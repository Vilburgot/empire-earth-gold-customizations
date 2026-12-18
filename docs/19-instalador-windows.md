# Instalador Windows completo

[English](en/19-instalador-windows.md) | **Português (Brasil)**

A versão 2.1.0 acrescentou [atualização manual, retorno de versão e recuperação](20-atualizacoes-manuais.md). A arquitetura abaixo registra a base de instalação introduzida em 2.0.0; a política anterior de desinstalar antes de trocar versão foi substituída para instalações gerenciadas 2.0+ pelo novo fluxo.

## Resultado e origem

O instalador anterior exigia Python e o Age of AI já instalado. Também não incluía mineração animada nem as 80 novas falas. O novo EXE reúne o runtime Python, a janela de instalação, a build fixada do Age of AI com a extensão Gold, 27 patches diferenciais e 220 WAVs. Não precisa de internet nem de modelos de IA no computador de destino.

É preciso ter uma instalação legítima do jogo. Não são distribuídos EXEs originais, bancos completos, SSA, saves, referências de voz ou pesos de modelos. O fluxo e a compatibilidade estão no [guia atual](../INSTALL.pt-BR.md). Os snapshots antigos continuam preservados e não devem ser reaplicados sobre a etapa atual.

## Compatibilidade e componentes

O alvo são os arquivos ingleses GOG de Empire Earth Gold e Windows de 64 bits. Windows 10/11 são o alvo de uso, sem alegação de teste em todas as versões. O suporte upstream a Steam, NeoEE e outros builds não torna os nossos patches compatíveis: os deltas exigem os bytes do [manifesto](../setup/manifest.json). Uma diferença isolada na flag LAA é normalizada em memória.

O Age of AI incluído é 772db66 mais a extensão Gold de mineração. SHA-256 da DLL: `68ba50c2bd12ee487487902d28e04d9b1ab78b8803cc0e750f95ff9f5de88dfb`. Não há atualização automática pela rede. Uma instalação conhecida do Age of AI oficial 0.2 também foi testada como origem. Outros scripts/DLLs modificados são protegidos e recusados quando não têm hash conhecido.

O AoC herda alguns recursos do jogo base; mesmo escolhendo somente AoC, a pasta base deve estar acessível quando contiver o recurso original necessário. Uma versão anterior do complemento com EXEs diferentes exige desinstalação antes da nova instalação. Uma instalação manual já no estado final é reconhecida, mas arquivos apenas encontrados prontos não são adotados como se tivessem backup.

Os limites dos capítulos próprios continuam válidos: 250 cidadãos nos mapas originais ampliados, teto 100 no gerador próprio do Age of AI, até 4 GiB de espaço virtual nos EXEs x86 com LAA e diferenças de conteúdo entre base/AoC. O empacotamento de 64 bits não converte o jogo em 64 bits.

## Interface e execução

A janela tenta localizar a coleção Gold em caminhos comuns e entradas de desinstalação do Windows. Também é possível escolher a pasta manualmente. Oferece seleção dos jogos, perfil opcional de efeitos reduzidos, conferência sem gravação, instalação, verificação e desinstalação. Uma thread de trabalho mantém a janela responsiva; os controles e o fechamento são bloqueados durante uma operação.

Os argumentos CLI permitem automação e relatório JSON no mesmo EXE. Não há execução de Python externo. O instalador chama tasklist para conferir os processos e usa os leitores BSDIFF40/SSA existentes do projeto. Não muda volume, resolução, preferência de GPU ou arquivos pessoais do mantenedor.

## Transação e recuperação

Os resultados são reconstruídos e conferidos por SHA-256 antes da primeira escrita. O instalador verifica os processos dos jogos e espaço para arquivos/backup. O registro da transação é salvo em `.ee-gold-customizations/backups` antes de substituir os arquivos.

Cada troca usa arquivo temporário e substituição atômica. Uma exceção de gravação aciona a reposição dos arquivos anteriores e remoção apenas dos novos. Isso cobre falhas de execução tratadas; não foi declarada recuperação automática de queda de energia ou encerramento forçado. O registro de transação e os backups permanecem disponíveis para recuperação manual nesses casos.

A desinstalação confere primeiro todos os arquivos e backups. Se algo mudou depois, para para preservar a edição. Restaura os bytes originais e mantém o histórico de backup. Logs do jogo e diretórios vazios podem permanecer. Use a mesma pasta raiz usada na instalação.

## Licenças e fontes correspondentes

O Age of AI conserva GPL-3.0 e sua permissão adicional para integração com o jogo. Fontes completas da build modificada, incluindo arquivos C, cabeçalhos gerados, configurações, testes e scripts de build, acompanham o EXE e são instaladas em `ageofai/source/ageofai-corresponding-source.zip`. O arquivo `customizations-installer-source.zip` contém as fontes do instalador.

Licenças são instaladas em `ageofai/licenses`, além das licenças próprias do Age of AI: Python, Tcl/Tk, PyInstaller e leitor de compressão zlib. O [upstream](https://github.com/Grille/Empire-Earth-Age-of-AI) mantém seus créditos. O [PyInstaller documenta](https://pyinstaller.org/en/stable/runtime-information.html) o runtime e os recursos extraídos em `_MEIPASS`. Os textos de licença Tcl/Tk foram obtidos das árvores oficiais core-9-0-branch; os links de origem ficam no diretório de licenças.

As 220 falas são sintéticas. As referências originais e os modelos permanecem fora do pacote. A pronúncia latina é uma aproximação artística, sem certificação histórica.

## Build e testes

Ferramenta de build: `tools/build_windows_setup.py`. Ambiente: Python 3.15.1 x64, PyInstaller 6.22.3 e bsdiff4 1.4.4. O script usa o workspace documentado, os backups vanilla e a árvore modificada do Age of AI. Não escreve no jogo. Empacota a DLL já compilada e validada, conferida por hash; não recompila C silenciosamente.

O EXE resultante é executado em fixtures separadas, com PATH sem Python. São verificados instalação vanilla sem Age of AI, conferência sem escrita, arquivos desconhecidos, repetição idempotente, hashes de todos os componentes, proteção de edição posterior, desinstalação exata, seleção individual dos jogos, perfil opcional e atualização/restauração do Age of AI0.2. Uma falha de gravação simulada testa o rollback do mesmo motor-fonte.

O teste nativo inicia a fixture instalada pelo EXE nos dois motores, adicionando os pré-requisitos originais do jogo legítimo, sem substituir arquivos gerenciados. As primeiras fixtures estavam incompletas: faltavam scripts e plugins originais do Miles em redist/win32. Sem esses drivers de áudio, o mixer do jogo encerrava antes da partida. Os pré-requisitos foram completados antes da validação final; a DLL e os patches do mod não precisaram de correção para essa falha. Não se distribuem esses originais no instalador.

Os relatórios finais registram [build](../reports/windows-setup-build.json), [testes do EXE](../reports/windows-setup-tests.json), [jogo base](../reports/windows-setup-native-ee.json) e [AoC](../reports/windows-setup-native-aoc.json). O hash do EXE testado deve coincidir com o da build. Os testes de interface verificam construção, comandos e estados dos controles; não equivalem a revisão visual. A atuação e a pronúncia não foram avaliadas por ouvido nesses testes; campanhas longas e multiplayer também não foram testados.

O EXE não tem assinatura digital e o Windows pode indicar editor desconhecido. SHA-256 permite comparar o download com o publicado, mas não equivale a assinatura digital. O pacote não solicita privilégios de administrador automaticamente; escolha uma pasta com permissão de gravação.
