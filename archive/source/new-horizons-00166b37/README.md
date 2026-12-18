# Integração New Horizons sobre Age of AI 00166b37

[English](README.en.md) | **Português (Brasil)**

Esta pasta conserva os 14 arquivos modificados ou acrescentados sobre o Age of AI `00166b3715e0dd40fb9b91caa3e5bdd9b4685e69`. O conjunto reúne as extensões anteriores do New Horizons: mineração humana, cotas 12/16, controles circulares de Initiative e Search Range, persistência de preferências por cidadão, atendimento móvel da Ambulance e comandos do pipe de testes.

O patch `new-horizons.patch` foi aplicado a uma extração limpa desse commit e reproduziu todos os 14 arquivos após normalizar finais de linha CRLF/LF. Os hashes estão registrados em `manifest.json`.

A DLL compilada tem SHA-256 `a35fd15d55855e92c105864b227b2d0dedcccf7945ee44ccbc6892959f903e9e`. Em uma cópia limpa do commit `00166b3715e0dd40fb9b91caa3e5bdd9b4685e69`, aplique `new-horizons.patch` com `git apply`, aponte `CC` e `WINDRES` para o alvo `i686-w64-mingw32` do llvm-mingw 20261202 e `PY` para Python 3, e execute `sh build.sh`. O build regenera os cabeçalhos de persistência (67 blocos, incluindo `g_trade`, `g_contact` e `g_gold_policy`) e produz `ageofai.dll`, `ageofai_check.exe` e `ageofai_config.exe`.

A DLL depende dos bancos, gráficos, modelos, texturas, scripts de mapa e áudios instalados pelo New Horizons. Copiá-la sozinha para um jogo sem modificações deixa a instalação incompleta. Os scripts de validação e aplicação desta etapa ficam em `archive/scripts/new-horizons-00166b37` e usam caminhos e ferramentas locais do ambiente de desenvolvimento; não substituem o instalador para jogadores.

O código derivado mantém a GNU GPL versão 3 e a permissão adicional de integração (`LICENSE-EXCEPTION`) do Age of AI. Nenhum executável original, banco completo ou recurso proprietário de Empire Earth integra esta pasta. Consulte [os detalhes da atualização](../../../docs/26-atualizacao-ageofai-00166b37.md) e [o guia de funções e jogabilidade](../../../docs/23-guia-de-funcoes-e-jogabilidade.md).
