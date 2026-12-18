# Fontes do atendimento móvel

[English](README.en.md) | **Português (Brasil)**

Esta pasta conserva os 14 arquivos modificados sobre o Age of AI `7e6164b6742c54399492eba0bfa12d35f53ae24a`, incluindo as extensões anteriores de mineração e interface. O patch foi aplicado a uma extração limpa desse commit e reproduziu as fontes depois de normalizar CRLF/LF. Os hashes estão em `manifest.json`.

A DLL produzida tem SHA-256 `4653d73e7a1d4c604506aaf9dd4e17d454b45fe220b67071206f3689b0cc8dbb`. O build completo usa llvm-mingw 20261202, alvo i686, e os verificadores do upstream. Em uma cópia limpa, aplique `new-horizons.patch`, configure `CC` e `PY` e execute `sh build.sh`.

O arquivo novo `dll/engine/ambulance.c` restringe o efeito nativo de cura da unidade 630 ao período após dois segundos parada. Os hospitais e demais fontes seguem as funções originais. Os endereços dos dois jogos são conferidos antes de alterar os dois pontos da tabela virtual. O estado temporário de movimento não é acrescentado aos saves. O comando `newh` pertence ao pipe de testes do mod.

A DLL depende dos bancos, gráficos, modelos, texturas e sons correspondentes. Copiá-la isoladamente não instala a ambulância nem as outras personalizações. O gerador original dos modelos fica em `tools/generate_ambulance_assets.py`, na raiz do repositório. Scripts de preparação e testes desta etapa estão em `archive/development/medical-update`; são registros do workspace de desenvolvimento, com dependências locais, e não um instalador portátil.

O código derivado mantém GPL-3.0 e a permissão adicional do Age of AI. Nenhum banco completo, executável original, gravação de referência ou código decompilado do OpenEE integra esta pasta. Consulte o [funcionamento e os limites dos testes](../../../docs/25-ambulancias-misseis-e-vozes-robotizadas.md) antes de preparar uma distribuição.
