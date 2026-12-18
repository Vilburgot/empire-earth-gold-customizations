# Versões e referências de reprodução

[English](en/12-reprodutibilidade.md) | **Português (Brasil)**

## Versões usadas no desenvolvimento

| Componente | Identificador registrado |
|---|---|
| Age of AI no primeiro snapshot | release 0.2; DLL SHA-256 na documentação histórica de memória |
| Age of AI no estado atual | 0.3-dev, commit `772db66e123b97fc28ab66b9117756e6898ca398`; detalhes no capítulo 13 |
| Checkout Age of AI consultado | `294da535444088b37c7a498ff1f6c20534f0ebc0` |
| Código Chatterbox usado | `ab55923c27757c90cfcc407baa57dc25a7d25217` |
| Modelo `ResembleAI/chatterbox-nano` | snapshot `71ccd1d0081b430592cea481f4307e764e07bc64` |
| `Systran/faster-whisper-tiny.en` | snapshot `0d3d19a32d3338f10357c0889762bd8d64bbdeba` |
| `Systran/faster-whisper-base.en` | snapshot `3d3d5dee26484f91867d81cb899cfcf72b96be6c` |
| Python do ambiente de síntese | CPython 3.11.18 |

## Pacotes principais do ambiente de voz

| Pacote | Versão observada |
|---|---|
| chatterbox-tts | 0.1.7, instalado a partir do checkout acima |
| torch | 2.6.0+cpu |
| torchaudio | 2.6.0+cpu |
| transformers | 5.2.0 |
| numpy | 1.26.4 |
| librosa | 0.11.0 |
| soundfile | 0.14.0 |
| faster-whisper | 1.2.1 |
| ctranslate2 | 4.9.3 |

Essas versões registram o ambiente que produziu os arquivos. As dependências indiretas não estão todas fixadas em um lockfile. As dependências e os binários de terceiros permanecem nos próprios projetos. O repositório não inclui a máquina virtual, o ambiente Python completo ou pesos de modelos.

## Parâmetros do lote

- Modelo Nano, CPU, quatro threads de geração.
- Cinco frases para cada um dos 28 perfis do plano.
- Condicionamento de locutor preparado uma vez por perfil.
- Referência concatenada com pausas, repetida quando curta e limitada a 12 segundos.
- `temperature=0.7` no lote.
- Semente `43000 + índice_do_perfil * 10 + índice_da_frase`.
- Pequenas margens de silêncio e ajuste de nível à referência.
- Exportação final PCM U8, mono, 22050 Hz.

Os textos, a ordem dos perfis e as referências nominais estão no [plano](../catalogs/Plano-de-falas.json). As amostras originais que condicionaram o modelo permanecem locais. Sem elas, esses parâmetros não reproduzem exatamente a voz; mesmo com as mesmas referências, diferenças de bibliotecas ou plataforma podem produzir WAVs diferentes.

## Reprodução de evidências sem sintetizar

`tools/verify_repository.py` usa apenas a biblioteca padrão do Python para verificar os WAVs já produzidos, hashes, ZIP, catálogos e links. Isso permite conferir o material publicado sem instalar PyTorch ou baixar modelos.

`tools/verify_installation.py` também é de leitura: compara os arquivos relevantes do snapshot com o manifesto atual, confere x86/LAA, a seção de voz, o padrão de 250 cidadãos, o orçamento 1000 e os 140 WAVs de cada instalação. O manifesto passou de 27 para 33 arquivos após a atualização, incluindo as tabelas de melhorias do Staff Car e as ferramentas atuais do mod. Um hash diferente pode ser uma atualização posterior legítima; o verificador não tenta corrigi-lo automaticamente.

## Arquivos antigos não equivalem a um pipeline novo

Os scripts em `archive/` preservam a lógica histórica, inclusive etapas corrigidas depois. Seu layout de caminhos é o do workspace original. Na etapa inicial, esses scripts ainda precisavam de identificação dos builds, diretórios parametrizados, sequência final de alterações e testes a partir de uma cópia limpa. O instalador foi desenvolvido depois; o [guia atual](../INSTALL.pt-BR.md) descreve seu uso.
