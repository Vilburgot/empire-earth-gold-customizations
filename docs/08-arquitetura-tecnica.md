# Formatos binários e endereços do build analisado

[English](en/08-arquitetura-tecnica.md) | **Português (Brasil)**

Esses endereços pertencem aos arquivos identificados no manifesto. Não são universais para outras versões, traduções, edições ou atualizações.

## Bancos envolvidos

| Banco | Papel |
|---|---|
| `dbworld.dat` | parâmetros globais, limite de coletores (`offset 636`) e orçamento (`offset 2148`) |
| `dbobjects.dat` | objetos, sons, capacidade, aparência e listas de produção |
| `dbtechtree.dat` | épocas, requisitos, custos, produtores, botões e eventos |
| `dbbuttons.dat` | textura e posição dos botões |
| `dbcivpowers.dat` | poderes de civilização |
| `dbevents.dat` | listas de efeitos |
| `dbeffects.dat` | efeitos, incluindo habilitação de tecnologia |
| `dbsounds.dat` | caminhos e parâmetros de áudio |
| `Language.dll` | textos da interface |

Os layouts de base e AoC diferem. Foram consultados esquemas do [DB Editor comunitário](https://github.com/EE-modders/Empire-Earth---DB-Editor) e ferramentas de pesquisa do Age of AI, sem incorporar integralmente esses projetos à publicação.

### Grupos de tecnologia

`dbtechtree.dat` não é uma lista única de registros fixos: tem grupos de época. O contador de cada grupo é uma unidade menor que o total efetivo, pois inclui o nó raiz da época. No layout AoC analisado, o trecho fixo é de 272 bytes, seguido de tantos IDs de construtores quanto seu último campo informa.

Perder a lista variável ou reconstruir apenas um cabeçalho global desloca os registros seguintes. Também é necessário distinguir a tecnologia-base do objeto das tecnologias que ele pode produzir.

### Eventos e efeitos sem cabeçalho padrão

`dbeffects.dat` contém 2.000 registros crus de 88 bytes, sem contador inicial. `dbevents.dat` também não usa esse cabeçalho: cada entrada tem nome de 100 bytes, sequência, quantidade de efeitos e IDs variáveis. Um parser genérico que espera quatro bytes de contagem no começo falha nesses arquivos.

O evento vazio 1499 e efeitos 1899–1999 liberam o prédio e os 100 clones. A referência foi o evento 654 do Market, que habilita sua construção usando um efeito de código 8.

### Caminho variável em sons

`dbsounds.dat` tem quantidade inicial de registros. Cada um contém tamanho do caminho, bytes do caminho, nome de 100 bytes e oito inteiros de quatro bytes. O caminho não é uma string de tamanho fixo. Os inteiros incluem sequência, ID e parâmetros usados pelo motor.

### Lista e contador de produção

No layout usado de `dbobjects.dat`, há até 200 posições de produção. A lista deve ser compacta e acompanhada por `Num techs it can build`. Alterar apenas a tecnologia, sem a lista e seu contador, causou uma das falhas iniciais dos veículos.

## Seções nativas

`.eud` foi acrescentada ao EXE AoC para auxiliares do bônus, exibição e limite da sede. O conjunto inicial ocupou 272 bytes; funções posteriores foram acrescentadas preservando os trechos instalados.

`.eevox` foi acrescentada a cada EXE para código, mapeamento e estado mutável da escolha de voz. O trecho final de escolha/carregamento tem 178 bytes. O estado fica em `+0x180`, a última posição por perfil em `+0x184` e a tabela em `+0x300` da seção.

| Ponto | Base | AoC |
|---|---:|---:|
| Resposta local | `0x53BB1D` | `0x54831C` |
| Trecho alterado | `0x53BB33` | `0x548332` |
| Continuação | `0x53BB39` | `0x548338` |
| Retorno sem resposta | `0x53BB62` | `0x548361` |
| Vetor de objetos de som | `0x8D1F7C` | `0x8E867C` |
| Final do vetor | `0x8D1F80` | `0x8E8680` |
| `LoadMedia` | `0x4D49A6` | `0x4DA7E6` |
| Seção de voz | `0xA82000` | `0xA7C000` |

No objeto de som: `+0x14` é volume, `+0x18` é amostra e `+0x28` é contador de uso. O carregamento precisa preservar o ponteiro apesar dos registradores voláteis da chamada.

## Ganchos do Elite no AoC

| Função/trecho | Endereço |
|---|---:|
| Acesso ao registro de poder | `0x683235` |
| Cópia do poder | `0x6831D0` |
| Nome do poder | `0x6831B3` |
| Inserção na categoria | `0x681647` |
| Despacho do atributo | `0x681EE3` |
| Aplicação de poder | `0x6832A3` |
| Formatador geral | `0x64E741` |
| Formatador da lista | `0x67DE9F` |
| Limpeza visual do prefixo | `0x67D97D` |
| Autorização de produção | `0x563A25` |
| Início de `.eud` | `0xA7B000` |

Os saltos respeitam fronteiras completas de instrução e reproduzem os efeitos ou o prólogo necessários antes da continuação. Cabeçalhos PE, alinhamento e `SizeOfImage` também fazem parte do patch; copiar somente um salto não reproduz o conjunto.

Contagens úteis do estado AoC: sede 76, Dock 88, Airport 80, Space Dock 6, cidadão 74, cidadã 73. São invariantes desta configuração, não valores a impor sobre outro mod que acrescente tecnologias.
