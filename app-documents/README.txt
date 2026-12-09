GoAwayBCA Beta 7

Install and manage Windows 8.1, Windows 10 and Windows 11 from Intel macOS, using an existing internal or experimental USB GPT partition and pure EFI booting. A USB installer is not required.
Windows 7 SP1 x64 and Windows 8 are supported on internal GPT partitions. Windows 8 NVMe driver preparation is optional and experimental.

Before starting
- Make a full backup. This app does not create or resize partitions. Prepare an empty exFAT or NTFS partition yourself; installation formats the selected partition after confirmations.
- Use an official, unmodified Windows ISO and verify its hash yourself. The app does not enforce an original ISO. You are responsible for your Windows licence and activation.
- Hybrid MBR and MBR-based Windows installations are not supported. Read the launch questions carefully. A normal GPT protective MBR is not a hybrid MBR.
- If Windows already exists, back it up before changing partitions. Where possible, shrink its partition from Windows Disk Management. This is a precaution, including for pure EFI Boot Camp installations.

Using the app
1. Open GoAwayBCA and approve administrator authorization. The authorization lasts for this running app session.
2. Complete the disk-layout check or manual confirmations. The app never changes SIP. Try automatic disk check uses the current permissions. If macOS denies the whole-disk read, choose Open questionnaire to confirm the layout yourself, or Quit if you are unsure.
3. Choose the ISO, click Start Windows installation, confirm your actual Mac model and follow the Windows edition, driver and destination prompts.
4. Review the destination and all formatting confirmations. Wait for the completion dialog before restarting.
5. Use Windows in OpenCore, or hold Option/Alt at startup and choose Windows or EFI Boot. Complete Windows setup and install the selected drivers.
6. Finish one Windows installation, including drivers and a successful restart, before preparing another. Windows can change boot files during setup. This order is recommended, even where simultaneous preparation might work.
7. Use Saved Files to review preparation files and driver downloads when you no longer need them. Files are not automatically deleted after a successful installation.

Tools include installation management, Windows boot-menu rebuild/rename, EFI mount/unmount, saved-file cleanup, hardware/boot diagnostics and experimental boot-configuration recovery. Review each tool's warnings before confirming. EFI backups do not back up Windows data. The Windows menu does not manage macOS or Linux.

Host range: Intel OS X Lion 10.7 through macOS Tahoe. Testing has included Mavericks, Mojave, Monterey and Tahoe across MacBookPro11,3, 11,4 and 11,5; this does not mean every host/Windows/model combination was tested. Windows 8.1 and 10 installations and menu coexistence have been tested on these Macs, including 4096-byte logical-sector storage on the 11,4. Windows 11 is available with compatibility guidance, but was not part of that installation test matrix. Older hosts and other models may need fixes based on reports.

The app simplifies EFI diagnostic creation: choose the Windows partition from disk information, then create a new target-bound diagnostic kit on that drive’s EFI partition. Windows files do not have to be readable in macOS to create the kit. This addresses the reported “NTFS root identity changed” discovery failure without requiring a Windows reinstall.

The custom Windows boot menu is now optional during installation. It is recommended for multiple Windows installations; a single installation can use the standard Microsoft boot path directly through OpenCore or the Mac’s Option/Alt picker. Choosing the standard path does not change the default startup disk. If other Windows installations already exist, the shared Windows entry will start the new installation; Rebuild Boot Menu can restore selection between them. Existing menu files are retained.

Advanced → Manage EFI Diagnostic Kits lists saved folders, their recorded GoAwayBCA versions and targets, and lets you choose which kits and logs to delete. Unselected kits are kept. Every new kit still gets its own Test-### folder. Unknown versions are labelled as unknown.

The general experimental EFI patch is no longer offered or applied to new supported Windows installations. Existing installations and helper files are not silently changed. Diagnostic tests continue to bypass a recognised old helper and also work with the standard boot path, without requiring a custom menu.

This is not a confirmed solution to the community MacBook5,1 boot failure. Please report what happened with each route and include the new diagnostic logs.

Experimental USB destinations and Windows partition backup/restore remain available. Leopard support and installation support for 32-bit EFI Macs are not included. Further installation optimisations and Linux/GRUB interaction testing remain future work.

Windows 7 driver setup on MacBookPro11,4 and 11,5

Expect three runs of the driver wizard and two prompted restarts.

1. Start BackToSeven Drivers Installer.exe manually. Approve User Account
   Control (UAC), click Install, and restart when the wizard asks.
2. Sign back in to the same Windows account. The installer should request UAC
   automatically for Continue-Driver-Setup.exe. Allow around 30–60 seconds for
   the prompt to appear. Click Yes, click Install in the wizard, and restart
   a second time when prompted.
3. Sign in again and wait for the same automatic UAC prompt. Click Yes, click
   Install, and let the final run finish. Check the results shown by the wizard.

If the prompt has still not appeared after a couple of minutes

First check whether a UAC prompt or driver wizard is already open. If it is,
continue with that copy. If neither is open, use the saved session from the
driver run that just requested the restart.

1. In Explorer, type %TEMP% into the address bar. Open the Setup Log .txt file
   for the driver run immediately before that restart. Look for the line
   containing "Results and rollback records". Copy the full folder path after
   it, including the braces. Each run can create a different session folder.
2. Paste that path into Explorer's address bar and press Enter. It normally
   begins with C:\ProgramData\Windows7-Driver-Setup-{ and contains both
   Windows7-Resume.exe and Continue-Driver-Setup.exe. If you cannot identify
   the session from that log, save the log for support rather than guessing.
3. In that folder, type cmd into Explorer's address bar and press Enter. In
   the Command Prompt that opens, run this exact command, including the quotes:

   .\Windows7-Resume.exe --continue "%CD%"

4. Approve UAC and click Install in the wizard. This uses the same helper and
   session argument as the automatic sign-in entry. The helper starts
   Continue-Driver-Setup.exe with /RESUME pointing to that folder. A plain
   double-click omits the resume argument. Use the original installer only
   for the first run.

Built-in camera and Thunderbolt dock Ethernet support are deferred on MacBookPro11,4 and 11,5. Bluetooth discovery worked in testing. Pairing has not been verified. After sleep, Windows can resume with input, SD or dock devices unresponsive until a restart.

Keep the Payload folder beside the installer. Use the Boot Camp Trackpad tab to change scrolling or tapping. On MacBookPro11,5, Repair graphics boot.cmd can check the recorded boot route if accelerated graphics later stops working.

Changes in this beta may affect features that worked in earlier versions. Please report bugs on the GoAwayBCA issue tracker with your Mac model, Windows version, app version, steps and saved log. If an earlier build worked, include its version.
https://github.com/jaegermeister-dev/GoAwayBCA/issues
