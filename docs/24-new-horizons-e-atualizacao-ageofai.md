# New Horizons e atualização do Age of AI

[English](en/24-new-horizons-e-atualizacao-ageofai.md) | **Português (Brasil)**

Em 14/12/2026, o projeto passou a se chamar **Empire Earth: New Horizons**. O nome anterior, Empire Earth Gold Customizations, continua em releases históricas, identificadores internos e arquivos de manutenção para preservar instalações e backups.

Esta etapa integra o Age of AI do commit `7e6164b6742c54399492eba0bfa12d35f53ae24a`, em lugar de `772db66e123b97fc28ab66b9117756e6898ca398`. É uma compilação de desenvolvimento da **0.3, ainda não lançada pelo upstream como release**. A última release empacotada consultada foi a 0.2. O código foi fixado nesse commit para permitir reprodução e testes.

O trabalho com animais adicionais ficou reservado para uma etapa futura. Nenhum modelo, textura ou definição do Extra Animals integra esta atualização.

## O que muda nas partidas

As mudanças abaixo vêm do Age of AI. Elas ampliam as decisões dos jogadores controlados pelo computador; não tornam automáticos os comandos militares do jogador humano.

| Mudança | Finalidade e efeito na partida |
|---|---|
| Bombardeiros atômicos | A IA passa a planejar seu uso contra alvos que considera valiosos, avaliar a defesa antiaérea e evitar atingir unidades de seu próprio lado ou de jogadores com quem não está em guerra. Isso torna a defesa aérea mais relevante nas épocas em que esses bombardeiros estão disponíveis. |
| Interceptação e escoltas | A IA organiza caças contra bombardeiros atômicos e pode acompanhar seus próprios bombardeiros com escoltas quando conhece caças inimigos na região. Ataques aéreos passam a depender mais da composição da força. |
| Retirada para tratamento | O padrão de `fall_back_hp` passa de 40% para 60% da vida. A IA tenta retirar feridos mais cedo, dando mais oportunidade de chegar ao hospital. Uma preferência explícita já configurada no INI é preservada pela integração. |
| Território dos aliados | A IA evita explorar minas e áreas de comida próximas às cidades aliadas e construir em seus territórios. A finalidade é reduzir a disputa econômica entre aliados. Isso não altera a iniciativa dos nossos aldeões humanos. |
| Muralhas | A IA considera mais a exposição à ameaça terrestre para decidir onde construir anéis de muralha, em vez de cercar todas as cidades da mesma forma. |
| Inícios sem cidade | Aliados procuram lugares próprios para se estabelecer, reduzindo o agrupamento de centros urbanos sobre a mesma área de recursos. |
| Alianças e inimigos em comum | Compartilhar um aliado deixa de impor paz automática entre inimigos. A relação pode se desgastar e levar a uma exigência de romper outra aliança; o objetivo é evitar que todas as IAs terminem num único bloco por encadeamento de alianças. |

Esses recursos dependem das condições da partida, das épocas e das decisões da IA. Compilar o código não comprova que cada situação ocorrerá numa partida específica. Os números de melhoria publicados nos testes do upstream não são benchmarks executados pelo New Horizons.

## Diplomacia experimental

O upstream também ampliou sua tela própria de diplomacia, com compartilhamento de renda, saída de alianças e ameaças. Ela é controlada por `[general] diplomacy_screen` e permanece **desligada na configuração local preservada**, com valor 0. A atualização não a ativa silenciosamente.

Quando essa tela é habilitada, um acordo de renda compartilha uma porcentagem dos recursos coletados pelo participante que paga. Não é um tributo fixo por minuto. A negociação precisa ser aceita, e seus termos alteram a renda disponível para cada lado. A lógica de avaliação diplomática agora usa o sistema novo de memória e opinião; a integração preserva os dados novos de persistência em vez de reinstalar a estrutura antiga.

Não foram ativados modelos de linguagem ou serviços externos durante esta atualização. As 220 falas adicionais do New Horizons continuam sendo áudios prontos.

## O que o New Horizons mantém

Os botões circulares **Initiative**, iniciativa de mineração dos homens ociosos, e **Search Range**, raio dessa procura, continuam com padrão ON / 20%. As cinco distâncias, seleção múltipla, ajuda, tarefas manuais e preferências individuais permanecem. O [guia de jogabilidade](23-guia-de-funcoes-e-jogabilidade.md) explica como usá-los e seus limites.

Também são preservados os 250 cidadãos nos mapas originais ampliados, os 1.000 pontos de civilização, o Rock Thrower minerador animado, as cotas de mineração 12/16, os transportes, a sede única do Elite Units Department no AoC e as 220 falas. A atualização dos componentes do Age of AI não substitui os executáveis, bancos ou mapas personalizados que implementam esses recursos.

O limite de 100 no gerador próprio do Age of AI e o limite de espaço virtual de até 4 GiB por processo x86 continuam. A troca de nome não altera essas condições.

## Integração e compatibilidade

As fontes modificadas foram transferidas para uma árvore separada baseada em 7e6164b. O conflito em `persist.c` foi resolvido mantendo tanto os novos blocos de diplomacia quanto `g_gold_policy`, que guarda as escolhas individuais dos aldeões. Os cabeçalhos de persistência e comandos de teste foram regenerados pelo build; a estrutura antiga `g_tr_pay`, removida pelo upstream, não foi reintroduzida.

As preferências existentes do INI que continuam disponíveis são preservadas ao aplicar o modelo de configuração atualizado. Arquivos de configuração personalizados que diferem da versão anterior são identificados e preservados. Não há atualização automática em segundo plano.

A aplicação local exige os jogos fechados, verifica os hashes anteriores e guarda backup dos arquivos substituídos e do manifesto. Uma falha de gravação aciona retorno dos arquivos já escritos. Os resultados da conferência devem acompanhar o registro da instalação.

## Validação e aplicação local

A compilação completa terminou com código 0. Os testes nativos passaram por 4.344 verificações no jogo base e 4.306 no AoC. A DLL final tem SHA-256 `ec98d3f5336b87b98a20df9f188ab056681ff2da938fa536c70c2b424c7a3a3e`.

- Cliques, ajuda, cinco alcances, seleção mista e construção com os botões circulares nos dois jogos.
- Doze quadros consecutivos por jogo com ambos os ícones visíveis, além da conferência durante mineração com carga.
- Initiative ON/OFF, respeito a ordens manuais, limite real do raio, save/load e passagem pelas 14/15 épocas.
- Mineração animada e entrega pelo Rock Thrower, retomada de coleta parada e combate após minerar. Cota normal de 12 e ampliada de 16 no AoC observadas em trabalho efetivo.
- Carregamento de saves anteriores à atualização, identificados pelo bloco antigo `g_tr_pay`, com restauração das preferências individuais e preservação dos arquivos de entrada.
- Patch aplicado sobre fontes upstream limpas, reproduzindo os 13 arquivos modificados após normalizar finais de linha.

A instalação real recebeu 39 arquivos novos ou atualizados. Dos 90 arquivos do snapshot anterior, 82 ficaram intactos; as alterações restantes são componentes do Age of AI. Os executáveis, bancos, mapas e 220 WAVs por jogo foram preservados. Os três `setup.eeai` personalizados existentes foram mantidos. A conferência final encontrou zero divergências no snapshot e o checker instalado reportou zero erros de configuração em cada jogo.

Backup local: `backup-new-horizons-20261214-171333`, na raiz da coleção. O plano inclui os hashes anteriores e posteriores, as cópias dos arquivos substituídos e o manifesto anterior. O script de aplicação arquivado contém a verificação e o retorno transacional de falhas; não é o instalador distribuível.

O [script de restauração local](../archive/restoration/restore_before_new_horizons.py) opera em conferência por padrão. A conferência real aprovou os 39 arquivos e backups, sem restaurá-los. `--apply` executa o retorno com os jogos fechados; `--repository-root` permite restaurar também o manifesto local. Ele recusa arquivos editados depois e caminhos fora da coleção. O retorno efetivo não foi executado sobre a instalação em uso.

Resultados em [reports/new-horizons-7e6164b](../reports/new-horizons-7e6164b), especialmente [conferência final](../reports/new-horizons-7e6164b/completion.json) e [instalação](../reports/new-horizons-7e6164b/installation.json). [Fontes e patch](../archive/source/new-horizons-7e6164b/README.md). Os testes de regressão comprovam a preservação dessas funções; não são uma avaliação completa da estratégia nuclear, das novas negociações, de multiplayer ou de campanhas prolongadas.

## Distribuição

A versão **2.4.0** reúne esta integração no instalador completo `EmpireEarthNewHorizons-Setup-2.4.0.exe`. A versão 2.3.0 permanece disponível como pacote anterior, com base 772db66. O mesmo EXE 2.4.0 atende instalação limpa e atualização direta de 2.0.0, 2.1.0, 2.2.0 ou 2.3.0, sem intermediárias.

O EXE distribuído passou pela instalação limpa e pelos quatro caminhos de atualização, incluindo retorno exato, nova atualização e desinstalação aos originais. A recuperação de uma operação interrompida também passou. Os testes dos jogos instalados pelo pacote conferiram 220 amostras, 14/15 épocas e os botões circulares em 12 quadros consecutivos, sem copiar componentes do mod por fora. Veja [o teste do instalador](../reports/windows-setup-tests.json), [a recuperação](../reports/windows-setup-recovery-tests.json) e os relatórios `windows-setup-upgrade-*-to-2.4.0.json` em [reports](../reports). Esses registros usam o SHA-256 do EXE 2.4.0; a evidência da 2.3.0 está arquivada com a versão no nome.

Uma futura distribuição precisa incluir todos os componentes e passar pelos testes de instalação limpa, atualização direta de cada versão gerenciada suportada, retorno, recuperação e desinstalação. Os registros das versões anteriores não devem ser sobrescritos para sugerir testes do novo EXE. O repositório passou a se chamar `empire-earth-new-horizons`, com redirecionamento do endereço anterior. A pasta `.ee-gold-customizations` é mantida para compatibilidade.

## Fontes

- [Age of AI fixado em 7e6164b](https://github.com/Grille/Empire-Earth-Age-of-AI/tree/7e6164b6742c54399492eba0bfa12d35f53ae24a).
- [Changelog dessa revisão](https://github.com/Grille/Empire-Earth-Age-of-AI/blob/7e6164b6742c54399492eba0bfa12d35f53ae24a/docs/changelog.md).
- [Releases oficiais](https://github.com/Grille/Empire-Earth-Age-of-AI/releases).
