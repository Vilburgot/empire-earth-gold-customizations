# Circular initiative controls: local change

**English** | [Português (Brasil)](README.md)

This directory contains interface changes against version 2.2.0. At this historical stage there was no new release/installer; publication was to wait for the next group of improvements.

The patch changes three files: initiative controls, interface API helpers and the test inspection command. Complete copies follow the same subdirectories. Apply it to the modified 2.2.0 tree, not directly to upstream 772db66 without previous Gold extensions. Behavior/continuation: [chapter 22](../../../docs/en/22-controles-circulares-locais.md).

Original artwork is in repository-root `assets/ui/citizen-initiative`. Each game needs 27 SSTs in `Data/Textures/eegc`; the DLL alone does not contain images. PNGs are for inspection. PowerShell generators in root `archive/scripts` use Windows System.Drawing without game-extracted images/fonts.

Build uses `work/ageofai-update-772db66`, llvm-mingw 20261202 targeting i686 and project generators. Preserve `ui_control_set_always_dirty(b, 1)` together with original UIButton DrawText in the overlay pass. Without SetAlwaysDirty, the frame counter reaches zero after two frames and 3D terrain covers medallions.
