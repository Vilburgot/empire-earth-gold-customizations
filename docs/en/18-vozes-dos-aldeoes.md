# Eighty new lines for male and female villagers

**English** | [Português (Brasil)](../18-vozes-dos-aldeoes.md)

## Implementation and result

This expansion replaces early grunts with articulated speech, adds eight ancient-language alternatives without English and expands male and female voice profiles for later generations. It provides **80 complete WAVs**, in addition to the previous 140: **220 synthetic recordings in total**.

The game reuses voice profiles across epochs. Coverage follows profiles actually found in the engine, including burps used by late-era AoC citizens. Every new profile has eight recordings; the six previously expanded English profiles also retain their earlier five variants.

| Male / female profiles | Observed internal epochs | New WAVs | Language |
|---|---|---:|---|
| dc0 / nc0 | 0–2: Paleolithic, Stone and Copper | 8 + 8 | Latin |
| dc1 / nc1 | 3–4: Bronze and Dark Age | 8 + 8 | Original English |
| dc2 / nc2 | 5–8: Medieval through Industrial | 8 + 8 | Original English |
| dc3 / nc3 | 9–13 base; 9–12 AoC | 8 + 8 | Original English |
| dc4 / nc4 | 13–14 AoC: Nano and Space | 8 + 8 | English, using future-citizen references |

The dc4/nc4 files also accompany the base game's copy of the set, but the corresponding epochs and burp replacement belong to AoC. The full script and hashes accompany the expansion manifest.

## Ancient language and voice

Latin was chosen for artistic atmosphere. Its earliest inscriptions belong to Antiquity, as described by the [Vatican Apostolic Library](https://spotlight.vatlib.it/en/latin-paleography/feature/3-prima-dei-libri-le-antiche-testimonianze-scritte). This does not mean Paleolithic people spoke Latin or that synthesis accurately reproduces historical pronunciation.

| Line | Meaning |
|---|---|
| Adsum. | I am here. |
| Paratus sum. / Parata sum. | I am ready. (male / female) |
| Te audio. | I hear you. |
| Quid iubes? | What do you command? |
| Ad laborem. | To work. |
| Terram colo. | I cultivate the land. |
| Lapides colligo. | I gather stones. |
| Pro vico laboro. | I work for the village. |

These short lines were composed for the mod. Forms such as adsum and paratus/parata can be checked in the [Imperium book 3 vocabulary](https://media.kellenberg.org/Latin/Imperium%20Book%203%20Amended.pdf). Final pronunciation is a synthetic approximation that still requires listener evaluation.

English lines were synthesized locally with Chatterbox Nano. Initial attempts to generate Latin directly with the English model were replaced: Latin text went through **eSpeak NG 1.52.0**'s Latin pronunciation system, followed by **Chatterbox S3Gen** voice conversion conditioned on local citizen references. [eSpeak NG came from its official project](https://github.com/espeak-ng/espeak-ng/releases/tag/1.52.0) and was extracted into a workspace tools directory.

For primitive profiles, grunts provide a timbre reference supplemented by articulated citizen-family lines. Late AoC references use future male/female voices rather than treating burps as sentences. Conditioning does not guarantee a perceptually identical reproduction of the original actor. No original recordings or conditioning references are committed; only newly synthesized lines are distributed.

## Game integration

Eighty records were appended to each game's `dbsounds.dat`. Previous records remain byte-identical. The four action/selection references on objects 32 and 480 point to new primitive alternatives; mining, combat, movement and capacity attributes remain unchanged.

Epoch testing identified two additional effect sets: switching to Greek citizen voices in the Stone Age and switching to burps in late AoC epochs. Only `New sound` fields on effects explicitly targeting objects 32 and 480 changed. The base game has eight affected 68-byte records; AoC has sixteen 88-byte records. Elite Units Department effects and other targets remain intact.

The selector in EXEs' `.eevox` section now accepts variable-length lists: 32 groups and 341 source associations. Six English citizen profiles have 13 synthetic variants (five previous plus eight new) and two positions retaining the original response. Primitive and new late-AoC profiles have eight articulated lines without positions reserved for replaced grunts/burps.

The last position per profile is remembered to avoid immediate repeats. Cosmetic randomness is separate from simulation RNG. Other previous-package profiles keep their five lines and previous policy. Original grunts shared with soldiers are not replaced globally: routing changes citizen references and their epoch effects.

Code includes on-demand media loading, vector-bound checks, null-sound handling and safe fallback to the source reference if an alternative cannot load. No Python or AI model runs during a match. The mining DLL is unchanged; EXE changes at this stage affect only the voice selector and section metadata.

## Format, tests and limits

Final files are mono WAV, unsigned 8-bit PCM at 22,050 Hz. Duration, level, peaks, uniqueness and SHA-256 were checked. One future voice was regenerated after excessive post-resampling peaks were detected; final conversion preserves headroom.

All 64 English lines passed faster-whisper text checks. Recognition of the 16 Latin lines is retained as diagnostic information: a small multilingual recognizer does not certify Latin or historical pronunciation, and its transcripts are not proof of audible fidelity.

The prepared selector passed **12,987 emulated cases per game**, covering 32 groups, every variant, register/stack preservation, null sound, incomplete vectors, load failure and retention of non-citizen grunts. Native tests load all 220 generated recordings and check four action/selection sounds on both citizens while advancing through every epoch. Final results are in this stage's reports.

Native media/reference tests neither play sound nor change system volume. Listening review of performance, response transitions and Latin pronunciation is a separate human assessment. Multiplayer and prolonged matches were not tested at this stage.

## Recovery and distribution

Backup and restoration scripts are generated before writing, preserving validated mining from commit 6ced707. Restore with both games closed. Restoration replaces previously existing files and removes only this stage's additions, including the loose base-game effects database when it did not exist before.

The commit contains all 80 WAVs, script, manifest, tool sources, reports, deltas and a media ZIP. Earlier ZIPs are historical snapshots and do not install this integration. This stage's local commit preceded remote publication and the complete installer.
