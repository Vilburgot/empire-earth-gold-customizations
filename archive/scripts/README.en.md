# Selected historical scripts

**English** | [Português (Brasil)](README.md)

These files preserve operations from the original workspace. **Do not run the directory alphabetically.** It contains intermediate stages, byte preconditions, original-layout paths and external dependencies not vendored here.

| Scripts | Role |
|---|---|
| `optimize.ps1` | Initial performance/GPU profile |
| `patch_quick_citizens.py` | Menu up to 100 |
| `upgrade_250.py` | Unsigned comparison/maps up to 250 |
| `install_civ_dealer.py` | Superseded historical dealership |
| `install_siege_vehicles.py`, `fix_siege_roster.py`, `fix_roster_counts.py` | Transports, lists and counters |
| `install_elite_department.py` | Initial structure; power 61 needed later fixes |
| `fix_elite_bonus_slot.py` | Attribute 36/helpers |
| `fix_elite_activation.py` | Activation event/initial text |
| `refine_elite_appearance.py` | Tower of London/another text routine |
| `fix_elite_name_spacing.py` | Final visual prefix cleanup |
| `limit_elite_headquarters.py` | Second-headquarters block |
| `plan_voice_lines.py` | Reference/line plan |
| `generate_voice_pack.py`, `verify_voice_pack.py` | Synthesis/transcription |
| `install_voice_pack.py`, `install_voice_pack_base.py` | Records/initial selection |
| `fix_voice_media_cache.py` | Required final on-demand-loading fix |
| `test_voice_media_cache.py`, `test_bonus_label.py` | Voice/attribute emulation |
| `test_native_voice_loading.py` | Native-loader test in identified test process |

Initial voice installers alone lack the final media fix; it is in the addon. Scripts document implementation. Many require prior file state and refuse reapplication.

Age of AI parsers and DB Editor schemas came from local checkouts and were not copied here. Obtain dependencies from their projects under their licenses.

For read-only checking, use `tools/verify_repository.py` and `tools/verify_installation.py`.

## Later update on 13 December

`update_staff_car_speed.py` records speed 18 and three-upgrade tables. `install_ageofai_772db66.py` documents compiled-build/INI migration. `test_updated_game_native.py` checks WAVs and progression through engine functions. `smoke_updated_game.py` records short map tests and needs a test installation/local save only to enter native map generation. `update_mine_gatherer_limit.py` and `test_mine_limit_native.py` record 6 → 12 gatherers (`dbworld.dat`, `dbcivpowers.dat`) and native validation in both games. These are historical files using the original workspace layout.

## Animated mining and recovery

apply_mining_animation.py, inspect_mining.py, test_gold_mining_native.py, test_gold_room_thunk.py and test_gold_mining_stress.py record [chapter 17](../../docs/en/17-mineracao-animada-e-recuperacao.md). These workspace/backup-dependent development tools do not replace the installer. C implementation/reviewable patch: [archive/source/gold-mining](../source/gold-mining/README.en.md). Package 1.1.0 remains before this DLL extension.
