# Mineração animada e recuperação de trabalhadores

[English](en/17-mineracao-animada-e-recuperacao.md) | **Português (Brasil)**

Esta etapa deu continuidade ao trabalho do Antigravity em 13/12/2026. A mineração animada e a recuperação de trabalhadores passaram pelos testes e pela avaliação em partida antes do commit local. Não faziam parte da release addon-v1.0.0; foram incorporadas depois ao instalador completo. Os resultados e limites dessa etapa estão registrados aqui.

## Ponto de partida

O Rock Thrower, objeto 170, já havia recebido classe de cidadão, script Citizen, capacidade de carga 10 e taxas de coleta de pedra, ouro e ferro. Vilburgot confirmou a coleta em partida e relatou que faltava a animação. A etapa anterior aumentou o limite normal de mineração para 12 e deixou o Advanced Mining também em 12.

A implementação precisava manter o combate do atirador, completar a animação de mineração, separar o limite normal 12 do bônus 16 e recuperar aldeões que não executam suas ordens de coleta. Também foi acrescentada a procura de minerais por aldeões homens ociosos num raio aproximado de 20% do mapa.

## Justificativa de design

O Rock Thrower continua sendo combatente e também pode coletar minerais. A justificativa é aproveitar a força que ele já usa para manejar e arremessar pedras na extração e no transporte de pedra, ouro e ferro. A caça também exige coordenação e atenção ao terreno, habilidades que combinam com a procura de materiais. Esse segundo papel mantém a unidade útil à colônia depois que tropas mais avançadas passam a ocupar seu lugar no combate.

O jogador decide quando usar o atirador para minerar, por meio de uma ordem direta. Ele mantém o combate, as taxas de coleta e a carga de 10 documentadas aqui. A referência à caça explica a escolha de design; não foi criada uma rotina automática de caça ou coleta de alimentos.

Os aldeões homens ociosos procuram minérios para ajudar na subsistência da colônia: pedra para construir, ouro para a economia e ferro para ferramentas e defesa. Eles esperam 30 segundos, para não reagir a pausas curtas, e procuram num raio de 20% do mapa. Só consideram minas descobertas, com vagas e acesso pelo mesmo continente.

A automação restrita aos homens é uma escolha de design deste mod. As aldeãs continuam disponíveis para as tarefas atribuídas pelo jogador; suas ordens de mineração também se beneficiam da recuperação de trabalho parado. Ordens existentes e cotas por mina têm prioridade sobre a iniciativa automática.

## Animação

O formato variável de dbgraphics.dat foi decodificado com apoio do esquema do DB Editor da comunidade. Cada registro contém 33 strings com prefixo de comprimento e uma parte fixa de 716 bytes. A leitura de todos os registros termina exatamente no fim de cada arquivo original, nas duas versões.

O gráfico 509, Rock Thrower-paleo, conserva seu modelo principal, suas texturas iniciais e os quadros de ataque, movimento normal, morte e repouso. Recebe os modelos auxiliares e os intervalos de animação de trabalho do gráfico 54, Citizen Paleo. A parte fixa alterada ocupa os bytes 368 a 647 do registro; as strings auxiliares não vazias do cidadão são acrescentadas nas posições 7 a 31. Os demais registros são conferidos sem alterações.

O atirador usa o visual original em combate e o modelo de cidadão paleolítico nas animações auxiliares de trabalho. Isso reutiliza animações nativas; não é uma animação inédita produzida para o esqueleto do soldado. Os slots de interesse são mineração 9, coleta/deslocamento 10 e transporte 11.

## Limites

O valor normal permanece 12 no registro 22 de dbworld.dat. No AoC, o campo Set amount do Advanced Mining passa de 12 para 16 no registro 9, ID 47, de dbcivpowers.dat. O motor guarda o limite específico do jogador em EEPlayer+0xAE4 no AoC. O bônus é próprio da expansão.

O teste inicial mediu apenas 12 trabalhadores mesmo com a cota do jogador em 16. A análise de EEUGGather no AoC mostrou que a disponibilidade também é limitada pelas posições em torno da mina: o resultado combina duas vezes as posições laterais com as diagonais e desconta obstáculos, antes de comparar com a cota do jogador. As minas de uma casa têm no máximo 12 posições ponderadas.

Foi experimentado aumentar Square occupied dos minerais do AoC para 2 e depois 3, com uma tentativa adicional de ajustar o collider. Essas tentativas prejudicaram a coleta e foram desfeitas, restaurando dbobjects.dat byte a byte do backup desta etapa. O relatório mining-geometry-16.json registra a tentativa revertida, não o estado instalado.

A solução validada altera em memória a contagem de posições no AoC: na instrução 0x6237F6, somente para minerais 4/5/6 e jogador com cota de pelo menos 16, o cálculo passa de 2 × laterais + diagonais para 2 × (laterais + diagonais). A comparação posterior com a cota e o desconto dos obstáculos permanecem nativos. O instalador do gancho verifica os seis bytes originais antes de ativá-lo. O tamanho, a área ocupada, a colisão e o gráfico das minas permanecem originais. O jogo base e a mineração normal de 12 não recebem esse cálculo ampliado.

## Recuperação de ordens de mineração

O código local acrescenta uma rotina executada no ponto seguro da simulação, sem thread externa alterando o estado. Uma passagem por segundo acompanha mudanças de posição, carga e ordem. Repete uma mineração sem progresso por 12 segundos, com intervalo mínimo de 10 segundos entre tentativas, se a mina ainda tiver recursos e vaga.

A procura automática é exclusiva do cidadão homem, objeto 32, após 30 segundos sem ordem e sem carga. Mulheres e Rock Throwers não são recrutados automaticamente. Ordens de construção, deslocamento, ataque e outras tarefas são preservadas. Unidades congeladas ou ocupadas ficam fora da intervenção. Uma mineração com caminho pendente, mas sem movimento nem coleta por 12 segundos, pode ser reemitida para tentar novo caminho. Filas com mais de uma ordem são preservadas.

O raio adotado é um quinto do lado do mapa, medido em círculo a partir do aldeão. A preferência é pela mina válida mais próxima, entre pedra, ouro e ferro, já descoberta e com uma borda no mesmo continente. A contagem inclui trabalhadores de todos os jogadores e as ordens pendentes de quem ainda caminha ou entrega sua carga, para reservar as vagas.

As reservas são usadas na procura automática. Para retomar uma ordem de coleta existente, a rotina consulta as vagas realmente ocupadas; uma multidão de ordens pendentes não pode esconder uma vaga que acabou de ficar livre. A admissão final continua sob o controle nativo do motor. Um carregador cheio é encaminhado à entrega antes de insistir em minerar.

Os minerais são objetos nas listas de cada casa do terreno, não na grade das unidades móveis. A rotina mantém um catálogo local atualizado a cada dez segundos de jogo, valida a identidade de cada objeto antes de reutilizá-lo e atualiza as reservas em uma passagem por segundo. Isso evita uma varredura de todas as unidades para cada mina candidata e para cada aldeão. O estado de acompanhamento é reiniciado ao iniciar ou carregar uma partida.

O comportamento automático é limitado a jogos com um jogador humano e vanilla_compatible desligado. A recuperação não garante acesso físico a uma mina cercada por terreno ou construções; os testes precisam separar lotação, caminho e trabalho efetivo.

## Backup e retorno

Antes das alterações foi criado backup-mining-animation-recovery-20261213-172130 na raiz da coleção. O script local outputs/Restaurar-antes-mineracao-animacao.ps1 restaura as DLLs e os bancos que existiam, e remove os dbgraphics.dat soltos acrescentados nesta etapa. Deve ser executado com os jogos fechados. O backup preserva a etapa herdada com Rock Thrower coletor e limite 12.

## Validação

A mesma DLL otimizada foi instalada na raiz da coleção e nos dois jogos. SHA-256: `68ba50c2bd12ee487487902d28e04d9b1ab78b8803cc0e750f95ff9f5de88dfb`. O build.sh original terminou com sucesso, incluindo os verificadores de camadas, estilo, duplicações, configurações, esquemas e scripts de personalidades/cenários. Nenhum EXE foi modificado nesta etapa.

| Verificação em partida nova | Empire Earth | AoC |
|---|---|---|
| Verificações de compatibilidade do motor | 4.332, todas válidas | 4.295, todas válidas |
| Rock Thrower minerando com modelo e quadros variando | Ouro e pedra | Ferro e pedra |
| Transporte de carga 10 com modelo e quadros variando | Sim | Sim |
| Entrega observada no estoque humano | Ouro 100 → 110 | Ferro 100 → 110 |
| Cota normal, trabalhadores ativos na mesma mina | 12 | 12 |
| Advanced Mining aplicado pelo caminho nativo do bônus | Não se aplica | 16 trabalhadores ativos |
| Ordem de coleta deliberadamente parada | Retomada | Retomada |
| Aldeões homens ociosos receberam coleta automática | Sim | Sim |
| Aldeãs ociosas foram preservadas sem ordem automática | Sim | Sim |
| Combate depois de minerar | Alvo 65 → 60 HP | Alvo 65 → 55 HP |
| Saída e save usado como entrada | Código 0, arquivo intacto | Código 0, arquivo intacto |

O teste de combate precisa desfazer a aliança que o harness original dá ao humano observador. A primeira tentativa contra um aliado foi recusada pelo motor, corretamente; depois de estabelecer guerra, os projéteis e o dano foram observados. Os testes emitem ordens de coleta nativas completas: criam o objetivo, atribuem o recurso, iniciam o estado de trabalho e notificam a classe da unidade.

Os relatórios completos estão em [Empire Earth](../reports/gold-mining-native-ee.json) e [AoC](../reports/gold-mining-native-aoc.json). Eles contêm a hash da DLL testada, amostras de slot/quadro/modelo, cargas, contagens por mina, retomadas e HP do alvo.

O gancho x86 de contagem de vagas passou por [625 casos em emulação](../reports/gold-mining-thunk-tests.json): cotas 6/7/12/16/20, recursos 2 a 6 e combinações de posições laterais/diagonais. Foram conferidos o resultado, a pilha, os registradores preservados e os flags. Comida, madeira e cotas inferiores a 16 mantêm o cálculo anterior.

Uma verificação adicional iniciou 250 cidadãos, 125 homens e 125 mulheres, nas duas versões. Após cerca de 75 segundos simulados, foram observadas 105 ordens automáticas emitidas no base e 99 no AoC, com máximo de 12 coletores ativos por mina sem bônus. Os números são acumulados de ordens, não contagem de pessoas distintas. Ambas as partidas encerraram com código 0 e save intacto. Isso é um teste funcional com 250 cidadãos, não um benchmark de batalhas gigantescas. Relatórios: [base](../reports/gold-mining-stress-ee.json) e [AoC](../reports/gold-mining-stress-aoc.json).

O manifesto local foi atualizado para 35 arquivos e o verificador também confere as 140 vozes em cada jogo. O pacote 1.1.0 continua registrando a etapa anterior; não foi regenerado nem publicado para esta extensão da DLL. Os [fontes e o patch local sobre 772db66](../archive/source/gold-mining/README.md) permitem revisar a implementação.

Em 13/12/2026, Vilburgot confirmou o funcionamento com “deu tudo certo” e aprovou o commit das mudanças locais. A confirmação encerrou a avaliação visual pendente nessa etapa. A [confirmação registrada](../reports/user-validation-mining.json) distingue essa aceitação dos resultados automatizados.

Observação prolongada em partidas e saves continua sendo útil. Não foram validados multiplayer, campanhas inteiras ou compatibilidade com outras revisões do Age of AI. Caminhos bloqueados, minas esgotadas e ausência de vagas não podem ser convertidos em trabalho garantido por esta rotina. A restrição herdada do Rock Thrower aceitar comida/madeira com taxa zero permanece; somente os três minerais têm rendimento configurado. O commit dessa etapa ainda não alterava a release nem o pacote distribuível.
