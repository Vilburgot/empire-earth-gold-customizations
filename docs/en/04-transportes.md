# Scenario transports at the Siege Factory

**English** | [Português (Brasil)](../04-transportes.md)

## Production

**Cargo Truck and Staff Car are produced at the Siege Factory from World War I**, for every player. The initial separate dealership was removed when production moved to the factory.

| Element | Identifier |
|---|---:|
| Siege Factory | object 63 |
| Cargo Truck | object 215, technology 10100, button 823 |
| Staff Car | object 397, technology 1433, button 790 |

Both start at epoch index 9, WW1. Base costs and times:

| Vehicle | Food | Wood | Stone | Gold | Iron | Time |
|---|---:|---:|---:|---:|---:|---:|
| Cargo Truck | 100 | 0 | 0 | 0 | 100 | 50 s |
| Staff Car | 50 | 0 | 0 | 75 | 50 | 30 s |

## Fixing missing buttons

The technology node must name the correct builder, but the producer also maintains its own technology list. The fix included:

1. Object 63 as builder in the production nodes.
2. Technologies 10100 and 1433 in the Siege Factory list.
3. An updated `Num techs it can build`.
4. Compacted lists for the former producers.
5. Free button positions 9 and 10.

The list increased from 34 to 36 entries in the base game and from 35 to 37 in AoC. Technologies were removed from former producers, including Tank Factory and Single Player Settlement. Vilburgot confirmed both vehicles beside the three available siege units in a match.

## Native icons

The assets already existed:

```text
textures/but_cargotruck_10t.sst
textures/but_staffcar.sst
```

They were extracted locally for inspection and reused. Original game SSTs and extracted images are not redistributed in this repository.

## Cargo Truck capacity 12

Object 215's `Transport capacity` increased from four to **12** in both installations. Boarding rules and each passenger class's space requirements remain native: capacity 12 does not mean twelve units of every size or class.

## Availability to AI players

The technologies are available to all players in the data. Age of AI's planner has no dedicated strategy for producing these vehicles. Availability does not guarantee autonomous AI production.

## Later speed update

On 13 December 2026, Staff Car gained base speed 18 and its own three-upgrade table, reaching 19, 20 and 21. The progression was executed through native functions in both games. [Full parameters and results](13-atualizacao-772db66-e-staff-car.md).
