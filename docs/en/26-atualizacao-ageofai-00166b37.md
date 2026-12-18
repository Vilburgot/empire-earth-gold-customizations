# Age of AI update to 00166b37

**English** | [Português (Brasil)](../26-atualizacao-ageofai-00166b37.md)

Record dated 18 December 2026. This stage locally updates **Empire Earth: New Horizons** from Age of AI commit `7e6164b6742c54399492eba0bfa12d35f53ae24a` to `00166b3715e0dd40fb9b91caa3e5bdd9b4685e69` (16 new commits in the 0.3 development branch). Both local games were updated and validated; at the time of this record, no commit, push or new public installer had been produced. GitHub still offered `setup-v2.5.0`.

## What changes in matches

These Age of AI changes mainly affect computer-player diplomacy, resource trade and alliance duration. They do not automate the human player's army or diplomacy.

### First contact (`first_contact`)

In random-map games without locked teams, players establish diplomatic relations only after meeting. Contact occurs when one side's unit/building enters the other's line of sight or when they fight. Allies share contacts: you know those your ally has already met.

Before contact, AI sends no proposals, threats, trades or messages to unknown players and accepts no treaties with them. First sighting displays a meeting notice and the AI greeting. Shared continents usually allow contact within a few minutes; islands may require shipping or aircraft.

This is enabled by default (`first_contact=1` in `[general]` of `ageofai.ini`). It does not apply to scenarios, campaigns, locked teams or old saves from earlier stages, where everyone stays introduced. To restore all-known behavior, set `first_contact=0` in the INI or `ageofai_config.exe`.

### AI resource trade

Previously, AI evaluated resource exchanges with equal fixed weight per unit. It now values food, wood, stone, gold and iron according to stocks and planned buildings, research, units and epoch advancement:

- A resource lacking for current plans is worth twice as much; large surpluses are worth half.
- Good relations improve rates, distrust adds a premium, and war enemies are refused except within a peace deal.
- After two minutes of shortage in one resource and surplus in another, AI may propose a trade of at least 200 units, at most once every five minutes. It first seeks a mutually benefiting AI, then the human. Refusal has no opinion penalty.

### Alliance-offer deadlines and termination reasons

AI alliance offers to humans no longer remain open indefinitely: the message states a **five-minute** deadline. Unanswered offers are withdrawn with the ignored-offer line and a longer retry delay.

When an offer ends for another reason, dialogue explains it instead of always claiming no response:

- Allying with the very enemy targeted by the offer triggers `offer_spurned`.
- If the proposing AI makes peace with that enemy, `offer_settled` explains that the invitation lost its purpose, without counting a human refusal.
- Enemy defeat or the proposer becoming a vassal simply ends the offer.

### Trust, deterioration and peaceful alliance exits

New rules prevent alliances from lasting forever after they stop making sense:

| Rule | Practical behavior |
|---|---|
| Common cause (`common_cause`) | Automatic allied trust lasts while both fight at least one common enemy and for 5–25 minutes afterward, according to personality loyalty. Without a common enemy or sufficient positive opinion, much stronger allies become threats and much weaker allies lose protection against betrayal. |
| Peaceful exit | An AI that distrusts and dislikes an ally may end the alliance without war, leaving peace. Exceptions cover fighting a strong common enemy, liege/vassal ties and allies sharing income with it. |
| Idle ally (`ally_idle`) | If AI loses units in war for five consecutive minutes while an ally with at least one quarter of its strength kills no enemies, it complains and loses opinion each additional minute, up to 30 points. One kill ends the count. |
| Vassal resentment and rebellion | Vassalage gradually lowers opinion of the liege, faster under high tribute and proud personalities. Military help/gifts offset it. A vassal may rebel when the liege enters an unfavorable war and the vassal plus current enemies outweigh the liege's side. |
| Shared spoils (`share_spoils`) | Allies that fought a newly acquired vassal expect part of its tribute. Less greedy AIs share proportionally to combat participation. Keeping everything lowers participating allies' opinion; humans can compensate by sending tribute. |
| Per-category memory cap (`cap`) | Opinion categories such as war help, tribute, losses, refusals and enemy alliances have separate caps on the 100-point scale, e.g. 50 for military help and 50 for tribute. Long wars or huge payments cannot build hidden reserves that cancel a betrayal hours later. |

### Optional Age of AI diplomacy screen

On its own screen (`diplomacy_screen=1`, still **disabled by default** at `0` in preserved configuration), offers now use phrases with underlined clickable words, e.g. `You give 100 (140) Gold` or `Temur declares war on Benedict`, instead of broad button rows that clipped names. Tribute numbers show what the recipient receives and what the payer spends including game tax, as `100 (140)`. Clicking opens an input box accepting either amount.

## What New Horizons preserves

All New Horizons features remain active on the new base:

- Circular **Initiative** above Stop and **Search Range** to its right, 10%–40%, for male citizens, with continuous redraw over 3D terrain, mixed selections and individual saved settings.
- Twelve miners per mine in both games, **Advanced Mining** 16 in AoC, stalled-worker recovery after 12 seconds and **Rock Thrower** combat plus animated mining.
- Hospital-produced **Ambulance** from WW1: 500 gold, 800 iron, treatment after two stationary seconds and automatic modern-model switch in Digital.
- Doubled configured nuclear destruction radius `7.0` and `+20%` speed; 250 citizens on expanded original maps; 1,000 civilization points; Cargo Truck capacity 12; Staff Car speed 18–21; single AoC Elite Units Department headquarters with 100 special entries.
- Complete synthetic audio: 220 WAVs in base and 226 in AoC, including early Latin and six robotized human Nano/Space citizen voices.

## Technical integration

Working tree: `work/ageofai-update-00166b37`; preceding `work/ageofai-update-7e6164b` remains intact for comparison. Of 14 New Horizons modified/added sources, 12 applied directly without conflicts. In `dll/persist.c`, `g_gold_policy` remains after new `g_trade` and `g_contact`, totaling **67 regenerated persistence blocks** in `dll/persist_layout.h` alongside new `g_cause_last` and `g_ally_idle`.

The complete build (`work/build_00166b37.ps1`, llvm-mingw 20261202 targeting i686) exited `0` and produced:

- `ageofai.dll`: `a35fd15d55855e92c105864b227b2d0dedcccf7945ee44ccbc6892959f903e9e`
- `ageofai_check.exe`: `3a8471446d7ca656450316de70a9ba75c5ee036c65b8549fa57b15e82ace3f86`
- `ageofai_config.exe`: `b98e05a6fcd1f3ae91be815b354b08a6d8dc895c17f463ec4fe3a6d059570b01`

Six AI personalities and `computer.eeai` received checker-required lines: `ally_idle`, `vassal_resents`, `alliance_ended`, `spoils_denied`, `spoils_shared`, `trade_offer`, `offer_spurned`, `offer_settled`. Three INIs merged existing preferences with `first_contact=1`, retaining `diplomacy_screen=0` and `vanilla_compatible=0`. Three customized `setup.eeai` files were identified and retained unchanged.

[Modified sources and reproducible patch](../../archive/source/new-horizons-00166b37/README.en.md) were checked against clean `00166b37`. Operational scripts are archived under `archive/scripts/new-horizons-00166b37`.

## Validation, local installation and restoration

Before changing the main installation, all tests ran in an isolated temporary copy of both games:

- `ageofai_check.exe` approved personalities and `setup.eeai` with `0 mistake(s)` in both.
- Saves from `7e6164b` without `g_contact`/`g_trade` opened normally, restoring distinct Initiative/Search Range policies (`OFF / 30%`, `ON / 15%`) without changing original `.ees`/`.ageofai` inputs.
- Circular buttons passed clicks, dynamic help, five ranges, mixed selection, BuildRepair construction, loaded mining and 12 consecutive frames per game.
- Policy, idle behavior, manual gathering, range boundary, Rock Thrower mining/combat, 12/16 AoC quotas, Hospital ambulance production with exact 500-gold/800-iron costs, stationary healing, movement suspension and Digital model switching passed in both engines.
- Native loading verified 220 samples and 14 epochs in base (4,344 EXE compatibility checks), and 226 samples including robot citizens and 15 epochs in AoC (4,306 checks).

These tests establish binary integration and preserved New Horizons features. They do not replace long matches assessing new AI diplomatic/trade balance, or validate multiplayer, full campaigns or AoC missile `750` normal-interface flight, the limitation already recorded in chapter 25.

At the real installation (`C:\Games\GOG\Empire Earth Gold`), 51 Age of AI files were updated across the three collection folders. Game executables, `.dat` databases, models, textures, map scripts and 220/226 WAVs remained byte-identical. Final `verify_installation.py` and `ageofai_check.exe` checks found zero differences/errors.

Backup at game root:

```text
backup-new-horizons-20261218-145816
```

To check or revert only this update with games closed, use [restore_before_new_horizons.py](../../archive/restoration/restore_before_new_horizons.py), read-only by default; add `--apply` to restore. Alternatively use workspace launcher `outputs/Restore-before-new-horizons-00166b37.ps1`. Isolated tests covered complete rollback, an unchanged second run and protection against subsequent edits. Evidence: [reports/new-horizons-00166b37](../../reports/new-horizons-00166b37).

## Next distribution

Public installer `EmpireEarthNewHorizons-Setup-2.5.0.exe` remains frozen on `7e6164b` pending a cumulative release. Do not run it over this updated local installation, as that would regress DLL/personality files. A future package must incorporate `00166b37` binaries and `config/`, preserve `setup/compatibility/2.5.0.json`, and validate clean installation plus direct updates from every managed version 2.0.0–2.5.0.
