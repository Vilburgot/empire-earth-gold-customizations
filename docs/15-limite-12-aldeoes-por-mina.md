# Limite de 12 aldeões por mina de ouro, pedra e ferro

## Solicitação e diagnóstico do motor

Em 13/12/2026, o usuário solicitou aumentar de **6 para 12** o limite de aldeões simultâneos por mina na coleta de **ouro, pedra e ferro**, mantendo toda a documentação sincronizada localmente sem publicação imediata no GitHub.

A inspeção dos bancos `dbobjects.dat` e `dbworld.dat`, dos executáveis (`Empire Earth.exe` e `EE-AOC.exe`) e do código-fonte do Age of AI (`0.3-dev`, commit `772db66`) demonstrou que o teto original de 6 coletores **não é um atributo individual de cada objeto de mina** em `dbobjects.dat`:

1. Os objetos de mina — pedra (`IDs 38, 135, 279, 280, 281, 394, 408`, `Resource type = 4`), ouro (`IDs 50, 517, 518, 519, 520, 521`, `Resource type = 5`) e ferro (`IDs 224, 616, 617`, `Resource type = 6`) — possuem `Square occupied = 1`, `Resource amount = 300000.0` e nenhum campo próprio de capacidade de trabalhadores.
2. O limite provém do registro global de índice **22** (`ID = 22` / `0x16`, `Sequence number = 23`) de `Data/db/dbworld.dat`, identificado internamente como **`Mining Limit`** (`Language.dll`, string `29681`).
3. Na rotina `EEUGGather::HasOpenGatherSlot` (`0x610E56` no jogo base; `0x623757` no AoC), o motor calcula primeiro a capacidade geométrica do perímetro do recurso (excluindo fazendas, `type 0x2A`, fixadas em `1`):
   - **4 células cardeais** ao redor de um recurso `1×1`, com peso **2** cada (`8` subposições);
   - **4 células diagonais**, com peso **1** cada (`4` subposições);
   - Total geométrico desimpedido de um recurso `1×1`: `4 × 2 + 4 = 12` subposições físicas (as mesmas calculadas por `EEUGGather::FindGatherSpot` em `0x60FE7E` / `0x6226CF` via `0x62A886`), descontando eventuais células adjacentes bloqueadas por terreno, árvores ou construções.
4. Em seguida, o motor aplica `min(vagas_geometricas_livres, Mining_Limit)`:
   - No **Empire Earth** base (`0x611026`), compara diretamente contra `[0x917BB8] + 0x278` (`22 × 28 + 16 = 632 = 0x278`).
   - No **Art of Conquest** (`0x623927`), compara contra `EEPlayer + 0xAE4`, inicializado no construtor do jogador (`0x565B12`) a partir de `[0x92FCA8] + 0x278` (o mesmo registro 22 de `dbworld.dat`).
5. O **Age of AI** (`ageofai.dll`, tanto na release oficial `0.2` quanto na build `0.3-dev` `772db66`) consulta dinamicamente esse mesmo registro em tempo de execução por meio de `table_value(0x16)` (`mines.c`, `sites.c`, `citizens.c`, `expand.c`, `navy.c`, `food.c` e `ecolog.c`). Assim, alterar `dbworld.dat` sincroniza automaticamente jogadores humanos e IAs do mod sem modificar `ageofai.dll`.

## Proteção contra regressão do bônus Advanced Mining no AoC

A desmontagem do aplicador de poderes de civilização do AoC (`0x6832A3`, despacho `0x6834EE → 0x6835F9` para o poder `ID = 47`, `0x2F`) revelou uma escrita direta sem comparação de máximo:

```asm
006835f9: mov eax, dword ptr [ebp - 0x20] ; Set amount de Advanced Mining
006835fc: mov dword ptr [esi + 0xae4], eax ; sobrescreve EEPlayer + 0xAE4
```

No `dbcivpowers.dat` original do AoC, o registro **Advanced Mining** (`índice 9`, `ID = 47`, string `32827`) possuía `Set amount = 7` (pensado para subir o padrão antigo de `6` para `7`). Com o novo padrão global de `12` e orçamento de 1.000 pontos de civilização, escolher **Advanced Mining** reduziria o limite do jogador de **12 para 7** caso `Set amount` permanecesse em `7`.

Para impedir essa regressão, `Set amount` de `Advanced Mining` em `Data/db/dbcivpowers.dat` do AoC também foi alinhado para **`12`**. Como o teto geométrico físico de uma mina `1×1` desimpedida em `HasOpenGatherSlot` já é `12`, o valor `12` preserva exatamente o limite máximo sem criar promessa superior às vagas físicas do perímetro.

## Alterações binárias aplicadas

| Jogo | Banco | Registro | Offset | Antes | Depois |
|---|---|---|---:|---:|---:|
| Empire Earth | `Data/db/dbworld.dat` | índice 22 (`ID = 22`, `Seq = 23`, `Mining Limit`) | `636` (`4 + 22×28 + 16`) | `6` | `12` |
| Art of Conquest | `Data/db/dbworld.dat` | índice 22 (`ID = 22`, `Seq = 23`, `Mining Limit`) | `636` (`4 + 22×28 + 16`) | `6` | `12` |
| Art of Conquest | `Data/db/dbcivpowers.dat` | índice 9 (`ID = 47`, `Advanced Mining`, `Set amount`) | `1492` (`4 + 9×152 + 120`) | `7` | `12` |

O orçamento de 1.000 pontos (`dbworld.dat`, offset `2148`) e a entrada 23 de `dbcivpowers.dat` (`Elite Units Department`, `ID = 36`) foram verificados e mantidos intactos byte a byte.

## Efeitos compartilhados e limites físicos preservados

- **Minas de pedra, ouro e ferro (`Resource type` 4, 5 e 6):** passam a aceitar até **12 aldeões trabalhando simultaneamente** em minas com as 8 células adjacentes livres (`4 × 2 + 4 = 12`).
- **Obstruções de terreno ou construções adjacentes:** se células encostadas à mina estiverem bloqueadas por falésias, água, árvores ou um Settlement colado à face da mina, `HasOpenGatherSlot` reduz proporcionalmente as vagas geométricas disponíveis naquela mina específica, evitando aldeões presos em geometria inválida.
- **Outros pontos naturais não agrícolas:** como `dbworld.dat[22]` é compartilhado pelo motor e por `table_value(0x16)` no `ageofai.dll` para fontes naturais não agrícolas (como arbustos de frutas, `Res - Forage Patch`), esses pontos também acompanham o teto `12`, mantendo coerência total entre o motor e a lógica antiaglomeramento (`mine_crowds` / `food_bush`) do Age of AI.
- **Fazendas (`type 0x2A`):** continuam fixadas em **1 cidadão por campo** (`cmp type_id, 0x2A → 1`), sem alteração.

## Backup e restauração

Antes da gravação, os três bancos anteriores foram preservados localmente em:

```text
backup-limite-minas-12-20261213-153414
```

O script operacional local `outputs/Restaurar-limite-minas-6.ps1` (com cópia sanitizada em [Restaurar-limite-minas-6.ps1](../archive/restoration/Restaurar-limite-minas-6.ps1)) restaura os três arquivos e confere seus hashes SHA-256 originais.

## Validação nativa nos dois jogos

Foram executadas partidas *headless* reais nos dois motores (`Empire Earth.exe` e `EE-AOC.exe`) com Age of AI `0.3-dev` (`772db66`), mapa Continental, 250 cidadãos iniciais e consulta em tempo real pelo pipe de controle (`foodcheck` e `minecheck`):

| Verificação em execução real | Empire Earth | Art of Conquest |
|---|---:|---:|
| Especificações nativas contra o EXE | `4332` (100%) | `4295` (100%) |
| `table_value(0x16)` lido ao vivo (`cap=`) | `12` | `12` |
| Cálculo de vagas da IA (`23 mines × 12 × 1.5`) | `414` | `414` |
| Minas com `> 6` coletores marcadas como abertas (`- ok`) | confirmado (`8 gatherers - ok`) | confirmado (`9 gatherers - ok`) |
| Lotação máxima ativa em uma única mina (`- full`) | `12 gatherers - full` (ouro e ferro) | `12 gatherers - full` (pedra, ouro e ferro) |
| Encerramento limpo e hash do save base preservado | código `0`, intacto | código `0`, intacto |

## Relatórios e pacote local

- [Alterações binárias e hashes dos bancos](../reports/mine-gatherer-limit-12.json).
- [Validação nativa em partida real (EE e AoC)](../reports/mine-limit-12-native-validation.json).
- O instalador distribuível local e seus 24 deltas BSDIFF40 foram atualizados para a versão **`1.1.0`** (`packages/empire-earth-gold-customizations-addon-1.1.0.zip`), aceitando tanto arquivos limpos quanto atualização sobre a `1.0.0`, sem envio ao GitHub até autorização explícita do usuário.
