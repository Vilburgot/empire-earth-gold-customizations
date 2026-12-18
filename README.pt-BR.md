# Empire Earth: New Horizons

[English](README.md) | **Português (Brasil)**

![Empire Earth: New Horizon — mineração, transportes, atendimento médico, unidades de elite e eras futuras](docs/assets/new-horizon-cover.png)

*Arte de apresentação do projeto. [Modelos e imagens dentro do jogo](docs/25-ambulancias-misseis-e-vozes-robotizadas.md).*

Empire Earth: New Horizons é um mod para **Empire Earth e The Art of Conquest** que funciona junto ao [Age of AI](https://github.com/Grille/Empire-Earth-Age-of-AI). Ele libera unidades e edifícios de cenário para partidas normais, permite começar com mais cidadãos e acrescenta opções de mineração e novas falas, mantendo o visual e os sons no estilo do jogo.

O projeto se chamava Empire Earth Gold Customizations. O repositório agora está em [Vilburgot/empire-earth-new-horizons](https://github.com/Vilburgot/empire-earth-new-horizons), com redirecionamento do endereço antigo. Releases antigas, nomes de arquivos e a pasta de manutenção `.ee-gold-customizations` preservam a identificação anterior para manter instalações e backups compatíveis.

A versão **2.6.0** integra o Age of AI `00166b37`, com primeiro contato diplomático, comércio de recursos avaliado por necessidade e novas regras para alianças e vassalos. Mantém as ambulâncias, os mísseis, as vozes robotizadas e todas as personalizações anteriores. Veja [como essa atualização afeta as partidas](docs/26-atualizacao-ageofai-00166b37.md). A base é uma revisão de desenvolvimento da 0.3 do Age of AI, incorporada e testada por este projeto.

As mudanças usam os bancos de dados do jogo, patches diferenciais dos executáveis e uma extensão do Age of AI. O instalador aplica o conjunto, confere os arquivos e guarda os backups necessários para atualizar ou desfazer a instalação.

**Começando agora? Leia o [guia de funções e jogabilidade](docs/23-guia-de-funcoes-e-jogabilidade.md).** Ele explica o que cada recurso faz, onde encontrá-lo, por que foi acrescentado e como muda a partida, incluindo Initiative, alcance de busca, mineração, transportes e unidades especiais.

## Instalar e atualizar

**[Baixar o instalador Windows 2.6.0](https://github.com/Vilburgot/empire-earth-new-horizons/releases/tag/setup-v2.6.0)** · **[Guia de instalação e updates](INSTALL.pt-BR.md)**

O EXE inclui o Age of AI com a extensão Gold, 29 patches diferenciais, os dois modelos de ambulância e os áudios completos. Funciona offline e não exige Python, instalação prévia do Age of AI ou modelos de IA em execução. É necessário ter uma cópia legítima compatível do jogo.

**Basta baixar o instalador mais recente.** Cada release contém o mod completo e serve tanto para quem tem o jogo sem modificações quanto para quem já usa uma versão gerenciada compatível. A 2.6.0 instala do zero ou atualiza diretamente da 2.0.0, da 2.1.0, da 2.2.0, da 2.3.0, da 2.4.0 e da 2.5.0, sem passar por versões intermediárias.

As atualizações são **sempre manuais**: baixe o novo EXE no GitHub, escolha a mesma pasta e clique em **Instalar / atualizar**. O instalador reconhece versões gerenciadas a partir da 2.0.0, preserva preferências do INI e mantém o backup original. **Voltar versão** desfaz o último update; **Desinstalar** restaura o estado anterior à primeira instalação gerenciada. Não há busca de versões, downloads ou atualizações em segundo plano.

## Recursos

| Recurso | Empire Earth | Art of Conquest |
|---|---|---|
| Age of AI 00166b37 com extensão New Horizons | Sim | Sim |
| Até 250 cidadãos iniciais nos mapas originais ampliados | Sim | Sim |
| 1.000 pontos para personalizar a civilização | Sim | Sim |
| Até 12 coletores por mina de pedra, ouro ou ferro | Sim | Sim |
| Advanced Mining com até 16 coletores | — | Sim |
| Rock Thrower como combatente e minerador, com animações de trabalho | Sim | Sim |
| Recuperação de mineração parada e busca de minérios por homens ociosos | Sim | Sim |
| Initiative ON/OFF e Search Range por cidadão: 10%, 15%, 20%, 30%, 40% | Sim | Sim |
| Cargo Truck e Staff Car na Siege Factory desde WW1 | Sim | Sim |
| Cargo Truck com 12 passageiros; Staff Car com velocidade 18–21 | Sim | Sim |
| Elite Units Department, unidades especiais e uma sede por jogador | — | Sim |
| Ambulance no Hospital desde WW1, com dois modelos por período | Sim | Sim |
| Raio destrutivo dos mísseis nucleares dobrado; velocidade +20% | Sim | Sim |
| Falas sintéticas adicionais para unidades e cidadãos | Sim | Sim, com novas vozes robotizadas |
| Perfil opcional de efeitos reduzidos | Sim | Sim |

O Rock Thrower continua sendo um soldado, mas também pode minerar. A ideia é aproveitar sua força no manejo de pedras e a atenção ao terreno desenvolvida na caça para mantê-lo útil quando surgem tropas mais avançadas. Já os aldeões homens ociosos procuram minérios para ajudar no abastecimento da colônia, respeitando as ordens do jogador, o alcance e as vagas nas minas.

A **Ambulance** custa 500 de ouro e 800 de ferro. Depois de dois segundos parada, trata as unidades elegíveis no mesmo alcance do hospital. O modelo clássico serve de WW1 até a Era Moderna; o moderno entra na Era Digital. [Como usar, imagens e testes](docs/25-ambulancias-misseis-e-vozes-robotizadas.md).

As vozes acrescentam respostas aos perfis mais comuns e oito alternativas adicionais nos perfis humanos de cidadãos e três variantes humanas robotizadas por sexo nos cidadãos Nano/Space do AoC. As primeiras épocas usam latim como escolha artística; as seguintes mantêm o inglês. As gravações são sintéticas, com pronúncia latina aproximada, e as referências originais não são redistribuídas.

**Initiative** significa iniciativa: permite que um aldeão homem sem tarefa e sem carga procure uma mina descoberta de pedra, ouro ou ferro após 30 segundos ocioso. Começa ligado (**ON**). **Search Range** é o raio dessa procura; começa em **20% do lado do mapa**, medidos a partir do aldeão. Os botões circulares ficam acima e à direita de Stop. Desligar a iniciativa impede novas atribuições automáticas, preservando trabalhos em andamento e ordens diretas. Cada aldeão guarda sua escolha, que é salva com o estado do mod. Veja [como usar e quando ajustar](docs/23-guia-de-funcoes-e-jogabilidade.md#initiative-iniciativa-do-aldeão), as [regras completas](docs/21-initiative-search-range.md) e a [interface circular e seus testes](docs/22-controles-circulares-locais.md).

## Compatibilidade e limites

O instalador é voltado a **Windows de 64 bits e aos arquivos ingleses GOG** identificados no [manifesto](setup/manifest.json). Builds, traduções e modificações desconhecidas são recusados antes da gravação. O suporte de outras edições depende de identificação e testes próprios.

Os jogos continuam x86: Large Address Aware permite até 4 GiB de espaço virtual em Windows de 64 bits. Os 250 cidadãos usam os mapas originais ampliados; o gerador próprio do Age of AI conserva o teto de 100. O projeto é independente e não constitui uma edição oficial do jogo ou do Age of AI.

## Instalação reversível

O instalador confere as origens, os deltas e os resultados por SHA-256 antes de gravar. Os arquivos anteriores e o histórico de versões ficam em `.ee-gold-customizations`. Uma atualização preserva os originais da primeira instalação e guarda uma cópia da versão anterior. Edições externas são protegidas; preferências do INI são preservadas nas atualizações.

Uma operação interrompida é identificada pelo diário de transação e pode ser desfeita pelo botão **Recuperar operação**. O EXE não tem assinatura digital; os hashes e as fontes correspondentes acompanham as releases. [Funcionamento de updates, retorno e recuperação](docs/20-atualizacoes-manuais.md).

## Documentação, fontes e validação

- [Índice completo em inglês e português](docs/README.pt-BR.md), incluindo capítulos técnicos e históricos.

- [Instalação, atualização e desinstalação](INSTALL.pt-BR.md).
- [Arquitetura do instalador](docs/19-instalador-windows.md) e [contrato de atualizações manuais](docs/20-atualizacoes-manuais.md).
- [Desempenho e memória](docs/02-desempenho-e-memoria.md), [cidadãos e civilizações](docs/03-cidadaos-e-civilizacoes.md) e [transportes](docs/04-transportes.md).
- [Elite Units Department](docs/05-elite-units-department.md), [sede única](docs/06-sede-unica.md) e [catálogo das 100 unidades especiais](catalogs/unidades-especiais.md).
- [Mineração animada, Advanced Mining e recuperação](docs/17-mineracao-animada-e-recuperacao.md).
- [Integração das vozes](docs/07-vozes.md), [expansão dos cidadãos](docs/18-vozes-dos-aldeoes.md), [WAVs completos](audio/generated) e [amostra latina](audio/previews/cidadaos-latim-16.wav).
- [Arquitetura binária](docs/08-arquitetura-tecnica.md), [reprodutibilidade](docs/12-reprodutibilidade.md), [matriz de testes](docs/09-validacao.md) e [relatórios](reports).
- [Histórico técnico](docs/01-historico.md) e [registro de mudanças](CHANGELOG.pt-BR.md).

O EXE é testado em instalações separadas, com Python removido do PATH. Os testes cobrem instalação limpa, migração da release anterior, preservação de preferências, retorno de versão, desinstalação, arquivos desconhecidos e falhas simuladas. Os testes nativos conferem 220 amostras no base e 226 no AoC e as 14 épocas do base e 15 do AoC. Multiplayer, campanhas prolongadas e a qualidade de atuação e pronúncia das vozes não foram avaliados por esses testes.

As ferramentas de conferência não alteram o jogo:

```powershell
py tools/verify_installation.py --game-root "C:\Games\GOG\Empire Earth Gold"
py tools/verify_repository.py
```

## Participar do projeto

Correções, novas unidades, ajustes de balanceamento, falas, traduções e melhorias de ferramentas são bem-vindos. É possível criar um fork, abrir issues e enviar pull requests. O [guia de contribuição](CONTRIBUTING.pt-BR.md) descreve os testes e os cuidados com recursos de terceiros.

O projeto é mantido por [Vilburgot](https://github.com/Vilburgot). O Age of AI é desenvolvido por [Grille e colaboradores](https://github.com/Grille/Empire-Earth-Age-of-AI); seus créditos e licenças são preservados.

## Licença e liberdade de edição

O código original do projeto é **software livre sob a [GNU GPL versão 3](LICENSE)**. Qualquer pessoa pode usar, estudar, copiar, modificar, incrementar e redistribuir o código, inclusive em forks, respeitando os avisos, a disponibilização das fontes correspondentes e as demais condições da licença.

O Age of AI conserva sua GPL e a [permissão adicional de integração com o jogo](LICENSE-EXCEPTION). Componentes externos mantêm suas licenças. Os recursos originais de Empire Earth pertencem aos seus titulares e não são relicenciados por este projeto. Consulte [os avisos de componentes e autoria](NOTICE.pt-BR.md).
