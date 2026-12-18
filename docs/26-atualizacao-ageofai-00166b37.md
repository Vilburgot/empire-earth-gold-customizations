# Atualização do Age of AI para 00166b37

[English](en/26-atualizacao-ageofai-00166b37.md) | **Português (Brasil)**

Registro de 18/12/2026. Esta etapa atualiza localmente a base do Age of AI usada pelo **Empire Earth: New Horizons**, passando do commit `7e6164b6742c54399492eba0bfa12d35f53ae24a` para `00166b3715e0dd40fb9b91caa3e5bdd9b4685e69` (16 commits novos do ramo de desenvolvimento da versão 0.3). A instalação local foi atualizada e validada nos dois jogos; ainda não houve commit, push ou geração de um novo instalador público. A release disponível no GitHub permanece a `setup-v2.5.0`.

## O que muda nas partidas

As novidades desta revisão vêm do Age of AI e afetam principalmente a diplomacia, o comércio de recursos e a duração das alianças dos jogadores controlados pelo computador. Elas não automatizam o exército nem a diplomacia do jogador humano.

### Primeiro contato (`first_contact`)

Em partidas de mapa aleatório sem equipes fixas, dois jogadores só passam a ter relações diplomáticas depois de se encontrarem. O encontro acontece quando uma unidade ou construção de um lado entra no campo de visão do outro, ou quando há combate entre os dois. Aliados compartilham contatos: você conhece quem seu aliado já encontrou.

Antes do encontro, o computador não envia propostas, ameaças, trocas ou mensagens para quem ainda não conhece, nem aceita tratados com esse jogador. Ao avistar outra civilização pela primeira vez, aparece o aviso de encontro e a IA faz sua saudação inicial. Em continentes compartilhados isso costuma levar poucos minutos; entre ilhas, depende de navegação ou aviação.

A regra vem ligada por padrão (`first_contact=1` na seção `[general]` de `ageofai.ini`). Ela não se aplica a cenários, campanhas, partidas com equipes travadas nem saves antigos carregados de etapas anteriores, nos quais todos continuam já apresentados. Para voltar ao comportamento original em que todos se conhecem desde o início, ajuste `first_contact=0` no `ageofai.ini` ou na ferramenta `ageofai_config.exe`.

### Comércio de recursos pela IA

Até a revisão anterior, o computador avaliava trocas de recursos contando cada unidade pelo mesmo peso fixo, sem diferenciar o que faltava do que sobrava. Agora cada IA calcula o valor de comida, madeira, pedra, ouro e ferro conforme seu estoque e o custo das construções, pesquisas, unidades e avanço de época que planeja fazer:

- Um recurso em falta nos planos atuais vale o dobro para a IA; estoques muito acima do necessário valem metade.
- A IA negocia taxas melhores com quem tem boa relação, cobra ágio de quem desconfia e recusa comércio com inimigos em guerra (exceto dentro de um acordo de paz).
- Quando fica dois minutos com falta de um recurso e sobra de outro, a própria IA pode propor uma troca (a partir de 200 unidades, no máximo uma oferta a cada cinco minutos), primeiro a outro computador que também saia ganhando e, se não houver, ao jogador humano. Recusar não gera penalidade de opinião.

### Propostas de aliança com prazo e motivo de encerramento

Ofertas de aliança enviadas pelo computador ao jogador humano não ficam mais abertas indefinidamente: a mensagem informa o prazo de **5 minutos**. Se ficar sem resposta, a IA retira o convite com a fala de oferta ignorada e demora mais a propor de novo.

Quando uma proposta aberta termina por outro motivo, a fala agora explica o que aconteceu em vez de repetir sempre que você não respondeu:

- Se você se aliou justamente ao inimigo contra quem a proposta foi feita, a IA reage com uma fala específica (`offer_spurned`).
- Se a própria IA fez paz com aquele inimigo, avisa que o convite perdeu o motivo (`offer_settled`) e não conta isso como recusa sua.
- Se o inimigo foi derrotado ou quem ofereceu virou vassalo, a oferta apenas se encerra.

### Confiança, desgaste e fim pacífico de alianças

Várias regras novas evitam que alianças durem para sempre quando deixam de fazer sentido na partida:

| Regra | Como funciona na prática |
|---|---|
| Causa em comum (`common_cause`) | A confiança automática em um aliado dura enquanto os dois combatem pelo menos um inimigo em comum e por mais 5 a 25 minutos depois que essa guerra acaba, conforme a lealdade da personalidade. Sem inimigo em comum nem boa opinião acumulada, um aliado muito mais forte passa a ser visto como ameaça e um muito fraco deixa de ter proteção contra traição. |
| Saída pacífica da aliança | Quando uma IA não confia mais no aliado e não gosta dele, pode encerrar a aliança sem declarar guerra, deixando os dois apenas em paz. Isso não ocorre enquanto lutam juntos contra um inimigo forte, entre suserano e vassalo ou quando o aliado compartilha renda com ela. |
| Aliado omisso (`ally_idle`) | Se uma IA perde unidades numa guerra por cinco minutos seguidos e um aliado com pelo menos um quarto da força dela não abate nenhum inimigo, ela reclama da omissão e perde opinião a cada minuto adicional, até 30 pontos. Um único abate encerra essa contagem. |
| Ressentimento e rebelião de vassalos | Servir como vassalo reduz gradualmente a opinião sobre o suserano, mais depressa quando o tributo cobrado é alto e a personalidade é orgulhosa. Ajuda militar e presentes compensam esse desgaste. Quando o suserano entra numa guerra desfavorável e a força combinada do vassalo com os inimigos atuais supera o lado do suserano, o vassalo pode se rebelar. |
| Partilha de espólios (`share_spoils`) | Quando alguém faz um novo vassalo, os aliados que também lutaram contra esse adversário esperam receber parte do tributo obtido. IAs menos gananciosas repassam uma fatia proporcional à participação na luta; guardar tudo gera perda de opinião entre os aliados que combateram, o que o jogador humano pode compensar enviando tributo. |
| Teto por categoria de memória (`cap`) | Cada motivo de opinião (ajuda em guerra, tributos, perdas sofridas, recusas, aliança com inimigo) passa a ter um limite próprio dentro da escala de 100, como 50 pontos para ajuda militar e 50 para tributos. Isso impede que uma guerra longa ou um pagamento enorme crie uma reserva oculta capaz de anular uma traição horas depois. |

### Tela opcional de diplomacia do Age of AI

Na tela própria do Age of AI (`diplomacy_screen=1`, que continua **desligada por padrão**, em `0`, na configuração preservada), as linhas de oferta passaram a aparecer como frases com palavras sublinhadas clicáveis — por exemplo, `You give 100 (140) Gold` ou `Temur declares war on Benedict` — em vez de fileiras de botões largos que cortavam nomes. Em tributos, os dois números mostram quanto o destinatário recebe e quanto quem paga desembolsa com a taxa de tributo do jogo (`100 (140)`), e clicar no valor abre uma caixa para digitar qualquer um dos dois.

## O que o New Horizons preserva

Todas as funções próprias do New Horizons continuam ativas sobre a nova base:

- Medalhões circulares de **Initiative** (acima de Stop) e **Search Range** (à direita de Stop, com faixas de 10% a 40%) para cidadãos homens, incluindo redesenho contínuo sobre o terreno 3D, seleção mista e salvamento individual.
- Limite de 12 mineradores por mina nos dois jogos, **Advanced Mining** com 16 no Art of Conquest, recuperação de mineradores travados após 12 segundos e **Rock Thrower** com combate e mineração animada.
- **Ambulance** produzida no Hospital desde a Primeira Guerra Mundial (500 de ouro, 800 de ferro, atendimento após dois segundos parada e troca automática para o modelo moderno na Era Digital).
- Raio destrutivo dobrado (`7,0`) e velocidade `+20%` nos mísseis nucleares configurados, 250 cidadãos iniciais nos mapas originais ampliados, 1.000 pontos de civilização, Cargo Truck (capacidade 12), Staff Car (velocidade 18–21) e sede única do Elite Units Department com 100 unidades especiais no AoC.
- Conjunto completo de áudios sintéticos: 220 WAVs no jogo base e 226 no AoC, incluindo as falas latinas das primeiras eras e as seis vozes humanas robotizadas dos cidadãos Nano e Espacial.

## Integração técnica

A árvore de trabalho desta etapa fica em `work/ageofai-update-00166b37`, preservando `work/ageofai-update-7e6164b` intacta para comparação. Das 14 fontes modificadas ou adicionadas pelo New Horizons, 12 aplicaram sem conflito direto sobre `00166b37`. Em `dll/persist.c`, `g_gold_policy` foi mantido logo após os novos blocos `g_trade` e `g_contact`, totalizando **67 blocos de persistência** regenerados em `dll/persist_layout.h` junto aos novos `g_cause_last` e `g_ally_idle`.

A compilação completa (`work/build_00166b37.ps1`, llvm-mingw 20261202 para i686) terminou com código `0` e gerou:

- `ageofai.dll`: `a35fd15d55855e92c105864b227b2d0dedcccf7945ee44ccbc6892959f903e9e`
- `ageofai_check.exe`: `3a8471446d7ca656450316de70a9ba75c5ee036c65b8549fa57b15e82ace3f86`
- `ageofai_config.exe`: `b98e05a6fcd1f3ae91be815b354b08a6d8dc895c17f463ec4fe3a6d059570b01`

As seis personalidades do computador e `computer.eeai` receberam as novas falas exigidas pelo verificador (`ally_idle`, `vassal_resents`, `alliance_ended`, `spoils_denied`, `spoils_shared`, `trade_offer`, `offer_spurned`, `offer_settled`). Os três arquivos `ageofai.ini` tiveram as preferências existentes mescladas com a nova chave `first_contact=1`, mantendo `diplomacy_screen=0` e `vanilla_compatible=0`. Os três `setup.eeai` personalizados existentes foram identificados e preservados sem alteração.

As [fontes modificadas e o patch reproduzível](../archive/source/new-horizons-00166b37/README.md) foram conferidos sobre uma extração limpa de `00166b37`. Os scripts operacionais foram arquivados em `archive/scripts/new-horizons-00166b37`.

## Validação, instalação local e restauração

Antes de alterar a instalação principal, todos os testes rodaram em uma cópia temporária isolada dos dois jogos:

- `ageofai_check.exe` aprovou personalidades e `setup.eeai` com `0 mistake(s)` no jogo base e no AoC.
- Saves gravados na base anterior (`7e6164b`, sem `g_contact` nem `g_trade`) abriram normalmente na `00166b37`, restaurando as políticas individuais de Initiative e Search Range (`OFF / 30%` e `ON / 15%`) sem modificar os arquivos `.ees` e `.ageofai` originais.
- Os botões circulares passaram nos cliques, na ajuda dinâmica, nos cinco alcances, em seleção mista, durante construção por `BuildRepair`, durante mineração com carga e em 12 quadros consecutivos por jogo.
- A regressão de políticas, ociosidade, coleta manual, fronteira de alcance, Rock Thrower minerador/combatente, cotas 12 e 16 no AoC, produção de Ambulance pelo hospital com desconto de 500 de ouro e 800 de ferro, cura parada, pausa em movimento e troca de modelo na Era Digital passou nos dois motores.
- O carregamento nativo conferiu 220 amostras e 14 épocas no base (`4.344` verificações de compatibilidade contra o executável) e 226 amostras, incluindo os cidadãos robôs, e 15 épocas no AoC (`4.306` verificações).

Esses testes automatizados comprovam a integração binária e a preservação dos recursos do New Horizons, mas não substituem partidas longas para observar o equilíbrio das novas decisões diplomáticas e comerciais da IA, nem validam multiplayer, campanhas completas ou o voo pela interface normal do míssil especial `750` do AoC (limitação já registrada no capítulo 25).

Na instalação real (`C:\Games\GOG\Empire Earth Gold`), 51 arquivos do Age of AI foram atualizados nas três pastas da coleção, enquanto todos os executáveis do jogo, bancos `.dat`, modelos, texturas, scripts de mapa e 220/226 WAVs permaneceram idênticos byte a byte. A conferência final com `verify_installation.py` e `ageofai_check.exe` encontrou zero divergências e zero erros.

Backup criado na raiz do jogo:

```text
backup-new-horizons-20261218-145816
```

Para conferir ou reverter apenas esta atualização com os jogos fechados, use [restore_before_new_horizons.py](../archive/restoration/restore_before_new_horizons.py) (por padrão em modo somente leitura; adicione `--apply` para restaurar) ou o atalho `outputs/Restore-before-new-horizons-00166b37.ps1` no workspace. A restauração foi validada em cópia isolada nos cenários de retorno completo, segunda execução sem mudanças e bloqueio contra edições posteriores. Todos os comprovantes estão em [reports/new-horizons-00166b37](../reports/new-horizons-00166b37).

## Próxima distribuição

O instalador público `EmpireEarthNewHorizons-Setup-2.5.0.exe` permanece congelado na base `7e6164b` até que uma nova versão cumulativa seja autorizada. Não execute o instalador `2.5.0` sobre a instalação local atualizada para não regredir a DLL e os arquivos de personalidade para `7e6164b`. Quando uma futura release for empacotada, ela deverá incorporar os binários e arquivos `config/` da `00166b37`, preservar `setup/compatibility/2.5.0.json` e validar instalação limpa e atualização direta desde `2.0.0` até `2.5.0`.
