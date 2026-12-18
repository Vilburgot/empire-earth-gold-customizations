# One constructible headquarters per player

**English** | [Português (Brasil)](../06-sede-unica.md)

## Rule

An existing Elite Units Department headquarters, including its foundation, blocks a second construction by the same player. Once it leaves that player's unit list, uniqueness no longer blocks construction. Normal bonus, epoch and resource requirements still apply.

```mermaid
stateDiagram-v2
    state "No headquarters" as SemSede
    state "Foundation" as Fundacao
    state "Completed headquarters" as SedePronta
    [*] --> SemSede
    SemSede --> Fundacao: first foundation
    Fundacao --> SedePronta: construction finished
    Fundacao --> SemSede: foundation removed
    SedePronta --> SemSede: headquarters removed after destruction or demolition
    Fundacao --> Fundacao: second construction refused
    SedePronta --> SedePronta: second construction refused
```

## Native integration

The hook is at AoC's production-authorization entry `0x563A25`. The additional check applies only to technology **6901**. Other technologies retain their original prologue and path.

| Field in the analyzed build | Offset |
|---|---:|
| Player unit-list head | `+0x450` |
| Next unit | `+0x0C` |
| Unit-type pointer | `+0x2C` |
| Type ID in the AoC record | `+0x1BC` |

The check walks the queried owner's list without a global counter. Finding object **753** returns false while respecting the function's convention and 24 argument bytes. Otherwise, native authorization continues. A 65,536-step guard prevents an endless walk of a corrupt list; reaching it refuses construction.

The helper was placed in `.eud` at `0xA7B200` for this installation. The prologue, stack and nonvolatile registers were checked on the tested paths.

## Emulated cases

1. Empty list: native check continues.
2. Existing foundation: second construction refused.
3. Only other buildings: native check continues.
4. Headquarters among other units: refused.
5. Another technology with an existing headquarters: original path.
6. Headquarters removed from the list: uniqueness requirement cleared.

The [manifest](../../reports/Elite-Units-Department-sede-unica.json) records these cases. Not every possible in-match situation was manually audited.

## Scope

The rule limits **new construction**. It does not remove duplicates from older saves, change the editor or attempt to prevent another headquarters acquired through an external capture mechanic. Re-enabling construction after destruction depends on removal from the owner's list, not just its visual destruction.

AI players using this authorization face the same requirement, but no dedicated AI strategy was added to build the headquarters. Direct creation by scenarios or tools is not equivalent to a normal construction order.
