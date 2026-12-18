# Publicação, origens e arquivos locais

[English](en/11-publicacao.md) | **Português (Brasil)**

Este capítulo registra a primeira publicação, com 140 falas, e o complemento 1.0.0. Para instalar o pacote atual, use o [guia de instalação](../INSTALL.pt-BR.md).

## Conteúdo publicado

- Documentação das decisões, correções, arquivos, endereços e limites.
- Catálogo de 100 unidades especiais e inventário de 211 unidades com seus sons.
- Roteiro, relatórios de geração e transcrição das 140 falas.
- **140 WAVs sintéticos completos**, com manifesto SHA-256.
- Duas amostras apenas de áudio novo, sem trechos de gravações originais.
- ZIP com os arquivos de mídia e sua estrutura de pastas.
- Scripts históricos selecionados e referências de recuperação.
- Verificadores de integridade sem escrita na instalação.

## Conteúdo local não publicado

EXEs, DLLs, SSAs, bancos DAT completos, SSTs, modelos gráficos, saves, gravações extraídas, pesos de IA e checkouts integrais de terceiros permanecem locais. As falas sintéticas adicionais foram incluídas integralmente na publicação.

Nos relatórios, a raiz da instalação foi substituída por `${GAME_ROOT}`, o workspace por `${WORKSPACE}` e o perfil pessoal por `${USERPROFILE}`. Tokens, credenciais, arquivos de ambiente e inventário de contas não são incluídos.

## Proveniência

| Componente | Origem |
|---|---|
| Jogo e recursos originais | instalação GOG local, não redistribuída |
| Age of AI | [Grille](https://github.com/Grille/Empire-Earth-Age-of-AI), release 0.2 verificada |
| Esquemas de bancos | [EE-modders/Empire-Earth---DB-Editor](https://github.com/EE-modders/Empire-Earth---DB-Editor) |
| Síntese | [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox), Nano local |
| Transcrição | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper), tiny.en e uma revisão base.en |
| Inspeção e testes | pefile, Capstone, Keystone e Unicorn |
| Documentos, roteiros e scripts de personalização | desenvolvimento do Gold Customizations |

As licenças de terceiros continuam próprias de cada projeto. Não se atribui aqui licença sobre o jogo, atores, personagens, recursos ou código de terceiros. A publicação não representa endosso dos desenvolvedores ou intérpretes.

## Origem sintética dos áudios

Os WAVs novos são síntese condicionada por amostras da instalação; não são gravações novas feitas pelos atores originais. A documentação explicita isso e conserva roteiro e ferramenta.

O ZIP permite baixar integralmente as falas sem obter pesos do sintetizador. Ele não inclui EXE nem banco do jogo e, sozinho, não habilita a alternância de uma instalação limpa.
# Atualização: complemento instalável

A release addon-v1.0.0 acrescenta o [instalador distribuível](../INSTALL.pt-BR.md), seus fontes, licenças e 24 patches diferenciais. Os deltas reconstroem os arquivos personalizados somente a partir de originais locais verificados; os arquivos completos do jogo continuam fora da distribuição. A DLL do Age of AI não acompanha o ZIP e deve ser instalada separadamente. As seções anteriores descrevem a publicação inicial.

