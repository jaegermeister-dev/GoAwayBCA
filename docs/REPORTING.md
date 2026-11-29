# Reporting a problem

Open the [bug-report form](https://github.com/jaegermeister-dev/GoAwayBCA/issues/new?template=bug_report.yml). It asks for the details below. Write **Unknown** when you cannot determine something, and explain if a log or report cannot be collected. The form cannot collect information from your Mac automatically.

Describe the actual symptoms, not just whether something "worked". Distinguish GoAwayBCA finishing deployment from Windows reaching the desktop, installing drivers and restarting successfully. Name the program or screen that displayed each error.

Include:

1. GoAwayBCA version and macOS version used to run it.
2. Mac model identifier and any relevant storage replacement or adapter.
3. Exact Windows version, edition, architecture and ISO build; whether the image was modified.
4. Drive model, logical-sector size if known, partition layout and available space.
5. What you selected, the exact error, and the last successful step.
6. Existing Windows/other OS installations, how they were installed, and installation order.
7. Whether setup and driver installation completed, and what happened after restarting.
8. OpenCore version if used, entries visible in each startup picker, and results with the native Option/Alt picker and OpenCore where available.
9. For Linux coexistence: distribution/version, bootloader/version, installation method/order and what still boots.

Attach the saved log and GoAwayBCA diagnostic/hardware report. The app collects much of this information automatically, but supplement anything missing or unknown. Photos of an exact boot error can also help.

Use **Save Log** after the problem, preferably before closing GoAwayBCA. Include **Collect Hardware Report** output if available. For an EFI diagnostic test, ZIP the complete relevant `Test-###` folder and state the GoAwayBCA version and each test's result. If collecting a report itself fails, include that failure in the saved log and explain it in the form.

If macOS behaves differently afterward, describe the specific symptoms and their timing. Include the OpenCore Legacy Patcher (OCLP) version, booted OpenCore version if known, startup route, and any macOS updates, root-patch changes, SIP changes or NVRAM resets. If reverting and reapplying root patches helped, state which patches were involved and what that repaired; timing alone does not establish the cause.

For repeated administrator prompts, say which action triggered each prompt and whether this happened within one continuously open app session or after closing and reopening it.

Do not reinstall Windows, erase partitions, remove OpenCore, disable SIP or repeat a risky action just to submit a report. Share existing evidence and describe any steps you have already taken. Include a link to related Reddit discussion so the history is preserved.

Review all reports for personal information before posting them. Never post passwords, private keys or a complete disk image. Reports are not uploaded automatically.

A community report is evidence about that particular configuration, not proof that every matching model behaves identically. T1 reports may be considered without a guarantee of a fix. T2-specific support is not provided.
