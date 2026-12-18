# 250 starting citizens and 1,000 civilization points

**English** | [Português (Brasil)](../03-cidadaos-e-civilizacoes.md)

## Menu options and actual spawning are separate

The original menu offered up to 20 citizens. It first increased to 100 and, after in-match confirmation, to 250. The final solution changes both the native list and placement positions in original maps. Changing only the displayed number can leave the match with fewer units than selected.

## An unsigned comparison for 250

The original sequence compares `ebx` with 20. The initial value 100 fits its signed immediate; `0xFA` in a 32-bit comparison with an 8-bit immediate may be sign-extended to `-6`.

The final code compares the low byte without increasing the sequence length:

```asm
inc ebx
cmp bl, 250
jbe ...
```

Final signature:

```text
43 80 fb fa 76 d5 83 45 08 04 81 7d 08 38 02 00 00 7c c5
```

Historical scripts verify the preceding signature and require a unique occurrence. Do not reuse an offset from another executable without checking its bytes.

## Six map scripts

All are under `Data/Random Map Scripts/`:

| Game | Script |
|---|---|
| Base | `Common/Common Initial Units.rmv` |
| Base | `Common/Tourney Common Initial Units.rmv` |
| AoC | `Common/Common Initial Units.rmv` |
| AoC | `Common/Tourney Common Initial Units.rmv` |
| AoC | `Common/Planet Initial Units.rmv` |
| AoC | `Mars.rmv` |

Each now contains 250 positions. Extra positions surround the start, avoid duplicate coordinates and alternate male and female citizens. Each player retains their selected starting count; lower values remain available.

`map_start_citizens=per_player` was retained. **Age of AI's own generator retains its internal limit of 100.** The 250-unit confirmation used an original map and showed `250/2000`. Expanding the menu does not remove the other generator's limit.

## A 1,000-point budget

In both installations, `Data/db/dbworld.dat` now provides 1,000 points instead of 100. The integer is in record index 76, with a 28-byte stride and field offset 16:

```text
offset = 4 + 76 * 28 + 16 = 2148
int32 little-endian = 1000
```

Vilburgot's interface check showed 105 points spent and 895 remaining, confirming the 1,000-point budget. Players still choose bonuses and pay their individual costs.

After voice integration, the integer 1000 and the 250 signature were checked again in both games. Audio changes did not overwrite them. Later, the same `dbworld.dat` gained a 12-gatherer limit in record 22 (offset `636`) while preserving the budget ([details](15-limite-12-aldeoes-por-mina.md)).

## Recovery

A historical script returns to the 100-citizen stage; others restore earlier stages. They depend on local backups and snapshot order and are not installers for computers without those backups.
