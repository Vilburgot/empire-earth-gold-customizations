# Initiative and Search Range — 2.2.0

**English** | [Português (Brasil)](../21-initiative-search-range.md)

To learn the controls, start with the [features and gameplay guide](23-guia-de-funcoes-e-jogabilidade.md). This chapter records 2.2.0 rules and implementation. In 2.3.0 the buttons moved to circles above and to the right of Stop, as [chapter 22](22-controles-circulares-locais.md) explains. Panel images below are historical.

## Per-villager controls

Male villagers have two native information-panel buttons below attributes and above selection cards. They are available in every epoch in both games, with no technology or extra cost.

- **Initiative: ON/OFF** permits or prevents new automatic stone, gold and iron assignments when the villager becomes idle. Default: **ON**.
- **Search Range** cycles search radius on each click. Default remains **20%** of the map side, matching the previous routine.

| Range | Relative to default |
|---|---|
| 10% | Smaller |
| 15% | Smaller |
| **20%** | **Default** |
| 30% | Larger |
| 40% | Larger |

Starting at default, the cycle is **20 → 30 → 40 → 10 → 15 → 20%**. This is straight-line radius, `floor(map_side × percentage / 100)`, not a percentage of map area or path distance.

Each man retains his preference. With multiple men selected, clicking applies the choice to selected men; women, soldiers and buildings are unaffected. Differing states display **Mixed**. Clicking Initiative then enables all; clicking Search Range standardizes them at 20%, and subsequent clicks follow the normal cycle.

Disabling Initiative does not cancel ongoing work, prevent direct orders or disable recovery of stalled manual mining. Changing range affects the next automatic search; it does not immediately redirect workers. Buttons do not appear for women, Rock Throwers or another player's units.

## Preserved work rules

Automatic searching applies to male villagers in games with one human player. It retains the 30-second idle delay, absence of orders/cargo, retry interval, prior resource discovery, terrain connectivity and mine-slot availability. Larger radius neither reveals unknown resources nor bypasses water or quotas.

Normal capacity 12 and AoC Advanced Mining capacity 16 remain unchanged. Manual-order recovery still uses the 12-second no-progress rule. Rock Thrower retains animated mining and combat. The 220 lines, transports, Elite Units Department and other databases did not change at this stage.

## Saving and compatibility

Preferences are recorded in Age of AI state block **g_gold_policy**, in the `.ageofai` file alongside `.ees`, with `save_state=1`, the package default. Keep both files when copying a match. Earlier saves without this block use **ON / 20%**, as do newly created villagers.

The block contains serials and flags, not unit pointers. Its table has 65,536 positions and checks the serial before applying preferences; unrecognized entries use defaults. Work-tracking timers are rebuilt on load, as before.

## Interface and implementation

Controls use the game's UIButton, events, font and frame. They are added to the main form at their own positions without consuming technology slots or replacing construction commands. Width follows the native panel and height follows selection-bar scale. The base game at 800×600 and AoC at 1920×1200 were observed with text and attributes visible.

Clicks change only addon flags, read atomically by the mining routine. Goal assignment remains at the safe simulation point. Clicking does not alter game RNG or units' current goals. Buttons and references are checked when the form is rebuilt.

Sources: `dll/engine/gold_initiative_ui.c`, `dll/engine/gold_mining.c`, integration in `cards.c` and an additional block in `persist.c`. The [source and patch archive](../../archive/source/gold-initiative/README.en.md) describes rebuilding against 772db66. No game EXE, database or Language.dll modification was required for these controls.

## Validation

Tests used isolated copies and the final DLL. Button events were activated through the native interface queue and checked against unit state.

- ON / 20% defaults, individual ON/OFF and multiple selection.
- Five ranges and radius calculation through native searching.
- Real boundary case: a mine outside 10% rejected there and accepted at 20%.
- A man with Initiative OFF remained idle beyond 30 seconds while an ON colleague sought mining.
- Manual gathering worked with Initiative OFF.
- Women had neither buttons nor policy changes.
- State-block writing, real save loading and restoration of distinct choices for two citizens.
- Interface and preferences across all 14 base-game and 15 AoC epochs.
- A save without the new block loaded with ON / 20%.

Reports: [Empire Earth](../../reports/initiative-native-ee.json), [Art of Conquest](../../reports/initiative-native-aoc.json). All 4,332/4,295 native checks passed. Visual inspection confirmed readable text and positioning without covering attributes. Multiplayer and long matches were not tested.

Examples after disabling Initiative; range remains at the 20% default:

![Citizen panel controls in Empire Earth](../assets/initiative-ee.png)

![Controls at Art of Conquest panel scale](../assets/initiative-aoc.png)

## Installation and rollback

Version 2.2.0 uses the same manual-update installer. Updates retain original backups and permit rollback. The development installation's replaced DLL and tools also have a [separate backup record](../../reports/initiative-installation.json). The installer preserves saves.
