"""Private candidate checks with file fixtures and no physical devices."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch
import zipfile

import install_backtoseven
import install_multiboot
import install_unified
import installation_policy
import product_scope
import win7_iso_source
import win8_nvme


ROOT = Path(install_unified.__file__).resolve().parent


class RestoredInstallation(unittest.TestCase):
    def test_selected_model_and_image_enter_the_original_engine(self):
        for model in ('MacBookPro11,3', 'MacBookPro11,4', 'MacBookPro11,5'):
            for family in product_scope.INSTALL_FAMILIES:
                with self.subTest(model=model, family=family):
                    owner = install_unified.UnifiedInstaller(Mock(), Mock())
                    selection = dict(model=model, edition=dict(family=family))
                    owner.prepare_installation_selection = Mock(return_value=selection)
                    with patch.object(install_backtoseven.BackToSevenInstaller, 'execute') as special, \
                         patch.object(install_multiboot.MultiBootInstaller, 'execute') as common:
                        owner.execute()
                        special_case = family == 'Windows 7' and model in ('MacBookPro11,4', 'MacBookPro11,5')
                        (special if special_case else common).assert_called_once_with(owner)
                        (common if special_case else special).assert_not_called()
                    self.assertNotIn('_unified_selection', owner.__dict__)

    def test_original_media_and_staged_driver(self):
        delta = ROOT / 'private-win7-delta/win7-compatibility.delta.wim'
        self.assertEqual(delta.stat().st_size, win7_iso_source.DELTA_BYTES)
        with delta.open('rb') as f:
            h = hashlib.sha256()
            for chunk in iter(lambda: f.read(2**20), b''):
                h.update(chunk)
        self.assertEqual(h.hexdigest(), win7_iso_source.DELTA_SHA256)
        driver = (ROOT / 'private-nvme/stornvme.sys').read_bytes()
        self.assertEqual(hashlib.sha256(driver).hexdigest(), win8_nvme.DRIVER_SHA)
        kit = json.loads((ROOT / 'community-support-release.json').read_text())
        with zipfile.ZipFile(str(ROOT / kit['asset'])) as z:
            self.assertEqual(hashlib.sha256(z.read('BackToSeven Drivers Installer.exe')).hexdigest(),
                             'd7633862c3dc64df4fdc7c0f52c0df07bf878c506e243734c4cb53f17c2343c5')

    def test_optional_nvme_is_selected_by_drive_and_family(self):
        owner = Mock()
        tgt = dict(disk=dict(DeviceIdentifier='disk99'))
        for family, bus, expect_prompt in [('Windows 8','NVMe',True), ('Windows 8','SATA',False),
                                          ('Windows 7','NVMe',False), ('Windows 10','NVMe',False)]:
            tree = [{'BSD Name':'disk99','Whole':True,'Protocol Characteristics':{'Physical Interconnect':bus}}]
            for choice in (True, False):
                owner.interaction.request.reset_mock()
                owner.interaction.request.return_value = choice
                with patch('install_windows7.plist_command', return_value=tree):
                    self.assertEqual(win8_nvme.configure(owner, tgt, dict(family=family)), choice and expect_prompt)
                self.assertEqual(owner.interaction.request.called, expect_prompt)

    def test_hardware_policy_and_family_scope(self):
        self.assertTrue(installation_policy.efi_policy('MacBookPro11,5','Windows 7')['mandatory'])
        for model in ('MacBookPro11,3', 'MacBookPro11,4'):
            self.assertFalse(installation_policy.efi_policy(model,'Windows 7')['mandatory'])
        for family in ('Windows 7', 'Windows 8'):
            product_scope.require_family(family)
            with self.assertRaises(ValueError):
                product_scope.require_backup_family(family)
        with self.assertRaises(ValueError):
            product_scope.require_family('Windows Vista')
