# Transportes de cenário na Siege Factory

[English](en/04-transportes.md) | **Português (Brasil)**

## Produção na Siege Factory

**Cargo Truck e Staff Car são produzidos na Siege Factory desde a Primeira Guerra**, para todos os jogadores. A primeira implementação usava uma concessionária separada, retirada quando a produção passou para a fábrica de cerco.

| Elemento | Identificador |
|---|---:|
| Siege Factory | objeto 63 |
| Cargo Truck | objeto 215, tecnologia 10100, botão 823 |
| Staff Car | objeto 397, tecnologia 1433, botão 790 |

Ambos usam índice de época inicial 9, correspondente a WW1. Custos e tempos-base:

| Veículo | Comida | Madeira | Pedra | Ouro | Ferro | Tempo |
|---|---:|---:|---:|---:|---:|---:|
| Cargo Truck | 100 | 0 | 0 | 0 | 100 | 50 s |
| Staff Car | 50 | 0 | 0 | 75 | 50 | 30 s |

## Correção dos botões ausentes

O nó tecnológico precisa indicar o construtor correto, mas o produtor também mantém sua própria lista de tecnologias. A solução incluiu:

1. Objeto 63 como construtor nos nós de produção.
2. Tecnologias 10100 e 1433 na lista da Siege Factory.
3. Atualização de `Num techs it can build`.
4. Compactação das listas dos produtores antigos.
5. Posições livres 9 e 10 para os botões.

A lista passou de 34 para 36 entradas no jogo base e de 35 para 37 em AoC. As tecnologias foram retiradas dos produtores antigos, incluindo Tank Factory e Single Player Settlement. Vilburgot confirmou os dois veículos em partida ao lado das três unidades de cerco disponíveis.

## Ícones nativos

Os recursos já existiam, dispensando desenho novo:

```text
textures/but_cargotruck_10t.sst
textures/but_staffcar.sst
```

Foram extraídos localmente para conferência e reutilizados. SSTs e imagens extraídas do jogo não são redistribuídos neste repositório.

## Cargo Truck para 12 passageiros

O campo `Transport capacity` do objeto 215 passou de quatro para **12**, nas duas instalações. As regras de embarque e o espaço ocupado por cada classe de passageiro continuam nativos: capacidade 12 não implica doze unidades de qualquer tamanho ou classe.

## Alcance para a IA

As tecnologias estão disponíveis nos dados para todos os jogadores. O planejador do Age of AI não recebeu uma estratégia específica para produzi-los. Eles estão liberados nos dados, mas isso não garante que a IA vá treiná-los por conta própria.

## Atualização posterior da velocidade

Em 13/12/2026, o Staff Car recebeu velocidade-base 18 e uma tabela própria com três melhorias, chegando a 19, 20 e 21. A progressão foi executada nas funções nativas das duas versões. [Parâmetros e resultados completos](13-atualizacao-772db66-e-staff-car.md).
