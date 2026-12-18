# Update to 772db66 and Staff Car 18–21

**English** | [Português (Brasil)](../13-atualizacao-772db66-e-staff-car.md)

## Adopted version

On 13 December 2026, Age of AI was updated while preserving the existing customizations. The same stage increased Staff Car speed and added upgrades.

The release page and GitHub API still showed **0.2** as the published release, with files dated 9 December 2026. The main branch had later changes, whose changelog identified the next version as **0.3, not yet released**.

The installed update was therefore a **local development build**, preceding official release 0.3:

```text
commit: 772db66e123b97fc28ab66b9117756e6898ca398
commit date: 2026-12-13
toolchain: llvm-mingw 20261202, i686 target
new DLL SHA-256:
762f7f33c21da679155bb4df7893899e9f490330a7b494f2716279f5137c077a
```

The checkout was kept separate from its predecessor and pinned to this commit. The project's `build.sh` ran without the automatic-install argument. Compilation and project checks exited with code zero. Installation was performed separately, preserving local files.

## Previous backup

A snapshot preserved **434 files, approximately 90.35 MB**: mod components, configuration, customized executables, loose databases, startup scripts and voices. Copying complete original SSA archives was unnecessary.

```text
backup-update-0.3-dev-20261213-132651
```

The manifest and added-file list allow restoration of the previous set. Recovery also undoes the new car speed adjustment. A sanitized reference is in `archive/restoration/Restaurar-antes-da-atualizacao-0.3.ps1`; operational scripts and backups remain local.

## Installation and configuration migration

The same new DLL and tools were installed in the base game, expansion and mod copy at the collection root. Mod language files, personalities and documentation were updated. Comparison with the previous official ZIP showed the installation's personality files were original; only the INI had local changes.

The new INI served as a template, with all **281 existing options** restored. No keys had been removed in this interval. The new `general.diplomacy_screen` key kept the project's default: disabled. The update therefore did not automatically enable a different experimental interface.

Existing `setup.eeai` and `texfix.eeai` files were preserved. Customized EXEs were not replaced: their SHA-256 hashes still matched the preceding snapshot. The `.eud` and `.eevox` sections, 250-citizen menu and naming/single-headquarters hooks did not need reapplication.

## Staff Car: three speed upgrades

The changed object is **397**, `x11 German Staff Car`. Its internal speed was approximately `0.7`, displayed as 14. Its upgrade table was entry zero, without progression.

Base speed became approximately `0.9`, displayed as **18**. A dedicated table was added to `dbupgrade.dat`, associated only with the Staff Car:

| Parameter | Value |
|---|---|
| New base-game table | ID 69; 70 tables total |
| New AoC table | ID 76; 77 tables total |
| Relative speed increment | `1/18` per upgrade |
| Maximum upgrades per attribute | 3 |
| Speed cost factor | 0.65 |
| Other offered attributes | None, zero coefficients |

The native system adds increments based on the initial value, with a minimum internal speed increment of `0.05`. Standard results:

| Purchased upgrades | Observed internal value | Equivalent display |
|---:|---:|---:|
| 0 | 0.899999976 | 18 |
| 1 | 0.949999988 | 19 |
| 2 | 1.000000000 | 20 |
| 3 | 1.049999952 | 21 |

Cost follows the native type, level and table-factor rules. Upgrade availability also depends on match rules and native upgrade points. Civilization or scenario bonuses may change statistics; no global cap was added to cancel them.

Cargo Truck speed did not change. Its capacity remains 12. Staff Car remains available at the Siege Factory from WW1.

## Tests with the new build

| Check | Base | AoC |
|---|---:|---:|
| Executable specifications, all satisfied | 4332 | 4295 |
| Loaded personalities | 6 | 6 |
| New WAVs loaded by the engine | 140 | 140 |
| Distinct new samples | 140 | 140 |
| Native Staff Car progression | 18–19–20–21 | 18–19–20–21 |
| Car table maximum | 3 | 3 |
| Citizens in test match | 125 + 125 | 125 + 125 |
| Scheduled test termination | Exit code 0 | Exit code 0 |

Progression ran through native statistics functions in a test instance, rather than being calculated only in Python. Temporary private statistics were created for the car type and incremented three times; personal-match units were untouched.

Short tests generated Continental maps with one human and one AI, 250 requested citizens, total population limit 4000 and termination after two simulated minutes. Human counts were `32:125 480:125`, plus the starting center. Existing autosave intervals were ten minutes, longer than the tests. Save files used only to enter map generation retained their hashes.

These tests are not a giant-battle benchmark or a full resumption test for every older save. Voice and display hooks also passed their emulated tests again.

## Reports

- [Build, files and hashes](../../reports/update-ageofai-772db66.json).
- [Old and new configuration keys](../../reports/update-config-key-differences.json).
- [Staff Car in both installations](../../reports/staff-car-speed-18-21.json).
- [AoC loading and progression](../../reports/update-Carregamento-AoC.json).
- [Base-game loading and progression](../../reports/update-Carregamento-base.json).
- [Short AoC match](../../reports/update-Partida-AoC.json).
- [Short base-game match](../../reports/update-Partida-base.json).

The installation manifest was updated to 33 relevant files. Earlier reports remain evidence of earlier stages. The 140-voice ZIP did not change, because its WAVs were preserved byte for byte.
