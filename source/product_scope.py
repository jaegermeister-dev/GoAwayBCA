"""Windows families supported by installation and by partition backup/restore."""
PRODUCT = 'GoAwayBCA'
BACKUP_FAMILIES = ('Windows 8.1', 'Windows 10', 'Windows 11')
INSTALL_FAMILIES = ('Windows 7', 'Windows 8') + BACKUP_FAMILIES


def require_family(family):
    if family not in INSTALL_FAMILIES:
        raise ValueError('Select a Windows 7, 8, 8.1, 10 or 11 image.')


def require_backup_family(family):
    if family not in BACKUP_FAMILIES:
        raise ValueError('Partition backup and restore support Windows 8.1, 10 and 11.')


def selectable_editions(editions):
    selected = [edition for edition in editions if edition.get('family') in INSTALL_FAMILIES]
    if not selected:
        raise ValueError('The selected media contains no supported Windows edition.')
    return selected
