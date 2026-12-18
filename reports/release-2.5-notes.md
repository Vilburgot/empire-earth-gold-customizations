## Ambulâncias, mísseis e vozes robotizadas

[English](release-2.5-notes.en.md) | **Português (Brasil)**

A **Ambulance**, ambulância, passa a ser produzida no **Hospital desde a Primeira Guerra Mundial**, por **500 de ouro e 800 de ferro**, com tempo-base de 65 segundos. Depois de dois segundos parada, trata automaticamente as unidades elegíveis no alcance do hospital. Não transporta passageiros. O modelo militar clássico vale até a Era Moderna; na Era Digital, os veículos já existentes e os novos passam a usar o modelo moderno/futurista.

Os mísseis nucleares recebem raio destrutivo de **3,5 para 7,0**, com velocidade e aceleração **20% maiores**. Dobrar o raio corresponde a aproximadamente quatro vezes a área geométrica. A bomba nuclear lançada por aviões não recebe essa alteração.

Os cidadãos robôs Nano/Space do **Art of Conquest** usam **três variantes masculinas e três femininas**, em inglês, geradas com voz humana e tratamento metálico. O jogo base mantém seus 220 WAVs; o AoC armazena 226, contando os legados preservados para retorno. Os dois perfis robóticos sorteiam apenas as três variantes novas de cada sexo.

[Funcionamento, imagens, atributos e resultados dos testes](https://github.com/Vilburgot/empire-earth-new-horizons/blob/main/docs/25-ambulancias-misseis-e-vozes-robotizadas.md).

## Instalar ou atualizar

Baixe **EmpireEarthNewHorizons-Setup-2.5.0.exe**, feche os jogos, escolha a pasta e use **Conferir compatibilidade → Instalar / atualizar**. Para conferir as novas tecnologias, comece uma partida nova.

O mesmo EXE instala sobre o jogo vanilla compatível ou atualiza diretamente de **2.0.0, 2.1.0, 2.2.0, 2.3.0 ou 2.4.0**. Inclui o Age of AI 7e6164b com a extensão New Horizons, 29 patches, modelos, texturas, ícones, áudios completos, ferramentas, licenças e fontes. Não exige releases intermediárias, Python, Age of AI separado ou downloads durante a instalação. As atualizações continuam manuais pelo GitHub.

As funções anteriores permanecem: 250 cidadãos nos mapas originais ampliados, 1.000 pontos, transportes na Siege Factory, Cargo Truck com capacidade 12, Staff Car 18–21, Elite Units Department com sede única no AoC, Rock Thrower minerador, cotas 12/16 e os círculos de Initiative/Search Range. Initiative permite que cidadãos homens procurem minérios após 30 segundos sem ordem e sem carga; Search Range define o raio dessa busca, com padrão de 20% do lado do mapa. [Guia para conhecer e usar as funções](https://github.com/Vilburgot/empire-earth-new-horizons/blob/main/docs/23-guia-de-funcoes-e-jogabilidade.md).

Requer Windows de 64 bits e arquivos ingleses GOG reconhecidos pelo manifesto. O jogo original não está incluído. Pacotes Python 1.0/1.1 precisam ser desinstalados pelo instalador original antes da migração. O gerador próprio do Age of AI conserva o teto de 100 cidadãos; o motor continua x86, com até 4 GiB de espaço virtual por processo via LAA.

## Validação e limites

O EXE foi testado em instalação limpa e nos cinco saltos diretos das versões gerenciadas anteriores, incluindo retorno exato, nova atualização, desinstalação aos originais e recuperação de interrupção. As preferências e os backups originais são preservados. Os testes nativos usaram os jogos instalados pelo pacote, sem copiar componentes do mod por fora: áudios, todas as eras, círculos, produção da ambulância, custo, cura e mudança de modelo.

O atendimento parado e em movimento, a sobreposição com hospital e o save/reload também foram conferidos em cópias isoladas. O ICBM 225 passou pela comparação de impacto contra a configuração antiga. **No míssil especial 750 do AoC, os atributos foram conferidos, mas o voo e o impacto pela sequência normal ainda precisam de validação.** O roteiro com um projétil criado separadamente não foi aprovado e está documentado.

Multiplayer, campanhas longas, todas as combinações de bônus e a migração das novas tecnologias para saves anteriores não estão demonstrados por esses testes. Os modelos das ambulâncias são os modelos iniciais desta versão; imagens e gerador acompanham as fontes.

O EXE não tem assinatura digital. Compare o download com **SHA256SUMS.txt**. O arquivo de fontes inclui os modelos, o gerador, as fontes correspondentes e os áudios adicionais completos. [Instalação, retorno e recuperação](https://github.com/Vilburgot/empire-earth-new-horizons/blob/main/INSTALL.md).

## Licença e contribuições

Código sob GPL-3.0, com a permissão adicional do Age of AI preservada. Forks, correções e contribuições são bem-vindos. New Horizons é mantido por Vilburgot; o Age of AI é de Grille e colaboradores. Os recursos originais do jogo continuam pertencendo aos seus titulares.
