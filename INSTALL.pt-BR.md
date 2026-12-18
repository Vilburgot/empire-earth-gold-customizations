# Instalar Empire Earth: New Horizons no Windows

[English](INSTALL.md) | **Português (Brasil)**

Empire Earth: New Horizons é o novo nome do Gold Customizations. A versão 2.6.0 usa o novo nome na janela e no arquivo do instalador; a pasta de manutenção e os backups anteriores continuam válidos.

O instalador **2.6.0** reúne o Age of AI, a extensão Gold e todas as personalizações atuais em um único EXE. Ele funciona offline sobre uma cópia inglesa GOG compatível de Empire Earth Gold. **Não é preciso instalar Python nem o Age of AI separadamente**.

## Instalação pela janela

1. Tenha o jogo legítimo instalado e feche Empire Earth e Art of Conquest.
2. Baixe `EmpireEarthNewHorizons-Setup-2.6.0.exe` da [release 2.6.0](https://github.com/Vilburgot/empire-earth-new-horizons/releases/tag/setup-v2.6.0).
3. Abra o arquivo e confira a pasta detectada. Se necessário, clique em **Procurar…** e selecione a coleção Gold ou a pasta de um dos jogos.
4. Clique em **Conferir compatibilidade**. Esse passo não altera o jogo.
5. Clique em **Instalar / atualizar** e aguarde a confirmação de conclusão.
6. Abra o jogo pelo seu atalho habitual.

O menu permite instalar nos jogos encontrados ou escolher somente Empire Earth ou somente Art of Conquest. O perfil de efeitos reduzidos é opcional. A pasta precisa permitir gravação e ter espaço para os arquivos e o backup.

## Conteúdo

- Age of AI 0.3-dev fixado em 00166b37, com a extensão de mineração deste projeto.
- Até 250 cidadãos iniciais nos mapas originais ampliados e 1.000 pontos de civilização.
- Rock Thrower minerador animado, minas com cota normal de 12 e Advanced Mining com 16 no AoC.
- Recuperação de mineração parada e busca de minérios por aldeões homens ociosos, com botões Initiative e Search Range por cidadão.
- Cargo Truck e Staff Car na Siege Factory desde WW1; capacidade de 12 no caminhão e velocidade 18–21 no carro.
- Elite Units Department no AoC, com uma sede construível por jogador.
- Ambulance no Hospital desde WW1, por 500 de ouro e 800 de ferro, com atendimento parada e dois modelos por período.
- Mísseis nucleares com raio destrutivo dobrado e velocidade 20% maior.
- 220 WAVs no base e 226 no AoC, incluindo três novas variantes robotizadas por sexo nas eras Nano/Space. Os arquivos legados são mantidos para retorno.
- Backup, desinstalação, licenças e fontes correspondentes.

O pacote não inclui o jogo original, suas gravações originais ou modelos de IA. Nenhum modelo precisa continuar aberto durante as partidas.

## Compatibilidade

O instalador foi preparado para **Windows de 64 bits** e os arquivos **ingleses GOG** identificados no [manifesto](setup/manifest.json). Se encontrar outro build, tradução ou modificação desconhecida, ele para antes de gravar. Outras edições precisam de patches e testes próprios.

O Age of AI oficial 0.2 conhecido pode ser usado como ponto de partida, mas não é necessário. Para quem instalou o complemento 1.0/1.1, desinstale essa versão com seu instalador original antes de aplicar a 2.6.0. Não use o instalador antigo sobre esta nova instalação.

Os 250 cidadãos usam os mapas originais ampliados: o gerador próprio do Age of AI continua com teto de 100. Os jogos continuam x86; LAA permite até 4 GiB de espaço virtual em Windows de 64 bits. O instalador não remove esse limite do motor.

## Atualizar manualmente

**Use somente o EXE mais recente. Cada versão reúne todo o conteúdo necessário:** Age of AI, extensão Gold, patches, áudios, ferramentas e licenças. Não é preciso baixar instaladores anteriores, pacotes de voz separados ou aplicar updates em sequência. A mesma release serve para a primeira instalação e para atualizar versões gerenciadas compatíveis.

Na 2.6.0, os caminhos são **vanilla → 2.6.0**, **2.0.0 → 2.6.0**, **2.1.0 → 2.6.0**, **2.2.0 → 2.6.0** e **2.3.0 → 2.6.0** e **2.4.0 → 2.6.0** e **2.5.0 → 2.6.0**. O salto da 2.0.0 não passa pela 2.1.0.

Baixe o novo EXE nas releases do GitHub, feche os jogos e selecione a **mesma pasta da instalação anterior**. Clique em **Conferir compatibilidade** e **Instalar / atualizar**. A janela mostra a versão encontrada e a versão do pacote.

A migração a partir dos instaladores 2.0.0, 2.1.0, 2.2.0, 2.3.0, 2.4.0 e 2.5.0 não exige desinstalação. As preferências do INI são preservadas; as opções necessárias à nova versão são ajustadas. Os backups originais da primeira instalação permanecem intactos e uma cópia da versão anterior é guardada antes do update. Todos os jogos já gerenciados devem ser atualizados juntos.

Não há busca automática de versões nem download em segundo plano. Uma edição externa em arquivo gerenciado faz o processo parar para preservar a edição. Guarde `.ee-gold-customizations` e não mova a instalação ou seus backups durante o processo.

## Conferir, voltar versão ou desinstalar

Abra novamente o mesmo EXE e selecione a **mesma pasta usada na instalação**.

- **Verificar instalação** confere os componentes e áudios por SHA-256.
- **Voltar versão** desfaz o último update e restaura os arquivos e o estado anterior.
- **Recuperar operação** desfaz uma operação interrompida, quando houver um diário pendente.
- **Desinstalar** restaura o backup original da primeira instalação e remove os novos arquivos gerenciados. Se um arquivo foi editado depois, a operação é interrompida para preservar a edição.

A verificação usa a versão instalada, inclusive depois de um retorno. O estado e os backups ficam em `.ee-gold-customizations` dentro da pasta escolhida. Guarde essa pasta enquanto quiser manter a opção de restauração. Logs criados pelo próprio jogo e pastas vazias podem permanecer.

O EXE não tem assinatura digital. O Windows pode exibir “editor desconhecido”; compare o SHA-256 com o arquivo de hashes da release para conferir se o download corresponde ao publicado.

## Automação opcional

O mesmo executável aceita argumentos, sem Python:

```powershell
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action install --root "C:\Games\GOG\Empire Earth Gold" --dry-run --report-json "compatibilidade.json"
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action install --root "C:\Games\GOG\Empire Earth Gold" --report-json "instalacao.json"
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action verify --root "C:\Games\GOG\Empire Earth Gold" --report-json "verificacao.json"
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action update --root "C:\Games\GOG\Empire Earth Gold" --report-json "atualizacao.json"
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action rollback --root "C:\Games\GOG\Empire Earth Gold" --report-json "retorno.json"
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action recover --root "C:\Games\GOG\Empire Earth Gold" --report-json "recuperacao.json"
.\EmpireEarthNewHorizons-Setup-2.6.0.exe --action uninstall --root "C:\Games\GOG\Empire Earth Gold" --report-json "restauracao.json"
```

O executável usa janela gráfica e não abre um terminal; os comandos gravam o resultado no JSON solicitado. Ao automatizar a instalação, aguarde o processo terminar e confira o código de saída e o relatório. `--game ee` e `--game aoc` limitam o destino; `--performance-profile` aplica o perfil opcional.

Os antigos ZIPs 1.1.0 e de áudio permanecem como snapshots históricos. O ZIP de áudio contém somente mídia e não instala o mod. Consulte [arquitetura, recuperação, fontes e testes do novo instalador](docs/19-instalador-windows.md).

[Detalhes do formato e da recuperação de updates](docs/20-atualizacoes-manuais.md) · [Contribuir](CONTRIBUTING.pt-BR.md) · [Licença](LICENSE).
