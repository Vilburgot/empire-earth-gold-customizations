# New Horizons 2.6.0 — diplomacy, trade and bilingual documentation

**English** | [Português (Brasil)](release-2.6-notes.pt-BR.md)

New Horizons extends Empire Earth Gold with larger starts, scenario transports, special units, mining controls and synthetic voice lines. Version 2.6.0 retains those features and integrates Age of AI development revision `00166b3715e0dd40fb9b91caa3e5bdd9b4685e69`.

## What changes in matches

On random maps without locked teams, **first contact** now opens diplomacy only after civilizations see or fight each other; allies share contacts. It defaults on. Campaigns, scenarios, locked teams and older saves retain their previous behavior. Set `[general] first_contact=0` to use the all-known rule.

AI resource trades now reflect stocks and planned spending. A shortage makes a resource more valuable; a surplus lowers its value. AI may propose trades after a sustained shortage, and rejecting one carries no opinion penalty. Alliance invitations to humans expire after five minutes; messages distinguish ignored offers from offers made irrelevant by peace or another alliance.

Alliances also account for common enemies, help in war, peaceful departures and shared vassal tribute. Vassals can resent tribute and rebel when their liege weakens. These rules affect computer decisions; human military and diplomatic commands remain manual. The optional Age of AI diplomacy screen remains off by default. [Full rules and integration evidence](../docs/en/26-atualizacao-ageofai-00166b37.md).

## English and Portuguese

The GitHub landing page now opens in English. Use **English | Português (Brasil)** links to switch languages. The documentation includes all 26 technical/historical chapters, installation and contribution guides, changelog, catalogs and source-archive explanations. Official licenses, code, hashes and machine-readable evidence retain their original form. [Documentation index](../docs/README.md).

New players can start with the [gameplay guide](../docs/en/23-guia-de-funcoes-e-jogabilidade.md). For example, **Initiative** lets male villagers seek discovered stone, gold or iron after 30 seconds without orders/cargo. It defaults ON. **Search Range** limits that radius to 10/15/20/30/40% of map side, default 20%. Disabling Initiative preserves existing work and manual orders. The circular buttons remain above/right of Stop.

## One complete installer

Download `EmpireEarthNewHorizons-Setup-2.6.0.exe`, close the games, select the installation root and choose **Conferir compatibilidade → Instalar / atualizar**. It installs on compatible vanilla or directly updates managed **2.0.0, 2.1.0, 2.2.0, 2.3.0, 2.4.0 or 2.5.0**. No intermediate release, separate Age of AI/audio, Python or internet connection is needed during installation. Updates remain manual GitHub downloads.

The package retains ambulances and both models, 250 citizens on expanded original maps, 1,000 civilization points, normal mining 12/AoC Advanced Mining 16, animated Rock Thrower mining/combat, Cargo Truck capacity 12, Staff Car 18–21, single AoC Elite Units Department headquarters and complete audio: 220 base-game/226 AoC files. Original backups and INI preferences survive updates; rollback, recovery and uninstall remain available. [Installation guide](../INSTALL.md).

## Validation and limits

The published EXE is checked on a clean installation and all six direct update paths, with preference preservation, exact rollback, re-update, uninstall to originals and interrupted-operation recovery. Package-installed games are checked for audio across 14/15 epochs, circular controls and Hospital Ambulance production, costs, healing and Digital model switching. Earlier evidence remains archived under versioned filenames.

Requires 64-bit Windows and recognized English GOG files. Original game files are not distributed. The game stays x86: LAA permits up to 4 GiB virtual address space per process. Age of AI's own generator retains its 100-citizen cap. Multiplayer, long campaigns, every bonus combination and AoC missile 750 normal-sequence flight/impact remain unvalidated. The update tests do not establish long-match balance of the new AI diplomacy/trading behavior.

The EXE is unsigned. Compare the download with `SHA256SUMS.txt`. Complete corresponding sources, original addon assets and all synthetic audio accompany the source ZIP.

## License and contributions

Code is GPL-3.0, preserving Age of AI's additional permission and third-party notices. Forks, fixes and contributions are welcome. Vilburgot maintains New Horizons; Grille and contributors develop Age of AI. Original game assets remain their owners' property.
