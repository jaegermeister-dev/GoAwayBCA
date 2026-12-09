"""The third SIP choice attempts a check; it never declares the disk safe."""
import argparse
import errno
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch
import startup_storage as s


NO_QUESTIONNAIRE = object()


class UserAutomaticCheck(unittest.TestCase):
    def exercise(self, choice, result, expected_error=None, declaration=NO_QUESTIONNAIRE):
        with tempfile.TemporaryDirectory() as temp:
            ui = Mock()
            replies = [choice]
            if declaration is not NO_QUESTIONNAIRE:
                replies.append(declaration)
            ui.request.side_effect = replies
            installer = s.StartupCheck(argparse.Namespace(work_dir=temp), interaction=ui)
            installer.ntfscat = 'fixture-ntfscat'
            status = {'status':'partial-or-unknown', 'automatic':False}
            with patch.object(installer, 'tools'), patch('startup_storage.DeploymentLock'), \
                 patch('drive_geometry.collect', return_value={'schema':1,'drives':{}}), \
                 patch('startup_storage.sip_status', return_value=status), \
                 patch('startup_storage.subprocess.check_output', return_value=b'MacBookPro11,4'), \
                 patch('mac_compatibility.load', return_value={'models':{}}), \
                 patch('startup_storage.inspect', return_value=result) as inspect:
                if expected_error:
                    with self.assertRaisesRegex(Exception, expected_error): installer.execute()
                else:
                    installer.execute()
                self.assertEqual(inspect.call_count, 1 if choice == 'automatic' else 0)
            self.assertEqual(ui.request.call_count, len(replies))
            if declaration is not NO_QUESTIONNAIRE:
                args, fields = ui.request.call_args
                self.assertEqual(args[0], 'layout_declaration')
                self.assertEqual(fields['denied_disks'], result['layout_read_denied'])
            self.assertEqual(json.loads((installer.session/'sip-status.json').read_text()), status)
            consent = installer.session/'startup-layout-consent.json'
            if declaration is NO_QUESTIONNAIRE or expected_error:
                self.assertFalse(consent.exists())
            else:
                record = json.loads(consent.read_text())
                self.assertEqual(record['basis'], 'user declaration')
                self.assertIs(record['automatic_layout_check'], False)
                self.assertEqual(record['declaration'], declaration)
            if choice == 'automatic':
                self.assertEqual(json.loads((installer.session/'startup-disk-check.json').read_text()), result)
                receipt = json.loads((installer.session/'sip-choice.json').read_text())
                self.assertEqual(receipt, {'choice':'automatic','detected_status':'partial-or-unknown','sip_changed':False})

    def test_current_permissions_can_pass_without_claiming_sip_disabled(self):
        self.exercise('automatic', {'blocked':[],'errors':[],'allowed':True})

    def test_hybrid_blocks_after_user_requests_automatic_check(self):
        self.exercise('automatic', {'blocked':['disk0: hybrid MBR'],'errors':[],'allowed':False}, 'THIS CONFIGURATION IS NOT SUPPORTED')

    def test_unreadable_does_not_fall_through_to_unchecked_session(self):
        self.exercise('automatic', {'blocked':[],'errors':['disk0: Operation not permitted'],'allowed':False}, 'could not be checked')

    def scan(self, layouts, partition_error=None, windows=False):
        disks = {'disk%d' % i: layout for i, layout in enumerate(layouts)}
        registry = {disk: {'node': {'Whole': True}} for disk in disks}
        listing = {'AllDisksAndPartitions': [
            {'DeviceIdentifier': disk, 'Partitions': [{'DeviceIdentifier': disk+'s1'}]}
            for disk in disks]}
        def info(device):
            return dict(DeviceIdentifier=device, IOKitSize=1024**3, DeviceBlockSize=512)
        def layout(device, block_size):
            value = disks[device]
            if isinstance(value, Exception):
                raise value
            return value
        def probe(part, ntfscat):
            if partition_error:
                raise partition_error
            return windows
        return s.inspect('fixture-ntfscat', listing, registry, info, layout, probe)

    def test_whole_disk_read_denial_offers_fresh_questionnaire(self):
        for code in (errno.EPERM, errno.EACCES):
            with self.subTest(errno=code):
                denied = PermissionError(code, 'denied', '/dev/disk1')
                result = self.scan(['gpt', denied])
                self.assertEqual(result['layout_read_denied'], ['disk1'])
                self.assertFalse(result['allowed'])
                self.exercise('automatic', result, declaration={'confirmed':True, 'remembered':False})

    def test_quitting_or_using_old_consent_after_denial_does_not_pass(self):
        result = self.scan([PermissionError(errno.EPERM, 'denied', '/dev/disk0')])
        for reply in (None, {'confirmed':False}, {'confirmed':True, 'remembered':True}):
            with self.subTest(reply=reply):
                self.exercise('automatic', result, 'cancelled', declaration=reply)

    def test_other_disk_findings_still_stop_after_layout_read_denial(self):
        denied = PermissionError(errno.EPERM, 'denied', '/dev/disk0')
        for other, message in [('hybrid', 'NOT SUPPORTED'), ('mbr', 'NOT SUPPORTED'),
                               (OSError(errno.EIO, 'read error'), 'could not be checked')]:
            with self.subTest(other=other):
                result = self.scan([denied, other], windows=True)
                self.exercise('automatic', result, message)

    def test_mbr_partition_read_denial_is_not_a_whole_disk_denial(self):
        denied = PermissionError(errno.EACCES, 'denied', '/dev/disk0s1')
        result = self.scan(['mbr'], partition_error=denied)
        self.assertEqual(result['layout_read_denied'], [])
        self.exercise('automatic', result, 'could not be checked')

    def test_instructions_do_not_inspect_disk(self):
        self.exercise('guide', None, 'csrutil disable')

    def test_invalid_or_cancelled_choice_does_not_inspect_disk(self):
        for choice in ('cancel', 'unknown', None):
            with self.subTest(choice=choice): self.exercise(choice, None, 'cancelled')


if __name__ == '__main__': unittest.main()
