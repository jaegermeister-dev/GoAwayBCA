# Build GoAwayBCA Beta 7

The matching-source archive includes the native and Python sources, pinned build inputs, hashes, and the recipe for reproducing the app. Use an Intel Mac and an ordinary user account. The compiler and SDK are specified in recipe/toolchain.json.

Extract the matching-source archive. From its top-level directory, run:

    python3 -I -B build.py --inputs inputs/GoAwayBCA-Beta-7-Build-Inputs.zip --output ../GoAwayBCA-rebuilt --skip-ui-check

Use --toolchain /path/to/CommandLineTools for a relocated matching toolchain. The output must be a new directory. The native app and CPU probe compile from source. Runtime dependencies, driver installers and EFI binaries come from the pinned inputs. The build verifies the code signature and compares every file, permission mode and symbolic link with recipe/APP-FILE-HASHES.json. Both bundled Python runtimes exercise the install, startup and diagnostic checks.

The GUI self-test opens a window. Omit --skip-ui-check when you want to run it. Component sources are under source/ and third-party/. Dependency recipes, associated notices and toolchain details are included. The input ZIP is supplied with the matching-source download.
