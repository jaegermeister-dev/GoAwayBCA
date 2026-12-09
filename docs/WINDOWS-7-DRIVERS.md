# Windows 7 drivers on MacBookPro11,4 and 11,5

Expect three runs of the driver wizard and two prompted restarts.

1. Start BackToSeven Drivers Installer.exe manually. Approve User Account
   Control (UAC), click Install, and restart when the wizard asks.
2. Sign back in to the same Windows account. The installer should request UAC
   automatically for Continue-Driver-Setup.exe. Allow around 30–60 seconds for
   the prompt to appear. Click Yes, click Install in the wizard, and restart
   a second time when prompted.
3. Sign in again and wait for the same automatic UAC prompt. Click Yes, click
   Install, and let the final run finish. Check the results shown by the wizard.

## If the prompt has still not appeared after a couple of minutes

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

   `.\Windows7-Resume.exe --continue "%CD%"`

4. Approve UAC and click Install in the wizard. This uses the same helper and
   session argument as the automatic sign-in entry. The helper starts
   Continue-Driver-Setup.exe with /RESUME pointing to that folder. A plain
   double-click omits the resume argument. Use the original installer only
   for the first run.

## Known limitations

Built-in camera and Thunderbolt dock Ethernet support are deferred on MacBookPro11,4 and 11,5. Bluetooth discovery worked in testing. Pairing has not been verified. After sleep, Windows can resume with input, SD or dock devices unresponsive until a restart.
