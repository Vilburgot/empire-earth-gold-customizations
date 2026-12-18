# Pacotes para download

[English](README.en.md) | **Português (Brasil)**

O instalador atual é a [versão 2.6.0](https://github.com/Vilburgot/empire-earth-new-horizons/releases/tag/setup-v2.6.0), com updates manuais, retorno de versão e recuperação. Os pacotes anteriores abaixo são snapshots históricos.

## Complemento instalável 1.1.0 (local)

`empire-earth-gold-customizations-addon-1.1.0.zip` reúne instalador, 24 patches diferenciais atualizados (incluindo o limite de 12 aldeões por mina) e 140 WAVs completos. Esse pacote antigo exige o Age of AI compatível instalado separadamente; para uma instalação nova, use o [guia atual](../INSTALL.pt-BR.md). O pacote tem backup, simulação, verificação e desinstalação. Quando esse pacote foi preparado, a release pública ainda era a `addon-v1.0.0`.

## Pacote anterior de novas vozes

O ZIP contém os 140 WAVs integrais sob `Data/Sounds/eevox/`, manifesto SHA-256 e instruções. Os arquivos são iguais aos de `audio/generated/`.

São as falas sintéticas adicionais, sem gravações originais, EXE, banco DAT ou pesos de modelo. Copiar o ZIP para uma instalação limpa não instala a lógica de alternância. Leia a [documentação de integração](../docs/07-vozes.md).

## Oitenta novas falas de cidadãos — somente mídia

[empire-earth-citizen-voices-80.zip](empire-earth-citizen-voices-80.zip) contém os 80 WAVs novos completos e manifesto. Não registra os sons nem instala o seletor. A integração local está documentada no [capítulo 18](../docs/18-vozes-dos-aldeoes.md), com oito deltas dependentes da base 6ced707. Os pacotes anteriores continuam congelados; nenhuma release nova foi publicada nesta etapa.


## Instalador Windows 2.0.0

O [EXE 2.0.0 e seus hashes](https://github.com/Vilburgot/empire-earth-new-horizons/releases/tag/setup-v2.0.0) instalam o conjunto completo da versão 2.0.0, incluindo Age of AI com extensão Gold,27 patches e220 vozes. O EXE é publicado como asset de release, em vez de incluir binários no histórico Git. [Guia](../INSTALL.pt-BR.md) e [build/testes](../docs/19-instalador-windows.md).
