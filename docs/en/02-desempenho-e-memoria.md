# Performance, configuration and memory

**English** | [Português (Brasil)](../02-desempenho-e-memoria.md)

## Applied settings

The initial stage applied a reduced-effects profile to both games while retaining the full AI and the mod's structural rendering optimizations. A high-performance GPU preference was also registered in Windows. This is a preference, not an FPS guarantee.

## Effects profile

| Setting | Applied value |
|---|---|
| `general.skip_intro` | `1` |
| `display.vsync` | `0` |
| `display.shadows` | `game` |
| `antialias`, `antialias_depth`, `ambient_occlusion` | `0` |
| `anisotropy` | `off` |
| `water_look`, `water_reflections`, `water_refraction` | `0` |
| `water_caustics`, `water_caustics_objects` | `0%` |
| `unit_soft_edges`, `unit_transparency`, `unit_silhouettes` | `0` |
| `remains_physics` | `0` |
| `remains_lie_seconds`, `remains_sink_seconds` | `5`, `15` |
| `ground_blend` | `0` |
| `ground_margin`, `object_margin` | `25%`, `5%` |

The full AI, personalities, D3D11, GPU instancing, GPU animation, text systems, route sharing and budgets, interpolation, and drawing during simulation steps were retained. Disabling VSync may introduce tearing. **No FPS measurements or long-match benchmark were made**; no percentage improvement has been demonstrated.

The mod's population option was set to 4,000 **across the entire match**, divided among players. `draw_limit=16384` is a drawing limit, not a promise of stability or performance at that unit count.

## Update check

On 12 December 2026, [Age of AI 0.2](https://github.com/Grille/Empire-Earth-Age-of-AI/releases/tag/v0.2), released on 9 December 2026, already matched the installation. No replacement was needed. The recorded DLL SHA-256 was:

```text
a4c83187d9cca2944ab9b3235403f02fbf56eab4010ef286b937640c36a5a63d
```

The research checkout was at `294da535444088b37c7a498ff1f6c20534f0ebc0`. That does not identify the installed DLL: the release specifies build commit `8d02648a5abdd3125960c59b0f96c41cfd347b43`. No replacement DLL was compiled from the research checkout.

Version 0.2 was the available release at that check. Subsequent updates are recorded in the project history.

## Memory limit

Both executables remain PE x86 (`Machine=0x14c`) and already had `IMAGE_FILE_LARGE_ADDRESS_AWARE`. On 64-bit Windows, this allows up to **4 GiB of virtual address space per 32-bit process**. Code, DLLs, data and other mappings share that space. The flag neither reserves 4 GB of physical RAM nor forces the game to use it.

Adding physical RAM or editing an INI does not turn the game into a 64-bit program. **Support for more than 4 GB in the original engine has not been implemented.** [Microsoft's documentation](https://learn.microsoft.com/en-us/windows/win32/memory/memory-limits-for-windows-releases) distinguishes these limits.

OpenEE64 was considered as a different architecture, but no experimental migration was performed. This project should not be described as a 64-bit edition of Empire Earth.

## Conversations with local AI

The project does not include conversations with a local AI. Unit responses are prerecorded WAV files; the game does not query a language model or speech synthesizer during a match.
