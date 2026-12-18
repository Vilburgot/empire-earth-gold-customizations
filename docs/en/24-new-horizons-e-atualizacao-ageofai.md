# New Horizons and the Age of AI update

**English** | [Português (Brasil)](../24-new-horizons-e-atualizacao-ageofai.md)

On 14 December 2026, the project became **Empire Earth: New Horizons**. Its former name, Empire Earth Gold Customizations, remains in historical releases, internal identifiers and maintenance files to preserve installations and backups.

This stage integrates Age of AI commit `7e6164b6742c54399492eba0bfa12d35f53ae24a`, replacing `772db66e123b97fc28ab66b9117756e6898ca398`. It is a development build of **0.3, not yet released upstream**. The latest packaged release consulted was 0.2. Code was pinned for reproduction and testing.

Extra animals were deferred to a future stage. No Extra Animals model, texture or definition is included.

## What changes in matches

These Age of AI changes expand computer-player decisions; they do not automate human military commands.

| Change | Purpose and match effect |
|---|---|
| Atomic bombers | AI plans attacks on valuable targets, assesses antiaircraft defense and avoids hitting its own side or players it is not at war with. Air defense becomes more relevant when these bombers are available. |
| Interception and escorts | AI organizes fighters against atomic bombers and may escort its own bombers when enemy fighters are known nearby. Air attacks depend more on force composition. |
| Retreat for treatment | Default `fall_back_hp` rises from 40% to 60% health. AI tries to withdraw wounded units sooner, improving their chance of reaching Hospital. Explicit existing INI preferences are preserved. |
| Allied territory | AI avoids food/mines near allied cities and building in allied territory, reducing economic competition. This does not change human villagers' Initiative. |
| Walls | AI pays more attention to ground-threat exposure when placing wall rings, rather than enclosing every city alike. |
| Starts without a city | Allies seek separate settlement locations, reducing overlapping centers around the same resources. |
| Alliances and common enemies | A shared ally no longer automatically forces peace between enemies. Relations may worsen and lead to demands to break another alliance, avoiding one giant AI bloc formed through alliance chains. |

These depend on match conditions, epochs and AI choices. Compilation does not establish that every situation will occur in a particular match. Upstream's published improvement figures are not New Horizons benchmarks.

## Experimental diplomacy

Upstream expanded its own diplomacy screen with income sharing, alliance exits and threats. `[general] diplomacy_screen` controls it and remains **disabled in preserved local configuration**, at 0. The update does not silently enable it.

When enabled, an income agreement shares a percentage of resources gathered by the payer, rather than a fixed tribute per minute. Negotiation must be accepted; its terms change both sides' available income. Diplomatic evaluation uses the new memory/opinion system. Integration preserves new persistence data instead of reinstalling the old structure.

No language models or external services were enabled. New Horizons' 220 extra lines remain prepared audio files.

## What New Horizons retains

Circular **Initiative** and **Search Range** controls retain ON / 20% defaults, five ranges, multiple selection, help, manual tasks and individual preferences. The [gameplay guide](23-guia-de-funcoes-e-jogabilidade.md) explains use and limits.

Also preserved: 250 citizens on expanded original maps, 1,000 civilization points, animated Rock Thrower mining, 12/16 mining quotas, transports, single AoC Elite Units Department headquarters and 220 lines. Updating Age of AI components does not replace customized executables, databases or maps implementing these features.

Age of AI's own generator cap of 100 and up to 4 GiB virtual address space per x86 process remain. Renaming changes neither limit.

## Integration and compatibility

Modified sources moved to a separate 7e6164b-based tree. The `persist.c` conflict was resolved by retaining both new diplomacy blocks and `g_gold_policy`, which stores individual villager choices. Persistence headers and test commands were regenerated; upstream-removed `g_tr_pay` was not reintroduced.

Existing INI preferences still supported are preserved when merging the updated template. Customized configuration files differing from the prior version are identified and preserved. There is no background automatic update.

Local application requires closed games, checks previous hashes and backs up replaced files and the manifest. A write failure rolls back files already written. Audit results accompany the installation record.

## Validation and local application

The complete build exited with code 0. Native tests passed 4,344 base-game and 4,306 AoC checks. Final DLL SHA-256: `ec98d3f5336b87b98a20df9f188ab056681ff2da938fa536c70c2b424c7a3a3e`.

- Clicks, help, five ranges, mixed selection and construction with circular buttons in both games.
- Twelve consecutive frames per game with both icons visible, plus loaded mining checks.
- Initiative ON/OFF, manual-order preservation, actual radius boundary, save/load and all 14/15 epochs.
- Rock Thrower animated mining, delivery, stalled-order recovery and combat after mining. Normal 12 and AoC 16 quotas observed in actual work.
- Loading pre-update saves identified by old `g_tr_pay`, restoring individual preferences and preserving input files.
- Patch application to clean upstream sources, reproducing 13 modified files after line-ending normalization.

The real installation received 39 new/updated files. Of 90 files in the preceding snapshot, 82 stayed intact; other changes were Age of AI components. Executables, databases, maps and 220 WAVs per game were preserved. Three customized `setup.eeai` files were retained. Final snapshot audit found zero differences; the installed checker reported zero configuration errors per game.

Local backup: `backup-new-horizons-20261214-171333` at collection root. Its plan includes before/after hashes, replaced-file copies and the preceding manifest. The archived application script includes checks and transactional rollback; it is not the distributable installer.

The [local restoration script](../../archive/restoration/restore_before_new_horizons.py) defaults to checking only. The real check approved all 39 files and backups without restoring them. `--apply` rolls back with games closed; `--repository-root` also restores the local manifest. Subsequent edits and paths outside the collection are refused. Actual restoration was not run on the active installation.

Results: [reports/new-horizons-7e6164b](../../reports/new-horizons-7e6164b), especially [completion](../../reports/new-horizons-7e6164b/completion.json) and [installation](../../reports/new-horizons-7e6164b/installation.json). [Sources and patch](../../archive/source/new-horizons-7e6164b/README.en.md). Regression tests establish preservation of these features, not full evaluation of nuclear strategy, new negotiations, multiplayer or long campaigns.

## Distribution

Version **2.4.0** packages this integration as `EmpireEarthNewHorizons-Setup-2.4.0.exe`. Version 2.3.0 remains available with the 772db66 base. The same 2.4.0 EXE handles clean installation and direct updates from 2.0.0, 2.1.0, 2.2.0 or 2.3.0, without intermediate versions.

The distributed EXE passed clean installation and all four update paths, including exact rollback, re-update and uninstall to originals. Interrupted-operation recovery passed too. Package-installed games verified 220 samples, 14/15 epochs and circular buttons across 12 consecutive frames, without externally copying mod components. See [installer tests](../../reports/windows-setup-tests.json), [recovery](../../reports/windows-setup-recovery-tests.json) and `windows-setup-upgrade-*-to-2.4.0.json` in [reports](../../reports). These records use the 2.4.0 EXE SHA-256; 2.3.0 evidence is archived with versioned filenames.

Future distribution must include all components and pass clean-install, direct-update from every supported managed version, rollback, recovery and uninstall tests. Earlier records must not be overwritten to imply testing of a new EXE. The repository was renamed `empire-earth-new-horizons`, with redirection from its former URL. `.ee-gold-customizations` remains for compatibility.

## Sources

- [Age of AI pinned at 7e6164b](https://github.com/Grille/Empire-Earth-Age-of-AI/tree/7e6164b6742c54399492eba0bfa12d35f53ae24a).
- [Revision changelog](https://github.com/Grille/Empire-Earth-Age-of-AI/blob/7e6164b6742c54399492eba0bfa12d35f53ae24a/docs/changelog.md).
- [Official releases](https://github.com/Grille/Empire-Earth-Age-of-AI/releases).
