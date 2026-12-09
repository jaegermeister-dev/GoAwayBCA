"""Model/image guidance and release policy; no hardware or filesystem changes.

An enabled recommendation is NOT proof that a suitable EFI payload has been
implemented. The publisher must additionally validate the selected profile.
"""

WIN7_LIMITATIONS = ('Built-in camera, sleep/resume repair and Thunderbolt dock Ethernet are deferred. Bluetooth discovery was tested; pairing was not.')

RETRY_GUIDANCE = (
    'To retry, you must erase and reinstall ONLY that Windows partition. '
    'Back up its files. For a verified GoAwayBCA or BackToSeven installation, '
    'use Manage Installations to delete it, format its partition as empty NTFS, '
    'and update the boot menu. Other installations must be removed manually: '
    'format only their Windows partition, then use Rebuild Boot Menu. '
    'Manual formatting can leave boot files behind. '
    'Installation requires an empty exFAT or NTFS destination. '
    'Unknown EFI files are preserved and reported for manual review. This erases all files on that '
    'Windows partition: back them up first. Do not erase the whole disk, '
    'macOS, OpenCore or another Windows installation.'
)
CLEANUP_WARNING = (
    'This installation has verified creation records, but some EFI files may '
    'be shared or owned by another installer. '
    'You may still proceed after the additional warnings and both '
    'formatting confirmations. All files on the selected partition will be '
    'erased. Unattributed or shared EFI files must not be blindly deleted; '
    'Files left untouched are listed in your saved log. '
    'Leftover boot files may remain and could cause unusual or unexpected '
    'boot behaviour, including stale menu entries or failed boot attempts. '
    'The review lists the files we will leave untouched because ownership '
    'or exclusive use could not be established. OpenCore and Apple EFI files '
    'are never removed by this operation. Save the operation report and follow '
    'the Manual EFI Cleanup guide if you choose to review leftovers yourself; '
    'that cleanup must be done manually. Only attempt manual cleanup if you '
    'know what you are doing. A mistake can make macOS, Windows or another '
    'installed OS unbootable. If unsure, leave the files and ask for help.'
)
UNOWNED_WARNING = (
    'Not verified as created by GoAwayBCA or its BackToSeven component. '
    'GoAwayBCA cannot uninstall this installation. A missing or invalid record '
    'does not prove another tool created it. You may still add it to the Windows '
    'boot menu or rename its menu entry. To remove it, back up its files first, '
    'then manually format only its Windows partition and use Rebuild Boot Menu. '
    'Do not erase the whole disk, the EFI partition or another operating system. '
    'Shared or unidentified EFI files are preserved; rebuilding the menu does '
    'not promise to remove every boot file left by another installer.'
)


def efi_policy(model, family):
    """Choose the UI policy from the SELECTED image, never the ISO filename."""
    if family not in ('Windows 7', 'Windows 8', 'Windows 8.1', 'Windows 10', 'Windows 11'):
        raise ValueError('This build targets Windows 7, 8, 8.1, 10 and 11.')
    if model == 'MacBookPro11,5' and family == 'Windows 7':
        return dict(default_enabled=True, mandatory=True, show_choice=False,
                    status='tested-with-limitations', message=(
                        'Windows 7 has been confirmed working on MacBookPro11,5 '
                        'with the validated EFI fixes. These are required and '
                        'cannot be disabled for this model. ' + WIN7_LIMITATIONS))
    if model == 'MacBookPro11,4' and family == 'Windows 7':
        return dict(default_enabled=False, mandatory=False, show_choice=False, status='tested-stock',
                    message='Windows 7 boots on MacBookPro11,4 with its original EFI path. The 11,5 graphics fix is not applied; it prevented boot on this model. Intel Iris and HDMI audio use the original signed Intel drivers.')
    return dict(default_enabled=False, mandatory=False, show_choice=False,
                status='stock-efi', message=family+' uses its original EFI loader.')


def validate_efi_choice(model, family, enabled):
    policy = efi_policy(model, family)
    if type(enabled) is not bool:
        raise ValueError('EFI choice must be explicit.')
    if policy['mandatory'] and not enabled:
        raise ValueError('The validated Windows 7 EFI fixes are mandatory on ' + model)
    if not policy['show_choice'] and enabled != policy['default_enabled']:
        raise ValueError('This model/Windows combination has a fixed EFI policy.')
    return policy
