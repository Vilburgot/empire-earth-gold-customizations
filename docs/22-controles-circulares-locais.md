# Initiative e Search Range em botões circulares

[English](en/22-controles-circulares-locais.md) | **Português (Brasil)**

Os controles circulares fazem parte da versão 2.3.0. Este capítulo descreve a implementação, os testes e o histórico local que precedeu a publicação.

## O que mudou

Os dois controles saíram do painel de atributos do aldeão. Esse espaço também é usado pelo jogo para informações de trabalho e carga, o que causava a sobreposição dos textos durante as tarefas.

Initiative agora ocupa o círculo acima de Stop. Search Range fica à direita de Stop, formando a mesma grade dos comandos existentes. As posições vêm dos retângulos nativos 327 e 325; os controles novos têm IDs próprios, 47000 e 47001. A interface não reserva mais linhas no painel do retrato.

Os ícones são originais: uma picareta com seta para Initiative e uma bússola para Search Range. A borda dourada acompanha o estilo dos comandos. O estado aparece dentro do medalhão: ON, OFF ou MIX para iniciativa; percentual ou MIX para alcance. Cada imagem tem versões normal, em destaque e pressionada. São nove estados e 27 arquivos SST com transparência.

Ao passar o mouse, a descrição aparece na barra de ajuda nativa do jogo, em inglês. Ela mostra o estado atual e explica o clique. Os textos são curtos porque essa barra exibe uma linha; descrições longas e quebras de linha ficavam cortadas.

As regras continuam iguais: Initiative começa ligado, o alcance inicial é 20% e os cliques percorrem 10%, 15%, 20%, 30% e 40%. Desligar a iniciativa preserva tarefas atuais e ordens manuais. Seleção múltipla, estados mistos, restrição aos cidadãos homens e salvamento das preferências continuam funcionando.

## Implementação

A árvore de desenvolvimento fica em `work/ageofai-update-772db66`, no workspace. Três arquivos mudaram:

- `dll/engine/gold_initiative_ui.c`: posicionamento, ícones por estado, ajuda nativa e desenho dos medalhões.
- `dll/game/api/ui.c`: auxiliares para a vtable de ajuda, posicionamento do bitmap, parâmetros de textura e imagem atual do UIButton.
- `dll/test/control.c`: leitura da ajuda pelo comando `controls help <índice>`, usada na validação.

Os controles continuam sendo UIButtons nativos. As imagens são carregadas pelo gerenciador de texturas do jogo. O código configura os modos de cor, alpha e filtragem como os botões nativos e usa os setters do UIButton para manter suas referências às imagens.

Os medalhões são desenhados na passagem de sobreposição/texto com `ui_control_set_always_dirty(b, 1)` ativo. Como as posições 327 e 325 ficam sobre o terreno 3D — que o motor redesenha a cada quadro —, manter `SetAlwaysDirty` garante que `UIControl::CopyData` renove o redesenho enquanto o botão estiver visível, mesmo depois que a chamada original de `UIButton::DrawTextA` decrementa o contador de quadros (`m_drawFrames`). Depender apenas da passagem de polígonos ou deixar `always_dirty` desligado fazia os ícones desaparecerem após dois quadros, embora as áreas clicáveis e a ajuda continuassem ativas. O desenho também recalcula posição e escala pelo retângulo atual do botão para acompanhar trocas de resolução, e o cache mantém os nove estados com suas três aparências.

A DLL final tem SHA-256:

```text
9e791a9aff58c5e321045b96f083401a5370a20d60075fa0b1c65115815f6938
```

Nenhum banco, executável do jogo, script de mapa ou arquivo de voz precisou ser alterado. O registro de instalação compara os demais arquivos com o snapshot anterior. Os 220 WAVs continuam sendo conferidos pelo verificador.

## Arquivos e reprodução

As [fontes e o patch](../archive/source/circular-initiative/README.md) registram a diferença em relação à árvore modificada da 2.2.0. A arte fica em `assets/ui/citizen-initiative`, na raiz do repositório, com PNGs para inspeção, 27 SSTs e manifesto de hashes. Cada jogo precisa desses SSTs em `Data/Textures/eegc`; substituir só a DLL deixa a instalação incompleta.

Os scripts `create_circle_icons.ps1` e `package_circle_icons.ps1`, em `archive/scripts`, geram a arte com System.Drawing e a empacotam como SST/TGA de 32 bits. Não usam imagens ou fontes extraídas do jogo. As cópias operacionais ficam em `work/`, junto de `validate_circle_ui.py`, `validate_initiative.py` e `validate_circle_final.py`. Os testes dependem das fontes, ferramentas e cópias legítimas isoladas do workspace; não são instaladores para o jogador.

O build completo foi executado por `work/build_gold.ps1`, usando llvm-mingw 20261202 para i686 e os geradores/verificadores do upstream. O log final está em `work/circle-ui-build.log`.

## Testes

Os testes usaram cópias separadas dos dois jogos, com a DLL final. A inspeção visual foi feita em 800×600 no base e 1920×1080 no AoC.

- Clique pelo mouse virtual no medalhão, eventos nativos dos dois botões e verificação por pixel de que os dois medalhões permanecem visíveis em repouso, durante construção e em seleção mista.
- Cinco alcances, ícones correspondentes e ajuda com o estado atual.
- Seleção múltipla, estado misto e ocultação dos controles ao selecionar uma aldeã.
- Ordem nativa BuildRepair sobre uma fundação, com aumento dos pontos de vida da construção e os botões nas posições dos comandos.
- Regressão completa das políticas: padrão ON/20%, ociosidade ON/OFF, mineração manual com OFF, limite real de alcance, gravação/carregamento e passagem pelas 14/15 épocas.
- 4.332 verificações de compatibilidade no base e 4.295 no AoC.

Os resultados estão em [testes da interface](../reports/local-circular-initiative/native-ui-tests.json), [regressão do base](../reports/local-circular-initiative/policy-regression-ee.json) e [regressão do AoC](../reports/local-circular-initiative/policy-regression-aoc.json). A avaliação do visual pelo mantenedor ainda pode orientar ajustes. Esses testes não cobrem partidas prolongadas, multiplayer ou todas as combinações de resolução e escala do Windows.

![Painel durante a construção no jogo base](assets/circular-initiative/citizen-building-ee.png)

![Painel durante a construção no Art of Conquest](assets/circular-initiative/citizen-building-aoc.png)

## Instalação local e restauração

A instalação recebeu seis substituições de componentes do mod, na raiz da coleção e nas pastas dos dois jogos, e 54 arquivos novos de textura. O manifesto local passou a conferir 90 arquivos e identifica esta etapa como desenvolvimento não publicado. O [registro de instalação](../reports/local-circular-initiative/installation.json) contém os hashes, os arquivos e o backup.

Backup na raiz da coleção:

```text
backup-circular-initiative-20261214-092455
```

O script [Restore-before-circular-initiative.ps1](../archive/restoration/Restore-before-circular-initiative.ps1) confere os arquivos atuais e as cópias antes de restaurar os componentes anteriores e retirar somente as texturas acrescentadas. Deve ser executado com os jogos fechados. O parâmetro opcional RepositoryRoot também permite restaurar o manifesto do repositório; sem ele, o retorno altera apenas os arquivos do jogo. A cópia operacional está em `outputs/Restore-before-circular-initiative.ps1`, no workspace.

## Distribuição e próximas versões

A correção foi concluída e conferida localmente antes da preparação da 2.3.0. O instalador dessa versão inclui os 27 SSTs junto da DLL; a 2.2.0 continua preservada como release anterior.

Nas próximas versões, o pacote deve incluir a nova DLL e as texturas, preservar as fontes correspondentes e passar novamente pelos testes de instalação limpa, atualização direta das versões suportadas, retorno e recuperação. Cada release deve continuar completa e cumulativa, com download manual pelo GitHub. Textos destinados ao GitHub devem passar pelo humanizer:humanizer.


## Conferência final após a correção de redesenho

Uma revisão independente confirmou a DLL 9e791a9aff58c5e321045b96f083401a5370a20d60075fa0b1c65115815f6938 na árvore de build e nas três pastas da instalação. O patch arquivado foi aplicado sobre as fontes anteriores e reproduziu exatamente os três arquivos atuais.

A gravação de 12 quadros consecutivos em cada jogo confirmou os dois medalhões em todos os quadros. Também foi capturada a mineração com carga visível de 1/15: a informação de carga permanece no painel do cidadão, sem sobreposição dos controles. A ajuda, os cliques, a construção e as políticas foram testados novamente. Resultados em [persistência visual](../reports/local-circular-initiative/persistence-audit.json) e [conferência final](../reports/local-circular-initiative/completion-audit.json).

![Cidadão minerando com carga e os controles fora do painel de atributos](assets/circular-initiative/citizen-loaded-aoc.png)

O teste de restauração encontrou uma dependência de Get-FileHash indisponível no PowerShell usado pelo teste. O script agora calcula SHA-256 com .NET e confere também a cópia do manifesto antes de restaurá-la. Em uma pasta temporária, recusou edições externas, backups corrompidos e caminhos fora da raiz; depois restaurou os arquivos anteriores, removeu somente as 54 texturas novas e aceitou uma segunda execução sem alterações indevidas. Nenhum arquivo do jogo real foi restaurado nesses testes. Veja o [relatório de restauração](../reports/local-circular-initiative/restoration-tests.json).

A conferência não exigiu outra mudança na DLL. A versão 2.3.0 reúne a DLL e os ícones validados; os registros locais anteriores preservam a sequência do desenvolvimento.
