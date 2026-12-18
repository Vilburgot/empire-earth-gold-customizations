# Installer licenses and components

**English** | [Português (Brasil)](THIRD_PARTY.md)

Code in `installer/` is distributed under GNU GPL version 3, as in `LICENSE.txt`. This grants no rights to the game, its original files, actors' voices or AI weights. Synthetic-audio provenance is described in project documentation.

`vendor/blast.py` comes from `scripts/re/blast.py` in Grille/Empire-Earth-Age-of-AI commit `294da535444088b37c7a498ff1f6c20534f0ebc0`, under that project's license. This copy was modified to validate DCL headers and limit output. The zlib contrib/blast.c port notice remains. Mark Adler/zlib's original algorithm license is in `vendor/ZLIB-LICENSE.txt`; upstream's license and additional permission accompany this directory.

Patches use BSDIFF40. The local generator used bsdiff4 1.4.4, but patch application here uses only `bz2` and other Python standard libraries. Installing the addon requires no bsdiff4, PyTorch, Chatterbox or voice models.
