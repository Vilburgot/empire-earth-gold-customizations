# New Horizons 2.6.0 — diplomacia, comércio e documentação bilíngue

[English](release-2.6-notes.md) | **Português (Brasil)**

New Horizons amplia o Empire Earth Gold com inícios maiores, transportes de cenário, unidades especiais, controles de mineração e falas sintéticas. A versão 2.6.0 mantém esses recursos e integra a revisão de desenvolvimento `00166b3715e0dd40fb9b91caa3e5bdd9b4685e69` do Age of AI.

## O que muda nas partidas

Em mapas aleatórios sem equipes fixas, o **primeiro contato** abre a diplomacia depois de as civilizações se avistarem ou entrarem em combate; aliados compartilham contatos. Vem ligado por padrão. Campanhas, cenários, equipes travadas e saves anteriores mantêm o comportamento prévio. Use `[general] first_contact=0` para que todos se conheçam desde o início.

As trocas de recursos da IA passam a considerar estoques e gastos planejados. A falta de um recurso aumenta seu valor; a sobra diminui. A IA pode propor trocas após uma carência prolongada, e recusar não reduz opinião. Convites de aliança ao humano expiram em cinco minutos; as mensagens diferenciam silêncio de propostas que perderam o sentido por uma paz ou outra aliança.

As alianças também consideram inimigos em comum, ajuda militar, saída pacífica e partilha do tributo de vassalos. Vassalos podem se ressentir dos tributos e se rebelar quando o suserano enfraquece. Essas regras afetam as decisões do computador; os comandos militares e diplomáticos humanos continuam manuais. A tela opcional de diplomacia permanece desligada por padrão. [Regras completas e evidências da integração](../docs/26-atualizacao-ageofai-00166b37.md).

## Inglês e português

A página inicial do GitHub abre em inglês. Os links **English | Português (Brasil)** trocam o idioma. A documentação inclui os 26 capítulos técnicos e históricos, guias de instalação e contribuição, changelog, catálogo e explicações dos arquivos de fontes. Licenças oficiais, código, hashes e evidências estruturadas mantêm sua forma original. [Índice da documentação](../docs/README.pt-BR.md).

Quem chega agora pode começar pelo [guia de jogabilidade](../docs/23-guia-de-funcoes-e-jogabilidade.md). **Initiative**, por exemplo, permite que aldeões homens procurem pedra, ouro ou ferro descobertos após 30 segundos sem ordem ou carga. Começa ON. **Search Range** limita o raio a 10/15/20/30/40% do lado do mapa, com padrão de 20%. Desligar Initiative preserva trabalhos atuais e ordens manuais. Os círculos continuam acima e à direita de Stop.

## Um instalador completo

Baixe `EmpireEarthNewHorizons-Setup-2.6.0.exe`, feche os jogos, selecione a raiz da instalação e use **Conferir compatibilidade → Instalar / atualizar**. Ele instala no vanilla compatível ou atualiza diretamente as versões gerenciadas **2.0.0, 2.1.0, 2.2.0, 2.3.0, 2.4.0 ou 2.5.0**. Não exige intermediárias, Age of AI/áudios separados, Python ou internet durante a instalação. Os updates continuam manuais pelo GitHub.

O pacote mantém as ambulâncias e os dois modelos, 250 cidadãos nos mapas originais ampliados, 1.000 pontos, mineração normal 12/Advanced Mining 16 no AoC, Rock Thrower minerador animado e combatente, Cargo Truck com capacidade 12, Staff Car 18–21, sede única do Elite Units Department no AoC e todos os áudios: 220 arquivos no base e 226 no AoC. Backups originais e preferências do INI são preservados; retorno, recuperação e desinstalação continuam disponíveis. [Guia de instalação](../INSTALL.pt-BR.md).

## Validação e limites

O EXE publicado é conferido em instalação limpa e nos seis saltos diretos, com preferências preservadas, retorno exato, nova atualização, desinstalação aos originais e recuperação de interrupção. Os jogos instalados pelo pacote são conferidos nos áudios das 14/15 épocas, círculos e produção, custo, cura e troca de modelo da ambulância na Era Digital. Evidências anteriores permanecem em arquivos com a versão no nome.

Requer Windows de 64 bits e arquivos ingleses GOG reconhecidos. O jogo original não é distribuído. O motor continua x86: LAA permite até 4 GiB de espaço virtual por processo. O gerador próprio do Age of AI mantém o teto de 100 cidadãos. Multiplayer, campanhas longas, todas as combinações de bônus e voo/impacto normal do míssil 750 do AoC continuam sem validação. Os testes de atualização não demonstram o equilíbrio das novas decisões diplomáticas e comerciais em partidas longas.

O EXE não tem assinatura digital. Compare com `SHA256SUMS.txt`. Fontes correspondentes completas, recursos próprios do complemento e todos os áudios sintéticos acompanham o ZIP de fontes.

## Licença e contribuições

Código GPL-3.0, preservando a permissão adicional do Age of AI e os avisos externos. Forks, correções e contribuições são bem-vindos. Vilburgot mantém o New Horizons; Grille e colaboradores desenvolvem o Age of AI. Os recursos originais continuam pertencendo aos seus titulares.
