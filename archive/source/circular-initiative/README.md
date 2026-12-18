# Controles circulares de iniciativa: alteração local

[English](README.en.md) | **Português (Brasil)**

Esta pasta contém a mudança da interface sobre a versão 2.2.0. Ainda não há release ou instalador novo. A publicação deve esperar a próxima série de melhorias.

O patch altera três arquivos: os controles de iniciativa, os auxiliares da API de interface e o comando de inspeção usado nos testes. As cópias completas desses arquivos estão nas mesmas subpastas. Aplique o patch sobre a árvore modificada da 2.2.0, não diretamente sobre o upstream 772db66 sem as extensões Gold anteriores. Para o comportamento e a continuidade, consulte o [capítulo 22](../../../docs/22-controles-circulares-locais.md).

Os ícones originais ficam em `assets/ui/citizen-initiative`, na raiz do repositório. Cada jogo precisa dos 27 SSTs em `Data/Textures/eegc`; a DLL sozinha não contém as imagens. Os PNGs servem para conferir a arte. Os scripts PowerShell de geração estão em `archive/scripts`, também na raiz, e usam System.Drawing do Windows. Não incluem imagens ou fontes extraídas do jogo.

A compilação usa a mesma árvore `work/ageofai-update-772db66`, o llvm-mingw 20261202 para i686 e os geradores do projeto. Preserve `ui_control_set_always_dirty(b, 1)` junto com a chamada original de DrawText do UIButton na passagem de sobreposição: sem `SetAlwaysDirty`, o contador de quadros chega a zero após dois quadros e o terreno 3D cobre os medalhões.
