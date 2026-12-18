# Matriz de validação e limites

[English](en/09-validacao.md) | **Português (Brasil)**

Os resultados distinguem testes em partida, inspeção de arquivos, emulação e execução no motor real. Cada método confirma uma parte do comportamento; os limites estão indicados junto aos resultados.

| Recurso | Evidência | Limite |
|---|---|---|
| Age of AI e perfil | inicialização, D3D11, personalidades e especificações na etapa inicial | sem benchmark de FPS ou partida longa |
| 100 cidadãos | confirmação do usuário | etapa substituída por 250 |
| 250 cidadãos | assinatura, seis scripts e confirmação `250/2000` no jogo base | gerador próprio do mod continua limitado a 100 |
| 1.000 pontos | banco e interface com 105 gastos + 895 restantes | não seleciona bônus automaticamente |
| Transportes | tecnologias, listas, contadores e confirmação do usuário em WW1 | sem estratégia específica da IA para produzi-los |
| Cargo Truck 12 | campo de capacidade nas duas instalações | regras de embarque e tamanho continuam nativas |
| Elite e unidades | bancos, evento, catálogo e confirmação de funcionamento | catálogo de 100 entradas, não de todo objeto oculto |
| Nome corrigido | classificação dos 60 IDs e confirmação posterior do usuário | específico ao build |
| Sede única | seis casos emulados e gancho final preservado | sem auditoria manual de todos os cenários de captura/criação direta |
| Texto das 140 falas | transcrição de todas; uma segunda verificação | não é revisão humana da atuação |
| Formato dos WAVs | cabeçalhos, duração, hashes e formato | não mede RAM máxima do mixer |
| Sorteio e carga de variantes | emulação nas duas versões, inclusive falhas | não é uma partida longa manual |
| Mídia no motor | 140 objetos e amostras distintas carregadas em cada jogo | confirma leitura, não avaliação auditiva de todas |
| Preservação final | 250, 1000, Cargo 12, modelo e ganchos Elite conferidos | não cobre mods externos aplicados depois |
| 12 aldeões por mina | bancos (`offset 636` e `1492`) e partidas nativas nos dois motores com `cap=12` e `12 gatherers - full` | obstruções adjacentes à mina reduzem vagas físicas daquela mina; teto compartilhado com arbustos |

## Rotina de voz

Os testes emulados cobriram entrada não mapeada, som nulo, original e cinco variantes, limites do vetor, carga uma vez por mídia e retorno ao original quando a carga falha. Registradores relevantes foram conferidos.

O teste real abriu uma instância de cada versão e acionou seu carregador para os 140 sons. O jogo base apresentou 1.105 registros; AoC, 1.227. Cada um carregou 140 amostras novas distintas, sem reprodução e sem mudança do volume do sistema. As instâncias de teste foram fechadas.

## Classificação e exibição do bônus

Foram testados os 60 IDs da estrutura de atributos. O ID 36 recebe tratamento visual de poder, preservando a classificação dos demais. O identificador salvo da civilização não é trocado por 61 apenas para alterar o texto.

## Relatórios

**Mineração animada, capítulo 17:** mineração animada e transporte do Rock Thrower, combate depois da coleta, retomada de uma ordem parada e coleta automática masculina passaram nas duas versões. A mesma DLL otimizada passou por 4.332 verificações nativas no base e 4.295 no AoC. Foram medidos 12 trabalhadores ativos sem bônus e 16 com Advanced Mining no AoC. O teste adicional com 250 cidadãos também passou. O funcionamento também foi confirmado em partida por Vilburgot em 13/12/2026, antes do commit local. [Condições, relatórios e limitações](17-mineracao-animada-e-recuperacao.md). Partidas prolongadas, multiplayer e campanhas completas não foram validados. Naquele momento, a etapa ainda não havia sido publicada.

- [Validação final](../reports/Validacao-final.json).
- [Carregamento base](../reports/Carregamento-base.json).
- [Carregamento AoC](../reports/Carregamento-AoC.json).
- [Transcrições](../reports/Verificacao-falas.json).
- [Diagnósticos de geração](../reports/Geracao-resultados.json).
- [Sede única](../reports/Elite-Units-Department-sede-unica.json).

PIDs nos relatórios são identificadores transitórios de testes, não requisitos da instalação. Caminhos pessoais foram substituídos por marcadores. Os resultados valem para os arquivos e as condições testadas.

## Avaliações ainda úteis

A avaliação humana pode ouvir cada perfil e testar seleção, ordens, troca de época, carregamento de saves e partidas prolongadas. Para a sede: cancelamento de fundação, destruição, troca de proprietário e saves duplicados. Essas verificações são pendentes, não presumidas a partir dos testes automáticos.

## Expansão das vozes — 13/12/2026

O seletor passou por 12.987 casos em cada EXE. O motor nativo carregou 220 amostras distintas por jogo, conferiu os quatro sons de ação/seleção dos cidadãos masculino/feminino nas 14 épocas do base e 15 do AoC e encerrou com código zero. Saves de entrada permanecem iguais. Foram executadas 4.332/4.295 verificações nativas. O teste não reproduz áudio nem altera o volume.

Os 80 arquivos passaram pelo controle técnico; 64 falas inglesas passaram pelo reconhecimento do texto. ASR latino é diagnóstico, sem aprovação de pronúncia. Revisão auditiva humana, campanhas longas e multiplayer não estão cobertos. O verificador do snapshot compara agora 36 arquivos e os 220 WAVs nos dois jogos. Os oito deltas desta etapa foram aplicados às respectivas fontes em memória e reconstruíram exatamente os arquivos instalados. [Relatório base](../reports/citizen-voices-native-ee.json), [relatório AoC](../reports/citizen-voices-native-aoc.json), [verificação de áudio](../reports/citizen-voices-verification-final.json) e [seletor](../reports/citizen-voices-selector-tests.json).


## Atualizações manuais — 2.1.0

O EXE 2.0.0 publicado foi instalado em uma fixture separada, atualizado pelo novo EXE, restaurado por rollback e atualizado novamente antes da desinstalação. Preferências do INI e originais foram conferidos. O novo EXE também desfez uma interrupção simulada registrada pelo motor-fonte, depois de recusar outra instalação enquanto havia operação pendente.

[Integração dos EXEs](../reports/windows-setup-tests.json), [recuperação explícita](../reports/windows-setup-recovery-tests.json) e [oito regressões com deltas reais](../reports/manual-update-regressions.json). Os testes nativos dos dois motores e a conferência das 220 amostras permanecem aprovados.


## Initiative e Search Range — 2.2.0

Dois botões por cidadão homem, padrões ON / 20% e faixas 10/15/20/30/40 foram testados nos dois jogos. Os eventos nativos cobriram seleção individual/múltipla, exclusão de mulheres, busca em fronteira real de raio, ociosidade OFF versus coleta ON, coleta manual com OFF, save/reload e todas as épocas. [Relatório base](../reports/initiative-native-ee.json), [AoC](../reports/initiative-native-aoc.json) e [preservação dos componentes](../reports/initiative-preservation.json).
