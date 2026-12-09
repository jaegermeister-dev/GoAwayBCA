# Changelog

## 0.7.0-beta.7

Beta 7 adds support for installing Windows 7 SP1 x64 and Windows 8.0 on internal GPT partitions. Windows 8.0 on NVMe can use the optional storage driver. The release includes the matching source and pinned build inputs.

- Saved Files now offers **Select All** and **Unselect All**.
- At startup, choose **Try automatic disk check**. If Mojave denies the disk read, continue with the questionnaire in the same session.

### Windows 7 driver installation on MacBookPro11,4 and 11,5

Start `C:\BackToSevenSupport\BackToSeven Drivers Installer.exe` manually once. Reboot when the wizard asks and sign back in to the same Windows account each time. The number of stages depends on the drive’s **logical sector size**.

| Drive | Installer stages in order | Prompted reboots | Automatic UAC prompts after sign-in |
| --- | --- | ---: | ---: |
| 512-byte logical sectors | Prepare, install drivers, finish | 2 | 2 |
| 4096-byte logical sectors (4Kn) | Prepare, configure services, install drivers, finish | 3 | 3 |

After each prompted reboot, allow around 30–60 seconds for UAC to appear. If two minutes pass, check whether a UAC prompt or wizard is already open. If neither is open:

1. Enter `%TEMP%` in Explorer. Open the **Setup Log** from the run immediately before that reboot. Find **Results and rollback records** and open the exact session folder shown there. Both `Windows7-Resume.exe` and `Continue-Driver-Setup.exe` are in that folder, normally `C:\ProgramData\Windows7-Driver-Setup-{GUID}\`.
2. In that folder, type `cmd` into Explorer’s address bar and press Enter. Run `.\Windows7-Resume.exe --continue "%CD%"`.
3. Approve UAC and continue the wizard. This starts **Continue-Driver-Setup.exe** with the correct session argument.

### Fn keys and keyboard backlight on MacBookPro11,4 and 11,5

Fresh Windows 7 installations completed on both models. Fn keys and keyboard illumination worked on the 11,4. On the 11,5, Fn keys appeared unresponsive after a subsequent reboot. Opening Boot Camp Control Panel did not restore them. The cause and whether the keys would have responded after a delay are unconfirmed.

If the Fn keys or keyboard illumination seem unresponsive on **either model**:

1. Sign in normally. Open **Task Manager → Processes** and look for `Bootcamp.exe`, the tray utility that handles these controls. Its usual location is `C:\Program Files\Boot Camp\Bootcamp.exe`. Boot Camp Control Panel opens a separate program, `C:\Windows\System32\AppleControlPanel.exe`.
2. If the tray utility is missing from Task Manager, open Command Prompt and run `reg query "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run" /v Apple_KbdMgr` to see its registered startup path. If it points to the installed Boot Camp utility, copy that path into **Win+R**, start it as your normal user, and retry the keys.
3. If the entry or executable is missing, or the utility is running and the keys still do not respond, include that observation and the driver session’s `component-results.xml` in a bug report. The manual start is a troubleshooting step and has not been verified as a fix for the reported 11,5 behavior.

### Other Windows 7 limitations

- Windows Update has not been tested with this build. Use caution on all systems, especially drives with 4096-byte logical sectors (4Kn).
- On the 11,4 and 11,5, the built-in camera and Thunderbolt dock Ethernet are unsupported. Bluetooth discovered devices in testing. Pairing is unverified.
- Sleep can leave the machine apparently locked up. Windows can resume while input, SD, or dock hardware remains unresponsive until restart.

Implementation changes can cause regressions. Please report any bugs with the Mac model, Windows and GoAwayBCA versions, steps to reproduce, and relevant logs. If a previous build worked, include its version. [GoAwayBCA issue tracker](https://github.com/jaegermeister-dev/GoAwayBCA/issues)

## 0.6.0-beta.6 — 24 November 2026

Beta 6 simplifies EFI diagnostic creation: choose the Windows partition from disk information, then create a new target-bound diagnostic kit on that drive’s EFI partition. Windows files do not have to be readable in macOS to create the kit. This addresses the reported “NTFS root identity changed” discovery failure without requiring a Windows reinstall.

The custom Windows boot menu is now optional during installation. It is recommended for multiple Windows installations; a single installation can use the standard Microsoft boot path directly through OpenCore or the Mac’s Option/Alt picker. Choosing the standard path does not change the default startup disk. If other Windows installations already exist, the shared Windows entry will start the new installation; Rebuild Boot Menu can restore selection between them. Existing menu files are retained.

Advanced → Manage EFI Diagnostic Kits lists saved folders, their recorded GoAwayBCA versions and targets, and lets you choose which kits and logs to delete. Unselected kits are kept. Every new kit still gets its own Test-### folder. Unknown versions are labelled as unknown.

The general experimental EFI patch is no longer offered or applied to new supported Windows installations. Existing installations and helper files are not silently changed. Diagnostic tests continue to bypass a recognised old helper and also work with the standard boot path, without requiring a custom menu.

This is not a confirmed solution to the community MacBook5,1 boot failure. Please report what happened with each route and include the new diagnostic logs. Windows 7 and Windows 8 remain unsupported.

## 0.5.0-beta.5 — 23 November 2026

- Correct all three EFI diagnostic tests to bypass the recognised experimental Fix.efi helper and directly load its hash-verified Original.efi. Direct bootmgfw.efi entries remain direct.
- Record the configured menu executable, actual launched executable and its SHA256. Refuse unknown helpers or missing/mismatched original-loader records.
- Keep the three loading-method comparisons, target identities, normal per-installation BCD selection and separate numbered diagnostic logs.
- Explain that Test 3's experimental EFI-partition context can fail on an otherwise working installation. Preserve every older diagnostic folder.
- Leave Windows deployment, drivers, partition management, the normal menu and diagnostic partition scanning unchanged. The separately reported repeat-creation failure still needs the failed app/scan report; a fix for it is not claimed.

## 0.4.0-beta.4 — 23 November 2026

- Create `Test1.efi`, `Test2.efi` and `Test3.efi` for the exact Windows partition selected by the user.
- Each EFI automatically collects reports and attempts Windows immediately when launched; no numbered menu or start prompt.
- Compare current memory loading, firmware file-path loading, and EFI-partition boot context using the same selected Windows loader.
- Save separate numbered logs, raw returned EFI status and bounded exit text; report the underlying ACPI collection error and last table visited.
- Preserve every older diagnostic folder and log. New instructions identify the new folder and require a restart between tests.
- Keep Windows deployment, drivers, management, the normal boot menu and OpenCore handling unchanged. This is diagnostic functionality, not a confirmed boot fix for the reported older Mac.

## 0.3.0-beta.3 — 22 November 2026

- Fix Windows detection when creating EFI diagnostics, including immediately after an installation and after reopening the app.
- Bound registry-header reads and helper cleanup so the diagnostic scan cannot wait indefinitely; report the current scan stage.
- Show the packaged version in the application window title.
- Use short diagnostic folders such as `Test-001`. Creating a new tool preserves earlier tools and logs; use the newly generated folder for the latest test.
- Report unavailable PCI devices as a partial inventory with their addresses and counts. Genuine read/save failures remain errors, and the main boot log includes the PCI result.
- Keep the existing Windows installation, driver, uninstall and normal boot-menu behaviour. This release does not add Windows 7 or Windows 8 support.

The updated tool was created through the actual app and both diagnostic options were exercised on MacBookPro11,5. The boot-attempt log reached the selected Windows loader without a returned EFI error. Additional checks cover both bundled Python runtimes and isolated firmware environments with 512/4096-byte logical sectors and EFI 1.10. These results do not establish that the older Mac from a community report can now boot Windows: Beta 3 provides the corrected diagnostic collection needed to investigate it.

## 0.2.0-beta.2 — 19 November 2026

- Add Windows-partition-specific OpenShell EFI diagnostics: collect only, or collect and attempt the selected Windows boot, with logs flushed before handoff.
- Add experimental USB destinations, Internal/External tabs, actual-drive geometry checks, portable preparation and separate menus per physical drive.
- Add experimental Windows partition backup/restore with verified archives, source/destination comparisons, retained origin and restore history, and per-drive menu refresh.
- Add Backup / Restore and Advanced controls; rename the main action to Start Windows installation.
- Add safe Cmd+Q handling. Manual EFI mounting defaults to read/write; an existing read-only mount can be normally unmounted/remounted with consent.
- Use the new GoAwayBCA icon and expand the tested-hardware, troubleshooting and feature documentation.
- Keep the normal Windows menu firmware and the internal installation path; no installation optimisations or new older-host/firmware support.

Windows 7 and Windows 8 are not yet supported; support is being actively developed for a future update. The new USB and backup/restore paths are experimental and have not been physically boot-tested. Tests used disposable filesystem images, both bundled runtimes, native UI checks and isolated firmware VMs; they did not install Windows on the owner’s Macs.

## 0.1.0-beta.1 — 16 November 2026

First public beta of GoAwayBCA.

- Install Windows 8.1, 10 and 11 from macOS to existing internal GPT partitions using pure EFI booting.
- Confirm the Mac model and assess the Windows image, CPU capabilities, firmware and drive geometry.
- Download and prepare model-appropriate drivers, with saved-download reuse and compatibility guidance.
- Maintain a Windows-only boot menu with named entries, rebuild/rename tools and scans for externally added or removed installations.
- Manage recognised installations, review saved files for deletion, mount/unmount EFI partitions and collect diagnostics.
- Provide experimental boot-configuration recovery and guarded boot-menu deletion.
- Reuse administrator authorization for the running app session.
- Offer automatic disk-layout checks or manual declarations when SIP may prevent disk reads. **Continue as is / SIP is disabled** attempts the existing automatic check with current permissions and still stops on failed or incompatible checks.
- Include public-facing guidance, matching source, pinned build inputs and checksums. No private SSH/VNC test tools are bundled.

Windows 7 and Windows 8 are not yet supported; support is being actively developed for a future update.

Not included: USB installation destinations, Windows partition backup/restore, Leopard support, 32-bit EFI support or Linux/GRUB validation. Windows 11 and Mac models outside the documented test matrix are not claimed as physically tested.

This release retains the tested installation and boot-menu behaviour. The published source reproduces the approved app using the recorded toolchain and pinned dependency inputs; it does not substitute newly rebuilt dependency or firmware binaries.
