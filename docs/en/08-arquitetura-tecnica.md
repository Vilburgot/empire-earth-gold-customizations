# Binary formats and addresses in the analyzed build

**English** | [Português (Brasil)](../08-arquitetura-tecnica.md)

These addresses belong to the files identified in the manifest. They are not universal across versions, translations, editions or updates.

## Databases

| Database | Role |
|---|---|
| `dbworld.dat` | Global parameters, gatherer limit (`offset 636`) and budget (`offset 2148`) |
| `dbobjects.dat` | Objects, sounds, capacity, appearance and production lists |
| `dbtechtree.dat` | Epochs, prerequisites, costs, producers, buttons and events |
| `dbbuttons.dat` | Button textures and positions |
| `dbcivpowers.dat` | Civilization powers |
| `dbevents.dat` | Effect lists |
| `dbeffects.dat` | Effects, including technology activation |
| `dbsounds.dat` | Audio paths and parameters |
| `Language.dll` | Interface strings |

Base-game and AoC layouts differ. Research used the [community DB Editor](https://github.com/EE-modders/Empire-Earth---DB-Editor) schemas and Age of AI's tools without incorporating those complete projects into the publication.

### Technology groups

`dbtechtree.dat` is grouped by epoch rather than being one fixed-record list. Each group's count is one less than its effective size because the epoch root is included. In the analyzed AoC layout, the fixed portion is 272 bytes, followed by as many builder IDs as the last field specifies.

Losing the variable list or rebuilding only a global header shifts subsequent records. An object's own base technology must also be distinguished from technologies it can produce.

### Events and effects without a standard header

`dbeffects.dat` contains 2,000 raw 88-byte records with no leading count. `dbevents.dat` also lacks that header: each entry has a 100-byte name, sequence, effect count and variable IDs. A generic parser expecting a four-byte initial count fails on these files.

Empty event 1499 and effects 1899–1999 unlock the building and 100 clones. The reference was Market event 654, enabling construction with an effect of code 8.

### Variable sound paths

`dbsounds.dat` begins with a record count. Each record contains the path length, path bytes, a 100-byte name and eight four-byte integers. The path is not a fixed-size string. Integers include sequence, ID and engine parameters.

### Production list and count

The inspected `dbobjects.dat` layout provides up to 200 production slots. The list must be compact and accompanied by `Num techs it can build`. Editing only the technology, without the list and count, caused an early vehicle failure.

## Native sections

`.eud` was added to the AoC EXE for bonus, display and headquarters-limit helpers. The initial set occupied 272 bytes; later functions preserved installed sequences.

`.eevox` was added to each EXE for voice-selection code, mappings and mutable state. The final selection/loading sequence at this stage is 178 bytes. State is at `+0x180`, each profile's last position at `+0x184`, and the table at `+0x300` within the section.

| Location | Base | AoC |
|---|---:|---:|
| Local response | `0x53BB1D` | `0x54831C` |
| Patched sequence | `0x53BB33` | `0x548332` |
| Continuation | `0x53BB39` | `0x548338` |
| Return without response | `0x53BB62` | `0x548361` |
| Sound-object vector | `0x8D1F7C` | `0x8E867C` |
| Vector end | `0x8D1F80` | `0x8E8680` |
| `LoadMedia` | `0x4D49A6` | `0x4DA7E6` |
| Voice section | `0xA82000` | `0xA7C000` |

Within a sound object, `+0x14` is volume, `+0x18` is the sample and `+0x28` is the usage count. Loading must preserve the pointer despite volatile call registers.

## AoC Elite hooks

| Function/sequence | Address |
|---|---:|
| Power-record access | `0x683235` |
| Power copy | `0x6831D0` |
| Power name | `0x6831B3` |
| Category insertion | `0x681647` |
| Attribute dispatch | `0x681EE3` |
| Power application | `0x6832A3` |
| General formatter | `0x64E741` |
| List formatter | `0x67DE9F` |
| Visual prefix cleanup | `0x67D97D` |
| Production authorization | `0x563A25` |
| `.eud` start | `0xA7B000` |

Jumps respect complete instruction boundaries and reproduce the required effects or prologue before continuing. PE headers, alignment and `SizeOfImage` are also part of the patch; copying one jump does not reproduce the complete change.

Useful AoC counts for this configuration: headquarters 76, Dock 88, Airport 80, Space Dock 6, male citizen 74, female citizen 73. These are configuration invariants, not values to impose on another mod adding technologies.
