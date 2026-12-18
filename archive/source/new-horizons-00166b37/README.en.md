# New Horizons integration on Age of AI 00166b37

**English** | [Português (Brasil)](README.md)

This directory preserves 14 modified/added files against Age of AI `00166b3715e0dd40fb9b91caa3e5bdd9b4685e69`: human mining, 12/16 quotas, Initiative/Search Range circles, per-citizen preferences, Ambulance mobile treatment and test-pipe commands.

`new-horizons.patch` applied to clean extraction reproduced all 14 files after CRLF/LF normalization. Hashes: `manifest.json`.

Built DLL SHA-256: `a35fd15d55855e92c105864b227b2d0dedcccf7945ee44ccbc6892959f903e9e`. In a clean copy of `00166b3715e0dd40fb9b91caa3e5bdd9b4685e69`, use `git apply new-horizons.patch`, set `CC` and `WINDRES` to llvm-mingw 20261202's `i686-w64-mingw32` target and `PY` to Python 3, then run `sh build.sh`. It regenerates persistence headers (67 blocks including `g_trade`, `g_contact`, `g_gold_policy`) and produces `ageofai.dll`, `ageofai_check.exe`, `ageofai_config.exe`.

The DLL depends on New Horizons databases, graphics, models, textures, map scripts and audio. Copying it alone onto vanilla leaves installation incomplete. Scripts in `archive/scripts/new-horizons-00166b37` depend on local development paths/tools and do not replace the player installer.

Derived code retains GNU GPL version 3 and Age of AI's `LICENSE-EXCEPTION` integration permission. No original executable, complete database or proprietary Empire Earth asset is included. [Update details](../../../docs/en/26-atualizacao-ageofai-00166b37.md), [features/gameplay guide](../../../docs/en/23-guia-de-funcoes-e-jogabilidade.md).
