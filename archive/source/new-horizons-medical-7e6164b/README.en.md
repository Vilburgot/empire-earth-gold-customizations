# Mobile-treatment sources

**English** | [Português (Brasil)](README.md)

This directory preserves 14 modified files against Age of AI `7e6164b6742c54399492eba0bfa12d35f53ae24a`, including preceding mining/interface extensions. Applying the patch to clean extraction reproduced sources after CRLF/LF normalization. Hashes: `manifest.json`.

Produced DLL SHA-256: `4653d73e7a1d4c604506aaf9dd4e17d454b45fe220b67071206f3689b0cc8dbb`. Full build uses llvm-mingw 20261202, i686 and upstream checkers. On a clean copy apply `new-horizons.patch`, set `CC`/`PY` and run `sh build.sh`.

New `dll/engine/ambulance.c` restricts unit 630's native healing to after two stationary seconds. Hospitals/other sources retain original functions. Both games' addresses are checked before modifying two vtable points. Temporary movement state is not added to saves. `newh` belongs to the mod test pipe.

DLL requires corresponding databases, graphics, models, textures and sounds. Copying it alone installs neither Ambulance nor other customizations. Original model generator: repository-root `tools/generate_ambulance_assets.py`. Preparation/test scripts are in `archive/development/medical-update`: workspace records with local dependencies, not a portable installer.

Derived code retains GPL-3.0 and Age of AI's additional permission. No complete databases, original executables, reference recordings or decompiled OpenEE code are included. Read [behavior and test limits](../../../docs/en/25-ambulancias-misseis-e-vozes-robotizadas.md) before distribution.
