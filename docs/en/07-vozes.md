# Voices: inventory, generation and integration

**English** | [Português (Brasil)](../07-vozes.md)

## Scope and coverage

The first package adds roughly five lines to common unit voices while retaining the original language. The inventory covered **211 normal units** and their selection/action sounds.

The installed batch contains **28 English profiles, five WAVs each: 140 complete files**, mapped to **142 unit records**, including epoch variants. Male and female citizens each have three historical profiles, used when the original game changes their voices.

The game shares actors between units. These are not five unique lines for each of the 211 entries: units sharing a profile share its five additional lines, and some use several profiles. Original Greek, prehistoric grunts, animal sounds and mechanical effects were preserved. Human speech was not added to every artillery piece.

| Family | Profiles |
|---|---|
| Male citizen | `dc1`, `dc2`, `dc3` |
| Female citizen | `nc1`, `nc2`, `nc3` |
| Military units and crews | `dv1`, `dv2`, `dv3`, `kv1`, `kv2`, `kv3`, `wv1`, `wv2`, `wv3`, `fv1`, `fv2`, `fv3`, `jv3`, `nv3` |
| Priests | `dp1`, `dp2`, `dp3` |
| Prophets | `dpr1`, `dpr2`, `dpr3` |
| Medics | `nm1`, `nm2` |

The [complete script](../../catalogs/Frases-adicionais.csv) includes `Ready for the next task.`, `We stand ready.`, `Every life matters.` and `The signs are clear.` These are short selection/order responses, not long narration.

## Original files and references

Local SSA indexes contain 761 audio files in the base archive and 129 in the expansion archive. These counts include effects and other media, not just speech. `dbsounds.dat` originally contained 965 records in the base game and 1,087 in AoC.

Objects reference two selection and two action sounds, with sharing and epoch changes. References were extracted locally and grouped by prefix; grunts and screams were excluded from prompts. The plan records 305 reference files and 309 covered native entries.

Extracted recordings are not published. The inventory retains names and associations; `audio/generated/` contains all 140 synthetic WAVs.

## Isolated local generation

A separate Python 3.11 environment held [Chatterbox Nano](https://github.com/resemble-ai/chatterbox), CPU PyTorch and dependencies. Generation used four CPU threads. The model does not need to stay open during a match.

References were concatenated by profile, repeated when too short for conditioning and limited to 12 seconds. Repetition increases duration without adding actor information. The new lines are synthetic recreations; their timbre may differ from the original actor.

Processing used speaker conditioning, a seed per profile/line, excess-silence trimming, short silence margins and reference-based level adjustment. Final format:

```text
WAV / PCM unsigned 8 bits / mono / 22.050 Hz
```

The 140 files total **4,034,834 bytes**, approximately 4.03 decimal MB per installation. This is file size, not measured mixer peak RAM.

## Automated validation

The pilot was transcribed as `Ready to carry out your orders!`. All 140 lines were checked for format, duration and text with faster-whisper tiny.en. `Our destiny awaits.` was ambiguous in the smaller model and confirmed by base.en; both results remain in the report.

Speaker embeddings help compare voices but do not measure perceived similarity as a percentage. Assessing all 140 performances and timbres requires listening; automated checks do not provide that assessment.

## New sound records

| Game | Before | After |
|---|---:|---:|
| Empire Earth | 965 | 1105 |
| Art of Conquest | 1087 | 1227 |

Original records retain their order. New records receive separate IDs and paths, copying the relevant profile parameters. Paths are `sounds/eevox/<perfil>-<1..5>.wav`, stored as loose files under `Data/Sounds/eevox/`.

## Selection flow

```mermaid
flowchart LR
    A[Original local response] --> B{Mapped sound?}
    B -->|no| O[Original response]
    B -->|yes| C[Cosmetic selection per profile]
    C -->|original| O
    C -->|variant| D{Media already loaded?}
    D -->|yes| F[Additional WAV]
    D -->|no| E[Native LoadMedia]
    E -->|success| F
    E -->|failure| O
```

The hook runs in the local-response routine after the native local-player check. The sound object is compared with 309 known entries. Each group points to its five variants.

Selection uses seven positions: two retain the original response and five choose new lines. The last position per profile is recorded to reduce immediate variant repeats; the two original positions may still play the same audio. Cosmetic state does not consume the simulation RNG. Multiplayer compatibility was not tested.

## Loading missing media

Initial engine inspection found all 140 new sound objects, but their sample IDs were zero. A variant absent from original unit-type references does not automatically receive a load call.

The fix checks the new object's usage count. At zero, it calls `EESoundObject::LoadMedia`, preserving the pointer across the call. An invalid sample ID falls back to the original response. Already-loaded media is not loaded again on every click.

A real instance of each game invoked the native loader for all 140 objects, **without playing audio or changing system volume**. Each loaded 140 distinct samples and was closed. Long-match variation has not been manually audited.

## Later expansion: citizens in every epoch

The 140 WAVs and five variants above describe the first stage. The next stage adds 80 WAVs, eight for each of ten citizen profiles, bringing the total to 220. The six earlier English profiles gain thirteen synthetic variants; the new primitive and final-era profiles have eight. See [chapter 18](18-vozes-dos-aldeoes.md) for Latin scripts, epoch-effect corrections and final validation.
