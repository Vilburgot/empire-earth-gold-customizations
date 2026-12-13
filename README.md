# Empire Earth Gold — personalizações com Age of AI

Registro técnico das alterações feitas para **Vilburgot**, entre **11 e 13 de dezembro de 2026**, em uma instalação GOG de Empire Earth Gold para Windows. Documenta o estado final, as tentativas corrigidas, os testes, as limitações e a recuperação dos arquivos.

Projeto independente: o Age of AI é desenvolvido em [Grille/Empire-Earth-Age-of-AI](https://github.com/Grille/Empire-Earth-Age-of-AI). Este repositório não é o jogo completo nem uma edição oficial do mod.

## Estado final

| Recurso | Empire Earth | Art of Conquest |
|---|---|---|
| Age of AI 0.2 instalado junto ao executável | Sim | Sim |
| Perfil de desempenho e preferência de GPU dedicada | Sim | Sim |
| Menu de cidadãos iniciais até 250 | Sim | Sim |
| Scripts de mapas originais com 250 posições | Sim | Sim |
| Orçamento de civilização de 1.000 pontos | Sim | Sim |
| Cargo Truck e Staff Car na Siege Factory desde WW1 | Sim | Sim |
| Cargo Truck com capacidade 12 | Sim | Sim |
| Bônus Elite Units Department e unidades especiais | — | Sim |
| Aparência da Tower of London e uma sede construível por jogador | — | Sim |
| 140 falas sintéticas adicionais em 28 perfis ingleses | Sim | Sim |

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

## Arquivos de voz completos

- [140 WAVs individuais](audio/generated/), cinco por perfil.
- [Manifesto com SHA-256, duração e formato](audio/manifest.json).
- [Amostra: cinco frases de cidadãos e cidadãs](audio/previews/cidadaos-cinco-frases.wav).
- [Piloto militar](audio/previews/piloto-infantaria.wav).
- [Download direto do ZIP completo](https://github.com/Vilburgot/empire-earth-gold-customizations/releases/download/snapshot-2026-12-13/empire-earth-additional-voices.zip).
- [Release do snapshot de 13/12/2026](https://github.com/Vilburgot/empire-earth-gold-customizations/releases/tag/snapshot-2026-12-13).
- [Cópia do ZIP dentro do repositório](packages/empire-earth-additional-voices.zip).
- [Roteiro das 140 falas](catalogs/Frases-adicionais.csv).

Os áudios foram gerados localmente com [Chatterbox Nano](https://github.com/resemble-ai/chatterbox), usando as gravações da instalação como referência. São reproduções sintéticas; a semelhança com cada ator pode variar. As gravações originais usadas como referência permanecem locais.

**Copiar somente os WAVs para uma instalação limpa não habilita o sorteio.** A integração depende dos registros novos em `dbsounds.dat` e da alteração nativa de escolha e carregamento. EXEs e bancos completos do jogo não são distribuídos. Os scripts históricos documentam operações sobre uma instalação específica; não são um instalador universal.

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
