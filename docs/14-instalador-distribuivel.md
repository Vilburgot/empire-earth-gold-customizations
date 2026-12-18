# Instalador distribuível do complemento (1.0.0 publicado / 1.1.0 local)

[English](en/14-instalador-distribuivel.md) | **Português (Brasil)**

Este capítulo descreve o instalador Python antigo. Para instalar a versão atual pelo EXE, siga o [guia de uso](../INSTALL.pt-BR.md). O instalador antigo já dispensava a execução manual dos scripts históricos. O pacote instala as personalizações junto ao Age of AI e preserva a DLL do mod principal. Seu código está em [installer/](../installer), com atalhos PowerShell na raiz.

## Conteúdo e reconstrução

São 24 deltas BSDIFF40: nove para Empire Earth e quinze para AoC. Na revisão local `1.1.0` ocupam 34.065 bytes (`34.053` na release `1.0.0` publicada). O manifesto descreve origem, destino, tamanho e hashes SHA-256 de cada delta e dos 140 WAVs. O instalador usa apenas a biblioteca padrão do Python 3.10+, incluindo bz2 para ler os deltas. Não depende de bsdiff4 durante a instalação.

Para executáveis, Language.dll e scripts RMV, a origem é o arquivo local com hash exato. Os bancos originais são lidos dos SSAs locais, considerando os recursos herdados do jogo base pelo AoC. Nenhum SSA é regravado. Os resultados são gravados como bancos soltos em Data/db, conforme a instalação validada. O descompactador PKWARE deriva do leitor do Age of AI, com os avisos de licença preservados.

O instalador aplica os mesmos arquivos finais testados nesta máquina: menu de 250 cidadãos, scripts ampliados, 1.000 pontos, limite de 12 aldeões por mina (e Advanced Mining alinhado a 12 no AoC), transportes, Cargo Truck para 12 pessoas, Staff Car 18–21, sede Elite Units Department exclusiva por jogador no AoC e integração das 140 vozes. A configuração obrigatória inclui os valores necessários à integração; o perfil gráfico reduzido exige uma opção explícita.

## Verificação antes da escrita

Todos os resultados são reconstruídos e conferidos antes de criar o backup ou alterar o jogo. A verificação abrange o hash da DLL do Age of AI, a origem dos patches, seus bytes e os hashes finais. EXEs originais com a flag LAA desligada são normalizados em memória; outras diferenças não são ignoradas.

Arquivos soltos de outros mods e versões desconhecidas são recusados. A compatibilidade validada é com os builds GOG ingleses e Age of AI 0.2 ou a DLL compilada de 772db66. Novas versões devem ser avaliadas e adicionadas ao manifesto, evitando declarar compatibilidade automaticamente.

## Recuperação

O instalador mantém cópias locais, hashes e registro de transação em .ee-gold-customizations. As gravações usam arquivos temporários e substituição atômica por arquivo. Uma exceção de instalação aciona a restauração dos arquivos da transação. Isso não constitui uma transação atômica de todos os arquivos em caso de perda de energia; o registro de recuperação e as cópias permanecem no disco.

A desinstalação confere os backups e os hashes atuais antes da primeira restauração. Recusa sobrescrever mudanças posteriores, salvo uso explícito de --force. Remove apenas arquivos novos que efetivamente instalou. Arquivos que já estavam no estado final são reconhecidos e não adotados; portanto uma instalação manual anterior não passa a ter desinstalação automática completa.

## Testes executados

Uma coleção de teste foi montada com os arquivos originais verificados, SSAs locais, Age of AI 0.2 e EXEs sem LAA. As duas versões receberam o complemento. Todos os 24 arquivos reconstruídos ficaram byte a byte iguais aos arquivos finais da instalação validada. Foram exercitados:

- Simulação completa sem mutação ou backup.
- Recusa de EXE desconhecido, banco solto de outro mod, DLL não validada e delta corrompido, sempre antes de qualquer alteração.
- Instalação com perfil opcional, verificação dos 304 arquivos de conteúdo e das configurações obrigatórias.
- Segunda instalação sem alterações.
- Proteção contra desinstalação sobre um INI modificado depois da instalação.
- Simulação da restauração e desinstalação completa, com retorno exato aos bytes anteriores e remoção somente dos arquivos adicionados.

O [relatório de integração](../reports/addon-installer-tests.json) registra esses resultados. Esses testes comprovam a instalação e recuperação de arquivos. Os testes de execução do jogo com Age of AI atualizado estão documentados [separadamente](13-atualizacao-772db66-e-staff-car.md), incluindo partidas com 250 cidadãos e carregamento das 140 amostras em ambas as versões.

## Distribuição e licenças

O ZIP contém código-fonte, manifestos, deltas e os 140 WAVs sintéticos completos. Não inclui executáveis completos, DLLs, SSAs, bancos completos, gravações originais ou pesos dos modelos. A DLL de desenvolvimento citada na documentação permanece uma compilação local: o complemento não a instala nem a baixa.

O instalador é distribuído sob GPLv3, com a exceção e os avisos aplicáveis preservados em [THIRD_PARTY.md](../installer/THIRD_PARTY.md). Esses textos não concedem direitos sobre o jogo ou as vozes dos atores. O arquivo ZIP do complemento pode ser obtido na release addon-v1.0.0; o ZIP anterior de vozes continua disponível para quem deseja somente os áudios.
