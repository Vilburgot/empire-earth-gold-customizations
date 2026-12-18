# Citizen-voice stage sources

**English** | [Português (Brasil)](README.md)

These scripts record local development, not a portable installer. They ran from `WORKSPACE/work` using tool directories, Age of AI sources, models and local references indicated in code. To reconstruct the environment, copy scripts to that location and supply dependencies; original references/models are not distributed.

Order: plan → English generation → Latin refinement → final verification → future-voice verification → database/EXE preparation → selector emulation → backed-up installation → native test. The future stage expanded the initial 64-file plan to 80 WAVs. The initial final-check script preserves its historical role; the following check produced the definitive 80-file report.

Archived preparation uses historical `citizen-voices-baseline-installation.json` from commit 6ced707. It requires those databases/EXEs and refuses already-expanded installations. `--install` writes after checking closed games and creating backup. Without it, files are prepared in the workspace. Do not run against another version.

Eight archived deltas require that exact baseline. Base-game `dbeffects.dat` uses SSA entry `db\dbeffects.dat` from `Data/data.ssa`, since no loose database existed. Restoration removes the new loose database so original SSA loading resumes.

See [chapter 18](../../../docs/en/18-vozes-dos-aldeoes.md) and manifests/reports for hashes, results and limits. Current installation needs no Python or voice model during matches.
