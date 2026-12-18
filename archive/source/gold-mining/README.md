# Fontes locais da rotina de mineração

[English](README.en.md) | **Português (Brasil)**

Esta pasta registra a extensão local do Age of AI para as personalizações de mineração. Na época, ainda não havia sido publicada e não fazia parte do pacote 1.1.0. Foi incorporada depois ao instalador completo. A base é Grille/Empire-Earth-Age-of-AI, commit 772db66e123b97fc28ab66b9117756e6898ca398.

Para reconstruir em uma cópia dessa revisão: aplique gold-mining-772db66.patch na raiz do código-fonte, copie os dois arquivos C de dll/ para os mesmos caminhos e execute o build.sh original com a toolchain llvm-mingw 32 bits e Python. Os geradores devem produzir cmd_verbs.h e os demais arquivos; não copie arquivos gerados de uma revisão diferente.

O patch inclui os pontos de execução e a adoção da cota específica do jogador nas rotinas de mineração da IA. Os novos arquivos contêm a integração com o construtor nativo de coleta, a rotina de recuperação, a busca de minerais e um comando goldmine no pipe de testes. O comando não integra o menu normal do jogo; é uma ferramenta local de teste.

O código mantém a licença GPLv3 e a permissão adicional do projeto de origem; consulte os textos em [installer/LICENSE.txt](../../../installer/LICENSE.txt) e [installer/LICENSE-EXCEPTION.txt](../../../installer/LICENSE-EXCEPTION.txt). A documentação completa está no [capítulo 17](../../../docs/17-mineracao-animada-e-recuperacao.md).

A mudança exige também os bancos locais de gráficos e o limite 16 do Advanced Mining. A contagem de posições de trabalho é ampliada por um gancho da DLL; a geometria original das minas é preservada. Compilar a DLL isoladamente não reproduz os bancos. O instalador 1.1.0 permanece como registro da etapa anterior, sem esta extensão.
