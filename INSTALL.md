# Install Empire Earth: New Horizons on Windows

**English** | [Português (Brasil)](INSTALL.pt-BR.md)

Empire Earth: New Horizons is the new name for Gold Customizations. Version 2.6.0 uses that name in the window and installer filename; the maintenance folder and existing backups remain valid.

The **2.6.0** installer combines Age of AI, the Gold extension and all current customizations in one EXE. It works offline over compatible English GOG Empire Earth Gold files. **Neither Python nor a separate Age of AI installation is required.**

## Install through the window

1. Install a legitimate game copy and close Empire Earth and Art of Conquest.
2. Download `EmpireEarthNewHorizons-Setup-2.6.0.exe` from [release 2.6.0](https://github.com/Vilburgot/empire-earth-new-horizons/releases/tag/setup-v2.6.0).
3. Open it and check the detected folder. If needed, click **Procurar…** (browse) and select the Gold collection or either game's folder.
4. Click **Conferir compatibilidade** (check compatibility). This does not alter the game.
5. Click **Instalar / atualizar** (install/update) and wait for completion.
6. Start the game using your usual shortcut.

You may install to detected games or choose only Empire Earth or Art of Conquest. Reduced effects are optional. The folder must be writable, with space for files and backups. Installer button labels remain Portuguese; this guide explains them in English.

## Contents

- Age of AI 0.3-dev pinned to 00166b37, with this project's mining extension and new diplomacy/trade rules.
- Up to 250 starting citizens on expanded original maps; 1,000 civilization points.
- Animated Rock Thrower mining; normal mine quota 12 and AoC Advanced Mining 16.
- Stalled-mining recovery and idle male villagers seeking minerals, with per-citizen Initiative/Search Range buttons.
- Cargo Truck/Staff Car at Siege Factory from WW1: truck capacity 12, car speed 18–21.
- AoC Elite Units Department, one buildable headquarters per player.
- Hospital Ambulance from WW1, 500 gold/800 iron, stationary treatment and two period-specific models.
- Doubled nuclear missile destruction radius and 20% higher speed.
- 220 base-game/226 AoC WAVs, including three robotized variants per sex in Nano/Space. Legacy files remain for rollback.
- Backups, uninstall, licenses and corresponding source.

The package excludes the original game, original recordings and AI models. No model needs to run during matches.

## Compatibility

The installer targets **64-bit Windows** and **English GOG files** identified in the [manifest](setup/manifest.json). Other builds, translations or unknown changes cause a stop before writing. Other editions need their own patches and tests.

Known official Age of AI 0.2 may be a starting point, but is optional. Uninstall addon 1.0/1.1 through its original installer before applying 2.6.0. Do not use that old installer over this installation.

The 250 citizens require expanded original maps; Age of AI's own generator retains a 100 cap. Games remain x86; LAA permits up to 4 GiB virtual address space on 64-bit Windows. The installer does not remove this engine limit.

## Update manually

**Use only the latest EXE. Every version contains everything needed:** Age of AI, Gold extension, patches, audio, tools and licenses. No earlier installers, separate voice packs or sequential updates are required. The same release handles first installation and supported managed updates.

Version 2.6.0 supports **vanilla → 2.6.0** and direct updates from **2.0.0, 2.1.0, 2.2.0, 2.3.0, 2.4.0 or 2.5.0 → 2.6.0**. The 2.0.0 path does not pass through 2.1.0.

Download the new EXE from GitHub releases, close the games and select the **same installation folder**. Click **Conferir compatibilidade** and **Instalar / atualizar**. The window shows detected and package versions.

Managed 2.0.0–2.5.0 migration needs no uninstall. INI preferences are retained; settings required by the new version are adjusted. First-install original backups remain intact, and the preceding version is saved before updating. All already-managed games must update together.

No background version checking or download occurs. External edits to managed files stop the operation to protect them. Keep `.ee-gold-customizations` and do not move the installation/backups during the process.

## Verify, roll back or uninstall

Reopen the same EXE and select the **same installation root**.

- **Verificar instalação** (verify) checks components/audio by SHA-256.
- **Voltar versão** (rollback) undoes the last update and restores prior files/state.
- **Recuperar operação** (recover) undoes an interrupted operation when a pending journal exists.
- **Desinstalar** (uninstall) restores the first-install originals and removes new managed files. Subsequent edits stop the operation to preserve them.

Verification follows the installed version, including after rollback. State/backups reside in `.ee-gold-customizations` inside the selected folder. Keep it while you want restoration available. Game-created logs and empty directories may remain.

The EXE is unsigned. Windows may show an unknown publisher. Compare its SHA-256 with the release hash file to confirm the downloaded bytes match publication.

## Optional automation

The same executable accepts arguments without Python:

```powershell
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action install --root "C:\Games\GOG\Empire Earth Gold" --dry-run --report-json "compatibilidade.json"
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action install --root "C:\Games\GOG\Empire Earth Gold" --report-json "instalacao.json"
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action verify --root "C:\Games\GOG\Empire Earth Gold" --report-json "verificacao.json"
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action update --root "C:\Games\GOG\Empire Earth Gold" --report-json "atualizacao.json"
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action rollback --root "C:\Games\GOG\Empire Earth Gold" --report-json "retorno.json"
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action recover --root "C:\Games\GOG\Empire Earth Gold" --report-json "recuperacao.json"
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action uninstall --root "C:\Games\GOG\Empire Earth Gold" --report-json "restauracao.json"
```

The EXE uses a graphical subsystem and opens no terminal. Commands write the requested JSON. Automation must wait for process completion and inspect exit code/report. `--game ee` and `--game aoc` limit destinations; `--performance-profile` enables optional reduced effects.

Legacy 1.1.0/audio ZIPs remain historical snapshots. The audio ZIP contains only media and does not install the mod. See [installer architecture, recovery, source and tests](docs/en/19-instalador-windows.md).

[Update format and recovery](docs/en/20-atualizacoes-manuais.md) · [Contribute](CONTRIBUTING.md) · [License](LICENSE).
