"""Exercise real pipe/subprocess failure modes without opening any disk."""
import os
from pathlib import Path
import select
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

sys.path.append(str(Path(__file__).resolve().parents[1]/'source'))
import ntfs_read as nt


@unittest.skipUnless(os.name=='posix','macOS/POSIX pipe lifecycle')
class PrefixReaderTests(unittest.TestCase):
    def run_reader(self, body, timeout=3, expect_output=True):
        # Set up the stderr file and real pipe before measuring the reader. A
        # cold test interpreter on external storage can take longer than the
        # deadline we deliberately use to exercise a stalled helper.
        prelude = ("import os, signal, sys, time\n"
                   "signal.signal(signal.SIGTERM, signal.SIG_IGN)\n"
                   "os.write(1, b'R')\n")
        with tempfile.TemporaryFile() as errors, subprocess.Popen(
                [sys.executable, '-I', '-S', '-B', '-c', prelude + body],
                stdout=subprocess.PIPE, stderr=errors, bufsize=0) as child:
            try:
                self.assertTrue(select.select([child.stdout], [], [], 180)[0],
                                'Fixture interpreter failed to start')
                self.assertEqual(os.read(child.stdout.fileno(), 1), b'R')
                if expect_output:
                    self.assertTrue(select.select([child.stdout], [], [], 180)[0],
                                    'Fixture failed to produce its data or EOF')
                with patch.object(nt.tempfile, 'TemporaryFile', return_value=errors), \
                        patch.object(nt.subprocess, 'Popen', return_value=child):
                    start = time.monotonic()
                    try:
                        return nt.raw_prefix_read('fixture', '/not-a-disk',
                                                  '/Windows/System32/config/SYSTEM', 4096, timeout)
                    finally:
                        self.assertLess(time.monotonic() - start, 8)
                        self.assertIsNotNone(child.poll(), 'Reader was left running')
                        self.assertTrue(child.stdout.closed)
            finally:
                if child.poll() is None:
                    child.kill()

    def test_full_pipe_with_ignored_termination_is_reaped(self):
        data=self.run_reader('''import os,signal,time
signal.signal(signal.SIGTERM,signal.SIG_IGN)
signal.signal(signal.SIGPIPE,signal.SIG_IGN)
os.write(1,b'regf'+bytes(4092))
while True:
    try:os.write(1,b'x'*65536)
    except BrokenPipeError:time.sleep(0.01)
''')
        self.assertEqual(data,b'regf'+bytes(4092))

    def test_no_output_times_out_and_reaps(self):
        with self.assertRaisesRegex(nt.Refusal,'Timed out reading'):
            self.run_reader('time.sleep(30)', timeout=0.25, expect_output=False)

    def test_short_success_is_returned_for_callers_validation(self):
        self.assertEqual(self.run_reader("import os;os.write(1,b'short')"),b'short')

    def test_short_failure_reports_stderr(self):
        with self.assertRaisesRegex(nt.Refusal,'fixture failure'):
            self.run_reader("import sys;sys.stderr.write('fixture failure');sys.exit(3)")

    def test_eof_without_exit_is_bounded(self):
        with self.assertRaisesRegex(nt.Refusal, 'Timed out waiting'):
            self.run_reader('os.close(1);time.sleep(30)', timeout=0.25)


if __name__=='__main__':unittest.main()
