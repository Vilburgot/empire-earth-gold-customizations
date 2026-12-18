# Animated mining and worker recovery

**English** | [Português (Brasil)](../17-mineracao-animada-e-recuperacao.md)

This stage continued Antigravity's work on 13 December 2026. Animated mining and worker recovery passed tests and in-game review before the local commit. They were absent from addon-v1.0.0 and later entered the complete installer. Results and limitations are recorded here.

## Starting point

Rock Thrower, object 170, already had citizen class, the Citizen script, capacity 10 and stone/gold/iron gathering rates. Vilburgot confirmed gathering in-game and reported missing animation. The preceding stage raised normal mining capacity to 12 and also set Advanced Mining to 12.

The implementation needed to preserve combat, complete mining animation, distinguish normal capacity 12 from bonus capacity 16 and recover villagers that failed to carry out gathering orders. It also added mineral searching by idle male villagers within approximately 20% of the map.

## Design rationale

Rock Thrower remains a fighter and can gather minerals. The design reuses the strength needed to handle and throw rocks for extracting and carrying stone, gold and iron. Hunting also calls for coordination and attention to terrain, skills suited to finding materials. This second role keeps the unit useful to the colony after more advanced troops take over combat.

The player decides when to mine through a direct order. Combat, documented gathering rates and capacity 10 remain. Hunting explains the design choice; no automatic hunting or food-gathering routine was added.

Idle male villagers seek minerals to support the colony: stone for construction, gold for the economy and iron for tools and defense. They wait 30 seconds to avoid reacting to short pauses, then search within 20% of the map. Only discovered mines with free slots and access on the same continent qualify.

Male-only automation is this mod's design choice. Female villagers remain available for player-assigned tasks; their mining orders also benefit from stalled-work recovery. Existing orders and mine quotas take priority over automatic initiative.

## Animation

The variable `dbgraphics.dat` format was decoded using the community DB Editor schema. Each record has 33 length-prefixed strings and a fixed 716-byte part. Reading all records ends exactly at each original file's end in both games.

Graphic 509, Rock Thrower-paleo, retains its main model, initial textures and attack, normal movement, death and idle frames. It receives auxiliary work models and animation ranges from graphic 54, Citizen Paleo. Fixed-part changes occupy bytes 368–647; nonempty auxiliary citizen strings are added at positions 7–31. Other records are checked unchanged.

The thrower uses its original combat appearance and the Paleolithic citizen model for auxiliary work animations. These are reused native animations, rather than new animation built for the soldier skeleton. Relevant slots are mining 9, gathering/movement 10 and carrying 11.

## Limits

Normal capacity remains 12 in `dbworld.dat` record 22. AoC Advanced Mining's `Set amount` changes from 12 to 16 in `dbcivpowers.dat` record 9, ID 47. AoC stores the player-specific limit at `EEPlayer+0xAE4`. This bonus belongs to the expansion.

Initial testing measured only 12 workers even with a player quota of 16. AoC `EEUGGather` analysis showed that availability also depends on positions around the mine: twice the side positions plus diagonals, minus obstacles, followed by comparison with the player's quota. A one-cell mine has at most 12 weighted positions.

Experiments increased AoC minerals' `Square occupied` to 2, then 3, with an additional collider adjustment. These harmed gathering and were reverted, restoring `dbobjects.dat` byte for byte from this stage's backup. `mining-geometry-16.json` records the reverted experiment, not the installed state.

The validated solution changes AoC's in-memory position count at instruction `0x6237F6`. Only for minerals 4/5/6 and a player quota of at least 16, the calculation changes from `2 × sides + diagonals` to `2 × (sides + diagonals)`. The subsequent quota comparison and obstacle deductions remain native. Hook installation checks the original six bytes. Mine size, footprint, collision and graphics remain original. The base game and normal 12-worker mining do not receive this expanded calculation.

## Recovering mining orders

Local code adds a routine at a safe simulation point, without an external thread changing state. Once per second it tracks position, cargo and order changes. Mining without progress for 12 seconds is reissued, with at least ten seconds between retries, provided the mine still has resources and a slot.

Automatic searching is exclusive to male citizen object 32, after 30 seconds without an order or cargo. Women and Rock Throwers are not automatically recruited. Construction, movement, attack and other tasks remain intact. Frozen or occupied units are excluded. Mining with a pending path but no movement or gathering for 12 seconds may be reissued to seek a new path. Queues containing more than one order remain intact.

Search radius is one fifth of the map side, measured in a circle from the villager. The nearest valid stone, gold or iron mine is preferred, provided it is discovered and has an edge on the same continent. Counts include every player's workers and pending orders from workers still walking or delivering cargo, reserving their slots.

Reservations apply to automatic searching. To resume an existing gathering order, the routine checks actually occupied slots; a crowd of pending orders must not hide a newly freed slot. Final admission remains under native engine control. A full carrier is sent to deliver before mining is retried.

Minerals are objects in terrain-cell lists, not the mobile-unit grid. The routine refreshes a local catalog every ten game seconds, validates each object's identity before reuse and updates reservations once per second. This avoids scanning every unit for every candidate mine and villager. Tracking state resets on match start or load.

Automation is limited to games with one human player and `vanilla_compatible` off. Recovery cannot guarantee access to a mine enclosed by terrain or buildings; tests must distinguish occupancy, pathfinding and actual work.

## Backup and rollback

Before changes, `backup-mining-animation-recovery-20261213-172130` was created at the collection root. Local `outputs/Restaurar-antes-mineracao-animacao.ps1` restores existing DLLs and databases and removes loose `dbgraphics.dat` files added at this stage. Run it with both games closed. The backup retains inherited Rock Thrower gathering and limit 12.

## Validation

The same optimized DLL was installed at the collection root and in both games. SHA-256: `68ba50c2bd12ee487487902d28e04d9b1ab78b8803cc0e750f95ff9f5de88dfb`. Original `build.sh` succeeded, including layer, style, duplication, configuration, schema and personality/scenario-script checks. No EXE was modified at this stage.

| New-match check | Empire Earth | AoC |
|---|---|---|
| Engine compatibility checks | 4,332, all valid | 4,295, all valid |
| Rock Thrower mining with changing model/frames | Gold and stone | Iron and stone |
| Carrying load 10 with changing model/frames | Yes | Yes |
| Observed delivery to human stock | Gold 100 → 110 | Iron 100 → 110 |
| Normal quota, active workers on one mine | 12 | 12 |
| Advanced Mining through native bonus path | Not applicable | 16 active workers |
| Deliberately stalled gathering order | Resumed | Resumed |
| Idle male villagers received automatic gathering | Yes | Yes |
| Idle female villagers left without automatic orders | Yes | Yes |
| Combat after mining | Target 65 → 60 HP | Target 65 → 55 HP |
| Exit and input save | Code 0, file unchanged | Code 0, file unchanged |

Combat tests must undo the alliance the original harness gives the human observer. The first attack against an ally was correctly refused; after war was established, projectiles and damage were observed. Tests issue complete native gathering orders: create the goal, assign the resource, begin work state and notify the unit class.

Full reports: [Empire Earth](../../reports/gold-mining-native-ee.json), [AoC](../../reports/gold-mining-native-aoc.json). They include the tested DLL hash, animation slot/frame/model samples, cargo, per-mine counts, recovery and target HP.

The x86 slot-count hook passed [625 emulated cases](../../reports/gold-mining-thunk-tests.json): quotas 6/7/12/16/20, resources 2–6 and side/diagonal combinations. Results, stack, preserved registers and flags were checked. Food, wood and quotas below 16 retain the previous calculation.

A further check started 250 citizens, 125 men and 125 women, in both games. After about 75 simulated seconds, 105 automatic orders had been issued in the base game and 99 in AoC, with at most 12 active gatherers per mine without the bonus. These are cumulative order counts, not distinct-person counts. Both matches exited with code 0 and intact saves. This is a functional 250-citizen test, not a giant-battle benchmark. Reports: [base](../../reports/gold-mining-stress-ee.json), [AoC](../../reports/gold-mining-stress-aoc.json).

The local manifest was updated to 35 files; the checker also verifies 140 voices per game. Package 1.1.0 still records the previous stage and was neither regenerated nor published for this DLL extension. [Source and local patch against 772db66](../../archive/source/gold-mining/README.en.md) allow implementation review.

On 13 December 2026, Vilburgot confirmed operation with “deu tudo certo” and approved the local commit. This completed the pending visual evaluation for this stage. The [recorded confirmation](../../reports/user-validation-mining.json) distinguishes that acceptance from automated results.

Longer observation in matches and saves remains useful. Multiplayer, complete campaigns and compatibility with other Age of AI revisions were not validated. Blocked paths, depleted mines and unavailable slots cannot be turned into guaranteed work. Rock Thrower's inherited acceptance of food/wood orders with zero rates remains; only the three minerals yield resources. This stage's commit did not yet change the release or distributable package.
