# Versions and reproduction references

**English** | [Português (Brasil)](../12-reprodutibilidade.md)

## Versions used during development

| Component | Recorded identifier |
|---|---|
| Age of AI in the first snapshot | Release 0.2; DLL SHA-256 in the historical memory documentation |
| Age of AI at this stage | 0.3-dev, commit `772db66e123b97fc28ab66b9117756e6898ca398`; details in chapter 13 |
| Age of AI checkout consulted | `294da535444088b37c7a498ff1f6c20534f0ebc0` |
| Chatterbox code used | `ab55923c27757c90cfcc407baa57dc25a7d25217` |
| `ResembleAI/chatterbox-nano` model | Snapshot `71ccd1d0081b430592cea481f4307e764e07bc64` |
| `Systran/faster-whisper-tiny.en` | Snapshot `0d3d19a32d3338f10357c0889762bd8d64bbdeba` |
| `Systran/faster-whisper-base.en` | Snapshot `3d3d5dee26484f91867d81cb899cfcf72b96be6c` |
| Voice environment Python | CPython 3.11.18 |

## Main voice environment packages

| Package | Observed version |
|---|---|
| chatterbox-tts | 0.1.7, installed from the checkout above |
| torch | 2.6.0+cpu |
| torchaudio | 2.6.0+cpu |
| transformers | 5.2.0 |
| numpy | 1.26.4 |
| librosa | 0.11.0 |
| soundfile | 0.14.0 |
| faster-whisper | 1.2.1 |
| ctranslate2 | 4.9.3 |

These versions record the environment that produced the files. Not every indirect dependency is pinned in a lockfile. Third-party dependencies and binaries remain with their projects. This repository does not include a virtual machine, the complete Python environment or model weights.

## Batch parameters

- Nano model, CPU, four generation threads.
- Five lines for each of the 28 planned profiles.
- Speaker conditioning prepared once per profile.
- References concatenated with pauses, repeated when short and limited to 12 seconds.
- `temperature=0.7` for the batch.
- Seed `43000 + profile_index * 10 + line_index`.
- Short silence margins and level adjustment against the reference.
- Final export: PCM U8, mono, 22050 Hz.

Texts, profile order and named references are in the [plan](../../catalogs/Plano-de-falas.json). Original conditioning samples remain local. Without them, these parameters cannot reproduce the exact voice. Even with the same references, different libraries or platforms may produce different WAVs.

## Reproducing evidence without synthesis

`tools/verify_repository.py` uses only the Python standard library to check existing WAVs, hashes, ZIPs, catalogs and links. This allows inspection of the published material without installing PyTorch or downloading models.

`tools/verify_installation.py` is also read-only: it compares relevant snapshot files with the current manifest and checks x86/LAA, the voice section, the 250-citizen default, the 1000-point budget and each installation's 140 WAVs. The manifest grew from 27 to 33 files after the update, including Staff Car upgrade tables and current mod tools. A different hash may represent a legitimate later update; the checker does not try to correct it automatically.

## Old files are not a new pipeline

Scripts in `archive/` preserve historical logic, including steps corrected later. Their paths follow the original workspace layout. At the initial stage, these scripts still needed build identification, parameterized directories, a final change sequence and tests against a clean copy. The installer came later; the [current guide](../../INSTALL.md) explains how to use it.
