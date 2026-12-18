# Initiative e Search Range — 2.2.0

[English](en/21-initiative-search-range.md) | **Português (Brasil)**

Para aprender a usar os controles, comece pelo [guia de funções e jogabilidade](23-guia-de-funcoes-e-jogabilidade.md). Este capítulo registra as regras e a implementação da 2.2.0; na 2.3.0, os botões passaram para os círculos acima e à direita de Stop, conforme o [capítulo 22](22-controles-circulares-locais.md). As imagens do painel abaixo são históricas.

## Controles por aldeão

Os aldeões homens têm dois botões nativos no painel de informações, abaixo dos atributos e acima das cartas de seleção. Estão disponíveis em todas as épocas dos dois jogos, sem tecnologia ou custo adicional.

- **Initiative: ON/OFF** permite ou impede novas atribuições automáticas de coleta de pedra, ouro e ferro quando o aldeão fica ocioso. O padrão é **ON**.
- **Search Range** alterna o raio da busca a cada clique. O padrão permanece **20%** do lado do mapa, igual à rotina anterior.

| Alcance | Relação com o padrão |
|---|---|
| 10% | Menor |
| 15% | Menor |
| **20%** | **Padrão** |
| 30% | Maior |
| 40% | Maior |

Partindo do padrão, a sequência é **20 → 30 → 40 → 10 → 15 → 20%**. A medida é o raio em linha reta, calculado como `floor(lado_do_mapa × percentual / 100)`; não é uma porcentagem da área do mapa nem da distância percorrida pelo caminho.

Cada homem mantém sua própria preferência. Em uma seleção com vários homens, o clique aplica a escolha aos homens selecionados; mulheres, soldados e edifícios não são alterados. Estados diferentes aparecem como **Mixed**. Um clique em Initiative nessa situação ativa todos; um clique em Search Range uniformiza em 20%, e os seguintes percorrem a sequência normal.

Desligar Initiative não cancela um trabalho em andamento, não impede ordens diretas e não desativa a recuperação de mineração manual parada. Alterar o alcance afeta a próxima busca automática; não troca imediatamente o destino de quem já está trabalhando. Os botões não aparecem para mulheres, Rock Throwers ou unidades de outro jogador.

## Regras de trabalho preservadas

A procura automática funciona para os aldeões homens em partidas com um único jogador humano. Conserva a espera de 30 segundos de ociosidade, a ausência de ordens e de carga, o intervalo entre tentativas, a exploração prévia do recurso, a conectividade do terreno e a disponibilidade de vaga na mina. O raio maior não revela recursos desconhecidos nem ignora água ou cotas.

A cota normal de 12 trabalhadores e o Advanced Mining de 16 no AoC permanecem iguais. A recuperação de uma ordem manual sem progresso continua usando a regra de 12 segundos. O Rock Thrower mantém mineração animada e combate; as 220 falas, os transportes, o Elite Units Department e os demais bancos não foram alterados nesta etapa.

## Salvamento e compatibilidade

As escolhas são registradas no bloco **g_gold_policy** do estado do Age of AI, no arquivo `.ageofai` que acompanha o `.ees`, com `save_state=1`, padrão do pacote. Preserve os dois arquivos ao copiar uma partida. Saves anteriores sem esse bloco usam **ON / 20%**. Um aldeão novo também começa com esses valores.

O bloco contém seriais e flags, sem ponteiros de unidades. A tabela tem 65.536 posições e confere o serial antes de aplicar uma preferência; entradas não reconhecidas usam o padrão. Os temporizadores de acompanhamento do trabalho continuam sendo reconstruídos ao carregar, como na rotina anterior.

## Interface e implementação

Os controles usam UIButton, eventos, fonte e moldura do próprio jogo. São acrescentados ao formulário principal, em posições próprias, sem consumir slots de tecnologias ou substituir comandos de construção. A largura acompanha o painel nativo e a altura acompanha a escala da barra de seleção. Foram observados o jogo base em 800×600 e o AoC em 1920×1200, com textos e atributos visíveis.

O evento de clique altera somente flags próprias do complemento, lidas atomicamente pela rotina de mineração. A atribuição de metas continua no ponto seguro da simulação. O sorteio de jogo e os objetivos atuais das unidades não são alterados pelo clique. Os botões e suas referências são conferidos quando o formulário é reconstruído.

Fontes: `dll/engine/gold_initiative_ui.c`, `dll/engine/gold_mining.c`, integração em `cards.c` e bloco adicional em `persist.c`. O arquivo de [fontes e patch](../archive/source/gold-initiative/README.md) descreve a reconstrução sobre 772db66. Nenhum EXE do jogo, banco ou Language.dll precisou ser modificado para criar estes controles.

## Validação

Os testes utilizaram cópias isoladas e a DLL final. Os eventos dos botões foram acionados pela fila nativa da interface e seus resultados conferidos no estado das unidades.

- Padrão ON / 20%, alternância ON/OFF individual e seleção múltipla.
- Cinco alcances e cálculo do raio pela busca nativa.
- Caso de fronteira real: mina fora de 10% recusada nesse alcance e aceita em 20%.
- Homem com Initiative OFF permanecendo ocioso por mais de 30 segundos enquanto um colega ON busca mineração.
- Coleta ordenada manualmente funcionando com Initiative OFF.
- Mulheres sem os botões e sem alteração de política.
- Gravação do bloco, carregamento real do save e recuperação de escolhas diferentes para dois cidadãos.
- Interface e preferências mantidas nas 14 épocas do base e 15 do AoC.
- Save sem o novo bloco carregando com ON / 20%.

Relatórios: [Empire Earth](../reports/initiative-native-ee.json) e [Art of Conquest](../reports/initiative-native-aoc.json). Foram aprovadas 4.332/4.295 verificações do código nativo. A inspeção visual confirmou os textos e o posicionamento sem encobrir os atributos. Multiplayer e partidas prolongadas não foram testados.

Exemplos após desligar Initiative pelo botão; o alcance permanece no padrão de 20%:

![Controles no painel do cidadão em Empire Earth](assets/initiative-ee.png)

![Controles com a escala do painel no Art of Conquest](assets/initiative-aoc.png)

## Instalação e retorno

A versão 2.2.0 é distribuída no mesmo instalador de updates manuais. A atualização mantém o backup original e permite voltar à versão anterior. A DLL antiga e as ferramentas substituídas na instalação de desenvolvimento também têm [registro próprio de backup](../reports/initiative-installation.json). Os saves são preservados pelo instalador.
