# Instalar o Gold Customizations como complemento do Age of AI

**Nota da instalação local em desenvolvimento:** a etapa de [mineração animada e recuperação](docs/17-mineracao-animada-e-recuperacao.md) usa uma DLL estendida e dois bancos de gráficos adicionais. Ela não está contida no ZIP 1.1.0 descrito neste guia. Não reaplique o pacote anterior sobre essa instalação; o usuário confirmou seu funcionamento, mas a distribuição da etapa nova ainda exige preparar e testar o instalador correspondente e receber uma ordem de publicação.

Este pacote aplica as personalizações **em paralelo ao Age of AI**. Ele não instala nem substitui a DLL do mod principal. Inclui 24 patches diferenciais, os 140 WAVs completos e um instalador em Python com backup e desinstalação.

## Requisitos e compatibilidade

- Windows e Python **3.10 ou superior**. Não precisa instalar pacotes com pip.
- Cópia legítima do jogo com os arquivos originais correspondentes aos builds listados em `installer/manifest.json`.
- Age of AI completo junto ao executável de cada jogo que receberá o complemento.
- DLLs verificadas: release oficial **0.2** ou a build local **0.3-dev do commit 772db66**, identificadas por SHA-256.
- Espaço e permissão de escrita na pasta do jogo para os backups.

Os testes utilizaram os executáveis ingleses GOG. Outros lançamentos só são aceitos se seus bytes corresponderem às assinaturas suportadas. O instalador também reconhece a diferença isolada da flag LAA no EXE original, normalizando-a em memória antes do patch. Uma tradução ou outro patch desconhecido faz a operação parar antes de alterar arquivos.

| Arquivo original canônico | SHA-256 |
|---|---|
| Empire Earth.exe | `957e35d75ba80309d094cbfb7367f7c6d61c5fd19fc5f7ca3f2e1cf636a065ab` |
| EE-AOC.exe | `632246d25f0d7ab9729581a77b62de389422f3cdb638355ce59ad6deee9f9e0d` |

O complemento não oferece compatibilidade geral com todas as traduções, NeoEE ou outros mods de banco de dados. Arquivos soltos desconhecidos não são sobrescritos. Para AoC, pode ser necessária a pasta base do Empire Earth para os recursos herdados do SSA.

## 1. Instalar o Age of AI

Baixe o mod principal de [Grille/Empire-Earth-Age-of-AI](https://github.com/Grille/Empire-Earth-Age-of-AI/releases). Coloque seus arquivos completos junto a `Empire Earth.exe` e/ou `EE-AOC.exe`, conforme o jogo utilizado. O complemento não baixa DLLs nem instala uma versão de desenvolvimento automaticamente.

## 2. Baixar e extrair o complemento

Baixe o arquivo ZIP do complemento (`empire-earth-gold-customizations-addon-1.1.0.zip` na árvore local atualizada, ou `empire-earth-gold-customizations-addon-1.0.0.zip` na [última release já publicada no GitHub](https://github.com/Vilburgot/empire-earth-gold-customizations/releases/tag/addon-v1.0.0)). Extraia em uma pasta separada do jogo. Preserve a estrutura com `installer/` e `audio/generated/`.

O ZIP antigo `empire-earth-additional-voices.zip` contém apenas áudio. **Use o ZIP com “addon” no nome para instalar o conjunto completo.**

## 3. Conferir sem alterar nada

Feche o jogo. No PowerShell aberto na pasta extraída:

```powershell
py -3 installer/install.py install --root "C:\Games\GOG\Empire Earth Gold" --dry-run
```

O instalador verifica a DLL do Age of AI, os arquivos de origem, todos os patches e WAVs, e calcula os resultados antes da primeira escrita. `--dry-run` não cria backup nem altera o jogo.

Se as pastas tiverem nomes diferentes:

```powershell
py -3 installer/install.py install --root "D:\MeusJogos\EEGold" --ee-dir "D:\MeusJogos\EE1" --aoc-dir "D:\MeusJogos\EEAOC" --dry-run
```

Use o mesmo `--root` para instalar e desinstalar, pois ele determina onde fica o registro de recuperação. `--ee-dir` e `--aoc-dir` definem os destinos dos jogos.

## 4. Aplicar

```powershell
py -3 installer/install.py install --root "C:\Games\GOG\Empire Earth Gold"
```

Para aplicar também o perfil de efeitos reduzidos:

```powershell
py -3 installer/install.py install --root "C:\Games\GOG\Empire Earth Gold" --performance-profile
```

As chaves mínimas necessárias são ajustadas, preservando os demais valores do INI. O perfil de desempenho é opcional e não altera a preferência de GPU do Windows; essa preferência foi uma configuração local da instalação documentada.

Também existem os atalhos `Install.ps1` e `Uninstall.ps1` para ambientes que permitem executar scripts PowerShell:

```powershell
.\Install.ps1 -GameRoot "C:\Games\GOG\Empire Earth Gold" -DryRun
.\Install.ps1 -GameRoot "C:\Games\GOG\Empire Earth Gold" -PerformanceProfile
```

`--game ee` ou `--game aoc` limita a instalação a uma versão. O padrão `both` processa as versões encontradas. Nenhuma delas precisa estar em execução.

## 5. Verificar e jogar

```powershell
py -3 installer/install.py verify --root "C:\Games\GOG\Empire Earth Gold"
```

Abra o executável usual do jogo. Para testar 250 cidadãos, escolha um mapa original: o gerador próprio do Age of AI conserva sua limitação interna de 100. As minas de ouro, pedra e ferro aceitam até 12 aldeões simultâneos por mina (e o bônus Advanced Mining do AoC foi alinhado a 12 para não reduzir esse teto). Para a sede, escolha o bônus Elite Units Department no AoC e comece na Idade Média ou depois. O Staff Car está na Siege Factory desde WW1, com velocidade-base 18 e três melhorias até 21.

As novas vozes entram na mistura com as originais. Não é necessário deixar Python, Chatterbox ou um modelo de IA aberto durante a partida.

## Desinstalar

```powershell
py -3 installer/install.py uninstall --root "C:\Games\GOG\Empire Earth Gold" --dry-run
py -3 installer/install.py uninstall --root "C:\Games\GOG\Empire Earth Gold"
```

O registro fica em `.ee-gold-customizations/installation.json` e os backups em `.ee-gold-customizations/backups/`. Arquivos que já existiam são restaurados; arquivos acrescentados pelo instalador são retirados. Os backups permanecem disponíveis.

Se um arquivo gerenciado mudou depois da instalação, a desinstalação normal recusa sobrescrevê-lo. Preserve sua cópia antes de considerar `--force`. O instalador não remove a DLL do Age of AI e não desinstala o mod principal.

## Idempotência e instalações manuais

Executar o instalador novamente sobre o mesmo estado não reaplica os patches. Arquivos já iguais ao destino são apenas reconhecidos. Alterações manuais anteriores não são automaticamente adotadas como propriedade do instalador; a desinstalação recupera somente o que essa instalação gerenciada efetivamente mudou.

Os backups são específicos de cada máquina. Não copie o estado de instalação ou o backup de outra pessoa para tentar restaurar o seu jogo.

## O que o pacote distribui

Patches BSDIFF40 que derivam os novos arquivos de uma origem verificada, código-fonte do instalador, licenças e as 140 falas sintéticas. Não contém EXEs, DLLs, bancos completos, SSAs, gravações originais ou pesos de IA. O descompactador lê apenas os recursos necessários dos arquivos SSA locais.

O código do instalador está sob GPL versão 3, com os avisos de terceiros em `installer/THIRD_PARTY.md`. Isso não atribui direitos sobre os recursos originais do jogo ou as vozes dos atores.

## Desenvolvimento local posterior: vozes dos cidadãos

A etapa de 80 falas, descrita no [capítulo 18](docs/18-vozes-dos-aldeoes.md), já está instalada no computador de desenvolvimento e tem commit local. O ZIP 1.1.0 não contém esta etapa nem a DLL de mineração estendida. Não o reaplique nessa instalação. O novo ZIP de 80 WAVs contém somente mídia; os arquivos precisam também do registro nos bancos e do seletor nos EXEs. Os deltas arquivados exigem a base exata 6ced707 e não são um instalador universal. Uma atualização do pacote distribuível requer uma etapa própria de compatibilidade e testes.
