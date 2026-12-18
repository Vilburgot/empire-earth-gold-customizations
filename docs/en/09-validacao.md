# Validation matrix and limits

**English** | [Português (Brasil)](../09-validacao.md)

Results distinguish match testing, file inspection, emulation and execution in the real engine. Each confirms part of the behavior; its limits are recorded alongside the evidence.

| Feature | Evidence | Limit |
|---|---|---|
| Age of AI and profile | Startup, D3D11, personalities and initial compatibility specifications | No FPS or long-match benchmark |
| 100 citizens | User confirmation | Superseded by 250 |
| 250 citizens | Signature, six scripts and `250/2000` confirmation in the base game | Mod's own generator remains limited to 100 |
| 1,000 points | Database and interface showing 105 spent + 895 remaining | Does not select bonuses automatically |
| Transports | Technologies, lists, counts and in-match WW1 confirmation | No dedicated AI production strategy |
| Cargo Truck 12 | Capacity field in both installations | Native boarding and size rules apply |
| Elite and units | Databases, event, catalog and confirmation | 100 selected entries, not every hidden object |
| Corrected name | Classification of 60 IDs and later confirmation | Build-specific |
| Single headquarters | Six emulated cases and preserved final hook | No manual audit of every capture/direct-creation scenario |
| 140 voice texts | Transcription of all lines; one second check | Not a human performance review |
| WAV format | Headers, duration, hashes and format | Does not measure mixer peak RAM |
| Variant selection/loading | Emulation in both games, including failures | Not a long manual match |
| Engine media | 140 objects and distinct samples loaded per game | Confirms reading, not listening to every line |
| Final preservation | 250, 1000, Cargo 12, Elite model and hooks checked | Does not cover external mods applied later |
| Twelve workers per mine | Databases (`offset 636`, `1492`) and native matches with `cap=12`, `12 gatherers - full` | Nearby obstructions reduce physical slots; limit shared with forage bushes |

## Voice routine

Emulation covered unmapped input, null sound, original/five variants, vector bounds, one load per media object and fallback after loading failure. Relevant registers were checked.

The real test opened each game and invoked its loader for all 140 sounds. The base game had 1,105 records and AoC 1,227. Each loaded 140 distinct new samples, without playback or system-volume changes, then closed.

## Bonus classification and display

All 60 attribute IDs were tested. ID 36 receives special-power display treatment while other classifications remain intact. The saved civilization identifier is not replaced with 61 merely to change its label.

## Reports

**Animated mining, chapter 17:** Rock Thrower mining/carrying animations, combat after gathering, stalled-order recovery and male automatic gathering passed in both games. The same optimized DLL passed 4,332 native checks in the base game and 4,295 in AoC. Tests measured 12 active workers without the bonus and 16 with Advanced Mining in AoC. An additional 250-citizen test passed. Vilburgot also confirmed behavior in a match on 13 December 2026 before the local commit. [Conditions, reports and limitations](17-mineracao-animada-e-recuperacao.md). Long matches, multiplayer and complete campaigns were not validated. This stage was not yet published at that time.

- [Final validation](../../reports/Validacao-final.json).
- [Base loading](../../reports/Carregamento-base.json).
- [AoC loading](../../reports/Carregamento-AoC.json).
- [Transcriptions](../../reports/Verificacao-falas.json).
- [Generation diagnostics](../../reports/Geracao-resultados.json).
- [Single headquarters](../../reports/Elite-Units-Department-sede-unica.json).

Report PIDs are transient test identifiers, not installation requirements. Personal paths were replaced with placeholders. Results apply to the tested files and conditions.

## Further useful checks

Human assessment can listen to each profile and test selections, orders, epoch transitions, save loading and long matches. Headquarters checks include foundation cancellation, destruction, ownership changes and duplicate saves. These remain pending rather than being inferred from automation.

## Citizen voice expansion — 13 December 2026

The selector passed 12,987 cases per EXE. The native engine loaded 220 distinct samples per game, checked all four male/female citizen action/selection sounds across 14 base-game and 15 AoC epochs, and exited with code zero. Input saves remained unchanged. Native checks totaled 4,332/4,295. The test neither plays audio nor changes volume.

All 80 files passed technical checks; 64 English lines passed text recognition. Latin ASR is diagnostic, not pronunciation approval. Human listening, long campaigns and multiplayer are not covered. The snapshot verifier then compared 36 files and 220 WAVs in both games. Eight deltas reconstructed the installed files exactly from their sources in memory. [Base report](../../reports/citizen-voices-native-ee.json), [AoC report](../../reports/citizen-voices-native-aoc.json), [audio checks](../../reports/citizen-voices-verification-final.json) and [selector](../../reports/citizen-voices-selector-tests.json).

## Manual updates — 2.1.0

The published 2.0.0 EXE was installed in an isolated fixture, updated with the new EXE, rolled back, updated again and uninstalled. INI preferences and originals were checked. The new EXE also recovered a simulated interruption recorded by the source engine after refusing another installation while a transaction was pending.

[EXE integration](../../reports/windows-setup-tests.json), [explicit recovery](../../reports/windows-setup-recovery-tests.json) and [eight real-delta regressions](../../reports/manual-update-regressions.json). Both native-engine tests and the 220-sample checks remained approved.

## Initiative and Search Range — 2.2.0

Both games tested two buttons per male citizen, defaults ON / 20%, and ranges 10/15/20/30/40. Native events covered individual/multiple selection, exclusion of women, a real radius boundary, idle OFF versus gathering ON, manual gathering with OFF, save/reload and every epoch. [Base report](../../reports/initiative-native-ee.json), [AoC report](../../reports/initiative-native-aoc.json) and [component preservation](../../reports/initiative-preservation.json).
