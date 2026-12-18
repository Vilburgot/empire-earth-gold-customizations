# Elite Units Department

[English](en/05-elite-units-department.md) | **Português (Brasil)**

## Comportamento final

Implementado na instalação de **Art of Conquest**. A civilização precisa escolher o bônus em **Available Bonuses**. O prédio fica disponível da Idade Média à Era Espacial e produz unidades especiais mediante recursos, respeitando suas épocas.

A aparência inicial de fábrica foi substituída pela **Tower of London**, objeto especial de cenário normalmente indisponível para construção. O objeto novo mantém sua própria identidade, produção e condições de desbloqueio.

| Elemento | Valor final |
|---|---|
| Atributo reservado do bônus | 36 |
| Custo na interface | 50 pontos; valor normalizado `0.5` |
| Objeto novo | 753 |
| Tecnologia de construção | 6901 |
| Tecnologia de desbloqueio | 1929 |
| Evento de habilitação | 1499 |
| Efeitos utilizados | 1899–1999, inclusive |
| String do prédio | 60000 |
| String do bônus | 32841 |
| Texto do bônus | `Elite Units Department (Epochs: 6-15)` |
| Primeira época interna | 5, época 6 da interface |
| Saúde-base | 3000 |
| Custo | 450 madeira + 300 pedra + 250 ouro |
| Tempo-base | 75 s |
| Botão | 1549, posição 39 |
| Modelo usado | Tower of London, objeto original 516, gráfico 661 |
| Ícone | `textures/but_toweroflondon.sst` |

Os cidadãos de objetos 32 e 480 receberam a tecnologia na lista de construção. A troca visual copiou gráfico, escala, ocupação, círculo de seleção, sombra e campos espaciais pertinentes, preservando o restante do objeto novo. A Tower of London original não foi transformada em um produtor global.

## Catálogo de 100 unidades especiais

Foram clonados 100 nós de produção, preservando os originais:

| Produtor | Entradas novas |
|---|---:|
| Elite Units Department | 76 |
| Airport | 16 |
| Dock | 6 |
| Space Dock | 2 |

O [catálogo completo](../catalogs/unidades-especiais.md) lista IDs, nomes internos, épocas, tecnologias, produtores e custos. Unidades aéreas, navais e espaciais continuam em produtores adequados; navios, por exemplo, são produzidos no Dock, e não no prédio terrestre.

A seleção procurou unidades ligadas a cenário ou poderes, com saúde, movimento, propriedade e tipo compatíveis com unidades. Objetos estáticos, bandeiras, câmeras, artefatos e construções foram excluídos. Também foi exigido um botão nativo reutilizável. O catálogo reúne 100 entradas selecionadas; outros objetos ocultos podem ter ficado de fora.

Cada clone recebe a tecnologia 1929 como requisito e perde a restrição de cenário. A primeira época é no mínimo a Idade Média e respeita as limitações práticas do produtor. Custos originais não nulos foram preservados. Quando não havia custo aproveitável, foram aplicados os valores-base definidos no script histórico. O tempo de produção foi limitado a 30–120 s na clonagem.

## Atributo reservado em vez de poder 61

A estrutura de civilização possui 60 posições. Acrescentar diretamente um poder de ID 61 ao banco não o torna armazenável nessa estrutura fixa. A solução final utilizou o atributo reservado **36**, verificado sem uso nas civilizações originais consultadas, e o encaminhou à entrada acrescentada ao vetor de poderes.

`dbcivpowers.dat` passou de 23 para 24 registros. Os poderes originais 38 a 60 foram preservados. Auxiliares de acesso, cópia e aplicação mapeiam o atributo 36 à nova entrada, sem ampliar a estrutura fixa indevidamente.

## Evento de habilitação

A tecnologia 1929 inicialmente existia sem um evento que liberasse o prédio. A correção reutilizou posições reservadas vazias: evento 1499 e 101 efeitos. Baseados no evento original do Market, os efeitos habilitam a tecnologia de construção 6901 e os 100 nós de produção clonados.

Isso mantém as contagens totais reservadas dos bancos de eventos e efeitos. O evento é concedido pelo caminho do bônus escolhido, preservando a condição de civilização.

## Placeholder e nome sem espaço

O atributo 36 era tratado como um percentual e usava `Placeholder9`. Duas rotinas diferentes montavam os textos. A correção precisou atuar tanto no formatador geral quanto no da lista.

Um campo vazio na linha serializada fez o menu perder a leitura de opções seguintes. Um espaço restabeleceu a leitura, mas causou recuo no nome. O resultado final restaura a serialização nativa e usa o caminho visual de poderes especiais para limpar o prefixo **depois de ler a linha**. O identificador salvo não é simplesmente trocado por 61 para mudar a aparência.

Vilburgot confirmou em partida o funcionamento do prédio e, depois, o nome sem espaço adicional. A regra de uma sede por jogador está no capítulo seguinte.
