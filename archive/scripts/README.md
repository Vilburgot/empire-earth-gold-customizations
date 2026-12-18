# Scripts históricos selecionados

[English](README.en.md) | **Português (Brasil)**

Os arquivos preservam operações do workspace original. **Não execute toda a pasta em ordem alfabética.** Há etapas intermediárias, condições de bytes, caminhos do layout original e dependências externas não vendorizadas.

| Scripts | Papel |
|---|---|
| `optimize.ps1` | perfil inicial e GPU |
| `patch_quick_citizens.py` | menu até 100 |
| `upgrade_250.py` | comparação unsigned e mapas até 250 |
| `install_civ_dealer.py` | concessionária histórica, substituída |
| `install_siege_vehicles.py`, `fix_siege_roster.py`, `fix_roster_counts.py` | transportes, listas e contadores |
| `install_elite_department.py` | estrutura inicial; o poder 61 exigiu correções posteriores |
| `fix_elite_bonus_slot.py` | atributo 36 e auxiliares |
| `fix_elite_activation.py` | evento de habilitação e texto inicial |
| `refine_elite_appearance.py` | Tower of London e outra rotina de texto |
| `fix_elite_name_spacing.py` | limpeza visual final do prefixo |
| `limit_elite_headquarters.py` | bloqueio da segunda sede |
| `plan_voice_lines.py` | plano de referências e frases |
| `generate_voice_pack.py`, `verify_voice_pack.py` | síntese e transcrição |
| `install_voice_pack.py`, `install_voice_pack_base.py` | registros e primeira alternância |
| `fix_voice_media_cache.py` | complemento final obrigatório de carga sob demanda |
| `test_voice_media_cache.py`, `test_bonus_label.py` | emulação de voz e atributos |
| `test_native_voice_loading.py` | teste no carregador nativo, em processo de teste identificado |

Os instaladores iniciais de voz não incluem isoladamente a correção final de mídia; ela está no complemento. Os scripts documentam como as alterações foram feitas. Muitos exigem o estado anterior dos arquivos e recusam reaplicação.

Parsers do Age of AI e esquemas do DB Editor vieram de checkouts locais. Eles não foram copiados para cá. Dependências devem ser obtidas dos respectivos projetos e seguir suas licenças.

Para conferência sem alterações, use `tools/verify_repository.py` e `tools/verify_installation.py`.

## Atualização posterior de 13/12

`update_staff_car_speed.py` registra a velocidade 18 e as tabelas de três melhorias. `install_ageofai_772db66.py` documenta a migração da build compilada e dos INIs. `test_updated_game_native.py` confere WAVs e progressão pelas funções do motor. `smoke_updated_game.py` registra os testes curtos de mapa; depende de uma instalação de teste e de um save local apenas para entrar no caminho nativo de geração. `update_mine_gatherer_limit.py` e `test_mine_limit_native.py` registram o aumento de 6 para 12 coletores por mina (`dbworld.dat` e `dbcivpowers.dat`) e sua validação nativa nos dois jogos. Esses arquivos também são históricos, com o layout do workspace original.
## Mineração animada e recuperação

Os scripts apply_mining_animation.py, inspect_mining.py, test_gold_mining_native.py, test_gold_room_thunk.py e test_gold_mining_stress.py registram a etapa do [capítulo 17](../../docs/17-mineracao-animada-e-recuperacao.md). São ferramentas de desenvolvimento ligadas ao workspace e aos backups descritos; não substituem o instalador. A implementação C e o patch revisável estão em [archive/source/gold-mining](../source/gold-mining/README.md). O pacote 1.1.0 permanece no estado anterior a essa extensão da DLL.
