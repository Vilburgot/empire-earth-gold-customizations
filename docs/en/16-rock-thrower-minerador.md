# Rock Thrower gathering stone, gold and iron

**English** | [Português (Brasil)](../16-rock-thrower-minerador.md)

## First implementation

On 13 December 2026, the Stone Age Rock Thrower gained a second role: gathering stone, gold and iron, keeping it useful after it loses ground in combat. This chapter records the initial local implementation, which still lacked mining animation.

## Unit and technical cause

Object **170**, `Inf01 - Rock Thrower` (display name from `Language ID 1275`), in both installations.

Gathering is not available to any arbitrary unit. The engine runs `EEUGGather` only for `EEUCBasicCitizen` (`Unit type = 6` in `dbobjects.dat`); Rock Thrower was `Unit type = 5`, a soldier. Evidence:

- `CanGather` (`0x616255` base; near `0x628D50` AoC) and the storage routine use `dynamic_cast` to `EEUCBasicCitizen`.
- `x10 Engineer` (ID 27) uses `Unit type = 6` with its own gathering rates and only walking/idle animations, providing a precedent for a citizen-class unit with few animations.
- The `Citizen` behavior script (`TAI Script`) includes `Gather.tai` and `Generic Attack.tai`, allowing gathering while retaining reactions to attacks.

## Applied change (`Data/db/dbobjects.dat`, row 170 in both games)

| Field | Before | After |
|---|---:|---:|
| `Unit type` | 5 | 6 |
| `TAI Script` | Land Patrolling | Citizen |
| `Stone gather rate` | 0 | 7500 |
| `Gold gather rate` | 0 | 4500 |
| `Iron gather rate` | 0 | 4500 |
| `Carry capacity` | 0 | 10 |

Citizen rates are 10500 / 6000 / 6000 with capacity 15; Rock Thrower gathers at about 70–75% of that rate. Attack, health, projectile, cost and epochs (0–1) did not change. All other database rows were checked unchanged.

Files: `work/update_rock_thrower_miner.py`, `outputs/Rock-Thrower-minerador.json` (before/after hashes).

## Backup and restoration

Snapshot: `backup-rock-thrower-miner-20261213-155510` (EXEs and both `dbobjects.dat` files). Restoration: `outputs/Restaurar-antes-do-Rock-Thrower-minerador.ps1`, which checks hashes. EXEs were not modified at this stage.

## Initial validation

The first test (`outputs/Validacao-Rock-Thrower-minerador.json`) confirmed both games opened with the new database, passed 4332 base / 4295 AoC native checks, accepted creation of five type-170 units and exited with code 0, preserving the source save.

**Not established by that test:** actual gathering. There was no test command issuing `EEUGGather`, and counts read immediately after creation did not yet show the units. An in-game test was required.

## Known limits and risks

- **Wood and food:** the engine accepts orders before checking the gathering rate. Sending Rock Thrower to a tree or bush can make it walk there without producing anything. Only stone, gold and iron have rates.
- **Animations:** the model has only walking, idle and attack animations. Mining may appear motionless or use walking. `SetAnimation` falls back to animation 0 when no model exists, as Engineer already does, but this had not yet been observed on screen.
- **Menus:** citizen classification can expose gathering/building buttons. `Can build` remains 0, so it should not build.
- **Age of AI:** roles depend on unit ID, not class; the AI does not automatically use it as a miner.
- **Installer:** local package `1.1.0` did **not yet** contain this change. Regeneration awaited in-game confirmation.

## How to test

Start in the Stone Age, train Rock Throwers, select a group and right-click a stone, gold or iron mine. Check carrying and Town Center delivery, the 12-worker mine limit and continued retaliation when attacked.

## In-game test

Vilburgot confirmed gathering with a load of 10, but **without mining animation**: the unit stood still facing the mine. Probable cause and correction options are in [HANDOFF.md](../../HANDOFF.md), section 3.

## Local continuation

Animation, gathering/combat tests and worker recovery were addressed in [chapter 17](17-mineracao-animada-e-recuperacao.md). The animation limitations above describe the inherited state. AI roles still depend on ID; automatic searching does not turn Rock Throwers into miners without an order.
