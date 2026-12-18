# History, requirements and design decisions

**English** | [Português (Brasil)](../01-historico.md)

## Installation and performance — 11 December 2026

Age of AI was in the GOG collection's root folder. Its components were placed beside the base game's and expansion's executables, and their settings were aligned. A reduced-effects profile preserved the AI, renderer and structural optimizations.

Both executables were already Large Address Aware. Initial validation passed 4,255 compatibility specifications in the base game and 4,218 in the expansion, with D3D11 and six personalities loaded. These results describe the initial stage; they are neither an FPS benchmark nor validation of every later patch.

## Citizens, civilization points and transports — 12 December 2026

The starting limit first rose from 20 to 100 citizens, then to 250. Changing the menu was insufficient: the maps also needed enough starting positions. The native list and six scripts were expanded, and Vilburgot confirmed the count in a match.

An update check found that release 0.2 was already installed. DLLs were compared with the official artifact. Memory analysis confirmed the x86/LAA limit: exceeding 4 GB would require another engine. No migration was performed.

The civilization budget increased from 100 to 1,000 points. A separate dealership was initially prepared for scenario vehicles. The final design produces **Cargo Truck and Staff Car at the Siege Factory from WW1**, for every player. The dealership was removed.

Early tests with missing buttons exposed three independent connections: the producer in the technology node, that technology in the producer's list, and the list count. After all three and the button positions were corrected, Vilburgot confirmed both vehicles in the match interface. Their original icons already existed.

## Elite Units Department

Cargo Truck capacity increased to 12 passengers. The **Elite Units Department** civilization bonus, named by Vilburgot, unlocks a building from the Middle Ages and lets players spend resources on special units.

The first attempt used power 61, outside the fixed structure of 60 civilization attributes. The final implementation uses reserved attribute 36 and routes access, copying and application through special-power routines. A missing activation event was also added: the bonus technology now grants effects enabling the building and cloned production nodes.

Vilburgot confirmed the building and pointed out that its factory appearance did not fit. It was replaced with the **Tower of London**, a special scenario building normally unavailable for construction. The new object retains its own identity and production.

## Placeholder text, blank rows and a single headquarters

`1% Placeholder9` came from treating the reserved attribute as a percentage. More than one formatter was involved. Emptying a serialized field to remove the prefix disrupted subsequent rows. A space restored parsing but appeared before the name.

The final fix preserves the native serialized field and applies the special-power prefix cleanup **after parsing the row**. The name then displayed without a percentage, placeholder or leading space. Vilburgot confirmed the fix in game.

A separate rule limits each player to one constructible headquarters. Foundations count immediately; the check walks the owner's unit list rather than using a global counter.

## Voice expansion — 13 December 2026

The first batch retained the original language, as selected by Vilburgot. The inventory covered 211 units and their responses, separating speech, grunts, animals and effects. It covers 28 English profiles, five lines each, reaching 142 unit records and the citizens' historical voice changes.

The 140 WAVs were synthesized locally, checked through transcription and converted to the original format. An ambiguous tiny.en result was checked with base.en.

Engine testing showed that registering a sound does not automatically load a new variant's media. The selector gained on-demand loading and a fallback to the original response. Each game loaded 140 distinct samples. Earlier changes were checked again.

## Publication

The first public repository included documentation, catalogs, reports, historical scripts and 140 complete synthetic WAVs. Executables, complete databases, original recordings and model weights remained local.

## Twelve workers per mine — 13 December 2026

Codex and Antigravity continued mining work on 13 December 2026. The stone, gold and iron mining limit increased from 6 to 12, developed and tested locally before publication. Reverse engineering identified the `Mining Limit` record (`dbworld.dat`, index 22, offset `636`) shared by the engine and Age of AI's `table_value(0x16)`, and the direct override of `EEPlayer + 0xAE4` by AoC's `Advanced Mining` power (`ID 47`, `dbcivpowers.dat`, offset `1492`), aligned from 7 to 12 at that stage. Native tests confirmed 12 simultaneous gatherers in both games, and the local package advanced to `1.1.0`.
