# Licenças e componentes do instalador

[English](THIRD_PARTY.en.md) | **Português (Brasil)**

O código do instalador em `installer/` é distribuído sob GNU GPL versão 3, conforme `LICENSE.txt`. Essa licença não atribui direitos sobre o jogo, seus arquivos originais, vozes dos atores ou pesos de IA. O conteúdo de áudio sintético tem a proveniência descrita na documentação do projeto.

`vendor/blast.py` vem de `scripts/re/blast.py` do projeto Grille/Empire-Earth-Age-of-AI, commit `294da535444088b37c7a498ff1f6c20534f0ebc0`, distribuído sob a licença do projeto. A cópia foi alterada para validar o cabeçalho DCL e limitar a saída. O aviso de portabilidade de zlib contrib/blast.c foi conservado. A licença do algoritmo original de Mark Adler/zlib está em `vendor/ZLIB-LICENSE.txt`; a licença e a permissão adicional do projeto de origem acompanham esta pasta.

Os patches são BSDIFF40. O gerador local usou bsdiff4 1.4.4, mas a aplicação dos patches nesta pasta usa somente `bz2` e outras bibliotecas padrão do Python. Não é necessário instalar bsdiff4, PyTorch, Chatterbox ou os modelos de voz para instalar o complemento.
