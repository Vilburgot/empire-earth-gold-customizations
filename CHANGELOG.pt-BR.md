# Registro de mudanças

[English](CHANGELOG.md) | **Português (Brasil)**

As entradas seguem a ordem de desenvolvimento. As indicações de trabalho local ou publicação pendente descrevem o estado de cada etapa na data registrada; o instalador atual reúne as mudanças já publicadas.

## 2026-12-18 — 2.6.0: Age of AI 00166b37 e documentação bilíngue

- Documentação completa em inglês e português brasileiro, com inglês como entrada e links de idioma, incluindo capítulos técnicos, históricos e instalação.
- Integra a atualização local validada do Age of AI descrita abaixo. O instalador continua completo, cumulativo, offline e baixado manualmente, com atualização direta das versões gerenciadas suportadas.
- Mantém a capa, ambulâncias, mineração, controles, veículos, unidades de elite e áudios completos. [Jogabilidade](docs/23-guia-de-funcoes-e-jogabilidade.md) e [detalhes da atualização](docs/26-atualizacao-ageofai-00166b37.md).

## 2026-12-18 — atualização local do Age of AI para 00166b37 (sem publicação)

- Base do Age of AI atualizada de `7e6164b` para `00166b37` (16 commits da 0.3 em desenvolvimento): primeiro contato diplomático antes de propostas ou tratados (`first_contact=1`), comércio de recursos calculado pelo estoque e pelas necessidades da IA com ofertas próprias de troca, prazo de 5 minutos e motivos específicos ao encerrar convites de aliança, confiança condicionada a inimigo em comum, saída pacífica de alianças, perda de opinião para aliados omissos em guerra, ressentimento e rebelião de vassalos, partilha de espólios, teto por categoria de memória e frases clicáveis com taxa explícita (`100 (140)`) na tela opcional de diplomacia.
- Todas as extensões do New Horizons portadas e validadas nos dois jogos (`ageofai.dll` `a35fd15d...`, 67 blocos de persistência incluindo `g_trade`, `g_contact` e `g_gold_policy`): controles circulares em 12 quadros seguidos, políticas de Initiative e Search Range, migração de saves da `7e6164b`, cotas de mineração 12/16, Rock Thrower minerador animado, Ambulance com produção no hospital e troca de modelo na Era Digital, e 220/226 vozes nas 14/15 épocas.
- Aplicada localmente com backup `backup-new-horizons-20261218-145816`, preservação dos `setup.eeai` personalizados, conferência `ageofai_check.exe` sem erros e teste isolado de restauração. Instalador público `2.5.0` preservado até futura autorização de nova release cumulativa. [Detalhes técnicos](docs/26-atualizacao-ageofai-00166b37.md) e [guia de jogabilidade](docs/23-guia-de-funcoes-e-jogabilidade.md).

## 2026-12-14 — 2.5.0: ambulâncias, mísseis e vozes robotizadas

- Ambulance produzida no hospital desde WW1: 500 de ouro, 800 de ferro, sem passageiros, tratamento automático após dois segundos parada. O apoio médico pode acompanhar as tropas, com alcance e pesquisas vinculados ao hospital.
- Dois modelos 3D e ícones próprios. A ambulância militar clássica muda para a versão moderna/futurista ao entrar na Era Digital, inclusive nos veículos já construídos.
- Raio destrutivo dos mísseis nucleares de 3,5 para 7,0, com velocidade e aceleração 20% maiores. A comparação de impacto do ICBM passou nos dois jogos; o voo do míssil especial 750 ainda precisa de conferência pela interface normal.
- Três falas humanas robotizadas por sexo para os cidadãos Nano/Space do AoC, com seis WAVs novos e preservação dos arquivos anteriores para retorno.
- Produção, custo, tratamento, movimento, sobreposição com hospital, troca de modelo, salvamento e eras futuras testados. Backup, restauração protegida, fontes e evidências locais preservados. Instalador completo e cumulativo para instalação limpa ou atualização direta das versões 2.0.0 a 2.4.0. [Funcionamento e limites dos testes](docs/25-ambulancias-misseis-e-vozes-robotizadas.md).

## 2026-12-14 — 2.4.0: New Horizons e Age of AI 7e6164b

- O projeto passa a se chamar Empire Earth: New Horizons. A apresentação, o guia e as fontes da janela do instalador usam o novo nome; links históricos e identificadores de instalação são preservados.
- Age of AI integrado sobre 7e6164b, revisão de desenvolvimento da 0.3: bombardeiros atômicos, escoltas, retirada de feridos, respeito ao território aliado e novas relações diplomáticas. [Funcionamento e impacto na partida](docs/24-new-horizons-e-atualizacao-ageofai.md).
- Preferências individuais dos aldeões mantidas junto dos novos blocos de salvamento do upstream. Fontes e patch reproduzível arquivados.
- Instalador completo 2.4.0 com nome New Horizons, para instalação limpa ou atualização direta de 2.0.0, 2.1.0, 2.2.0 e 2.3.0. Os animais adicionais ficam para uma etapa futura.

## 2026-12-14 — 2.3.0: controles circulares

- Initiative acima de Stop e Search Range à direita, com ícones próprios e descrições na barra de ajuda.
- Estados ON/OFF/MIX e cinco alcances visíveis no botão, sem ocupar o painel de atributos ou sobrepor a carga do cidadão.
- Redesenho contínuo para impedir que o terreno apague os medalhões depois de alguns quadros.
- Instalador completo com os 27 SSTs, fontes e geradores da arte; atualização direta das versões gerenciadas anteriores.
- Interface, construção, mineração com carga, 12 quadros consecutivos por jogo, salvamento e todas as épocas conferidos. [Detalhes](docs/22-controles-circulares-locais.md).

## 2026-12-14 — 2.2.0: Initiative e Search Range

- Dois botões nativos no painel dos cidadãos homens: Initiative ON/OFF, padrão ON, e Search Range 10/15/20/30/40%, padrão 20%.
- Preferências individuais, seleção múltipla e persistência no estado do mod. Mulheres e outros tipos de unidade não são alterados.
- Desligar iniciativa preserva ordens atuais e recuperação de mineração manual. Cotas 12/16 e demais personalizações mantidas.
- Cliques, busca real, fronteira de raio, ociosidade, ordens manuais, save/reload e todas as épocas testados nos dois jogos. [Detalhes](docs/21-initiative-search-range.md).

## 2026-12-13 — 2.1.0: updates manuais e colaboração aberta

- Instalação e atualização no mesmo EXE, sem busca de versões ou downloads em segundo plano; migração de 2.0.0 sem desinstalar.
- Backups originais preservados entre versões, preferências do INI mantidas, retirada de componentes, retorno da versão e diário de recuperação de interrupções.
- Interface com versão instalada/pacote e comandos de retorno/recuperação; versão do build centralizada.
- Apresentação reescrita como projeto comunitário, com guia de contribuição, GPL-3.0 na raiz e avisos de terceiros; licença e liberdade de edição ao fim do README.
- Regressões com deltas reais e testes dos EXEs publicados, instalação limpa, update, retorno e desinstalação. [Contrato técnico](docs/20-atualizacoes-manuais.md).

## 2026-12-13 — instalador Windows completo 2.0.0

- Um único EXE com janela, runtime Python incorporado, Age of AI fixado com extensão Gold,27 patches e220 WAVs; instalação vanilla sem downloads adicionais.
- Conferência antes da escrita, backup transacional, verificação e restauração; proteção de arquivos desconhecidos e edições posteriores.
- Fontes correspondentes completas e licenças incorporadas. O pacote não distribui o jogo original.
- Testes com o EXE empacotado em fixtures separadas e PATH sem Python, falha de escrita simulada e teste nativo dos dois motores. [Detalhes](docs/19-instalador-windows.md).

## 2026-12-13 — 80 falas adicionais para cidadãos, commit local

- Oito falas por perfil masculino e feminino: latim artístico nas três primeiras épocas; inglês nas demais gerações, incluindo Nano/Space do AoC. Total: 220 WAVs sintéticos, contando os 140 anteriores.
- eSpeak NG Latin seguido de conversão Chatterbox S3Gen para as 16 falas antigas; Chatterbox Nano para 64 falas inglesas. Referências originais e modelos permanecem locais.
- Seletor variável com 32 grupos e 341 associações; referências e efeitos de época restritos aos cidadãos 32/480. Preservados combate, mineração, DLL estendida e demais personalizações.
- 12.987 casos de seletor por jogo; 220 amostras carregadas em cada motor; 14 épocas no base e 15 no AoC conferidas. ASR das 64 falas inglesas aprovado; latim registrado como diagnóstico, sem certificação auditiva.
- Oito deltas reconstruídos e verificados, fontes, roteiro, hashes, backup e ZIP dos 80 novos WAVs. Ainda sem push ou release nessa etapa. [Detalhes](docs/18-vozes-dos-aldeoes.md).

## 2026-12-13 — mineração animada e recuperação de trabalhadores, somente local

- Leitura do handoff e preservação das alterações do Antigravity.
- Modelos e quadros auxiliares de trabalho para o Rock Thrower, preservando ataque e movimento normais.
- Advanced Mining em 16; rotina de contagem de vagas do AoC ajustada somente para minerais com essa cota. Minas mantêm tamanho e colisão originais; tentativas de ampliar sua área foram revertidas após falharem nos testes.
- Recuperação de mineração sem progresso por 12 segundos; coleta automática após 30 segundos para aldeões homens, num raio de 20% do lado do mapa.
- Backup, script de retorno, fontes C, patch sobre 772db66 e testes nativos documentados no capítulo 17.
- Funcionamento confirmado pelo usuário; todas as mudanças locais consolidadas em commit autorizado, com as justificativas de design do soldado minerador e do abastecimento local. Ainda sem push, release ou atualização remota nessa etapa.

## 2026-12-13 — Rock Thrower minerador (local, aguardando teste em jogo)

- Objeto 170 passa a `Unit type 6` com script `Citizen`, taxas de pedra/ouro/ferro e carga 10, nas duas versões ([capítulo 16](docs/16-rock-thrower-minerador.md)).
- Backup `backup-rock-thrower-miner-20261213-155510` e script de restauração. Coleta ainda não verificada em partida; pacote 1.1.0 não regenerado.

## 2026-12-13 — limite de 12 aldeões por mina e pacote local 1.1.0

- Limite global `Mining Limit` (`dbworld.dat`, índice 22, offset 636) ampliado de 6 para 12 no jogo base e no AoC, sincronizando motor e `ageofai.dll` (`table_value(0x16)`).
- Poder `Advanced Mining` (`dbcivpowers.dat`, índice 9, ID 47, offset 1492) alinhado de 7 para 12 no AoC para impedir redução do teto ao escolher o bônus.
- Snapshot de backup `backup-limite-minas-12-20261213-153414` e script de restauração testável.
- Validação nativa *headless* nas duas versões confirmando `cap=12` e 12 coletores ativos simultâneos na mesma mina.
- Pacote instalável local e 24 patches diferenciais atualizados para `1.1.0` (ainda sem publicação no GitHub nessa etapa).

## 2026-12-13 — complemento distribuível 1.0.0

- Instalador Python sem dependências externas, atalhos PowerShell e guia para outros usuários.
- 24 patches diferenciais e 140 WAVs completos; os arquivos completos do jogo não são incluídos.
- Age of AI instalado separadamente, com DLL preservada e compatibilidade conferida por hash.
- Simulação, backup, verificação e desinstalação com proteção contra mudanças posteriores.
- Instalação e restauração testadas nas duas versões; 24 resultados idênticos à instalação validada.

## 2026-12-13 — atualização posterior do mod e do Staff Car

- Compilação local da 0.3-dev, commit upstream 772db66; release oficial ainda 0.2.
- Snapshot anterior de 434 arquivos e migração preservando 281 opções de configuração.
- EXEs personalizados e 140 WAVs preservados.
- Staff Car com base 18 e três melhorias até 21.
- Validações nativas e partidas curtas nas duas versões, com 250 cidadãos reais.
- Manifesto atual atualizado e documentação de origem, limites e recuperação no capítulo 13.

## 2026-12-13

- Inventário de 211 unidades e suas vozes.
- 140 falas novas em 28 perfis ingleses.
- Integração na base e AoC, preservando as originais.
- Carga sob demanda, retorno em falha e testes nativos de mídia.
- Publicação da documentação e dos WAVs completos.

## 2026-12-12

- 250 cidadãos nos menus e em seis scripts de mapas originais.
- Verificação de Age of AI 0.2 e esclarecimento do teto x86/LAA.
- Orçamento de 1.000 pontos.
- Cargo Truck e Staff Car na Siege Factory desde WW1.
- Cargo Truck para 12 passageiros.
- Elite Units Department com 100 nós especiais e requisitos por época.
- Correções de atributo, evento, placeholder e prefixo do nome.
- Tower of London e limite de uma sede construível por jogador.

## 2026-12-11

- Posição dos arquivos do mod corrigida nas duas instalações.
- Perfil de desempenho, preferência de GPU e validação inicial.

O [histórico detalhado](docs/01-historico.md) registra as etapas substituídas. Os manifestos e backups locais identificam os snapshots de cada operação.
