# Features and gameplay guide

**English** | [Português (Brasil)](../23-guia-de-funcoes-e-jogabilidade.md)

Empire Earth: New Horizons, formerly Gold Customizations, is a community expansion for Empire Earth Gold, comprising Empire Earth and The Art of Conquest, abbreviated here as AoC. It works alongside Age of AI, by Grille and contributors, which provides the integration base used by this addon. The complete installer includes that base with the Gold extension; no separate Age of AI installation is needed.

The addon expands match-start choices, unlocks transports and special units, and reduces repetitive mining management. It also adds voice lines and controls for deciding how independently villagers can act. The rules below describe version 2.6.0.

Changes published in 2.4.0 and retained in 2.5.0 are in [New Horizons and the Age of AI update](24-new-horizons-e-atualizacao-ageofai.md), explaining military/diplomatic AI decisions on revision `7e6164b`. The local 18 December 2026 update advances this to `00166b37`: first diplomatic contact, dynamic resource trading, alliance-offer deadlines and termination reasons, declining trust without a common enemy, peaceful alliance exits, idle-ally complaints, vassal rebellion, shared spoils and clickable diplomacy-screen phrases. These are detailed in [the 00166b37 update](26-atualizacao-ageofai-00166b37.md) and summarized below. Cumulative version 2.6.0 incorporates this integration in the complete installer.

Version 2.5.0 adds [ambulances, larger missile destruction radius and robotized voices](25-ambulancias-misseis-e-vozes-robotizadas.md). That chapter explains Hospital production, stationary-only treatment, two period-specific models and new voice pools. These features are included in complete installer 2.5.0.

## Initiative: villager initiative

**Initiative** allows an idle male villager to seek work at a stone, gold or iron mine. It helps supply the colony while the player is busy elsewhere. Its scope is mining: it does not choose buildings, research technologies or organize the whole economy.

Select one of your male villagers. The circular pickaxe-and-arrow button is **above Stop**. It starts **ON**; click to toggle **OFF** and back. It is available in every epoch in both games, without cost or research.

A search requires **30 idle seconds without an order or cargo**. The routine seeks the nearest valid mine within the chosen range. The resource must be discovered, have a free slot and an edge accessible on the same continent. Reservations for workers already on their way prevent everyone being sent to the same slot.

For example, a man finishes a task and remains free. After 30 seconds, if a valid mine is in range, he may receive a mining order. A construction, movement or attack order preserves the player's decision and excludes him from automatic assignment.

Use **OFF** to keep that man available for a future task. Disabling does not interrupt mining already begun or bring him back to base. Give another order to change his current task. Manual mining remains available with Initiative off.

Automation works in matches with **one human player** and `vanilla_compatible` off. Female villagers and Rock Throwers do not receive automatic searches; they still accept player orders. Male-only automation is an addon design choice.

## Search Range

**Search Range** sets how far Initiative can seek a mine. The circular compass button is **to the right of Stop**. Default is **20%**; clicks cycle **20 → 30 → 40 → 10 → 15 → 20%**.

The percentage is a **straight-line radius from the villager**, based on the map side. It is not explored area or actual walking distance. On a hypothetical map with a 200-terrain-unit side, 20% means a radius of 40 units.

| Option | Search effect |
|---|---|
| 10% | Restricts searching to nearby mines. |
| 15% | Extends it slightly, still below default. |
| 20% | Keeps the default range. |
| 30% | Allows more distant mines. |
| 40% | Provides the largest available radius. |

Smaller ranges help limit travel. Larger ranges may find work after nearby mines run out, but permit longer trips. Radius is not a safety zone: the search cannot guarantee protection against enemies along the route.

Changing range affects the next automatic search, without immediately redirecting miners. Even at 40%, units neither reveal hidden resources, cross water nor bypass mine limits.

## Multiple selection and saves

Each man retains his settings. With multiple men selected, buttons apply choices to them. Different settings display **MIX**. In that state, clicking Initiative enables it for everyone; clicking Search Range sets everyone to 20%. Later clicks follow the normal cycle. Women and other units in a mixed selection have no policy change.

Preferences are saved in the `.ageofai` companion to `.ees`, with `save_state=1`, the package default. Copy both when transferring a match. New villagers and old saves without preferences use ON / 20%.

Version 2.3.0 circular controls replace text that occupied the attributes panel in 2.2.0, preventing overlap with construction/cargo information. Hover over buttons for native-bar help.

![Mining villager with circular controls outside the attributes panel](../assets/circular-initiative/citizen-loaded-aoc.png)

## Mining slots and stalled-order recovery

The normal limit becomes **up to 12 workers per stone, gold or iron mine** in both games. In AoC, selecting **Advanced Mining** permits **up to 16**. This allows more workers per deposit while retaining a need to distribute the economy.

Recovery addresses a different problem: a unit received a gathering order but stopped making progress. After **12 seconds without movement or gathering** under monitored conditions, the routine may reissue it to try another path. This also covers female villagers' and Rock Throwers' manual orders and stays active with Initiative OFF. Queues containing multiple orders remain intact.

Limits are ceilings, not promises of a physical position for every worker. Obstacles, depleted mines, unavailable slots and blocked paths can still prevent work. A stationary villager does not by itself establish an Initiative failure: check the 30-second delay, cargo, existing orders, range, discovery and mine access.

## Rock Thrower: fighter and miner

**Rock Thrower** retains combat and can gather **stone, gold and iron**, with work animations and capacity 10. Select it and issue a direct mining order on the resource.

The role reuses strength needed to handle and throw rocks and the attention to terrain associated with hunting. It gives the unit an economic purpose after more advanced troops take over fighting. This rationale adds no automatic hunting: Initiative's work searching remains restricted to male citizens.

Mining animations reuse the Paleolithic citizen's work model; combat retains the soldier's original appearance. Avoid food/wood gathering: only the three minerals have configured yields.

## More citizens and civilization points

Quick creation allows **up to 250 starting citizens per player** on expanded original maps. This accelerates the economy and increases the units to manage from the outset. Smaller counts remain available. **Age of AI's own generator retains its 100 cap**; selecting 250 in the menu does not remove that generator's limit.

Civilization creation increases from **100 to 1,000 points**. Available Bonuses allows more advantages within that budget. Bonuses retain costs and conditions. These choices strengthen civilizations, so original match balance should not be assumed.

## Siege Factory vehicles

The **Siege Factory** produces **Cargo Truck** and **Staff Car** from World War I in both games. These scenario-associated vehicles are reused to expand transport choices in ordinary matches.

Cargo Truck costs 100 food and 100 iron, with a 50-second base production time. Transport capacity is **12**; boarding and space used by each passenger type still follow native rules. This does not mean twelve units of any class.

Staff Car costs 50 food, 75 gold and 50 iron, with a 30-second base time. Base speed **18** upgrades three times to **19, 20 and 21**, making it faster than the previous 14 setting.

Data availability applies to all players. No specific AI production strategy was added, so availability does not guarantee computer use.

## Elite Units Department

Exclusive to **The Art of Conquest**. When creating a civilization, choose **Elite Units Department (Epochs: 6-15)** in Available Bonuses for **50 points**. From the Middle Ages, citizens can build its headquarters, which remains available through the Space Age. It uses the special Tower of London appearance, normally restricted to scenarios.

Headquarters costs **450 wood, 300 stone and 250 gold**, with a **75-second** base build time. Each player may build **one headquarters**, counting its foundation. If removed, construction becomes available again when other requirements are met. The rule neither removes duplicates from old saves nor aims to prevent capture or direct scenario creation.

The bonus unlocks **100 special-unit entries**, with production costs and epochs: 76 at headquarters, 16 at Airport, six at Dock and two at Space Dock. Air, naval and space units remain with appropriate producers. It does not include every hidden game object: flags, cameras and other objects without a unit role were excluded.

This allows new army compositions using units previously restricted to scenarios or powers. It provides neither free production nor immediate access to every epoch. See the [unit catalog](../../catalogs/unidades-especiais.en.md) for each producer's entries.

## AI diplomacy, first contact and trade (local 00166b37 update)

The local Age of AI update to `00166b37`, included in cumulative installer 2.6.0, adds diplomatic/trading rules for computer players in random-map games without locked teams:

- **First contact (`first_contact=1` by default):** civilizations open diplomacy after seeing each other or entering combat; allies share contacts. Before that, AI sends no proposals, threats, trades or messages, and treaties between unknown players are blocked. Scenarios, campaigns, locked teams and earlier saves are unaffected. For classic all-known behavior, set `first_contact=0` in `[general]` of `ageofai.ini`.
- **Need-based trade:** AI values food, wood, stone, gold and iron based on stocks and shortfalls for buildings, research, units and epoch advancement. Good relations improve rates, war enemies are refused, and AI may offer exchanges after two minutes of shortage in one resource and surplus in another. Minimum quantity is 200; refusing does not lower opinion.
- **Timed offers and dynamic alliances:** human-facing alliance offers expire after five unanswered minutes and explain earlier termination, such as the human allying with the target or AI making peace. Automatic trust depends on a common enemy. Allies that do not help in war lose opinion; unhelpful alliances may end peacefully without betrayal. Allies that fought together expect part of a new vassal's tribute, and resentful vassals may rebel when their liege weakens.

These are computer decisions; human diplomatic/military commands stay manual. Age of AI's own diplomacy screen (`diplomacy_screen=0` by default) remains optional. When enabled, it shows clickable offer phrases including total tribute-tax cost, such as `100 (140)`. Full rules and limits: [00166b37 update](26-atualizacao-ageofai-00166b37.md).

## Voices, effects and engine limits

The package adds **220 synthetic lines** to vary unit responses, including eight new alternatives for human citizen profiles. In AoC, six new WAVs provide three robotized variants per sex in Nano/Space eras. The previous 16 future files remain stored for rollback, but those two profiles now select only their three new variants. Earliest epochs use Latin as an artistic choice with approximate pronunciation; later ones retain English. These are prepared WAVs: there is no AI conversation or runtime voice generation. Audio does not alter unit attributes.

The optional reduced-effects profile lowers visual features to ease rendering. No measured FPS gain can be promised. Larger battles also demand AI and pathfinding processing.

The game remains **32-bit**. Large Address Aware permits up to **4 GiB virtual address space per process** on 64-bit Windows. It neither converts the engine to 64-bit nor guarantees use of all available RAM. Multiplayer, long campaigns and every Windows resolution/scaling combination remain unvalidated.

## Installation and further reading

The [complete installer](../../INSTALL.md) handles compatible vanilla games or direct updates from supported managed releases. Updates are manual GitHub downloads. The package includes backups, rollback, recovery and uninstall, but not the original game. Current compatibility requires 64-bit Windows and manifest-recognized English GOG files.

For technical rules and results, see [Initiative and Search Range](21-initiative-search-range.md), [mining and recovery](17-mineracao-animada-e-recuperacao.md), [transports](04-transportes.md), [Elite Units Department](05-elite-units-department.md) and [circular interface/tests](22-controles-circulares-locais.md). The [changelog](../../CHANGELOG.md) records when each change entered the project.
