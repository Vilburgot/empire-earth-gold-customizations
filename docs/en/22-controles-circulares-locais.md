# Initiative and Search Range as circular buttons

**English** | [Português (Brasil)](../22-controles-circulares-locais.md)

Circular controls are part of version 2.3.0. This chapter describes implementation, testing and the local history before publication.

## What changed

Both controls moved out of the villager attributes panel. The game also uses that space for work and cargo information, causing text overlap during tasks.

Initiative occupies the circle above Stop. Search Range is to the right of Stop, following the existing command grid. Positions come from native rectangles 327 and 325; new controls have their own IDs, 47000 and 47001. No lines are reserved in the portrait panel anymore.

Original icons show a pickaxe with an arrow for Initiative and a compass for Search Range. Gold borders follow the command style. Medallions display ON, OFF or MIX for initiative, and a percentage or MIX for range. Every image has normal, highlighted and pressed appearances: nine states and 27 transparent SST files.

Hovering shows an English description in the native help bar, stating the current setting and click action. Text is short because the bar has one line; longer descriptions and line breaks were clipped.

Rules remain unchanged: Initiative starts enabled, initial range is 20%, and clicks cycle through 10%, 15%, 20%, 30% and 40%. Disabling initiative preserves current tasks and manual orders. Multiple selection, mixed states, male-citizen restriction and saved preferences continue working.

## Implementation

The development tree is `work/ageofai-update-772db66` in the workspace. Three files changed:

- `dll/engine/gold_initiative_ui.c`: positioning, state icons, native help and medallion drawing.
- `dll/game/api/ui.c`: helpers for the help vtable, bitmap positioning, texture parameters and UIButton's current image.
- `dll/test/control.c`: reading help through `controls help <index>` for validation.

Controls remain native UIButtons. Images load through the game's texture manager. Code configures color, alpha and filtering like native buttons and uses UIButton setters to retain image references.

Medallions draw during the overlay/text pass with `ui_control_set_always_dirty(b, 1)` enabled. Positions 327 and 325 sit over 3D terrain, which redraws every frame. Keeping `SetAlwaysDirty` ensures `UIControl::CopyData` renews drawing while the button is visible, even after original `UIButton::DrawTextA` decrements `m_drawFrames`. Relying only on the polygon pass, or disabling `always_dirty`, made icons disappear after two frames even though click areas and help remained active. Drawing also recalculates position and scale from the current button rectangle for resolution changes. The cache retains nine states and three appearances each.

Final DLL SHA-256:

```text
9e791a9aff58c5e321045b96f083401a5370a20d60075fa0b1c65115815f6938
```

No database, game executable, map script or voice file needed changes. Installation records compare other files against the preceding snapshot. All 220 WAVs remain checked by the verifier.

## Files and reproduction

The [sources and patch](../../archive/source/circular-initiative/README.en.md) record changes against the modified 2.2.0 tree. Artwork is in repository-root `assets/ui/citizen-initiative`, with inspection PNGs, 27 SSTs and a hash manifest. Each game needs these SSTs in `Data/Textures/eegc`; replacing only the DLL leaves an incomplete installation.

`create_circle_icons.ps1` and `package_circle_icons.ps1` in `archive/scripts` generate artwork with System.Drawing and package 32-bit SST/TGA. They use no images or fonts extracted from the game. Operational copies are in `work/`, with `validate_circle_ui.py`, `validate_initiative.py` and `validate_circle_final.py`. Tests depend on workspace sources, tools and isolated legitimate game copies; they are not player installers.

The full build ran through `work/build_gold.ps1`, using llvm-mingw 20261202 for i686 and upstream generators/checkers. Final log: `work/circle-ui-build.log`.

## Tests

Tests used separate game copies and the final DLL. Visual inspection covered 800×600 in the base game and 1920×1080 in AoC.

- Virtual-mouse medallion clicks, both buttons' native events and pixel checks showing both medallions remain visible when idle, building and in mixed selections.
- Five ranges, corresponding icons and help reflecting current state.
- Multiple selection, mixed state and hidden controls for a selected female villager.
- Native BuildRepair on a foundation, with increasing building HP and buttons at command positions.
- Full policy regression: ON/20% defaults, idle ON/OFF, manual mining while OFF, actual range boundary, save/load and all 14/15 epochs.
- 4,332 base-game compatibility checks and 4,295 AoC checks.

Results: [interface tests](../../reports/local-circular-initiative/native-ui-tests.json), [base regression](../../reports/local-circular-initiative/policy-regression-ee.json), [AoC regression](../../reports/local-circular-initiative/policy-regression-aoc.json). Maintainer visual review may still guide adjustments. Tests do not cover prolonged matches, multiplayer or every resolution/Windows scaling combination.

![Panel during base-game construction](../assets/circular-initiative/citizen-building-ee.png)

![Panel during Art of Conquest construction](../assets/circular-initiative/citizen-building-aoc.png)

## Local installation and restoration

Installation replaced six mod components across the collection root and both game folders and added 54 texture files. The local manifest checked 90 files and identified this stage as unpublished development. The [installation record](../../reports/local-circular-initiative/installation.json) contains hashes, files and backup information.

Backup at collection root:

```text
backup-circular-initiative-20261214-092455
```

[Restore-before-circular-initiative.ps1](../../archive/restoration/Restore-before-circular-initiative.ps1) checks current files and backup copies before restoring preceding components and removing only added textures. Run with games closed. Optional RepositoryRoot also restores the repository manifest; without it, restoration affects only game files. Operational copy: `outputs/Restore-before-circular-initiative.ps1` in the workspace.

## Distribution and future versions

The fix was completed and checked locally before preparing 2.3.0. That installer includes the 27 SSTs with the DLL; 2.2.0 remains preserved as an earlier release.

Future packages must include the new DLL and textures, retain corresponding source and repeat clean-install, direct-update, rollback and recovery tests for supported versions. Every release must remain complete and cumulative, downloaded manually from GitHub. GitHub prose must pass through humanizer:humanizer.

## Final check after the redraw fix

An independent review confirmed DLL 9e791a9aff58c5e321045b96f083401a5370a20d60075fa0b1c65115815f6938 in the build tree and all three installation folders. Applying the archived patch to preceding sources exactly reproduced the three current files.

Capturing 12 consecutive frames per game confirmed both medallions in every frame. Mining with visible cargo 1/15 was also captured: cargo stays in the citizen panel without control overlap. Help, clicking, construction and policies were retested. See [visual persistence](../../reports/local-circular-initiative/persistence-audit.json) and [final audit](../../reports/local-circular-initiative/completion-audit.json).

![Mining citizen with cargo and controls outside the attributes panel](../assets/circular-initiative/citizen-loaded-aoc.png)

Restoration testing found that Get-FileHash was unavailable in the test's PowerShell. The script now calculates SHA-256 through .NET and also checks the manifest copy before restoring it. In a temporary folder it refused external edits, corrupted backups and paths outside the root, then restored prior files, removed only the 54 new textures and accepted an idempotent second run. No real game files were restored during testing. See the [restoration report](../../reports/local-circular-initiative/restoration-tests.json).

This audit required no further DLL change. Version 2.3.0 combines the validated DLL and icons; earlier local records preserve the development sequence.
