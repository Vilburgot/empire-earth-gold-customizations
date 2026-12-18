# Publication, sources and local files

**English** | [Português (Brasil)](../11-publicacao.md)

This chapter records the first publication, with 140 lines, and addon 1.0.0. For the current package, use the [installation guide](../../INSTALL.md).

## Published content

- Documentation of decisions, fixes, files, addresses and limitations.
- A catalog of 100 special units and an inventory of 211 units and their sounds.
- Scripts, generation reports and transcriptions for the 140 lines.
- **140 complete synthetic WAVs**, with a SHA-256 manifest.
- Two samples containing only new audio, without excerpts from original recordings.
- A ZIP containing the media and its directory structure.
- Selected historical scripts and recovery references.
- Integrity checkers that do not write to the installation.

## Local content not published

EXEs, DLLs, SSAs, complete DAT databases, SSTs, graphics models, saves, extracted recordings, AI weights and complete third-party checkouts remain local. The additional synthetic lines were published in full.

Reports replace the installation root with `${GAME_ROOT}`, the workspace with `${WORKSPACE}` and the personal profile with `${USERPROFILE}`. Tokens, credentials, environment files and account inventories are excluded.

## Provenance

| Component | Source |
|---|---|
| Game and original assets | Local GOG installation, not redistributed |
| Age of AI | [Grille](https://github.com/Grille/Empire-Earth-Age-of-AI), verified release 0.2 |
| Database schemas | [EE-modders/Empire-Earth---DB-Editor](https://github.com/EE-modders/Empire-Earth---DB-Editor) |
| Synthesis | [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox), local Nano |
| Transcription | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper), tiny.en and one base.en review |
| Inspection and testing | pefile, Capstone, Keystone and Unicorn |
| Documents, scripts and customization tools | Gold Customizations development |

Third-party licenses remain those of their respective projects. This publication grants no license to the game, actors, characters, assets or third-party code, and implies no endorsement by the developers or performers.

## Synthetic origin of the audio

The new WAVs are synthesized using samples from the installation as conditioning references. They are not new recordings by the original actors. The documentation identifies the process and preserves the scripts and tool information.

The ZIP provides all the lines without requiring synthesizer weights. It contains neither a game EXE nor a game database; by itself, it does not enable line selection in a clean installation.

# Update: installable addon

Release addon-v1.0.0 adds the [distributable installer](../../INSTALL.md), source code, licenses and 24 differential patches. The deltas reconstruct customized files only from verified local originals; complete game files remain excluded. The Age of AI DLL is not in this ZIP and must be installed separately. The preceding sections describe the initial publication.
