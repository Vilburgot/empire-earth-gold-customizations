# Fontes da mineração e dos controles de iniciativa

[English](README.en.md) | **Português (Brasil)**

Base: Age of AI772db66 com as extensões Gold anteriores. O patch contém as alterações dos arquivos já existentes, incluindo a mineração, integração dos botões, controles de teste e bloco de persistência. Os três arquivos novos são fornecidos integralmente ao lado do patch e devem ser copiados para os caminhos correspondentes antes da build.

Use a árvore de fontes correspondente da release para a reconstrução completa. Ela inclui as fontes upstream, estas mudanças, os cabeçalhos gerados e as ferramentas de build. O compilador usado é llvm-mingw20261202, alvo i686, com Python para os geradores e verificadores do projeto. O pacote não contém os arquivos originais do jogo nem o toolchain.

As alterações de layout do estado são geradas por `scripts/build/persist_layout.py`. O bloco `g_gold_policy` guarda apenas seriais e flags, sem ponteiros. A documentação funcional e os testes estão no [capítulo 21](../../../docs/21-initiative-search-range.md).

Os scripts históricos de validação em `archive/scripts` foram executados a partir de `WORKSPACE/work`: `test_initiative_ui.py` prepara uma cópia isolada e `validate_initiative.py` testa a interface, o trabalho, os alcances e os saves. Eles dependem dos arquivos legítimos, fontes e ferramentas do workspace de desenvolvimento; não são o instalador destinado ao jogador.
