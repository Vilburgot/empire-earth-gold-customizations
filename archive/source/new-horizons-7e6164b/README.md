# Integração New Horizons sobre Age of AI 7e6164b

[English](README.en.md) | **Português (Brasil)**

Esta pasta guarda os 13 arquivos modificados e o patch completo da integração. O manifesto registra os hashes. O patch foi aplicado a uma extração limpa do commit upstream; todos os arquivos resultantes correspondem às fontes usadas no build, após normalizar CRLF/LF.

Base: [Age of AI 7e6164b6742c54399492eba0bfa12d35f53ae24a](https://github.com/Grille/Empire-Earth-Age-of-AI/tree/7e6164b6742c54399492eba0bfa12d35f53ae24a). As mudanças incluem mineração humana, cotas, rotina de trabalho, controles circulares, comandos de teste e persistência das escolhas individuais. Os novos blocos de diplomacia do upstream foram preservados.

Em uma cópia limpa do upstream, aplique `new-horizons.patch` com `git apply`, configure CC para o compilador i686-w64-mingw32-clang do llvm-mingw 20261202 e PY para Python e execute `sh build.sh`. O build executa seus verificadores, regenera os cabeçalhos e produz a DLL e as ferramentas. Não é um instalador para o jogador.

A DLL validada tem SHA-256 `ec98d3f5336b87b98a20df9f188ab056681ff2da938fa536c70c2b424c7a3a3e`. Os 27 SSTs próprios de `assets/ui/citizen-initiative` continuam necessários nos dois jogos, além dos bancos, mapas e demais componentes documentados. Não instalar apenas a DLL sobre um jogo vanilla.

O código derivado conserva GPL-3.0 e LICENSE-EXCEPTION do upstream. A pasta não contém executáveis, bancos completos ou recursos originais do jogo. Veja [a explicação da atualização](../../../docs/24-new-horizons-e-atualizacao-ageofai.md) e [o guia de jogabilidade](../../../docs/23-guia-de-funcoes-e-jogabilidade.md).
