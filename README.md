# Empire Earth Gold — personalizações com Age of AI

Registro técnico das alterações feitas para **Vilburgot**, entre **11 e 13 de dezembro de 2026**, em uma instalação GOG de Empire Earth Gold para Windows. Documenta o estado final, as tentativas corrigidas, os testes, as limitações e a recuperação dos arquivos.

**Estado atual:** Age of AI **0.3-dev**, compilado localmente do commit `772db66`, com as personalizações preservadas. A release oficial consultada ainda é 0.2. O Staff Car passou a 18, com três melhorias até 21 ([detalhes da atualização](docs/13-atualizacao-772db66-e-staff-car.md)), e as minas de ouro, pedra e ferro passaram a aceitar até **12 aldeões por mina** ([detalhes e validação das minas](docs/15-limite-12-aldeoes-por-mina.md)).

Projeto independente: o Age of AI é desenvolvido em [Grille/Empire-Earth-Age-of-AI](https://github.com/Grille/Empire-Earth-Age-of-AI). Este repositório não é o jogo completo nem uma edição oficial do mod.

**Atualização validada pelo usuário e publicada no código:** mineração animada do Rock Thrower, cota de 16 com Advanced Mining no AoC e recuperação de mineração/coleta automática por aldeões homens. Essa etapa usa uma DLL local estendida do Age of AI. Consulte o [capítulo 17](docs/17-mineracao-animada-e-recuperacao.md) para a justificativa de design, os testes e os limites. O ZIP 1.1.0 abaixo registra a etapa anterior e não instala estes recursos; não o reaplique sobre essa instalação.

O papel de soldado e minerador reaproveita a força física e as habilidades de caça atribuídas ao Rock Thrower para manter sua utilidade na economia da colônia. Já a busca de minérios por aldeões homens ociosos representa uma iniciativa local de subsistência, respeitando as tarefas do jogador, a proximidade dos recursos e as vagas disponíveis.

**Vozes ampliadas localmente:** mais 80 falas de cidadãos, totalizando 220 WAVs sintéticos. Aldeões e aldeãs recebem oito alternativas em cada perfil de época, com latim artístico nas primeiras eras e inglês nas seguintes. Integração instalada e testada nos dois motores; [documentação, testes e limites](docs/18-vozes-dos-aldeoes.md). O código e os áudios desta etapa foram publicados em main por autorização do usuário. O instalador 1.1.0 continua sendo um snapshot anterior.

## Instalar com um único EXE

**[Baixar o instalador Windows 2.0.0](https://github.com/Vilburgot/empire-earth-gold-customizations/releases/tag/setup-v2.0.0)**. Instala o Age of AI com a extensão Gold e todas as personalizações atuais, incluindo mineração e 220 vozes, sobre o jogo inglês GOG compatível. Não precisa de Python nem do Age of AI previamente instalado. Tem janela, conferência, backup e desinstalação. [Guia de instalação](INSTALL.md) e [arquitetura/testes](docs/19-instalador-windows.md).

## Instalador Python anterior — histórico

O pacote Python anterior é a versão **1.1.0** ([snapshot preservado do ZIP](packages/empire-earth-gold-customizations-addon-1.1.0.zip); a [release 1.0.0](https://github.com/Vilburgot/empire-earth-gold-customizations/releases/tag/addon-v1.0.0) também permanece como histórico). Inclui os 24 patches diferenciais, as 140 vozes completas, verificação de compatibilidade, backup e desinstalação. O Age of AI deve ser instalado separadamente e sua DLL é preservada.

Siga o **[guia de instalação passo a passo](INSTALL.md)**. Requer Windows, Python 3.10+ e os arquivos GOG ingleses compatíveis. O instalador aceita o Age of AI oficial 0.2 e a build 772db66 documentada; outras versões são recusadas até validação. Não precisa de pip nem de um modelo de IA em execução.

```powershell
py -3 installer/install.py install --root "C:\Games\GOG\Empire Earth Gold" --dry-run
py -3 installer/install.py install --root "C:\Games\GOG\Empire Earth Gold"
py -3 installer/install.py verify --root "C:\Games\GOG\Empire Earth Gold"
```

Os comandos são executados na pasta extraída do ZIP. Os arquivos originais do jogo são necessários para aplicar os patches; não são distribuídos no pacote. [Funcionamento e testes do instalador](docs/14-instalador-distribuivel.md).

## Estado final

| Recurso | Empire Earth | Art of Conquest |
|---|---|---|
| Age of AI 0.3-dev, commit 772db66 | Sim | Sim |
| Perfil de desempenho e preferência de GPU dedicada | Sim | Sim |
| Menu de cidadãos iniciais até 250 | Sim | Sim |
| Scripts de mapas originais com 250 posições | Sim | Sim |
| Orçamento de civilização de 1.000 pontos | Sim | Sim |
| Limite de 12 aldeões por mina (ouro, pedra e ferro) | Sim | Sim |
| Bônus Advanced Mining para 16 coletores, com posições de trabalho ampliadas em memória | — | Local |
| Rock Thrower com mineração animada e combate preservado | Local | Local |
| Recuperação de mineração e coleta automática por aldeões homens ociosos | Local | Local |
| Cargo Truck e Staff Car na Siege Factory desde WW1 | Sim | Sim |
| Cargo Truck com capacidade 12 | Sim | Sim |
| Staff Car com velocidade 18 → 19 → 20 → 21 | Sim | Sim |
| Bônus Elite Units Department e unidades especiais | — | Sim |
| Aparência da Tower of London e uma sede construível por jogador | — | Sim |
| 140 falas anteriores em 28 perfis, preservadas | Sim | Sim |
| 80 novas falas de aldeões/aldeãs: 16 latinas e 64 inglesas | Local | Local |

**Limites preservados:** o gerador próprio do Age of AI continua limitado internamente a 100 cidadãos iniciais; os 250 usam os mapas originais ampliados. Os executáveis continuam x86: Large Address Aware permite até 4 GiB de espaço virtual em Windows de 64 bits, sem ultrapassar esse teto por configuração.

## Documentação detalhada

1. [Histórico e decisões](docs/01-historico.md).
2. [Instalação, desempenho, atualização e memória](docs/02-desempenho-e-memoria.md).
3. [250 cidadãos e 1.000 pontos](docs/03-cidadaos-e-civilizacoes.md).
4. [Transportes na Siege Factory](docs/04-transportes.md).
5. [Elite Units Department](docs/05-elite-units-department.md).
6. [Uma sede por jogador](docs/06-sede-unica.md).
7. [Levantamento, geração e integração das vozes](docs/07-vozes.md).
8. [Formatos binários e endereços](docs/08-arquitetura-tecnica.md).
9. [Matriz de validação](docs/09-validacao.md).
10. [Backups, restauração e atualizações futuras](docs/10-restauracao.md).
11. [Publicação e proveniência](docs/11-publicacao.md).
12. [Versões, modelos e parâmetros de reprodução](docs/12-reprodutibilidade.md).
13. [Atualização 772db66 e Staff Car 18–21](docs/13-atualizacao-772db66-e-staff-car.md).
14. [Instalador distribuível e testes de recuperação](docs/14-instalador-distribuivel.md).
15. [Limite de 12 aldeões por mina de ouro, pedra e ferro](docs/15-limite-12-aldeoes-por-mina.md).
16. [Rock Thrower minerador: etapa herdada](docs/16-rock-thrower-minerador.md).
17. [Mineração animada, Advanced Mining 16 e recuperação de trabalhadores](docs/17-mineracao-animada-e-recuperacao.md).

18. [Oitenta falas adicionais de aldeões e aldeãs](docs/18-vozes-dos-aldeoes.md).

19. [Instalador Windows completo 2.0.0](docs/19-instalador-windows.md).

## Arquivos de voz completos

- [220 WAVs individuais](audio/generated/): 140 anteriores e 80 desta etapa.
- [Novo manifesto de 80 falas](audio/citizens-expansion-manifest.json) e [roteiro](catalogs/Frases-aldeoes-80.csv).
- [ZIP das 80 novas falas, somente mídia](packages/empire-earth-citizen-voices-80.zip).
- [Amostra das 16 falas latinas](audio/previews/cidadaos-latim-16.wav).
- [Manifesto com SHA-256, duração e formato](audio/manifest.json).
- [Amostra: cinco frases de cidadãos e cidadãs](audio/previews/cidadaos-cinco-frases.wav).
- [Piloto militar](audio/previews/piloto-infantaria.wav).
- [Download direto do ZIP completo](https://github.com/Vilburgot/empire-earth-gold-customizations/releases/download/snapshot-2026-12-13/empire-earth-additional-voices.zip).
- [Release do snapshot de 13/12/2026](https://github.com/Vilburgot/empire-earth-gold-customizations/releases/tag/snapshot-2026-12-13).
- [Cópia do ZIP dentro do repositório](packages/empire-earth-additional-voices.zip).
- [Roteiro das 140 falas](catalogs/Frases-adicionais.csv).

Os áudios foram gerados localmente com [Chatterbox Nano](https://github.com/resemble-ai/chatterbox), usando as gravações da instalação como referência. São reproduções sintéticas; a semelhança com cada ator pode variar. As gravações originais usadas como referência permanecem locais.

**Copiar somente os WAVs para uma instalação limpa não habilita o sorteio.** Use o [instalador do complemento](INSTALL.md), que aplica também os registros de `dbsounds.dat` e a integração nativa. EXEs e bancos completos não são distribuídos. Os scripts em `archive/` permanecem registros históricos; o código mantido para instalação está em `installer/`.

## Catálogos e evidências

- [100 unidades especiais: época, produtor, tecnologia e custos](catalogs/unidades-especiais.md).
- [Inventário de 211 unidades e suas vozes](catalogs/Levantamento-unidades-e-vozes.csv).
- [142 registros de unidades abrangidos pelo mapeamento de vozes](catalogs/Unidades-abrangidas.json).
- [Validação final](reports/Validacao-final.json).
- [Transcrições](reports/Verificacao-falas.json).
- [Mapa dos scripts históricos](archive/scripts/README.md).

## Verificadores sem alterações no jogo

```powershell
py tools/verify_installation.py --game-root "C:\Games\GOG\Empire Earth Gold"
py tools/verify_repository.py
```

O primeiro compara a instalação com o manifesto publicado e verifica indicadores estruturais. O segundo confere os documentos, os links locais e os 140 WAVs. Nenhum aplica patches.

Houve confirmações do usuário para cidadãos em partida, transportes, funcionamento do prédio e correção de seu nome. Outras etapas receberam testes de arquivos, emulação ou carregamento pelo motor. O áudio foi carregado nas duas versões; sua alternância em uma partida longa ainda não foi auditada manualmente. A [matriz de validação](docs/09-validacao.md) separa esses níveis de evidência.
