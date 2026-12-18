# Distributable addon installer (1.0.0 published / 1.1.0 local)

**English** | [Português (Brasil)](../14-instalador-distribuivel.md)

This chapter describes the old Python installer. For today's EXE installer, follow the [usage guide](../../INSTALL.md). The old installer already removed the need to run historical scripts manually. It installs the customizations alongside Age of AI and preserves the main mod DLL. Its code is in [installer/](../../installer), with PowerShell launchers at the root.

## Content and reconstruction

There are 24 BSDIFF40 deltas: nine for Empire Earth and fifteen for AoC. Local revision `1.1.0` uses 34,065 bytes (`34,053` in published release `1.0.0`). The manifest describes the source, destination, size and SHA-256 hashes of each delta and all 140 WAVs. Installation uses only the Python 3.10+ standard library, including bz2 for reading deltas; bsdiff4 is not required at install time.

For executables, Language.dll and RMV scripts, the source is the local file with an exact matching hash. Original databases are read from local SSAs, accounting for resources AoC inherits from the base game. No SSA is rewritten. Results are written as loose databases in Data/db, matching the validated installation. The PKWARE decompressor derives from the Age of AI reader, with license notices preserved.

The installer applies the tested final files: 250-citizen menu, expanded scripts, 1,000 points, 12 villagers per mine (with AoC Advanced Mining aligned to 12), transports, 12-person Cargo Truck, Staff Car 18–21, one Elite Units Department headquarters per AoC player and 140 integrated voices. Required configuration includes integration settings; the reduced graphics profile requires an explicit option.

## Verification before writing

All results are reconstructed and checked before creating a backup or changing the game. Checks cover the Age of AI DLL hash, patch sources and bytes, and final hashes. Original EXEs with LAA disabled are normalized in memory; other differences are not ignored.

Loose files from other mods and unknown versions are refused. Validated compatibility covers English GOG builds and Age of AI 0.2 or the DLL built from 772db66. Later versions must be assessed and added to the manifest, rather than automatically declared compatible.

## Recovery

Local copies, hashes and transaction records are kept in .ee-gold-customizations. Writes use temporary files and atomic replacement per file. An installation exception restores the transaction's files. This is not an atomic transaction across all files during a power failure; recovery records and backups remain on disk.

Uninstallation checks backups and current hashes before its first restoration. It refuses to overwrite subsequent changes unless --force is explicit. Only newly installed files are removed. Files already in the final state are recognized without being adopted, so an earlier manual installation does not acquire full automatic uninstallation.

## Tests performed

A test collection used verified original files, local SSAs, Age of AI 0.2 and EXEs without LAA. Both games received the addon. All 24 reconstructed files matched the validated final installation byte for byte. Tests covered:

- Complete dry run without mutation or backup.
- Refusal of unknown EXEs, loose databases from another mod, unvalidated DLLs and corrupted deltas, always before any change.
- Installation with the optional profile, verification of 304 content files and required settings.
- A second installation with no changes.
- Protection against uninstalling over a subsequently modified INI.
- Simulated restoration and complete uninstall, returning to exact prior bytes and removing only added files.

The [integration report](../../reports/addon-installer-tests.json) records these results. These tests establish file installation and recovery behavior. Game execution tests with updated Age of AI are documented [separately](13-atualizacao-772db66-e-staff-car.md), including 250-citizen matches and loading all 140 samples in both games.

## Distribution and licenses

The ZIP contains source code, manifests, deltas and all 140 synthetic WAVs. It excludes complete executables, DLLs, SSAs, complete databases, original recordings and model weights. The documented development DLL remained a local build; this addon neither installs nor downloads it.

The installer is distributed under GPLv3, preserving the applicable exception and notices in [THIRD_PARTY.md](../../installer/THIRD_PARTY.en.md). These do not grant rights to the game or actors' voices. The addon ZIP is available in release addon-v1.0.0; the earlier voice ZIP remains available for audio-only downloads.
