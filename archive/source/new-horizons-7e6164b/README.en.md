# New Horizons integration on Age of AI 7e6164b

**English** | [Português (Brasil)](README.md)

This directory preserves 13 modified files and the full integration patch, with hashes in its manifest. The patch was applied to clean upstream extraction and reproduced build sources after CRLF/LF normalization.

Base: [Age of AI 7e6164b6742c54399492eba0bfa12d35f53ae24a](https://github.com/Grille/Empire-Earth-Age-of-AI/tree/7e6164b6742c54399492eba0bfa12d35f53ae24a). Changes cover human mining, quotas, work routine, circular controls, test commands and individual-policy persistence. New upstream diplomacy blocks remain intact.

Apply `new-horizons.patch` to clean upstream with `git apply`, set CC to llvm-mingw 20261202's i686-w64-mingw32-clang and PY to Python, then run `sh build.sh`. The build checks/regenerates headers and produces DLL/tools. This is not a player installer.

Validated DLL SHA-256: `ec98d3f5336b87b98a20df9f188ab056681ff2da938fa536c70c2b424c7a3a3e`. Both games still need 27 original SSTs from `assets/ui/citizen-initiative`, databases, maps and other documented components. Do not install just the DLL on vanilla.

Derived code retains upstream GPL-3.0/LICENSE-EXCEPTION. No executables, complete databases or original game assets are here. [Update explanation](../../../docs/en/24-new-horizons-e-atualizacao-ageofai.md), [gameplay guide](../../../docs/en/23-guia-de-funcoes-e-jogabilidade.md).
