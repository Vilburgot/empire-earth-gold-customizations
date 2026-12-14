# Atualizações manuais, retorno de versão e recuperação

## Fluxo de atualização

O instalador 2.1.0 introduz o formato de estado 2. As versões são baixadas manualmente nas releases do GitHub. Não há consulta de atualização em segundo plano, download automático ou atualização silenciosa.

Para atualizar, feche os jogos, baixe o novo EXE, selecione a mesma pasta usada na instalação anterior e clique em **Conferir compatibilidade** e **Instalar / atualizar**. A janela mostra a versão gerenciada encontrada e a versão do pacote. O comando `--action update` exige uma instalação anterior; `--action install` reconhece tanto instalação inicial quanto atualização.

A migração a partir da release 2.0.0 é suportada sem desinstalar. Os instaladores Python 1.0/1.1 continuam sendo snapshots distintos e exigem restauração pelo próprio instalador antes de adotar o novo fluxo. Arquivos de uma instalação manual apenas reconhecidos pelo hash não são adotados retroativamente como se tivessem backup original.

## Backups e reconstrução

O registro ativo fica em `.ee-gold-customizations/installation.json`. Cada arquivo gerenciado aponta para os bytes anteriores à sua primeira alteração pelo instalador. Uma atualização conserva esses apontadores, em vez de trocar o backup original pelo arquivo já modificado da versão anterior.

Os patches de EXE e de outros arquivos são reconstruídos a partir desses originais conferidos. Recursos de SSA continuam sendo lidos dos arquivos legítimos do jogo. Isso evita encadear deltas dependentes de todas as versões intermediárias. Cada pacote futuro ainda precisa ser testado e identificar os arquivos de origem aceitos; o formato não promete compatibilidade automática com qualquer mod ou build.

Antes de atualizar, o instalador confere os arquivos gerenciados e os backups. Alterações externas em EXEs, DLLs, bancos, scripts ou áudios são protegidas. O INI é a exceção prevista: preferências e comentários são preservados, e somente as chaves exigidas pela nova versão ou pelo perfil opcional são ajustadas. Arquivos pessoais, saves e componentes fora da gestão do instalador não são removidos.

Novos arquivos passam a ter backup quando já existiam, ou são registrados como novos quando não existiam. Um arquivo retirado do pacote retorna ao original se havia um antes da primeira instalação; caso contrário, é removido. A versão anterior fica disponível na cópia da transação.

Os jogos já gerenciados devem ser atualizados juntos, para evitar um único estado indicando versões diferentes. É possível acrescentar um jogo ainda não gerenciado. Não mova o diretório de backup ou a instalação entre pastas durante uma atualização: os registros existentes contêm caminhos absolutos, validados contra a raiz de estado.

## Voltar versão e desinstalar

**Voltar versão** restaura os arquivos e o registro da versão anterior ao último update. Inclui as preferências do INI presentes naquele momento. O histórico permite retornar por mais de uma atualização enquanto as cópias correspondentes estiverem intactas. A ação verifica antes os arquivos atuais e os backups; edições posteriores são protegidas.

**Desinstalar** retorna aos arquivos anteriores à primeira instalação gerenciada, mesmo depois de vários updates. Os backups e os registros históricos são mantidos. Essa operação não equivale a voltar apenas uma versão.

Pacotes mais antigos são recusados pelo novo motor; use o retorno por backup para desfazer uma atualização. O botão de verificação usa o manifesto da versão instalada, inclusive após um retorno. O pacote 2.1.0 inclui o manifesto de compatibilidade 2.0.0 para verificar uma instalação restaurada dessa release.

## Interrupções e falhas

Antes de qualquer alteração, a transação guarda as cópias dos arquivos, o estado anterior e o estado pretendido em `backups/<identificador>/transaction.json`. O marcador `pending.json` registra a operação em andamento. A conclusão grava o novo estado e marca o diário como concluído antes de retirar o marcador.

Uma exceção de gravação tenta restaurar o estado anterior imediatamente. Se o processo terminar abruptamente, a próxima operação para e orienta usar **Recuperar operação**. A recuperação explícita desfaz uma transação incompleta ou finaliza o marcador de uma transação já concluída. Não é executada atualização ou recuperação silenciosa.

Antes de recuperar, os arquivos devem corresponder a uma das identidades registradas antes/depois da operação. Arquivos diferentes são protegidos. Os backups também são conferidos. Esse mecanismo foi testado com interrupção e falhas simuladas; não elimina falhas físicas de armazenamento nem substitui backups externos.

## Testes e manutenção

Os testes de regressão usam deltas BSDIFF40 reais e verificam mudanças de EXE, inclusão/substituição/retirada de áudios, remoção de componentes com original preexistente, preferências do INI, migração do formato 1, sequência de versões, retorno, proteção de edições, backup danificado e recuperação de interrupção.

A integração executa o EXE 2.0.0 publicado, aplica o novo EXE sobre ele, confere preferências, retorna à versão antiga, verifica a instalação restaurada e atualiza novamente antes de desinstalar ao estado original. O teste nativo separado abre os dois motores instalados pelo novo pacote e confere as 220 amostras e todas as épocas.

Fontes: `setup/maintenance.py`, `setup/engine.py`, `setup/launcher.py`. O pacote usa a versão de `setup/version.py`; a ferramenta de build gera o nome do EXE e os manifestos a partir desse valor. Manifestos anteriores permanecem em `setup/compatibility`. As fontes correspondentes e licenças acompanham cada release.
