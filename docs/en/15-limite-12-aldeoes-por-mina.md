# Limit of 12 villagers per gold, stone and iron mine

**English** | [Português (Brasil)](../15-limite-12-aldeoes-por-mina.md)

## Engine diagnosis

On 13 December 2026, the simultaneous villager limit for **gold, stone and iron** mines changed from **6 to 12**. Changes and tests were documented locally before publication.

Inspection of `dbobjects.dat`, `dbworld.dat`, executables (`Empire Earth.exe`, `EE-AOC.exe`) and Age of AI source (`0.3-dev`, commit `772db66`) established that the original six-gatherer cap **is not an individual mine-object attribute** in `dbobjects.dat`:

1. Stone objects (`IDs 38, 135, 279, 280, 281, 394, 408`, `Resource type = 4`), gold objects (`IDs 50, 517, 518, 519, 520, 521`, `Resource type = 5`) and iron objects (`IDs 224, 616, 617`, `Resource type = 6`) have `Square occupied = 1`, `Resource amount = 300000.0` and no dedicated worker-capacity field.
2. The limit comes from global record **22** (`ID = 22` / `0x16`, `Sequence number = 23`) in `Data/db/dbworld.dat`, internally named **`Mining Limit`** (`Language.dll`, string `29681`).
3. `EEUGGather::HasOpenGatherSlot` (`0x610E56` base; `0x623757` AoC) first calculates perimeter geometry, excluding farms (`type 0x2A`, fixed at `1`). A `1×1` resource has four cardinal cells weighted two each (eight subpositions), plus four diagonal cells weighted one each (four subpositions). Unobstructed capacity is `4 × 2 + 4 = 12`, also calculated by `EEUGGather::FindGatherSpot` at `0x60FE7E` / `0x6226CF` via `0x62A886`. Terrain, trees and buildings can block adjacent cells and reduce this number.
4. The engine then applies `min(free_geometric_slots, Mining_Limit)`. In **Empire Earth** (`0x611026`), it compares directly against `[0x917BB8] + 0x278` (`22 × 28 + 16 = 632 = 0x278`). In **Art of Conquest** (`0x623927`), it compares against `EEPlayer + 0xAE4`, initialized in the player constructor (`0x565B12`) from `[0x92FCA8] + 0x278`, the same dbworld record 22.
5. **Age of AI** (`ageofai.dll`, official `0.2` and development `772db66`) reads this same record dynamically through `table_value(0x16)` in `mines.c`, `sites.c`, `citizens.c`, `expand.c`, `navy.c`, `food.c` and `ecolog.c`. Changing `dbworld.dat` therefore synchronizes humans and mod AIs without changing `ageofai.dll`.

## Preventing an AoC Advanced Mining regression

Disassembly of the AoC civilization-power applicator (`0x6832A3`, dispatch `0x6834EE → 0x6835F9` for power `ID = 47`, `0x2F`) revealed a direct write without a maximum comparison:

```asm
006835f9: mov eax, dword ptr [ebp - 0x20] ; Advanced Mining Set amount
006835fc: mov dword ptr [esi + 0xae4], eax ; overwrites EEPlayer + 0xAE4
```

Original AoC `dbcivpowers.dat` **Advanced Mining** (index `9`, `ID = 47`, string `32827`) had `Set amount = 7`, intended to raise the old default from six to seven. With the new global default of 12 and 1,000 civilization points, selecting it would **reduce the player's cap from 12 to 7** if left unchanged.

To prevent this, its `Set amount` in AoC `Data/db/dbcivpowers.dat` was also set to **`12`**. Since an unobstructed `1×1` mine's physical limit in `HasOpenGatherSlot` is already 12, this preserves the maximum without exceeding its perimeter slots.

## Binary changes

| Game | Database | Record | Offset | Before | After |
|---|---|---|---:|---:|---:|
| Empire Earth | `Data/db/dbworld.dat` | Index 22 (`ID = 22`, `Seq = 23`, `Mining Limit`) | `636` (`4 + 22×28 + 16`) | `6` | `12` |
| Art of Conquest | `Data/db/dbworld.dat` | Index 22 (`ID = 22`, `Seq = 23`, `Mining Limit`) | `636` (`4 + 22×28 + 16`) | `6` | `12` |
| Art of Conquest | `Data/db/dbcivpowers.dat` | Index 9 (`ID = 47`, `Advanced Mining`, `Set amount`) | `1492` (`4 + 9×152 + 120`) | `7` | `12` |

The 1,000-point budget (`dbworld.dat`, offset `2148`) and `dbcivpowers.dat` entry 23 (`Elite Units Department`, `ID = 36`) were checked and preserved byte for byte.

## Shared effects and physical limits

- **Stone, gold and iron mines (`Resource type` 4, 5 and 6):** up to **12 simultaneous villagers** when all eight adjacent cells are clear (`4 × 2 + 4 = 12`).
- **Obstructions:** cliffs, water, trees or a Settlement directly against a mine reduce its available geometric slots. `HasOpenGatherSlot` keeps villagers out of invalid geometry.
- **Other natural non-farm resources:** `dbworld.dat[22]` is shared by the engine and Age of AI's `table_value(0x16)` for sources such as `Res - Forage Patch`. These also inherit the cap of 12, keeping engine behavior consistent with Age of AI's `mine_crowds` / `food_bush` crowd checks.
- **Farms (`type 0x2A`):** remain fixed at **one citizen per field** (`cmp type_id, 0x2A → 1`).

## Backup and restoration

The three previous databases were preserved before writing:

```text
backup-limite-minas-12-20261213-153414
```

Local operational script `outputs/Restaurar-limite-minas-6.ps1`, with a sanitized copy in [Restaurar-limite-minas-6.ps1](../../archive/restoration/Restaurar-limite-minas-6.ps1), restores all three files and checks original SHA-256 hashes.

## Native validation in both games

Real headless matches ran in both engines with Age of AI `0.3-dev` (`772db66`), Continental maps, 250 starting citizens and live control-pipe queries (`foodcheck`, `minecheck`):

| Live check | Empire Earth | Art of Conquest |
|---|---:|---:|
| Native EXE specifications | `4332` (100%) | `4295` (100%) |
| Live `table_value(0x16)` (`cap=`) | `12` | `12` |
| AI slot calculation (`23 mines × 12 × 1.5`) | `414` | `414` |
| Mines with `> 6` gatherers marked open (`- ok`) | Confirmed (`8 gatherers - ok`) | Confirmed (`9 gatherers - ok`) |
| Maximum active occupancy on one mine (`- full`) | `12 gatherers - full` (gold and iron) | `12 gatherers - full` (stone, gold and iron) |
| Clean shutdown and preserved baseline save hash | Exit `0`, unchanged | Exit `0`, unchanged |

## Reports and local package

- [Binary changes and database hashes](../../reports/mine-gatherer-limit-12.json).
- [Native match validation, EE and AoC](../../reports/mine-limit-12-native-validation.json).
- The local distributable installer and its 24 BSDIFF40 deltas were updated to **`1.1.0`** (`packages/empire-earth-gold-customizations-addon-1.1.0.zip`). It accepted clean files and upgrades from `1.0.0`; it had not yet been published on GitHub at this stage.
