# Estado publicado: New Horizons 2.6.0 — documentação bilíngue e Age of AI 00166b37

18/12/2026. A publicação completa foi autorizada, incluindo a atualização local abaixo. O README padrão agora é inglês, com `README.pt-BR.md` e links de idioma em toda a documentação pública: 26 capítulos técnicos/históricos, guias, changelog, catálogos, notas e arquivos explicativos de fontes. `docs/languages.json` registra os pares; `tools/verify_documentation_languages.py` confere cobertura e navegação. AGENTS.md e este handoff são registros internos de manutenção; código, evidências estruturadas e textos oficiais de licença mantêm sua forma original.

O EXE 2.6.0 foi gerado com 45.841.208 bytes e SHA-256 `819d56dc2888eccb1377ece9d9db266a1dc3e08ccd8851d189c483103aed6790`, 29 patches, 67 arquivos de runtime, 27 ícones e 220/226 WAVs. Os 29 patches são idênticos aos da 2.5.0; a base do Age of AI passa à DLL `a35fd15d...`. Os comprovantes da 2.5.0 foram preservados como `reports/windows-setup-2.5.0-*.json`; seu manifesto está em `setup/compatibility/2.5.0.json`.

Os caminhos históricos de alguns backups deixaram de existir. Dez originais necessários ao build e às fixtures foram recuperados de cópias de teste anteriores, conferidos pelos SHA-256 de origem do manifesto 2.5.0 e guardados somente no workspace em `work/release-baseline`. Nenhum original foi publicado ou gravado sobre a instalação em uso. Os manifestos locais de consulta mantêm cópias anteriores com sufixo `.pre-baseline-recovery.json`.

Os testes do EXE são executados em cópias isoladas: vanilla, saltos 2.0.0 a 2.5.0, preferências, retorno exato, nova atualização, desinstalação e recuperação. Os testes nativos usam somente os componentes instalados pelo EXE. A limitação do míssil 750 e os limites de multiplayer/campanhas continuam documentados. A matriz completa passou, incluindo os seis saltos diretos e a recuperação. Release [setup-v2.6.0](https://github.com/Vilburgot/empire-earth-new-horizons/releases/tag/setup-v2.6.0), código `458688c60ffa4a32698a85e21623110a2c82bf78`. Os quatro assets públicos foram baixados sem autenticação e comparados byte a byte aos locais; recibo em `reports/windows-setup-release.json` e conclusão em `reports/windows-setup-2.6.0-completion.json`.

Os registros seguintes descrevem os estados anteriores nas datas originais.

---

# Estado local atual: Age of AI atualizado para 00166b37 (sem publicação)

18/12/2026. A base do Age of AI foi atualizada localmente de `7e6164b6742c54399492eba0bfa12d35f53ae24a` para `00166b3715e0dd40fb9b91caa3e5bdd9b4685e69` (16 commits novos de diplomacia, primeiro contato e comércio), preservando todas as funções do New Horizons 2.5.0 (mineração 12/16, Rock Thrower animado, controles circulares, Ambulance nos dois períodos, mísseis e 220/226 vozes). **Ainda não houve commit, push, tag ou novo instalador EXE**; a release pública permanece `setup-v2.5.0` (`HEAD` em `ffe92a6`).

- Árvore operacional atual: `work/ageofai-update-00166b37` (`work/ageofai-update-7e6164b` preservada intacta).
- DLL instalada nas três pastas: `a35fd15d55855e92c105864b227b2d0dedcccf7945ee44ccbc6892959f903e9e` (`ageofai_check.exe` `3a847144...`, `ageofai_config.exe` `b98e05a6...`, 67 blocos em `persist_layout.h`).
- Backup local na raiz do jogo: `backup-new-horizons-20261218-145816` (51 arquivos atualizados; os três `setup.eeai` personalizados e as preferências existentes do `ageofai.ini`, como `diplomacy_screen=0`, foram preservados). Restauração por `archive/restoration/restore_before_new_horizons.py` ou `outputs/Restore-before-new-horizons-00166b37.ps1` (testada em modo leitura real e em aplicação isolada com proteção contra adulteração e repetição idempotente).
- Documentação, fontes e relatórios: [capítulo 26](docs/26-atualizacao-ageofai-00166b37.md), [guia de funções atualizado](docs/23-guia-de-funcoes-e-jogabilidade.md), [fontes e patch reproduzível](archive/source/new-horizons-00166b37/README.md), scripts em `archive/scripts/new-horizons-00166b37` e comprovantes em [reports/new-horizons-00166b37](reports/new-horizons-00166b37/).
- Não reaplicar `EmpireEarthNewHorizons-Setup-2.5.0.exe` sobre a instalação local atualizada. Numa futura release autorizada, incorporar `00166b37` ao builder completo/cumulativo, preservar `setup/compatibility/2.5.0.json` e validar instalação limpa e saltos diretos `2.0.0` → `2.5.0`.

Os registros seguintes descrevem a última release publicada (`2.5.0`) e o histórico anterior.

---

# Estado publicado: New Horizons 2.5.0 publicada

A versão 2.5.0 reúne as ambulâncias, os ajustes nucleares e as vozes robotizadas com todas as personalizações anteriores. A publicação desta etapa foi autorizada. Os avisos de não publicar nas seções históricas abaixo descrevem etapas anteriores; não impedem esta publicação.

O EXE `EmpireEarthNewHorizons-Setup-2.5.0.exe` tem 35.261.787 bytes e SHA-256 `588d7bd2b3ed6ce58c8730d60cb7ba52172489984bd933051a173e4629d10214`. Inclui 29 patches, 66 arquivos de runtime, os dois modelos e suas texturas, 27 ícones circulares, 220 WAVs no base e 226 no AoC. Os seis WAVs novos são instalados somente no AoC. A DLL permanece `4653d73e7a1d4c604506aaf9dd4e17d454b45fe220b67071206f3689b0cc8dbb`.

Passaram instalação limpa, saltos diretos de 2.0.0/2.1.0/2.2.0/2.3.0/2.4.0, retorno exato, nova atualização, desinstalação aos originais e recuperação de interrupção. O pacote instalou os jogos usados nos testes nativos de áudios, eras, controles e ambulâncias, sem copiar componentes do mod por fora. Evidências em [resumo da 2.5.0](reports/windows-setup-2.5.0-completion.json). Os comprovantes da 2.4.0 foram preservados com nomes versionados; `setup/compatibility/2.4.0.json` mantém o manifesto anterior.

A limitação do míssil 750 permanece explícita no capítulo 25 e nas notas: atributos conferidos, voo/impacto pela sequência normal ainda não demonstrados. A autorização de publicação inclui o conjunto apresentado com essa limitação; não converter as tentativas artificiais em aprovação. Multiplayer, campanhas longas e migração das tecnologias novas para saves anteriores também não estão demonstrados.

Release [setup-v2.5.0](https://github.com/Vilburgot/empire-earth-new-horizons/releases/tag/setup-v2.5.0), código `8404a98c44b1d719448e247b240dbff719f708cd`. Os quatro assets foram baixados sem autenticação e comparados byte a byte aos locais; recibo em [reports/windows-setup-release.json](reports/windows-setup-release.json). Releases futuras continuam completas, cumulativas e offline, incluindo instalação limpa e todos os saltos diretos suportados. Depois da publicação da release, a capa foi criada com image_gen e colocada no topo do README. Usa o texto New Horizon conforme a referência escolhida para a arte, sem renomear novamente o projeto. PNG em docs/assets/new-horizon-cover.png; prompt e registro em docs/assets/new-horizon-cover-prompt.txt e reports/new-horizon-cover.json. É uma ilustração de apresentação; o README aponta para as imagens reais do jogo no capítulo 25. Nenhum modelo ou arquivo do jogo foi alterado nessa etapa.

Os registros seguintes são históricos.

# Estado local: ambulâncias, mísseis e vozes robotizadas

Etapa aplicada em 14/12/2026, sobre a versão pública 2.4.0. Não houve commit, push, release nem novo instalador. A instalação local usa a DLL `4653d73e7a1d4c604506aaf9dd4e17d454b45fe220b67071206f3689b0cc8dbb`, com as personalizações anteriores preservadas. Backup: `backup-new-horizons-medical-20261214-223538`, com script de restauração protegido por hashes e testado separadamente.

Leia o [capítulo 25](docs/25-ambulancias-misseis-e-vozes-robotizadas.md), os [relatórios](reports/local-medical-update) e as [fontes correspondentes](archive/source/new-horizons-medical-7e6164b/README.md). Ambulance é a unidade 630, produzida no Hospital 62 desde WW1, por 500 de ouro e 800 de ferro. Dois modelos, troca automática na Era Digital e tratamento nativo somente após dois segundos parada. Mísseis com raio 7,0 e velocidade/aceleração 20% maiores. AoC com três falas robotizadas masculinas e três femininas para cidadãos Nano/Space.

Produção, bloqueio antes de WW1, custo, cura parada/movimento, sobreposição com hospital, troca de gráfico, save/reload e eras futuras passaram nos dois jogos. O raio e a intensidade de tratamento carregados do save coincidem com o hospital. O ICBM 225 passou pela comparação nativa de impacto contra a configuração antiga. O segundo míssil, 750, teve os atributos conferidos, mas o roteiro de lançamento de um projétil criado separadamente não conseguiu reproduzir seu voo: testar a sequência normal pela interface antes de uma publicação. Não apresentar esse roteiro como aprovado.

O manifesto ativo e os verificadores distinguem 1185/1313 registros de som e os seis WAVs adicionais somente no AoC. Os 220 arquivos anteriores continuam presentes; os 16 antigos dos perfis futuros ficam armazenados para retorno, mas os dois perfis sorteiam apenas três variantes novas por sexo. O instalador público continua congelado em 2.4.0. Uma release futura deve reconstruir um pacote completo e cumulativo, com instalação limpa e saltos diretos de todas as versões suportadas, conforme AGENTS.md. Não reaplicar o EXE 2.4.0 sobre este desenvolvimento local.

As seções seguintes são históricas.

# Empire Earth: New Horizons 2.4.0 publicada

Em 14/12/2026, o nome público passou a ser **Empire Earth: New Horizons**. A instalação local foi atualizada para Age of AI `7e6164b6742c54399492eba0bfa12d35f53ae24a` com todas as extensões existentes. DLL SHA-256 `ec98d3f5336b87b98a20df9f188ab056681ff2da938fa536c70c2b424c7a3a3e`, nas três pastas da coleção. Backup `backup-new-horizons-20261214-171333`. Animais adicionais são pesquisa para o futuro e não entram nesta etapa.

Build completo, interface circular, 12 quadros seguidos, políticas, 14/15 épocas, saves anteriores e mineração/entrega/combate/cotas passaram nos dois jogos. São 4.344/4.306 verificações nativas. A instalação real tem zero divergências no snapshot e zero erros de configuração; executáveis, bancos, mapas e 220 áudios por jogo foram preservados. Os novos blocos de diplomacia e g_gold_policy coexistem; não reintroduzir g_tr_pay, removido pelo upstream.

Leia [o capítulo 24](docs/24-new-horizons-e-atualizacao-ageofai.md), [o relatório final](reports/new-horizons-7e6164b/completion.json) e [as fontes/patch](archive/source/new-horizons-7e6164b/README.md). A árvore operacional é `work/ageofai-update-7e6164b`; a anterior 772db66 continua preservada. Scripts operacionais ficam em work e cópias documentais em archive/scripts/new-horizons-7e6164b. Ao reproduzi-los, usar cópias isoladas legítimas e os caminhos de fixture documentados; não apontar testes destrutivos para a instalação em uso.

O instalador completo **2.4.0** foi gerado como `EmpireEarthNewHorizons-Setup-2.4.0.exe`, com 32.519.590 bytes e SHA-256 `100d2d33f42b6754f0e9f6cf50c00612f1001d1e8bdec514a281c39246c677e9`. Inclui 27 patches, 61 arquivos de runtime, 27 ícones e 220 falas. A matriz passou: instalação limpa, saltos diretos 2.0/2.1/2.2/2.3, retorno exato, nova atualização, recuperação e desinstalação. Áudios, 14/15 épocas e controles instalados pelo EXE foram testados nos dois jogos. Os registros anteriores foram preservados como reports/windows-setup-2.3.0-*.json e setup/compatibility/2.3.0.json; não atribuir seus resultados ao novo EXE.

Release pública [setup-v2.4.0](https://github.com/Vilburgot/empire-earth-new-horizons/releases/tag/setup-v2.4.0), código `933b7c16900de868d05cdff8192ea9a02319bf8b`. Os quatro arquivos públicos — EXE, fontes correspondentes, guia e SHA256SUMS — foram baixados sem autenticação e comparados byte a byte aos locais. Comprovante em [reports/windows-setup-release.json](reports/windows-setup-release.json). A instalação local já contém a integração; não reaplicar instaladores anteriores sobre ela.

O repositório foi renomeado para [Vilburgot/empire-earth-new-horizons](https://github.com/Vilburgot/empire-earth-new-horizons), com redirecionamento do endereço antigo e origin local atualizado. Os seis registros de release e os identificadores, tamanhos e digests dos assets foram preservados; comprovante em reports/repository-rename.json. Nomes de assets antigos e `.ee-gold-customizations` permanecem para compatibilidade. Textos novos usam New Horizons e humanizer; sempre atualizar o guia de funções, justificando finalidade, uso e efeito na jogabilidade. Os registros abaixo são históricos.

---

# Versão 2.3.0: publicada

A publicação dos controles circulares foi autorizada em 14/12/2026. A DLL permanece 9e791a9aff58c5e321045b96f083401a5370a20d60075fa0b1c65115815f6938. O instalador inclui os 27 SSTs, 61 arquivos de runtime, 27 patches e 220 falas. Os geradores dos ícones acompanham as fontes correspondentes.

O EXE 2.3.0 tem 31.961.672 bytes e SHA-256 `d9f1ae377b57791556d44e185a17c79aa2f353e4d40d9f0ab09871f367286b88`. Passaram instalação limpa, atualização direta de 2.0.0/2.1.0/2.2.0, retorno exato, nova atualização, desinstalação e recuperação de interrupção. A interface instalada pelo próprio EXE foi testada nos dois jogos, sem copiar componentes por fora: cliques, ajuda e 12 quadros consecutivos com os ícones visíveis. Os relatórios em reports/windows-setup-* registram o mesmo hash do EXE.

Release pública [setup-v2.3.0](https://github.com/Vilburgot/empire-earth-new-horizons/releases/tag/setup-v2.3.0), código `c8b5e0bde8909a0a20e2ccd12f160bc6ac8e2fa4`. Os quatro arquivos — instalador, fontes correspondentes, guia e SHA256SUMS — foram baixados sem autenticação e comparados byte a byte aos arquivos locais. Comprovante em [reports/windows-setup-release.json](reports/windows-setup-release.json). O registro da versão 2.2.0 foi preservado em reports/windows-setup-2.2.0-release.json.

Os registros abaixo descrevem o desenvolvimento e a decisão anterior de manter as mudanças locais. Essa restrição foi substituída pela autorização de publicação atual.

---

# Estado local: controles circulares concluídos, sem publicação

Conferência final concluída: as alterações da outra IA foram efetivas. Os dois ícones passaram por 12 quadros consecutivos por jogo, mineração com carga visível, construção e nova regressão de políticas/saves/épocas. O patch arquivado reproduz as fontes atuais; a instalação confere 90 arquivos e 220 áudios. O script de restauração foi corrigido para calcular SHA-256 com .NET e passou por testes isolados de proteção, retorno completo e repetição. Relatório: [completion-audit.json](reports/local-circular-initiative/completion-audit.json). Não houve nova alteração da DLL, commit ou publicação nesta revisão.

14/12/2026. Initiative e Search Range saíram do painel de atributos e passaram para medalhões acima e à direita de Stop, nas posições nativas 327 e 325. Ícones originais, estados ON/OFF/MIX e cinco alcances; descrições na barra de ajuda. A DLL foi aplicada à instalação real nos dois jogos após a validação em cópias isoladas.

DLL final: `9e791a9aff58c5e321045b96f083401a5370a20d60075fa0b1c65115815f6938` (inclui `ui_control_set_always_dirty` para manter os medalhões visíveis sobre o viewport 3D em todos os quadros). Backup: `backup-circular-initiative-20261214-092455`. O manifesto ativo tem 90 arquivos e um campo local_development; o snapshot anterior está em reports/local-circular-initiative/installation-manifest-before.json.

Leia primeiro o [capítulo 22](docs/22-controles-circulares-locais.md), os [resultados da interface](reports/local-circular-initiative/native-ui-tests.json) e o [registro de instalação](reports/local-circular-initiative/installation.json). Fontes e patch em archive/source/circular-initiative; arte em assets/ui/citizen-initiative. As cópias operacionais dos scripts ficam em WORKSPACE/work. O documento CONTINUAR-AQUI.md, na raiz do workspace, reúne os caminhos para a próxima IA.

Os dois jogos passaram nos cliques, ajuda dinâmica, cinco alcances, seleção mista e construção por BuildRepair. A regressão também passou por ociosidade, coleta manual, fronteira real de alcance, saves e todas as 14/15 épocas. Inspeção visual em 800×600 e 1920×1080. As demais personalizações e 220 falas foram preservadas.

**Parar nesta etapa. Não fazer commit, push ou release.** A publicação deve esperar a série de melhorias e uma nova autorização. HEAD continua em 9078117, e a release pública permanece 2.2.0. O builder atual ainda precisa incluir os 27 SSTs antes de gerar um instalador para esta mudança. Não reaplicar instaladores antigos sobre os arquivos locais em desenvolvimento.

Abaixo fica o estado publicado e o histórico. Avisos antigos de tarefas pendentes ou publicação não substituem este registro.

---

# Estado atual: 2.2.0, Initiative e Search Range

A DLL da 2.2.0 tem SHA-256 2dfd247dbfd33dabd204beaf58f568b16edb5ee7e7f161f6e84c3430fbc96e6f. Cada cidadão homem tem os botões Initiative e Search Range no painel, com padrão ON / 20% e faixas de 10, 15, 20, 30 e 40%. A interface acompanha a escala do jogo e aceita seleção múltipla. As preferências são salvas em g_gold_policy. Os relatórios initiative-native-ee/aoc cobrem gravação e carregamento de saves e as 14/15 épocas. Bancos e EXEs foram preservados. Fontes em archive/source/gold-initiative, documentação no capítulo 21 e backup local em reports/initiative-installation.json.

Release pública [setup-v2.2.0](https://github.com/Vilburgot/empire-earth-new-horizons/releases/tag/setup-v2.2.0), código 98067f9. EXE de 30.749.402 bytes, SHA-256 532ef8d4b41c85e196ab2e2e7e7328954314ed921875fd69c6ba5f623b4e82af. Quatro assets públicos baixados e comparados byte a byte. Migração real 2.1.0 → 2.2.0, rollback, re-update, desinstalação e recuperação de interrupção aprovados. Comprovante em reports/windows-setup-release.json; README público conferido contra o blob do commit publicado.

Política permanente para todas as releases futuras: instalador completo e cumulativo, instalação limpa ou atualização direta das versões gerenciadas suportadas, sem intermediárias. Atualizações continuam manuais pelo GitHub. Regras em AGENTS.md, CONTRIBUTING.md e docs/20-atualizacoes-manuais.md.

As seções abaixo são históricas.

---

## Histórico: 2.1.0, atualização manual

Release publicada: setup-v2.1.0, código dbe33c7. EXE 30.689.475 bytes, SHA-256 4046d8e8133535f831b36809639edcd334ce62d58dbf66b2cae4afd9f338bb5a. Os quatro assets foram baixados e comparados aos locais. GitHub reconhece GPL-3.0; forks/issues habilitados. Comprovante em reports/windows-setup-release.json.

Instalador com estado no formato 2 em setup/maintenance.py; migra registros da 2.0.0, mantém os backups originais, salva snapshots por update, preserva preferências INI e permite rollback/recover explícitos. Sem consultas de versão ou downloads automáticos. Versão centralizada em setup/version.py. Manifesto anterior em setup/compatibility/2.0.0.json.

O README passou a apresentar o projeto sem relatos de conversa. GPL-3.0 na raiz; NOTICE preserva licenças/recursos de terceiros, CONTRIBUTING orienta forks e contribuições. A seção de licença fecha a apresentação. Capítulo 20 e INSTALL descrevem o novo fluxo. Relatórios 2.0 preservados com nome versionado. Build/testes/release atuais devem coincidir em SHA-256.

As seções abaixo são registros históricos e não substituem o estado atual.

---

## Histórico: instalador Windows 2.0.0

Publicação concluída: release setup-v2.0.0, código-base 9218c13. EXE 30.596.410 bytes, SHA-256 90b166b71d3dc6cc2b66ae4f38963ce32c75a574838996814981e9269b721482. Os quatro assets foram baixados novamente e comparados byte a byte. Comprovante: reports/windows-setup-release.json.

Em 13/12/2026, o instalador para o jogo vanilla passou a ter um EXE próprio. A implementação fica em setup/launcher.py e setup/engine.py e usa os leitores delta/SSA do instalador legado, preservando o snapshot 1.1.0. Build por tools/build_windows_setup.py. Testes por tests/test_windows_setup_integration.py.

O EXE inclui Age of AI 772db66 com a DLL de mineração 68ba50..., configurações upstream, ferramentas, 27 deltas, 220 WAVs, licenças e fontes correspondentes. Sem Python/internet no destino. Restrito aos bytes ingleses GOG e Windows de 64 bits. SHA e tamanho finais estão em reports/windows-setup-build.json; os testes devem ter o mesmo SHA. Não reutilizar um relatório de build anterior após recompilar.

O instalador faz backup e restauração em .ee-gold-customizations na raiz selecionada. Valida tudo antes de gravar, protege arquivos desconhecidos e edições posteriores. Pacotes antigos 1.0/1.1 devem ser desinstalados antes; instalações manuais prontas são reconhecidas mas arquivos apenas ignorados não são adotados para desinstalação. O EXE não tem assinatura digital. O jogo atual não foi reinstalado; fixtures isoladas receberam os testes.

O guia INSTALL.md agora descreve o EXE. Capítulo 19 documenta fontes, recuperação, build e limites. Os handoffs abaixo são históricos, incluindo avisos de publicação que foram superados por autorizações posteriores do usuário. A autorização de envio ao GitHub foi dada após o commit d8307f2 e esse commit, com 6ced707, já está em origin/main.

---

## Histórico: 80 novas falas de cidadãos

Registro de 13/12/2026, quando as falas estavam prontas para commit local e ainda não havia push ou release. Naquele momento, origin/main estava em 57bc4b8. A publicação ocorreu depois, conforme o estado atual no início deste arquivo.

- Instalados 80 WAVs adicionais nas duas versões, total 220. Dez perfis com oito falas: dc0/nc0 em latim aproximado (épocas 0–2), dc1..3/nc1..3 em inglês, dc4/nc4 nas épocas 13–14 do AoC. Os perfis ingleses anteriores preservam cinco variantes além das oito novas.
- 64 falas inglesas geradas com Chatterbox Nano; 16 latinas com eSpeak NG Latin e conversão Chatterbox S3Gen. Referências originais/modelos ficam fora do Git. ASR latino é diagnóstico; não alegar revisão auditiva ou pronúncia histórica certificada.
- dbsounds: 1185/1307; somente oito campos de sons dos objetos 32/480 por jogo; efeitos de época 8/16 nos respectivos bancos. Seletor .eevox: 223 B, 32 grupos, 341 associações; último argumento não é um identificador de unidade. EXE base b5e60e572ff0c703941306203e0f8bce98be88a838da91539cc7501f5b2d108a; AoC 36ef3af81aa677429d5a7aab1d6f068ee8fdd91b58957e63aebf632d6a0e713e.
- DLL de mineração inalterada: 68ba50c2bd12ee487487902d28e04d9b1ab78b8803cc0e750f95ff9f5de88dfb. Preservadas as demais personalizações. Snapshot atualizado para 36 arquivos.
- Testes: 12.987 casos de seletor por jogo; 220 amostras distintas carregadas; 14/15 épocas verificadas; 4.332/4.295 verificações nativas; encerramento com código 0; saves intactos. Não houve reprodução de áudio/alteração de volume no teste nativo.
- Backup: backup-citizen-voices-80-20261213-222641 na raiz do jogo, 168 entradas. Script operacional em outputs/vozes-aldeoes/Restaurar-antes-vozes-aldeoes-80.ps1; cópia arquivada parametrizada. Retorna exatamente à etapa 6ced707, removendo os novos arquivos quando não existiam.
- Documentação: docs/18-vozes-dos-aldeoes.md; reports/citizen-voices-*; audio/citizens-expansion-manifest.json. Oito deltas sobre a base 6ced707, reconstruídos e verificados. Scripts em archive/scripts/citizen-voices são fontes históricas de desenvolvimento, dependentes do workspace e dos modelos locais; não são instalador portátil.
- ZIP de 80 WAVs somente mídia. O instalador 1.1.0 permanece congelado e não deve ser reaplicado nesta instalação. Publicação remota e pacote universal futuro dependem de nova autorização/validação.

---

## Histórico: mineração animada, Advanced Mining 16 e recuperação

Registro do Codex de 13/12/2026. A implementação substituiu o estado técnico descrito pelo Antigravity, preservado abaixo. As restrições de publicação deste registro valiam naquela etapa. **Não publicar, não fazer commit/push/release sem ordem explícita do usuário.** O usuário confirmou o funcionamento e autorizou o commit local de todas as mudanças. A publicação remota continua sem autorização; origin/main permanece em 57bc4b8. Consulte git log -1 para o commit local.

- **Concluído no jogo instalado:** animação nativa de mineração e transporte do Rock Thrower nas duas versões, mantendo combate; 12 coletores normais e 16 com Advanced Mining no AoC; recuperação de mineração parada por 12 segundos; coleta automática para homens ID 32 ociosos por 30 segundos, em raio de 20% do lado do mapa. Mulheres e Rock Throwers não recebem atribuição automática.
- **Implementação:** DLL local do Age of AI estendida a partir de 772db66. SHA-256 instalado nas três pastas: 68ba50c2bd12ee487487902d28e04d9b1ab78b8803cc0e750f95ff9f5de88dfb. Arquivos novos dll/game/api/gold_mining.c e dll/engine/gold_mining.c; chamadas e cotas ajustadas em eeaimod.c, api.c, control.c, sites.c e work.c. Os fontes e o patch revisável estão em archive/source/gold-mining/. Não substituir a DLL por uma oficial sem reconstruir esta extensão.
- **Bancos:** dbgraphics.dat solto nos dois jogos, gráfico 509 completado com animações auxiliares do cidadão 54; dbcivpowers.dat AoC com Set amount 16. dbobjects.dat permaneceu igual ao recebido. Tentativas de aumentar a área das minas foram revertidas; a solução modifica em memória o peso das posições diagonais em 0x6237F6 somente para minerais e cota 16+, conferindo os bytes originais. Nenhum EXE foi alterado.
- **Testado na DLL otimizada final:** build.sh completo; 4332/4295 verificações nativas; mineração animada, transporte de 10, entrega, combate com dano, retomada de ordem parada, cota 12 e cota 16 pelo caminho nativo do bônus; 625 casos do gancho x86 em Unicorn. Partidas adicionais com 250 cidadãos encerraram normalmente, sem ultrapassar 12 trabalhadores por mina sem bônus. Saves usados como entrada preservados.
- **Documentação principal:** docs/17-mineracao-animada-e-recuperacao.md, relatórios gold-mining-*.json e manifesto atual de 35 arquivos. tools/verify_installation.py exige Advanced Mining 16. README foi corrigido de uma dupla codificação de caracteres herdada.
- **Retorno:** backup-mining-animation-recovery-20261213-172130 na raiz do jogo, com state.json. Script operacional em outputs/Restaurar-antes-mineracao-animacao.ps1; arquivo parametrizado em archive/restoration/. Restaura a etapa recebida: Rock Thrower coletor sem animação e Advanced Mining 12. Executar com o jogo fechado.
- **Aceitação e pendências:** o usuário confirmou que deu tudo certo e autorizou o commit local. Permanecem observação prolongada em suas partidas/saves; não alegar teste de multiplayer ou campanhas completas. Rock Thrower ainda pode aceitar comida/madeira com taxa zero, limitação herdada. Automação não resolve impossibilidade física de acesso ou mina sem vaga/recurso.
- **Pacote:** o ZIP local 1.1.0 continua sendo o da etapa 15; não contém Rock Thrower nem esta DLL. O instalador recusa a nova DLL porque seu manifesto é daquela etapa; isso não indica defeito no jogo atual. Não executar rebuild_addon_1_1_0.py cegamente: uma distribuição futura precisa incorporar a DLL estendida, novos deltas de gráficos, compatibilidade, fontes/licenças e testes de instalação/retorno. Na data desse registro, a etapa ainda não havia sido enviada ao GitHub.

---

## Handoff histórico do Antigravity — estado anterior, superado nos pontos acima

# HANDOFF — estado do projeto e próximos passos (para outra IA/pessoa)

Atualizado em 13/12/2026 16:05 (UTC−3). Escrito pelo Antigravity, que continuava o trabalho do Codex. Leia este arquivo inteiro antes de mexer em qualquer coisa.

## 0. Regras do usuário (Vilburgot)

1. **Nunca publicar no GitHub sem ordem explícita** ("publique"). Todo o trabalho desta sessão é só local. O repositório remoto é `Vilburgot/empire-earth-gold-customizations`; a última publicação é o commit `57bc4b8` (release `addon-v1.0.0`).
2. **Documentar tudo** (capítulos em `docs/`, `CHANGELOG.md`, relatórios em `reports/`, scripts em `archive/scripts/`) e **sempre criar backup + script de restauração antes de alterar o jogo**.
3. Idioma: português do Brasil. Respostas curtas e diretas.
4. Seja honesto sobre o que foi provado e o que não foi (o repositório separa evidência em `docs/09-validacao.md`).

## 1. Onde está tudo

| O quê | Caminho |
|---|---|
| Jogo instalado (GOG) | `C:\Games\GOG\Empire Earth Gold\` (pastas `Empire Earth` e `Empire Earth - The Art of Conquest`) |
| Workspace do Codex | `${WORKSPACE}\` (`work/` = scripts e ferramentas; `outputs/` = resultados e repositório) |
| Repositório de documentação (git local) | `outputs\empire-earth-gold-customizations\` |
| Histórico de conversa | Mantido localmente pelo usuário; não incluído no repositório. |
| Código-fonte do Age of AI 0.3-dev (commit 772db66) | `work\ageofai-update-772db66\` (leia `docs\engine-notes.md`, ótimo mapa do motor) |
| Esquemas dos bancos `.dat` | `work\ageofai-source\local\games\ee\dats` (base) e `work\dats-aoc` (AoC) |
| Leitor de bancos | `work\ageofai-source\scripts\re\dat_read.py` (`dat_read.DATS = <pasta dats>`; `dat_read.read(path,'dbobjects')`, `dat_read.layout(nome)`) |
| Leitor de SSA (data.ssa) | `work\ageofai-source\scripts\re\cem_export.py` (`read_archive`, `read_file`) |
| Capstone/pefile (disassembly) | `work\python-libs` (`sys.path.insert(0, ...)`) |
| Python com `bsdiff4` | `work\voice-env\Scripts\python.exe` (o `py -3` normal NÃO tem bsdiff4) |

Ambiente: Windows, PowerShell 5.1 (sem `&&`, sem `grep`). Para scripts Python longos use here-string `@'...'@ | py -3 -` ou grave em `work/`.

## 2. Estado do jogo e do repositório

- Age of AI **0.3-dev** (build local do commit 772db66) instalado nas duas versões; EXEs personalizados (seções `.eevox`, e `.eud` no AoC) e LAA.
- Recursos entregues antes desta sessão (docs 01–14): 250 cidadãos iniciais, 1.000 pontos, Cargo Truck/Staff Car na Siege Factory, Elite Units Department (AoC), sede única, 140 vozes, instalador 1.0.0 (publicado).
- **Sessão atual (tudo local, não publicado):**
  1. **Limite de 12 aldeões por mina** — doc `docs/15-limite-12-aldeoes-por-mina.md`. Concluído e validado no motor. Pacote local `packages/empire-earth-gold-customizations-addon-1.1.0.zip` (24 patches, instalador testado) **contém só esta etapa**.
  2. **Rock Thrower minerador** — doc `docs/16-rock-thrower-minerador.md`. **Coleta funciona (confirmado pelo usuário)**, mas **falta a animação de mineração** (ver seção 3). Pacote 1.1.0 **não** inclui esta etapa.
- `git status` no repositório: muitas modificações não commitadas (de propósito). Não faça commit/push sem ordem.
- `tools/verify_installation.py` reporta divergência em `dbobjects.dat` das duas versões: esperado, o manifesto `reports/installation-manifest.json` ainda é o da etapa 1. Atualize-o (script `work/rebuild_addon_1_1_0.py` faz isso) depois que o Rock Thrower estiver fechado.
- `tools/verify_repository.py` passa.

### Backups e restauração (todos em `C:\Games\GOG\Empire Earth Gold\`)

| Etapa | Pasta de backup | Script de restauração (em `outputs\`) |
|---|---|---|
| 12 por mina | `backup-limite-minas-12-20261213-153414` | `Restaurar-limite-minas-6.ps1` |
| Rock Thrower | `backup-rock-thrower-miner-20261213-155510` | `Restaurar-antes-do-Rock-Thrower-minerador.ps1` |
| Atualização 0.3-dev | `backup-update-0.3-dev-20261213-132651` | `Restaurar-antes-da-atualizacao-0.3.ps1` |

Restaurar uma etapa antiga com EXE de etapa antiga perde patches posteriores (ver `docs/10-restauracao.md`). Feche o jogo antes.

## 3. TAREFA EM ABERTO: animação do Rock Thrower ao minerar

**Sintoma (relato do usuário):** a coleta funciona e a carga é 10, mas ao minerar a unidade fica parada diante da mina, sem animação, e sai quando junta 10.

### O que já foi feito (dbobjects.dat, objeto ID 170, `Inf01 - Rock Thrower`, base e AoC)

`Unit type 5→6` (classe cidadão), `TAI Script "Land Patrolling"→"Citizen"`, `Stone/Gold/Iron gather rate = 7500/4500/4500`, `Carry capacity 0→10`. Script: `work/update_rock_thrower_miner.py`. Relatório: `reports/rock-thrower-miner.json`.

### Causa provável (engenharia reversa já feita)

O motor seleciona a animação por índice de "slot" no registro gráfico do objeto (`dbgraphics.dat`, link `dbgraphics.dat:0` do objeto; Rock Thrower = gráfico **509**, Citizen = **54**, Engineer = **122**):

- `SetAnimation` = `0x5EFD6D` (EE) / `0x5FE02A` (AoC), assinatura `(slot, frame=-1, flag)`. Lê, por slot, o modelo em `gfx+0x234[slot]` (EE; AoC +0x244), o primeiro quadro em `+0x350` (AoC +0x360), o último em `+0x388` (AoC +0x398), tempo por quadro `+0x3C0`, quadro do golpe `+0x3F8`. Slot sem modelo = nada anima.
- Slots usados na coleta (de `EEUGGather`, rotina `0x61029e` / `0x611860`):
  - **9** = minerar (recursos tipo 4/5/6: pedra/ouro/ferro)
  - **3** = cortar madeira; **6** = campo/fazenda; **0xA** = andar sem carga e colher forragem; **0xB** = andar carregando (usado quando `carga > 0` para classes 5/6)
  - 7/8 = parado, **0xD** = andar, 4 = atacar, 2 = carregar.
- O registro gráfico do Rock Thrower ("Rock Thrower-paleo", modelo `models\men_stonethrower_01`) só define andar/parar/atacar. O do Citizen define vários modelos (`men_citizenone_01`, `citizentwo`, `citizenfour`...) com texturas `men_citizen*_01T`, incluindo mineração/corte/carregar. Por isso o slot 9 do Rock Thrower está vazio.
- Anotação: o `x10 Engineer` (ID 27, tipo 6) também tem poucos slots; não foi verificado se ele anima ao coletar.

### Opções para corrigir (da mais limpa à mais simples)

**A (recomendada): completar o registro gráfico 509 com os slots 9, 0xA, 0xB (e 3 se quiser) copiados do Citizen (gráfico 54).**
  - O visual ao minerar passa a ser o modelo de cidadão paleolítico (modelo/textura diferentes do atirador). Aceitável; documente.
  - Obstáculo: o formato binário de um registro de `dbgraphics.dat` **ainda não foi decodificado**. Dados disponíveis: no `data.ssa` da base, `db\dbgraphics.dat` tem 803.195 bytes, contador 858; registros começam com o nome (ex.: `Citizen Paleo` em 50.442, `Engineer` em 114.515, `Rock Thrower-paleo` em 473.331, offsets no arquivo base), seguidos de pares caminho de modelo / textura em strings com prefixo de tamanho e uma tabela de inteiros por slot (primeiro quadro, último, ms/quadro, quadro de golpe). A leitura de strings já foi feita; falta a estrutura numérica.
  - Como decodificar: (1) baixar o esquema do DB Editor da comunidade (`https://github.com/EE-modders/Empire-Earth---DB-Editor`, procure o esquema de `dbgraphics`); (2) ou ler o carregador do registro no EXE: função em `0x4d1f6a` (EE) copia campos do registro (`+0x7c→+0x350`, `+0x80→+0x388`, `+0x84→+0x3c0`...) e `dmg_model_acquire` `0x4D29BC` (AoC `0x4D85ED`) carrega os modelos; (3) comparar byte a byte os registros 54 e 509 para achar o layout por slot.
  - Entrega: gravar um `Data/db/dbgraphics.dat` solto em cada jogo (o motor aceita bancos soltos; os outros `.dat` já são assim). **Cuidado:** o AoC herda recursos do jogo base; o `dbgraphics.dat` de cada jogo vem do `data.ssa` respectivo (o instalador trata `source: archive`, ver `installer/install.py`). Faça backup.

**B (rápida, sem decodificar o banco): patch no EXE para usar uma animação existente.** Em `SetAnimation`, quando o modelo do slot pedido for nulo, cair para o slot 0xD (andar) ou 7 (parado). A unidade aparece "andando no lugar" ou parada, mas ao menos visível/animada. Exige código novo na seção `.eevox` (EE `VA 0xA82000`, AoC `0xA7C000`; há espaço depois de `+0x1188`; no AoC também `.eud`). Siga o padrão dos ganchos documentados em `docs/08-arquitetura-tecnica.md`. Menos bonito, mais invasivo.

**C: trocar o gráfico do objeto 170 (campo `dbgraphics.dat:0`) pelo do Citizen (54).** Resolve a animação mas troca o visual do soldado inteiro (e some a animação de arremesso). Só como último recurso.

### Efeitos colaterais conhecidos do Rock Thrower (já documentados em `docs/16`)

- Aceita ordem de coletar madeira/comida (taxa 0, rende nada). Correção ideal: gancho em `CanGather` (`0x616255` EE; AoC bytes em `0x628D50`) recusando tipos 2/3 para este objeto.
- Pode mostrar botões de cidadão no menu.
- A IA do Age of AI não o usa como minerador (papéis por ID).

### Como validar (testes disponíveis)

- Teste nativo "headless": `work/test_rock_thrower_miner.py` (cria 5 unidades 170 e fecha com código 0; **não ordena coleta**, não prova animação). Modelo de uso do pipe de controle: `work/test_mine_limit_native.py` (comandos `status`, `minecheck`, `foodcheck`, `spawn P tipo x y n`, `count P`, `units P`).
- Animação só se vê em partida real: peça ao usuário para testar (criar Rock Throwers na Idade da Pedra, clicar com o botão direito numa mina). Não há comando de teste que ordene `EEUGGather`; criar um exigiria recompilar a DLL (toolchain em `work/toolchains`, `build.sh` do projeto).

## 4. Depois que a animação estiver resolvida

1. Rodar `work/update_...` / novos scripts, validar no jogo com o usuário.
2. Regenerar o pacote: `.\work\voice-env\Scripts\python.exe work/rebuild_addon_1_1_0.py` (reconstrói os 24 deltas a partir dos arquivos atuais do jogo, roda a suíte de instalação/desinstalação, regera ZIP e `reports/installation-manifest.json`). Se o `dbgraphics.dat` solto virar arquivo novo, o número de patches muda (hoje a asserção exige 24 e `verify_repository.py` também) — ajuste ambos conscientemente e atualize `docs/14-instalador-distribuivel.md`. Considere subir a versão para `1.2.0` (o script ainda diz 1.1.0).
3. Atualizar `docs/16-rock-thrower-minerador.md`, `docs/09-validacao.md` (linha do Rock Thrower), `CHANGELOG.md`, `INSTALL.md`, `README.md`.
4. Rodar `py -3 tools\verify_repository.py` e `py -3 tools\verify_installation.py --game-root "C:\Games\GOG\Empire Earth Gold"` (deve dar 0 divergências após regerar o manifesto).
5. **Perguntar ao usuário** antes de commit/push/release.

## 5. Armadilhas aprendidas

- Os EXEs usados no jogo são versões já patchadas (menu de 250, vozes etc.). Nunca regrave um EXE a partir de uma cópia antiga sem checar `docs/10-restauracao.md`.
- Offsets de `dbworld.dat`: `4 + índice*28 + 16` (limite de coletores índice 22 = offset 636; orçamento índice 76 = offset 2148). `dbcivpowers.dat`: linhas de 152 bytes (Advanced Mining índice 9, `Set amount` offset 1492).
- Em `dbobjects.dat`, o campo `Unit type` (+0x4B4 no EXE base, +0x1B8 no AoC) decide a classe C++; 6 = cidadão (`EEUCLandCitizen`/`EEUCBasicCitizen`), 5 = soldado terrestre, 22 = barco pesqueiro.
- `dat_read` não tem esquema para `dbgraphics` (não existe `dbgraphics.dats`).
- O jogo precisa estar fechado para substituir EXEs/DLLs; testes headless abrem e fecham o jogo sozinhos (limite de 120 s).
- O comando `tinfo` do pipe de teste espera jogador, não tipo; use `count`.
- Resultados anteriores e a conversa do Codex estão no histórico em `.codex\sessions`; o `docs/01-historico.md` resume as decisões.

## 6. Resumo em uma frase

Rock Thrower já coleta pedra/ouro/ferro (carga 10) mas não anima ao minerar porque seu registro em `dbgraphics.dat` não tem os slots 9/0xA/0xB; o próximo passo é decodificar esse registro e copiar os slots do Citizen (ou aplicar um fallback no EXE), validar com o usuário, regenerar o pacote local e só então perguntar sobre publicar.
