# Empire Earth Gold Customizations

Uma expansão comunitária para **Empire Earth e The Art of Conquest**, integrada ao [Age of AI](https://github.com/Grille/Empire-Earth-Age-of-AI). O projeto acrescenta opções de partida, reaproveita unidades e edifícios especiais, amplia a economia e dá mais variedade às vozes dos cidadãos, preservando o estilo do jogo original.

As personalizações combinam alterações nos bancos do jogo, patches diferenciais dos executáveis, integração nativa de áudio e uma extensão do Age of AI para mineração e recuperação de tarefas. O instalador reúne esses componentes em um único pacote com verificação, backup, atualização manual e restauração.

## Instalar e atualizar

**[Baixar o instalador Windows 2.2.0](https://github.com/Vilburgot/empire-earth-gold-customizations/releases/tag/setup-v2.2.0)** · **[Guia de instalação e updates](INSTALL.md)**

O EXE inclui o Age of AI com a extensão Gold, 27 patches diferenciais e 220 falas sintéticas. Funciona offline e não exige Python, instalação prévia do Age of AI ou modelos de IA em execução. É necessário ter uma cópia legítima compatível do jogo.

**Cada release é um instalador completo e cumulativo.** Basta baixar a versão mais recente: ela instala sobre o jogo vanilla compatível ou atualiza diretamente uma versão gerenciada anterior, sem instalar releases intermediárias. Por exemplo, a 2.2.0 aceita instalação limpa e o salto direto da 2.0.0, além da atualização da 2.1.0.

As atualizações são **sempre manuais**: baixe o novo EXE no GitHub, escolha a mesma pasta e clique em **Instalar / atualizar**. O instalador reconhece versões gerenciadas a partir da 2.0.0, preserva preferências do INI e mantém o backup original. **Voltar versão** desfaz o último update; **Desinstalar** restaura o estado anterior à primeira instalação gerenciada. Não há busca de versões, downloads ou atualizações em segundo plano.

## Recursos

| Recurso | Empire Earth | Art of Conquest |
|---|---|---|
| Age of AI 772db66 com extensão Gold de mineração | Sim | Sim |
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
| 220 falas sintéticas adicionais | Sim | Sim |
| Perfil opcional de efeitos reduzidos | Sim | Sim |

O Rock Thrower mantém o papel militar e aproveita sua força física e suas habilidades de caça em tarefas de mineração, prolongando sua utilidade na economia. A iniciativa dos aldeões homens ociosos de buscar minérios representa a subsistência da localidade, respeitando ordens, distância e vagas nas minas.

As vozes acrescentam respostas aos perfis mais comuns e oito novas alternativas por perfil masculino e feminino de cidadãos. As primeiras épocas usam latim como escolha artística; as seguintes mantêm o inglês. As gravações são sintéticas, com pronúncia latina aproximada, e as referências originais não são redistribuídas.

**Controles de iniciativa:** os homens começam com Initiative ON e Search Range 20%. Os dois botões no painel permitem desligar a busca automática por minérios ou escolher um raio menor/maior. As escolhas são individuais e acompanham o save do mod. [Funcionamento e testes](docs/21-initiative-search-range.md).

## Compatibilidade e limites

O instalador é voltado a **Windows de 64 bits e aos arquivos ingleses GOG** identificados no [manifesto](setup/manifest.json). Builds, traduções e modificações desconhecidas são recusados antes da gravação. O suporte de outras edições depende de identificação e testes próprios.

Os jogos continuam x86: Large Address Aware permite até 4 GiB de espaço virtual em Windows de 64 bits. Os 250 cidadãos usam os mapas originais ampliados; o gerador próprio do Age of AI conserva o teto de 100. O projeto é independente e não constitui uma edição oficial do jogo ou do Age of AI.

## Instalação reversível

O instalador confere as origens, os deltas e os resultados por SHA-256 antes de gravar. Os arquivos anteriores e o histórico de versões ficam em `.ee-gold-customizations`. Uma atualização preserva os originais da primeira instalação e guarda uma cópia da versão anterior. Edições externas são protegidas; preferências do INI são preservadas nas atualizações.

Uma operação interrompida é identificada pelo diário de transação e pode ser desfeita pelo botão **Recuperar operação**. O EXE não tem assinatura digital; os hashes e as fontes correspondentes acompanham as releases. [Funcionamento de updates, retorno e recuperação](docs/20-atualizacoes-manuais.md).

## Documentação, fontes e validação

- [Instalação, atualização e desinstalação](INSTALL.md).
- [Arquitetura do instalador](docs/19-instalador-windows.md) e [contrato de atualizações manuais](docs/20-atualizacoes-manuais.md).
- [Desempenho e memória](docs/02-desempenho-e-memoria.md), [cidadãos e civilizações](docs/03-cidadaos-e-civilizacoes.md) e [transportes](docs/04-transportes.md).
- [Elite Units Department](docs/05-elite-units-department.md), [sede única](docs/06-sede-unica.md) e [catálogo das 100 unidades especiais](catalogs/unidades-especiais.md).
- [Mineração animada, Advanced Mining e recuperação](docs/17-mineracao-animada-e-recuperacao.md).
- [Integração das vozes](docs/07-vozes.md), [expansão dos cidadãos](docs/18-vozes-dos-aldeoes.md), [220 WAVs completos](audio/generated/) e [amostra latina](audio/previews/cidadaos-latim-16.wav).
- [Arquitetura binária](docs/08-arquitetura-tecnica.md), [reprodutibilidade](docs/12-reprodutibilidade.md), [matriz de testes](docs/09-validacao.md) e [relatórios](reports/).
- [Histórico técnico](docs/01-historico.md) e [registro de mudanças](CHANGELOG.md).

O EXE é testado em instalações separadas, com Python removido do PATH. Os testes cobrem instalação limpa, migração da release anterior, preservação de preferências, retorno de versão, desinstalação, arquivos desconhecidos e falhas simuladas. Os testes nativos conferem 220 amostras e as 14 épocas do base e 15 do AoC. Isso não equivale a certificação de multiplayer, campanhas prolongadas ou revisão auditiva de atuação e pronúncia.

As ferramentas de conferência não alteram o jogo:

```powershell
py tools/verify_installation.py --game-root "C:\Games\GOG\Empire Earth Gold"
py tools/verify_repository.py
```

## Participar do projeto

Correções, novas unidades, ajustes de balanceamento, falas, traduções e melhorias de ferramentas são bem-vindos. É possível criar um fork, abrir issues e enviar pull requests. O [guia de contribuição](CONTRIBUTING.md) descreve os testes e os cuidados com recursos de terceiros.

O projeto é mantido por [Vilburgot](https://github.com/Vilburgot). O Age of AI é desenvolvido por [Grille e colaboradores](https://github.com/Grille/Empire-Earth-Age-of-AI); seus créditos e licenças são preservados.

## Licença — livre para editar e incrementar

O código original do projeto é **software livre sob a [GNU GPL versão 3](LICENSE)**. Qualquer pessoa pode usar, estudar, copiar, modificar, incrementar e redistribuir o código, inclusive em forks, respeitando os avisos, a disponibilização das fontes correspondentes e as demais condições da licença.

O Age of AI conserva sua GPL e a [permissão adicional de integração com o jogo](LICENSE-EXCEPTION). Componentes externos mantêm suas licenças. Os recursos originais de Empire Earth pertencem aos seus titulares e não são relicenciados por este projeto. Consulte [os avisos de componentes e autoria](NOTICE.md).
