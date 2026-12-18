# Guia de funções e jogabilidade

[English](en/23-guia-de-funcoes-e-jogabilidade.md) | **Português (Brasil)**

Empire Earth: New Horizons, anteriormente Gold Customizations, é uma expansão comunitária para Empire Earth Gold, que reúne Empire Earth e The Art of Conquest, abreviado aqui como AoC. Funciona junto ao Age of AI, projeto de Grille e colaboradores que fornece a base de integração usada pelo complemento. O instalador completo inclui essa base com a extensão Gold; não é necessário instalar o Age of AI separado.

O complemento amplia as opções de início de partida, libera transportes e unidades especiais e reduz parte do trabalho repetitivo de mineração. Também acrescenta falas e controles para o jogador decidir quanto os aldeões podem agir por conta própria. As regras abaixo descrevem a versão 2.6.0.

As mudanças da integração publicada na 2.4.0 e mantidas na 2.5.0 estão em [New Horizons e atualização do Age of AI](24-new-horizons-e-atualizacao-ageofai.md), com a finalidade e o efeito das decisões militares e diplomáticas da IA sobre a revisão `7e6164b`. A atualização local de 18/12/2026 avança essa base para `00166b37` (primeiro contato diplomático, comércio dinâmico de recursos, prazo e motivos de encerramento em propostas de aliança, desgaste de confiança sem inimigo em comum, saída pacífica de alianças, cobrança de aliados omissos, rebelião de vassalos, partilha de espólios e frases clicáveis na tela própria de diplomacia), detalhada em [atualização do Age of AI para 00166b37](26-atualizacao-ageofai-00166b37.md) e resumida na seção de diplomacia abaixo. A versão cumulativa 2.6.0 incorpora essa integração ao instalador completo.

A versão 2.5.0 acrescenta [ambulâncias, maior raio destrutivo dos mísseis e vozes robotizadas](25-ambulancias-misseis-e-vozes-robotizadas.md). Esse capítulo explica a produção pelo hospital, o tratamento apenas com o veículo parado, os dois modelos por período e os novos conjuntos de voz. Esses recursos estão incluídos no instalador completo 2.5.0.

## Initiative: iniciativa do aldeão

**Initiative** permite que um aldeão homem ocioso procure trabalho em uma mina de pedra, ouro ou ferro. A ideia é ajudar no abastecimento da colônia quando o jogador está ocupado em outra parte do mapa. Essa iniciativa se limita à mineração: não escolhe construções, não pesquisa tecnologias e não organiza toda a economia.

Selecione um aldeão homem seu. O botão circular com picareta e seta fica **acima de Stop**, o comando de parar. Ele começa em **ON**, ligado. Clique para alternar entre ON e **OFF**, desligado. Está disponível em todas as épocas dos dois jogos, sem custo ou pesquisa.

Para começar uma busca, o homem precisa ficar **30 segundos ocioso, sem ordem e sem carga**. A rotina procura a mina válida mais próxima dentro do alcance escolhido. O recurso precisa estar descoberto, ter vaga e apresentar uma borda acessível pelo mesmo continente. A rotina considera reservas de trabalhadores a caminho para evitar enviar todos à mesma vaga.

Por exemplo: um homem ficou sem tarefa depois de terminar uma atividade. Se continuar livre por 30 segundos e houver uma mina válida no alcance, pode receber uma ordem de mineração. Uma ordem de construção, movimento ou ataque preserva a decisão do jogador e o deixa fora dessa atribuição automática.

Use **OFF** quando quiser manter aquele homem livre para uma tarefa futura. Desligar não interrompe a mineração já iniciada e não o traz de volta à base. Para mudar a tarefa atual, dê outra ordem. Ele também continua aceitando mineração manual com Initiative desligado.

Essa automação funciona em partidas com **um único jogador humano** e com `vanilla_compatible` desligado. Aldeãs e Rock Throwers não recebem essa busca automática; continuam aceitando ordens do jogador. A restrição aos homens é uma escolha de design do complemento.

## Search Range: alcance de busca

**Search Range** define até onde a iniciativa pode procurar uma mina. O botão circular com bússola fica **à direita de Stop**. O padrão é **20%**, e cada clique percorre a sequência **20 → 30 → 40 → 10 → 15 → 20%**.

O percentual representa o **raio em linha reta a partir do aldeão**, calculado sobre o lado do mapa. Não representa a área explorada nem a distância real percorrida pelo caminho. Em um mapa hipotético com lado de 200 unidades de terreno, 20% corresponde a um raio de 40 unidades.

| Opção | Efeito na procura |
|---|---|
| 10% | Restringe a busca às proximidades do aldeão. |
| 15% | Dá um pouco mais de alcance, ainda abaixo do padrão. |
| 20% | Mantém o alcance padrão. |
| 30% | Permite considerar minas mais distantes. |
| 40% | Oferece o maior raio disponível. |

Alcances menores ajudam a limitar deslocamentos. Alcances maiores podem encontrar trabalho depois que as minas próximas se esgotam, mas também permitem viagens mais longas. O raio não é uma zona de segurança: a busca não oferece garantia de proteção contra inimigos no trajeto.

Alterar o alcance vale para a próxima busca automática; não muda imediatamente o destino de quem já está minerando. Mesmo em 40%, a unidade não descobre recursos ocultos, atravessa água nem ignora o limite da mina.

## Seleção de vários aldeões e salvamento

Cada homem guarda sua própria configuração. Ao selecionar vários homens, os botões aplicam a escolha aos selecionados. Se eles tiverem valores diferentes, aparece **MIX**, estado misto. Nesse estado, clicar em Initiative liga a opção para todos; clicar em Search Range coloca todos em 20%. Os cliques seguintes seguem o ciclo normal. Mulheres e outras unidades numa seleção mista não têm sua política alterada.

As preferências são salvas no arquivo `.ageofai` que acompanha o save `.ees`, com `save_state=1`, padrão do pacote. Copie os dois ao transferir uma partida. Novos aldeões e saves antigos sem preferências usam ON / 20%.

Os controles circulares da 2.3.0 substituem os textos que ocupavam o painel de atributos na 2.2.0. Isso evita sobreposição com informações de construção e carga. Passe o mouse sobre os botões para ver a ajuda na barra nativa do jogo.

![Aldeão minerando, com os controles circulares fora do painel de atributos](assets/circular-initiative/citizen-loaded-aoc.png)

## Mineração: vagas e retomada de ordens paradas

O limite normal passa a ser de **até 12 trabalhadores por mina de pedra, ouro ou ferro**, nos dois jogos. No AoC, escolher o bônus **Advanced Mining**, mineração avançada, permite **até 16**. O objetivo é aproveitar mais trabalhadores por depósito sem eliminar a necessidade de distribuir a economia.

A recuperação de mineração trata outro problema: uma unidade recebeu uma ordem de coleta, mas ficou sem avançar. Após **12 segundos sem movimento nem coleta** nas condições acompanhadas, a rotina pode reenviar a ordem para tentar um novo caminho. Essa recuperação também atende ordens manuais de aldeãs e Rock Throwers e continua ativa com Initiative OFF. Filas com mais de uma ordem são preservadas.

Os limites são tetos, não uma promessa de que todo trabalhador encontrará uma posição física. Obstáculos, minas esgotadas, ausência de vaga e caminhos bloqueados ainda podem impedir o serviço. Um aldeão parado não prova que Initiative falhou: confira os 30 segundos de espera, carga, ordens existentes, alcance, descoberta e acesso à mina.

## Rock Thrower: soldado e minerador

O **Rock Thrower**, atirador de pedras, mantém seu papel de combatente e também coleta **pedra, ouro e ferro**, com animações de trabalho e carga de 10. Selecione-o e dê uma ordem direta de mineração sobre o recurso.

A função aproveita a força usada para manejar e arremessar pedras e a atenção ao terreno associada à caça. Isso oferece um uso econômico para a unidade quando tropas mais avançadas assumem o combate. Essa justificativa não acrescenta caça automática: a busca de trabalho do Initiative continua restrita aos cidadãos homens.

As animações de mineração reutilizam o modelo de trabalho do cidadão paleolítico; em combate, o soldado conserva seu visual original. Evite usá-lo para comida ou madeira: somente os três minerais têm rendimento configurado.

## Mais cidadãos e pontos de civilização

O menu de criação rápida permite escolher **até 250 cidadãos iniciais por jogador** nos mapas originais ampliados. Isso acelera o começo da economia e aumenta a quantidade de unidades a administrar desde o início. Quantidades menores continuam disponíveis. O **gerador próprio do Age of AI conserva o limite de 100**; selecionar 250 no menu não remove esse limite do outro gerador.

A criação de civilizações passa de **100 para 1.000 pontos**. Em Available Bonuses, bônus disponíveis, você pode combinar mais vantagens dentro desse orçamento. Os bônus mantêm seus custos e condições. Como essas escolhas ampliam a força das civilizações, não se deve presumir o equilíbrio das partidas originais.

## Veículos na Siege Factory

A **Siege Factory**, fábrica de cerco, passa a produzir **Cargo Truck** e **Staff Car** desde a Primeira Guerra Mundial, nos dois jogos. São veículos antes ligados a cenários, reaproveitados para ampliar as opções de transporte nas partidas normais.

O Cargo Truck custa 100 de comida e 100 de ferro, com tempo-base de 50 segundos. Sua capacidade de transporte é **12**; o embarque e o espaço ocupado por cada tipo de passageiro continuam seguindo as regras nativas. Não significa doze unidades de qualquer classe.

O Staff Car custa 50 de comida, 75 de ouro e 50 de ferro, com tempo-base de 30 segundos. Tem velocidade-base **18** e três melhorias que levam a **19, 20 e 21**, tornando seu deslocamento mais rápido que a configuração anterior de 14.

As opções estão liberadas nos dados para todos os jogadores. Não foi acrescentada uma estratégia específica para a IA decidir produzi-las; disponibilidade não garante uso automático pelo computador.

## Elite Units Department: departamento de unidades de elite

Este recurso é exclusivo de **The Art of Conquest**. Na criação da civilização, escolha **Elite Units Department (Epochs: 6-15)** em Available Bonuses, por **50 pontos**. A partir da Idade Média, os cidadãos podem construir a sede, que permanece disponível até a Era Espacial. O prédio usa o visual especial da Tower of London, normalmente restrito a cenários.

A sede custa **450 de madeira, 300 de pedra e 250 de ouro**, com tempo-base de **75 segundos**. Cada jogador pode construir **uma sede**, contando a fundação. Se ela for removida, a construção volta a ser permitida, desde que os demais requisitos sejam atendidos. A regra não apaga duplicatas de saves antigos nem foi concebida para impedir aquisições por captura ou criação direta em cenários.

O bônus libera um catálogo de **100 entradas de unidades especiais**, com custos e épocas de produção. São 76 na sede, 16 no Airport, 6 no Dock e 2 no Space Dock. Unidades aéreas, navais e espaciais continuam nos produtores apropriados. O catálogo não inclui todo objeto oculto do jogo: bandeiras, câmeras e outros objetos sem papel de unidade foram excluídos.

A proposta é permitir novas composições de exército com unidades antes restritas a cenários ou poderes. Não é produção gratuita nem acesso imediato a todas as épocas. Consulte o [catálogo de unidades](../catalogs/unidades-especiais.md) para saber o que cada produtor libera.

## Diplomacia, primeiro contato e comércio da IA (atualização local 00166b37)

Na atualização local do Age of AI para a revisão `00166b37` (incorporada ao instalador cumulativo 2.6.0), o comportamento diplomático e comercial dos jogadores controlados pelo computador ganha novas regras em partidas de mapa aleatório sem equipes fixas:

- **Primeiro contato (`first_contact=1` por padrão):** duas civilizações só abrem diplomacia depois de se avistarem ou entrarem em combate (aliados compartilham quem já encontraram). Antes disso, a IA não envia propostas, ameaças, trocas ou mensagens, e tratados entre desconhecidos ficam bloqueados. Cenários, campanhas, equipes fixas e saves anteriores não são afetados; para voltar ao modo clássico em que todos se conhecem desde o início, defina `first_contact=0` em `[general]` no `ageofai.ini`.
- **Comércio avaliado por necessidade:** cada IA precifica comida, madeira, pedra, ouro e ferro conforme seu estoque e o que falta para construções, pesquisas, unidades e avanço de época. Ela negocia taxas melhores com quem tem boa relação, recusa comércio com inimigos em guerra e pode propor trocas por conta própria quando passa dois minutos com falta de um recurso e sobra de outro (mínimo de 200 unidades; recusar não tira opinião).
- **Propostas com prazo e alianças dinâmicas:** ofertas de aliança feitas ao jogador humano expiram em 5 minutos sem resposta e informam o motivo real quando terminam antes (como você ter se aliado ao alvo ou a própria IA ter feito paz). Além disso, a confiança automática entre aliados passa a depender de um inimigo em comum, aliados que não ajudam numa guerra perdem opinião, alianças sem utilidade podem terminar em paz sem traição, aliados que lutaram juntos esperam parte do tributo de um novo vassalo e vassalos desgastados podem se rebelar quando o suserano enfraquece.

Essas decisões valem para o computador; os comandos diplomáticos e militares do jogador humano continuam manuais. A tela própria de diplomacia do Age of AI (`diplomacy_screen=0` por padrão) permanece opcional e, quando ativada, exibe ofertas em frases clicáveis mostrando também o custo total com a taxa de tributo, como `100 (140)`. Veja todas as regras e limites em [atualização do Age of AI para 00166b37](26-atualizacao-ageofai-00166b37.md).

## Falas, efeitos e limites do motor

O pacote acrescenta **220 falas sintéticas** para variar as respostas das unidades, incluindo oito novas alternativas nos perfis humanos de cidadãos. No AoC, seis novos WAVs formam três variantes robotizadas por sexo nas eras Nano/Space. Os 16 arquivos futuros anteriores ficam armazenados para retorno, mas esses dois perfis passam a sortear apenas as três variantes novas. As primeiras épocas usam latim como escolha artística, com pronúncia aproximada; as seguintes mantêm o inglês. São WAVs prontos: não há conversa com IA nem geração de voz durante a partida. Os áudios não mudam os atributos das unidades.

O perfil opcional de efeitos reduzidos diminui recursos visuais para aliviar a renderização. Não há um ganho de FPS medido que possa ser prometido. Batalhas maiores também exigem processamento de IA e caminhos.

O jogo permanece de **32 bits**. Large Address Aware permite até **4 GiB de espaço virtual por processo** em Windows de 64 bits; não transforma o motor em 64 bits nem garante uso de toda a RAM disponível. Multiplayer, campanhas prolongadas e todas as combinações de resolução e escala do Windows não foram validados.

## Instalar e consultar os detalhes

O [instalador completo](../INSTALL.pt-BR.md) serve para o jogo vanilla compatível ou para atualizar diretamente versões gerenciadas suportadas. Os updates são manuais, baixados do GitHub. O pacote inclui backups e opções de retorno, recuperação e desinstalação; não inclui o jogo original. A compatibilidade atual exige Windows de 64 bits e os arquivos ingleses GOG reconhecidos pelo manifesto.

Para regras e resultados técnicos, consulte [Initiative e Search Range](21-initiative-search-range.md), [mineração e recuperação](17-mineracao-animada-e-recuperacao.md), [transportes](04-transportes.md), [Elite Units Department](05-elite-units-department.md) e [interface circular e testes](22-controles-circulares-locais.md). O [changelog](../CHANGELOG.pt-BR.md) registra quando cada mudança entrou no projeto.
