# Changelog

**English** | [Português (Brasil)](CHANGELOG.pt-BR.md)

Entries follow development order. Local-work and pending-publication labels describe each stage on its recorded date; the current installer includes published changes.

## 2026-12-18 — 2.6.0: Age of AI 00166b37 and bilingual documentation

- Complete English/Brazilian Portuguese documentation with English as the entry page and language links, including technical chapters, history and installation guidance.
- Integrates the previously validated local Age of AI update below. New installers remain complete, cumulative, offline and manually downloaded; supported managed versions update directly without intermediate releases.
- Keeps the presentation artwork, ambulances, mining, controls, vehicles, elite units and complete audio. See [gameplay](docs/en/23-guia-de-funcoes-e-jogabilidade.md) and [update details](docs/en/26-atualizacao-ageofai-00166b37.md).

## 2026-12-18 — local Age of AI update to 00166b37 (unpublished at this stage)

- Base changes from `7e6164b` to `00166b37`, 16 development-0.3 commits: diplomatic first contact (`first_contact=1`), resource valuation based on AI stock/needs with proactive trade offers, five-minute alliance invitations with specific ending reasons, common-enemy trust, peaceful alliance exits, idle-ally opinion loss, vassal resentment/rebellion, shared spoils, category memory caps and clickable phrases with explicit tax (`100 (140)`) in optional diplomacy.
- All New Horizons extensions ported/validated in both games (`ageofai.dll` `a35fd15d...`, 67 persistence blocks including `g_trade`, `g_contact`, `g_gold_policy`): circular controls in 12 consecutive frames, Initiative/Search Range policies, 7e6164b save migration, mining 12/16, animated Rock Thrower mining, Hospital Ambulance/Digital model switch and 220/226 voices in 14/15 epochs.
- Local backup `backup-new-horizons-20261218-145816`, customized `setup.eeai` preserved, zero checker errors and isolated restoration tests. Public 2.5.0 was retained pending a cumulative release. [Technical details](docs/en/26-atualizacao-ageofai-00166b37.md), [gameplay guide](docs/en/23-guia-de-funcoes-e-jogabilidade.md).

## 2026-12-14 — 2.5.0: ambulances, missiles and robotized voices

- Hospital Ambulance from WW1: 500 gold/800 iron, no passengers, automatic treatment after two stationary seconds. Mobile support follows Hospital range/research.
- Two original 3D models/icons. Classic military ambulance changes to modern/futuristic on entering Digital, including existing vehicles.
- Nuclear missile destruction radius 3.5 → 7.0, speed/acceleration +20%. ICBM impact comparison passed in both games; special missile 750 normal-interface flight remains pending.
- Three robotized human lines per sex for AoC Nano/Space citizens; six new WAVs, previous files retained for rollback.
- Production, costs, treatment, movement, Hospital overlap, model switch, saves and future eras tested. Backup, guarded restoration, source and local evidence retained. Complete cumulative installer for vanilla or direct 2.0.0–2.4.0 updates. [Behavior and test limits](docs/en/25-ambulancias-misseis-e-vozes-robotizadas.md).

## 2026-12-14 — 2.4.0: New Horizons and Age of AI 7e6164b

- Renamed Empire Earth: New Horizons. Presentation, guide and installer-window sources use the name; historical links/installation identifiers remain.
- Age of AI 7e6164b development 0.3 integration: atomic bombers, escorts, wounded-unit withdrawal, allied-territory respect and diplomatic relationships. [Gameplay effects](docs/en/24-new-horizons-e-atualizacao-ageofai.md).
- Individual villager preferences retained alongside new upstream save blocks; source and reproducible patch archived.
- Complete 2.4.0 New Horizons installer for vanilla or direct 2.0.0/2.1.0/2.2.0/2.3.0 updates. Extra animals deferred.

## 2026-12-14 — 2.3.0: circular controls

- Initiative above Stop and Search Range to its right, with original icons and native help descriptions.
- ON/OFF/MIX and five ranges visible without occupying attributes or overlapping citizen cargo.
- Continuous redraw prevents terrain covering medallions after a few frames.
- Complete installer with 27 SSTs, sources/art generators and direct earlier-version updates.
- Interface, construction, loaded mining, 12 frames per game, saves and every epoch checked. [Details](docs/en/22-controles-circulares-locais.md).

## 2026-12-14 — 2.2.0: Initiative and Search Range

- Two native male-citizen panel buttons: Initiative ON/OFF, default ON, and Search Range 10/15/20/30/40%, default 20%.
- Individual preferences, multiple selection and mod-state persistence. Women/other types unchanged.
- Disabling preserves current orders/manual-mining recovery. Quotas 12/16 and other customizations retained.
- Clicks, actual search, radius boundary, idleness, manual orders, save/reload and all epochs tested in both games. [Details](docs/en/21-initiative-search-range.md).

## 2026-12-13 — 2.1.0: manual updates and open collaboration

- Install/update in one EXE without background version checks/downloads; 2.0.0 migration without uninstall.
- Original backups across versions, retained INI preferences, component retirement, rollback and interrupted-operation journal.
- Installed/package versions and rollback/recovery UI; centralized build version.
- Community-project presentation, contribution guide, root GPL-3.0 and third-party notices; license/freedom to edit at README end.
- Real-delta regression and published-EXE clean-install/update/rollback/uninstall tests. [Technical contract](docs/en/20-atualizacoes-manuais.md).

## 2026-12-13 — complete Windows installer 2.0.0

- One windowed EXE with embedded Python, pinned Age of AI/Gold extension, 27 patches and 220 WAVs; vanilla installation without extra downloads.
- Pre-write checks, transactional backup, verification/restoration and unknown-file/subsequent-edit protection.
- Complete corresponding source/licenses included; original game excluded.
- Packaged EXE tested in isolated fixtures with Python removed from PATH, simulated write failure and both native engines. [Details](docs/en/19-instalador-windows.md).

## 2026-12-13 — 80 extra citizen lines, local commit

- Eight lines per male/female profile: artistic Latin in first three epochs, English in later generations including AoC Nano/Space. Total 220 synthetic WAVs with previous 140.
- eSpeak NG Latin then Chatterbox S3Gen conversion for 16 ancient lines; Chatterbox Nano for 64 English lines. Original references/models remain local.
- Variable selector: 32 groups/341 associations; citizen-32/480-only references/epoch effects. Combat, mining, extended DLL and other changes preserved.
- 12,987 selector cases per game; 220 samples loaded per engine; 14/15 epochs checked. English ASR passed; Latin diagnostic only, without listening certification.
- Eight reconstructed/verified deltas, source, script, hashes, backup and 80-WAV ZIP. No push/release yet at this stage. [Details](docs/en/18-vozes-dos-aldeoes.md).

## 2026-12-13 — animated mining and worker recovery, local only

- Read handoff and preserved Antigravity changes.
- Auxiliary Rock Thrower work models/frames; normal attack/movement retained.
- Advanced Mining 16, AoC slot count changed only for minerals at that quota. Mine size/collision remain original; failed footprint-expansion experiments reverted.
- Mining recovery after 12 no-progress seconds; automatic male-villager gathering after 30 idle seconds within 20% of map side.
- Backup, rollback script, C sources, patch against 772db66 and native tests in chapter 17.
- Operation confirmed by the user; all local changes consolidated in an authorized commit with soldier-miner and local-supply design rationale. No push, release or remote update yet at this stage.

## 2026-12-13 — Rock Thrower miner (local, awaiting in-game test)

- Object 170 receives `Unit type 6`, `Citizen` script, stone/gold/iron rates and capacity 10 in both games ([chapter 16](docs/en/16-rock-thrower-minerador.md)).
- Backup `backup-rock-thrower-miner-20261213-155510` and restoration script. Gathering not yet verified in-game; 1.1.0 package not regenerated.

## 2026-12-13 — 12 villagers per mine and local 1.1.0 package

- Global `Mining Limit` (`dbworld.dat`, index 22, offset 636) 6 → 12 in both games, synchronizing engine/`ageofai.dll` (`table_value(0x16)`).
- AoC `Advanced Mining` (`dbcivpowers.dat`, index 9, ID 47, offset 1492) 7 → 12 to prevent lowering the cap on selection.
- Backup `backup-limite-minas-12-20261213-153414` and testable restoration script.
- Native headless validation confirmed `cap=12` and 12 simultaneous active gatherers per mine.
- Local installer/24 differential patches updated to `1.1.0`, not yet published at this stage.

## 2026-12-13 — distributable addon 1.0.0

- Standard-library Python installer, PowerShell launchers and guide for other users.
- 24 differential patches and 140 complete WAVs; complete game files excluded.
- Separately installed Age of AI, DLL preserved/hash-checked.
- Dry run, backup, verification and protected uninstall.
- Both games' install/restoration tested; 24 outputs identical to validated installation.

## 2026-12-13 — later mod and Staff Car update

- Local upstream 772db66 0.3-dev build; official release still 0.2.
- 434-file preceding snapshot; 281 configuration options retained.
- Customized EXEs/140 WAVs preserved.
- Staff Car base 18, three upgrades to 21.
- Native checks and short matches in both games with 250 actual citizens.
- Current manifest updated; provenance, limits/recovery in chapter 13.

## 2026-12-13

- Inventory of 211 units and voices.
- 140 new lines across 28 English profiles.
- Base/AoC integration preserving originals.
- On-demand loading, failure fallback and native media tests.
- Documentation and complete WAV publication.

## 2026-12-12

- 250 citizens in menus and six original map scripts.
- Age of AI 0.2 checked; x86/LAA limit clarified.
- 1,000-point budget.
- Cargo Truck/Staff Car at Siege Factory from WW1.
- Cargo Truck capacity 12.
- Elite Units Department with 100 special nodes/epoch requirements.
- Attribute, event, placeholder/name-prefix fixes.
- Tower of London and one buildable headquarters per player.

## 2026-12-11

- Corrected mod file placement in both installations.
- Performance profile, GPU preference and initial validation.

[Detailed history](docs/en/01-historico.md) records superseded stages. Local manifests/backups identify each operation's snapshot.
