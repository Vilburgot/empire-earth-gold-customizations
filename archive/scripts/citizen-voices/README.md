# Fontes da etapa de vozes dos cidadãos

[English](README.en.md) | **Português (Brasil)**

Estes scripts registram o desenvolvimento local. Não são um instalador portátil. Foram executados a partir de `WORKSPACE/work`, com os diretórios de ferramentas, fontes do Age of AI, modelos e referências locais indicados no código. Para reconstruir esse ambiente, copie os scripts para essa posição e forneça as dependências; as referências originais e os modelos não são distribuídos aqui.

Ordem usada: plano → geração inglesa → refinamento latino → verificação final → verificação das vozes futuras → preparação dos bancos/EXEs → emulação do seletor → instalação com backup → teste nativo. A etapa futura ampliou o plano inicial de 64 para 80 WAVs. O script de verificação final inicial conserva sua função histórica; o relatório definitivo de 80 arquivos foi produzido pela verificação seguinte.

O preparador arquivado usa o manifesto histórico `citizen-voices-baseline-installation.json`, do commit 6ced707. Exige os bancos e EXEs dessa base e recusa uma instalação já ampliada. A opção `--install` grava o jogo, após conferir que está fechado e criar backup. Sem essa opção, prepara os arquivos no workspace. Não execute sobre outra versão.

Os oito deltas arquivados também exigem essa base exata. O delta de `dbeffects.dat` do jogo base usa a entrada `db\dbeffects.dat` de `Data/data.ssa`, porque não existia banco solto. A restauração remove o novo banco solto para voltar ao carregamento do arquivo original do SSA.

Veja o [capítulo 18](../../../docs/18-vozes-dos-aldeoes.md) e os manifestos/relatórios para os hashes, resultados e limites. A instalação atual não exige Python nem modelo de voz durante as partidas.
