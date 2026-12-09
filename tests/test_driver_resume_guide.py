"""Exercise fresh and cached Windows 7 driver delivery without a physical disk."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
import zipfile
from unittest.mock import patch

import community_download as download
import community_driver_pack as pack
from community_payload import AMD, INTEL, MODELS, SHARED


class DriverResumeGuide(unittest.TestCase):
    def test_model_specific_driver_pack_and_cached_guide_refresh(self):
        resources = Path(pack.__file__).resolve().parent
        release = json.loads((resources / 'community-support-release.json').read_bytes())
        guide = (resources / 'WINDOWS-7-DRIVERS.txt').read_text(encoding='utf-8')
        expected = guide.replace('\n', '\r\n').encode('utf-8')
        self.assertIn('Windows7-Resume.exe --continue "%CD%"', guide)
        self.assertIn('Continue-Driver-Setup.exe', guide)
        for model in MODELS:
            with self.subTest(model=model), tempfile.TemporaryDirectory() as temp:
                root = Path(temp).resolve()
                (root / 'original').mkdir()
                inventory = {'status': 'PASS', 'private_engineering_only': True, 'files': []}
                for group in SHARED + AMD + INTEL:
                    models = list(MODELS) if group in SHARED else [MODELS[0] if group in AMD else MODELS[1]]
                    relative = 'Payload/' + group + '/fixture.dat'
                    path = root / 'original' / relative
                    path.parent.mkdir(parents=True)
                    data = group.encode('ascii')
                    path.write_bytes(data)
                    inventory['files'].append(dict(path=relative, bytes=len(data),
                        sha256=hashlib.sha256(data).hexdigest(), models=models))
                installer = root / pack.INSTALLER_NAME
                with zipfile.ZipFile(resources / release['asset']) as archive:
                    installer.write_bytes(archive.read(installer.name))
                folder = root / 'BackToSevenSupport'
                pack.stage(inventory, root / 'original', installer, folder, model, 'Windows 7', True)
                self.assertEqual((folder / pack.GUIDE_NAME).read_bytes(), expected)
                self.assertEqual((folder / pack.REPAIR_NAME).exists(), model == 'MacBookPro11,5')
                saved = dict(root=root, receipt={})
                self.assertIs(download.refresh_installer(saved, model, 'Windows 7', resources,
                    root, lambda message: None), saved)
                (folder / pack.GUIDE_NAME).write_bytes(b'old instructions')
                with patch.object(download.publisher, 'load_recipe', return_value=inventory):
                    refreshed = download.refresh_installer(saved, model, 'Windows 7', resources,
                        root, lambda message: None)
                new = refreshed['root'] / 'BackToSevenSupport'
                self.assertEqual((new / pack.GUIDE_NAME).read_bytes(), expected)
                self.assertEqual((new / pack.INSTALLER_NAME).read_bytes(), installer.read_bytes())
                self.assertEqual((folder / pack.GUIDE_NAME).read_bytes(), b'old instructions')
