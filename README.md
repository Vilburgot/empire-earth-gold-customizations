# Empire Earth: New Horizons

**English** | [Português (Brasil)](README.pt-BR.md)

![Empire Earth: New Horizon — mining, transports, mobile medical support, elite units and future eras](docs/assets/new-horizon-cover.png)

*Project presentation artwork. [Actual in-game models and images](docs/en/25-ambulancias-misseis-e-vozes-robotizadas.md).*

Empire Earth: New Horizons is a mod for **Empire Earth and The Art of Conquest** that works alongside [Age of AI](https://github.com/Grille/Empire-Earth-Age-of-AI). It brings scenario units and buildings into normal matches, allows more starting citizens and adds mining options and voice lines in the game's visual and audio style.

The project was formerly Empire Earth Gold Customizations. Its repository is now [Vilburgot/empire-earth-new-horizons](https://github.com/Vilburgot/empire-earth-new-horizons), with redirection from the old URL. Historical releases, filenames and the `.ee-gold-customizations` maintenance folder retain the old identity for installation and backup compatibility.

Version **2.6.0** integrates Age of AI development revision `00166b37` while retaining New Horizons features. It adds first diplomatic contact, need-based resource trade and revised alliance/vassal rules. [How the update affects matches](docs/en/26-atualizacao-ageofai-00166b37.md). The preceding [military and diplomatic changes](docs/en/24-new-horizons-e-atualizacao-ageofai.md) remain included, as do ambulances, expanded missile radius and robot-citizen voices.

Changes use game databases, differential executable patches and an Age of AI extension. The installer checks files and keeps backups for updating or reversing installation.

**New here? Read the [features and gameplay guide](docs/en/23-guia-de-funcoes-e-jogabilidade.md).** It explains what each feature does, where to find it, why it was added and how it changes a match, including Initiative, search radius, mining, transports and special units. [All documentation](docs/README.md), including technical and historical chapters, is available in English and Brazilian Portuguese through each page's language links.

## Install and update

**[Download Windows installer 2.6.0](https://github.com/Vilburgot/empire-earth-new-horizons/releases/tag/setup-v2.6.0)** · **[Installation and update guide](INSTALL.md)**

The EXE includes Age of AI with the Gold extension, 29 differential patches, both ambulance models and complete audio. It works offline, without Python, a prior Age of AI installation or running AI models. A compatible legitimate game copy is required.

**Download only the latest installer.** Every release contains the complete mod for both compatible vanilla games and supported managed installations. Version 2.6.0 installs cleanly or updates directly from 2.0.0, 2.1.0, 2.2.0, 2.3.0, 2.4.0 and 2.5.0, without intermediate installers.

Updates are **always manual**: download the new EXE from GitHub, choose the same folder and click **Instalar / atualizar** (install/update). Managed versions from 2.0.0 are recognized, INI preferences are retained and the original backup is preserved. **Voltar versão** rolls back the last update; **Desinstalar** restores the state before the first managed installation. There are no background version checks, downloads or updates.

## Features

| Feature | Empire Earth | Art of Conquest |
|---|---|---|
| Age of AI 00166b37 with New Horizons extension | Yes | Yes |
| Up to 250 starting citizens on expanded original maps | Yes | Yes |
| 1,000 civilization customization points | Yes | Yes |
| Up to 12 gatherers per stone, gold or iron mine | Yes | Yes |
| Advanced Mining with up to 16 gatherers | — | Yes |
| Rock Thrower combat and mining, with work animations | Yes | Yes |
| Stalled-mining recovery and idle male villagers seeking minerals | Yes | Yes |
| Per-citizen Initiative ON/OFF and Search Range: 10%, 15%, 20%, 30%, 40% | Yes | Yes |
| Cargo Truck and Staff Car at Siege Factory from WW1 | Yes | Yes |
| Cargo Truck capacity 12; Staff Car speed 18–21 | Yes | Yes |
| Elite Units Department, special units and one headquarters per player | — | Yes |
| Hospital Ambulance from WW1, two period-specific models | Yes | Yes |
| Doubled nuclear missile destruction radius; speed +20% | Yes | Yes |
| Additional synthetic unit/citizen responses | Yes | Yes, including robotized voices |
| Optional reduced-effects profile | Yes | Yes |

Rock Thrower remains a soldier and can also mine. Its strength in handling rocks and attention to terrain associated with hunting give it a useful economic role after newer troops arrive. Idle male villagers seek minerals to supply the colony while respecting player orders, range and mine slots.

**Ambulance** costs 500 gold and 800 iron. After two stationary seconds, it treats eligible units within Hospital range. The classic model covers WW1 through Modern; the modern one begins in Digital. [Usage, images and tests](docs/en/25-ambulancias-misseis-e-vozes-robotizadas.md).

Voices add responses to common profiles, eight extra alternatives for human citizen profiles and three robotized human variants per sex for AoC Nano/Space citizens. Early epochs use Latin as an artistic choice; later epochs retain English. Recordings are synthetic, Latin pronunciation is approximate and original references are not redistributed.

**Initiative** lets an idle male villager without orders/cargo seek a discovered stone, gold or iron mine after 30 seconds. It starts **ON**. **Search Range** defines that search radius, initially **20% of the map side**, measured from the villager. Circular buttons sit above and to the right of Stop. Disabling Initiative prevents new automatic assignments while preserving current work and direct orders. Each villager keeps a preference saved with mod state. See [usage and adjustment](docs/en/23-guia-de-funcoes-e-jogabilidade.md#initiative-villager-initiative), [full rules](docs/en/21-initiative-search-range.md) and [circular interface/testing](docs/en/22-controles-circulares-locais.md).

## Compatibility and limits

The installer targets **64-bit Windows and English GOG files** identified by the [manifest](setup/manifest.json). Unknown builds, translations and modifications are refused before writing. Other editions need separate identification and testing.

Games remain x86: Large Address Aware permits up to 4 GiB virtual address space on 64-bit Windows. The 250 citizens use expanded original maps; Age of AI's own generator retains its 100 cap. This independent project is not an official game or Age of AI edition.

## Reversible installation

Source files, deltas and results are SHA-256-checked before writing. Original files and version history stay in `.ee-gold-customizations`. Updating preserves first-install originals and saves the preceding version. External edits are protected; updates retain INI preferences.

Interrupted operations are identified by the transaction journal and can be undone with **Recuperar operação**. The EXE is unsigned; hashes and corresponding sources accompany releases. [Updates, rollback and recovery](docs/en/20-atualizacoes-manuais.md).

## Documentation, source and validation

- [Complete English/Portuguese documentation index](docs/README.md).
- [Installation, update and uninstall](INSTALL.md).
- [Installer architecture](docs/en/19-instalador-windows.md) and [manual-update contract](docs/en/20-atualizacoes-manuais.md).
- [Performance and memory](docs/en/02-desempenho-e-memoria.md), [citizens/civilizations](docs/en/03-cidadaos-e-civilizacoes.md), [transports](docs/en/04-transportes.md).
- [Elite Units Department](docs/en/05-elite-units-department.md), [single headquarters](docs/en/06-sede-unica.md), [100 special-unit catalog](catalogs/unidades-especiais.en.md).
- [Animated mining, Advanced Mining and recovery](docs/en/17-mineracao-animada-e-recuperacao.md).
- [Voice integration](docs/en/07-vozes.md), [citizen expansion](docs/en/18-vozes-dos-aldeoes.md), [complete WAVs](audio/generated), [Latin sample](audio/previews/cidadaos-latim-16.wav).
- [Binary architecture](docs/en/08-arquitetura-tecnica.md), [reproducibility](docs/en/12-reprodutibilidade.md), [test matrix](docs/en/09-validacao.md), [reports](reports).
- [Technical history](docs/en/01-historico.md) and [changelog](CHANGELOG.md).

The EXE is tested in separate installations with Python removed from PATH. Tests cover clean installation, direct updates, preferences, rollback, uninstall, unknown files and simulated failures. Native tests check 220 base-game and 226 AoC samples across 14/15 epochs. Multiplayer, long campaigns and audible acting/pronunciation quality are outside these tests.

Verification tools do not modify the game:

```powershell
py tools/verify_installation.py --game-root "C:\Games\GOG\Empire Earth Gold"
py tools/verify_repository.py
```

## Contribute

Fixes, units, balancing, voices, translations and tool improvements are welcome through forks, issues and pull requests. The [contribution guide](CONTRIBUTING.md) describes tests and care with third-party assets.

Maintained by [Vilburgot](https://github.com/Vilburgot). Age of AI is developed by [Grille and contributors](https://github.com/Grille/Empire-Earth-Age-of-AI), whose credits and licenses are preserved.

## License and freedom to modify

Original project code is **free software under [GNU GPL version 3](LICENSE)**. Anyone may use, study, copy, modify, extend and redistribute it, including forks, while retaining notices, providing corresponding source and following the license's other conditions.

Age of AI retains its GPL and [additional game-integration permission](LICENSE-EXCEPTION). External components retain their licenses. Original Empire Earth assets belong to their owners and are not relicensed here. See [component and authorship notices](NOTICE.md).
