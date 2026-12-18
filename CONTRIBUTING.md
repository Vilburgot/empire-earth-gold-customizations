# Contribute to Empire Earth: New Horizons

**English** | [Português (Brasil)](CONTRIBUTING.pt-BR.md)

Contribute fixes, units, balancing, voice lines, translations, documentation or installer improvements. Forks and code changes are welcome under [GPL-3.0](LICENSE), preserving component licenses and credits.

## Contribution flow

1. Open an issue describing a problem or discussing a larger change.
2. Create a fork and implementation branch.
3. Document behavior, compatibility and limitations.
4. Test in a separate game copy and submit a pull request with results.

Explain the problem, resulting behavior and validation for someone who did not follow development conversations.

For gameplay changes, also update the [features and gameplay guide](docs/en/23-guia-de-funcoes-e-jogabilidade.md). Explain the name, purpose, access, usage, defaults, requirements and limits. Describe effects on player decisions and give an example where helpful. Changelog/release notes should link to this explanation without requiring internal-code knowledge.

Maintain English and Brazilian Portuguese counterparts for all project documentation, including technical/history chapters. English is the GitHub entry page; use each page's language links. Apply humanizer:humanizer to GitHub prose while preserving technical facts, numbers, qualifications and third-party notices.

## Accepted files

Include code, documentation, manifests, sanitized reports, deltas and new assets permitted for distribution. Do not submit original game executables, SSA archives, complete databases, personal saves, credentials, model weights or original conditioning recordings.

Installers are release attachments. The repository stores source, tools and test results. Third-party assets retain their notices. Original code contributions must follow the project license; declare origin/license for new external components.

## Compatibility and tests

Current installation uses manifest-identified English GOG files. Supporting another build requires identification, dedicated deltas and tests; do not remove hash checks to force compatibility.

Every release must be complete and cumulative: the same EXE installs compatible vanilla games or directly updates supported earlier managed versions without intermediate releases, separate Age of AI or extra audio packs. This applies to all future publications.

Before publication, test clean installation and direct updates from every supported managed release, including the oldest, plus INI preferences, rollback, uninstall to originals and write/interruption failures. Do not publish a package requiring intermediate releases. Updates are always manual GitHub EXE downloads; add no background version checking or automatic download.

```powershell
py tests/test_installer.py
py tests/test_manual_updates.py
py tools/verify_repository.py
```

Update tests require bsdiff4 in the development environment. Players need no Python. EXE integration requires a legitimate installation and vanilla backups in the documented workspace; never target the only active installation.

Read [the update contract](docs/en/20-atualizacoes-manuais.md), [installer architecture](docs/en/19-instalador-windows.md) and [binary architecture](docs/en/08-arquitetura-tecnica.md) before changing formats.
