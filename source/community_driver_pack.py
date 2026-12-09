"""Private driver-pack delivery. Never executes Windows code or installs drivers."""
import json
from pathlib import Path
from community_payload import stage as stage_payload, require, digest

INSTALLER_SHA256='d7633862c3dc64df4fdc7c0f52c0df07bf878c506e243734c4cb53f17c2343c5'
INSTALLER_BYTES=2447538
INSTALLER_NAME='BackToSeven Drivers Installer.exe'
GUIDE_NAME='READ-ME-FIRST.txt'
REPAIR_NAME='Repair graphics boot.cmd'
REPAIR_COMMAND=('@echo off\r\ncd /d "%~dp0"\r\n'
    'start "" /wait "%~dp0BackToSeven Drivers Installer.exe" /REPAIRGRAPHICS=1\r\n')

def recovery_matches(folder,model):
    path=Path(folder)/REPAIR_NAME
    if model!='MacBookPro11,5':return not path.exists()
    return path.is_file() and not path.is_symlink() and path.read_bytes()==REPAIR_COMMAND.encode('ascii')



def stage(manifest,source,installer,destination,model,family,opt_in):
    if not opt_in:return dict(status='skipped',files=[],drivers_executed=False)
    installer=Path(installer);destination=Path(destination)
    require(installer.is_absolute() and installer.resolve()==installer and installer.is_file()
        and not installer.is_symlink(),'Installer source is not a canonical regular file')
    require(installer.stat().st_size==INSTALLER_BYTES and digest(installer)==INSTALLER_SHA256,
        'Driver installer failed pinned integrity check')
    result=stage_payload(manifest,source,destination,model,family,True)
    # stage_payload performs model/OS/path checks and refuses destination reuse.
    data=installer.read_bytes()
    import hashlib
    require(len(data)==INSTALLER_BYTES and hashlib.sha256(data).hexdigest()==INSTALLER_SHA256,
        'Driver installer source changed during staging')
    with (destination/INSTALLER_NAME).open('xb') as out:out.write(data)
    require(digest(destination/INSTALLER_NAME)==INSTALLER_SHA256,'Installer copy verification failed')
    guide = Path(__file__).with_name('WINDOWS-7-DRIVERS.txt').read_text(encoding='utf-8')
    guide = guide.replace('\n', '\r\n')
    with (destination/GUIDE_NAME).open('x',encoding='utf-8',newline='') as out:out.write(guide)
    result['files'].extend([dict(path=INSTALLER_NAME,bytes=INSTALLER_BYTES,sha256=INSTALLER_SHA256),
        dict(path=GUIDE_NAME,bytes=(destination/GUIDE_NAME).stat().st_size,sha256=digest(destination/GUIDE_NAME))])
    if model=='MacBookPro11,5':
        with (destination/REPAIR_NAME).open('xb') as out:out.write(REPAIR_COMMAND.encode('ascii'))
        result['files'].append(dict(path=REPAIR_NAME,bytes=(destination/REPAIR_NAME).stat().st_size,sha256=digest(destination/REPAIR_NAME)))
    result.pop('private_engineering_only', None)
    result.update(status='driver-pack-staged', installer_complete=True)
    (destination/'payload.json').write_text(json.dumps(result,indent=2)+'\n')
    return result
