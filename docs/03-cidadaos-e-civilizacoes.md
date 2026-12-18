# 250 cidadãos iniciais e 1.000 pontos de civilização

[English](en/03-cidadaos-e-civilizacoes.md) | **Português (Brasil)**

## Menu e criação real são etapas diferentes

O menu original oferecia até 20 cidadãos. Primeiro foi elevado a 100; após confirmação em partida, passou a 250. A solução final altera a lista nativa e as posições de colocação nos mapas originais. Aumentar apenas o número exibido pode deixar a partida com menos unidades do que o escolhido.

## Comparação unsigned para 250

O trecho original compara `ebx` com 20. O valor 100 cabe no imediato assinado usado inicialmente; `0xFA` em uma comparação de 32 bits com imediato de 8 bits pode ser estendido com sinal e significar `-6`.

A versão final compara o byte baixo sem aumentar o tamanho do trecho:

```asm
inc ebx
cmp bl, 250
jbe ...
```

Assinatura final:

```text
43 80 fb fa 76 d5 83 45 08 04 81 7d 08 38 02 00 00 7c c5
```

Os scripts históricos verificam a assinatura anterior e exigem uma ocorrência única. Não se deve aplicar um offset de outro executável sem conferir os bytes.

## Seis scripts de mapas

Todos ficam em `Data/Random Map Scripts/`:

| Jogo | Script |
|---|---|
| Base | `Common/Common Initial Units.rmv` |
| Base | `Common/Tourney Common Initial Units.rmv` |
| AoC | `Common/Common Initial Units.rmv` |
| AoC | `Common/Tourney Common Initial Units.rmv` |
| AoC | `Common/Planet Initial Units.rmv` |
| AoC | `Mars.rmv` |

Cada um passou a conter 250 posições. Os pontos extras foram distribuídos ao redor do início, evitando coordenadas repetidas e alternando cidadãos e cidadãs. Cada jogador continua usando sua própria quantidade escolhida; valores menores permanecem disponíveis.

`map_start_citizens=per_player` foi mantido. **O gerador próprio do Age of AI conserva o limite interno de 100.** A confirmação de 250 ocorreu em mapa original, com contador `250/2000`. A ampliação do menu não remove essa limitação interna do outro gerador.

## Orçamento de 1.000 pontos

Em ambas as instalações, `Data/db/dbworld.dat` passou a fornecer 1.000 pontos em vez de 100. O inteiro está no registro de índice 76, tamanho 28 bytes, campo de deslocamento 16:

```text
offset = 4 + 76 * 28 + 16 = 2148
int32 little-endian = 1000
```

A conferência feita por Vilburgot na interface mostrou 105 pontos gastos e 895 restantes, confirmando o orçamento de 1.000. Os bônus continuam sendo escolhidos pelo jogador e mantêm seus próprios custos.

Ao finalizar as vozes, foram novamente conferidos o inteiro 1000 e a assinatura de 250 nos dois jogos. As alterações de áudio não substituíram esses ajustes. Em etapa posterior, o mesmo `dbworld.dat` também recebeu o limite de 12 coletores no registro 22 (offset `636`), preservando integralmente o orçamento de 1.000 pontos ([detalhes](15-limite-12-aldeoes-por-mina.md)).

## Recuperação

Há um script histórico para voltar à etapa de 100 e outros para restaurar etapas anteriores. Eles dependem dos backups locais e da sequência dos snapshots; não constituem um instalador para máquinas sem esses backups.
