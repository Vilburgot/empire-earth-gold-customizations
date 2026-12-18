# Complete Windows installer

**English** | [Português (Brasil)](../19-instalador-windows.md)

Version 2.1.0 added [manual updates, rollback and recovery](20-atualizacoes-manuais.md). The architecture below records the installation foundation introduced in 2.0.0. For managed 2.0+ installations, the new flow replaced the old requirement to uninstall before switching versions.

## Result and origin

The preceding installer required Python and an existing Age of AI installation. It also lacked animated mining and the 80 new lines. The new EXE bundles the Python runtime, installation window, pinned Age of AI build with the Gold extension, 27 differential patches and 220 WAVs. The destination computer needs neither internet nor AI models.

A legitimate game installation is required. Original EXEs, complete databases, SSAs, saves, voice references and model weights are not distributed. The [current guide](../../INSTALL.md) describes usage and compatibility. Old snapshots remain preserved and must not be reapplied over the current stage.

## Compatibility and components

Targets are English GOG Empire Earth Gold files and 64-bit Windows. Windows 10/11 are the intended platforms, without claiming tests on every version. Upstream support for Steam, NeoEE or other builds does not make our patches compatible: deltas require the [manifest's](../../setup/manifest.json) exact bytes. An isolated LAA-flag difference is normalized in memory.

Included Age of AI is 772db66 plus the Gold mining extension. DLL SHA-256: `68ba50c2bd12ee487487902d28e04d9b1ab78b8803cc0e750f95ff9f5de88dfb`. There is no automatic network update. A known official Age of AI 0.2 installation was also tested as a source. Modified scripts/DLLs are protected and refused unless their hashes are known.

AoC inherits some base-game resources. Even when selecting only AoC, the base folder must be accessible if it contains a required original resource. An older addon with different EXEs requires uninstallation first. An already-final manual installation is recognized, but files merely found ready are not adopted as if backups existed.

Chapter-specific limits remain: 250 citizens in expanded original maps, 100 in Age of AI's own generator, up to 4 GiB virtual address space for x86 LAA EXEs, and base/AoC content differences. A 64-bit installer does not convert the game to 64-bit.

## Interface and execution

The window searches common paths and Windows uninstall entries for Gold. A folder can also be selected manually. Options cover game selection, optional reduced effects, dry-run checking, installation, verification and uninstall. A worker thread keeps the window responsive; controls and closing are blocked during an operation.

CLI arguments support automation and JSON reports through the same EXE, without external Python. The installer uses tasklist to check processes and the project's existing BSDIFF40/SSA readers. It does not change volume, resolution, GPU preference or the maintainer's personal files.

## Transactions and recovery

Outputs are reconstructed and SHA-256-checked before the first write. Running games and free space for files/backups are checked. The transaction record is saved under `.ee-gold-customizations/backups` before replacing files.

Each replacement uses a temporary file and atomic replacement. A write exception restores prior files and removes only new additions. This covers handled execution failures; automatic recovery from power loss or forced termination was not claimed. Transaction records and backups remain available for manual recovery.

Uninstall checks every file and backup first. If something changed later, it stops to preserve that edit. It restores original bytes and retains backup history. Game logs and empty directories may remain. Use the same root folder used during installation.

## Licenses and corresponding source

Age of AI retains GPL-3.0 and its additional permission for game integration. Complete modified-build sources, including C files, generated headers, configuration, tests and build scripts, accompany the EXE and install to `ageofai/source/ageofai-corresponding-source.zip`. `customizations-installer-source.zip` contains installer sources.

Licenses install under `ageofai/licenses`, alongside Age of AI's own licenses: Python, Tcl/Tk, PyInstaller and the zlib compression reader. [Upstream](https://github.com/Grille/Empire-Earth-Age-of-AI) retains its credits. [PyInstaller documents](https://pyinstaller.org/en/stable/runtime-information.html) its runtime and resources extracted into `_MEIPASS`. Tcl/Tk license texts came from official core-9-0-branch trees; source links are in the license directory.

The 220 lines are synthetic. Original references and models stay outside the package. Latin pronunciation is an artistic approximation without historical certification.

## Build and tests

Build tool: `tools/build_windows_setup.py`. Environment: Python 3.15.1 x64, PyInstaller 6.22.3, bsdiff4 1.4.4. The script uses the documented workspace, vanilla backups and modified Age of AI tree. It does not write to the game. It packages the already compiled and validated DLL after hash verification; it does not silently recompile C.

The resulting EXE runs in separate fixtures with Python removed from PATH. Checks cover vanilla installation without Age of AI, dry runs, unknown files, idempotent repetition, all component hashes, protection of subsequent edits, exact uninstall, individual-game selection, optional profile and Age of AI 0.2 update/restoration. A simulated write failure tests rollback in the same source engine.

Native tests start the EXE-installed fixture in both engines, adding legitimate-game prerequisites without replacing managed files. Initial fixtures lacked original scripts and Miles plugins in redist/win32. Without those audio drivers, the mixer exited before the match. Prerequisites were completed before final validation; mod DLL and patches needed no correction for that failure. Those original files are not distributed in the installer.

Final reports record [build](../../reports/windows-setup-build.json), [EXE tests](../../reports/windows-setup-tests.json), [base game](../../reports/windows-setup-native-ee.json) and [AoC](../../reports/windows-setup-native-aoc.json). Tested EXE hashes must match the build hash. Interface tests check construction, commands and control states; they do not replace visual review. Acting and pronunciation were not assessed by listening in these tests; long campaigns and multiplayer were not tested either.

The EXE is not digitally signed; Windows may report an unknown publisher. SHA-256 allows comparison with the published download, but is not a digital signature. The package does not automatically request administrator privileges; choose a writable folder.
