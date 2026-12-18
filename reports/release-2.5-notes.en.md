## Ambulances, missiles and robotized voices

**English** | [Português (Brasil)](release-2.5-notes.md)

**Ambulance** is produced at **Hospital from World War I**, for **500 gold and 800 iron**, with a 65-second base production time. After two stationary seconds it automatically treats eligible units within Hospital range. It carries no passengers. The classic military model lasts through Modern; Digital switches new and existing vehicles to the modern/futuristic model.

Nuclear missiles receive destruction radius **3.5 → 7.0**, with **20% higher speed and acceleration**. Doubling radius means approximately four times the geometric area. Aircraft-dropped nuclear bombs are unchanged.

**Art of Conquest** Nano/Space robot citizens use **three male and three female English variants**, synthesized with human voices and metallic processing. Base retains 220 WAVs; AoC stores 226 including legacy rollback files. Robot profiles select only their three new variants per sex.

[Behavior, images, attributes and test results](../docs/en/25-ambulancias-misseis-e-vozes-robotizadas.md).

## Install or update

Download **EmpireEarthNewHorizons-Setup-2.5.0.exe**, close the games, select the folder and use **Conferir compatibilidade → Instalar / atualizar**. Start a new match to check added technologies.

The same EXE installs compatible vanilla or directly updates **2.0.0, 2.1.0, 2.2.0, 2.3.0 or 2.4.0**. It includes Age of AI 7e6164b with New Horizons, 29 patches, models, textures, icons, complete audio, tools, licenses and source. No intermediate releases, Python, separate Age of AI or installation-time downloads are needed. Updates remain manual GitHub downloads.

Earlier features remain: 250 citizens on expanded original maps, 1,000 points, Siege Factory transports, Cargo Truck capacity 12, Staff Car 18–21, single AoC Elite Units Department headquarters, Rock Thrower mining, quotas 12/16 and Initiative/Search Range circles. Initiative lets male citizens seek minerals after 30 seconds without orders/cargo; Search Range defines radius, default 20% of map side. [Feature usage guide](../docs/en/23-guia-de-funcoes-e-jogabilidade.md).

Requires 64-bit Windows and manifest-recognized English GOG files. Original game excluded. Python packages 1.0/1.1 must be uninstalled through their original installer before migration. Age of AI's own generator retains its 100-citizen cap; the engine remains x86, with up to 4 GiB virtual address space per process through LAA.

## Validation and limits

The EXE passed clean installation and five direct upgrade paths, exact rollback, re-update, uninstall to originals and interruption recovery. Preferences and original backups are preserved. Native tests used package-installed games without externally copying mod files: audio, every era, circles, Hospital ambulance production, costs, healing and model switch.

Stationary/moving treatment, Hospital overlap and save/reload were also checked in isolated copies. ICBM 225 passed impact comparison against old configuration. **AoC special missile 750 attributes were checked, but normal-sequence flight and impact still need validation.** The separately-created-projectile script was not approved and is documented.

Multiplayer, long campaigns, every bonus combination and migration of new technologies into older saves are not demonstrated. Ambulance models are this version's initial models; images and generator accompany source.

The EXE is unsigned. Compare downloads against **SHA256SUMS.txt**. The source archive includes models, generator, corresponding source and all additional audio. [Installation, rollback and recovery](../INSTALL.md).

## License and contributions

GPL-3.0 code, preserving Age of AI's additional permission. Forks, fixes and contributions are welcome. Vilburgot maintains New Horizons; Grille and contributors develop Age of AI. Original game assets remain their owners' property.
