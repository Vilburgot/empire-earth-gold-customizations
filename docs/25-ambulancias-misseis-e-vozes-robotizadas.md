# Ambulâncias, mísseis e vozes robotizadas

[English](en/25-ambulancias-misseis-e-vozes-robotizadas.md) | **Português (Brasil)**

O New Horizons 2.5.0 acrescenta ambulâncias, ajusta os mísseis nucleares e muda as vozes dos cidadãos robôs. Mantém o Age of AI `7e6164b` e reúne as personalizações anteriores no mesmo instalador. Os relatórios distinguem os testes concluídos das verificações pendentes.

## Ambulance no hospital

A **Ambulance**, ambulância, leva atendimento médico até as tropas. É produzida no **Hospital** a partir de **Atomic Age — WW1**, a Primeira Guerra Mundial, nos dois jogos. Selecione um hospital concluído e use o botão do veículo. O custo é **500 de ouro e 800 de ferro**, com tempo-base de **65 segundos**. A unidade tem **600 pontos de vida** e velocidade-base **18**.

Mova a ambulância para perto das unidades feridas e mande parar. Depois de **dois segundos parada**, ela pode tratar automaticamente as unidades elegíveis dentro da área. Durante o movimento, o tratamento fica suspenso. Ela usa as regras nativas de cura do hospital, incluindo os filtros de aliança e de unidades reparáveis; não recebe uma rotina própria de perseguir pacientes.

O alcance acompanha o hospital: ambos usam o mesmo efeito de cura e a mesma escala de área. Na configuração conferida em jogo, o raio foi **9 unidades de terreno** para o hospital e para as duas ambulâncias observadas. As quatro pesquisas nativas que substituem o efeito de cura do hospital também receberam uma aplicação equivalente à ambulância. A regra nativa mantém o efeito mais forte; aproximar várias fontes não deve somar suas taxas de tratamento.

A ambulância **não transporta passageiros** e não tem ataque. Seu custo torna o apoio médico móvel uma decisão econômica, e sua vulnerabilidade exige proteção. A disponibilidade foi acrescentada aos dados de todos os jogadores; ainda não existe uma estratégia específica para o Age of AI decidir quando produzi-la.

## Dois modelos para todas as eras seguintes

| Período | Modelo |
|---|---|
| Primeira Guerra, Segunda Guerra e Era Moderna | Veículo militar clássico, com compartimento médico. |
| Era Digital, Nano e Espacial | Van médica moderna, com detalhes de estilo futurista. |

O hospital oferece uma única unidade chamada **Ambulance**. Ao entrar na Era Digital, o jogo troca o modelo e o ícone, inclusive nas ambulâncias já existentes. Não há duas opções de compra concorrentes. Empire Earth conserva a versão moderna até sua última era; a Era Espacial pertence ao Art of Conquest.

Os dois modelos CEM, suas texturas e seus ícones foram criados para o complemento. Incluem quadros de repouso, deslocamento e destruição. Os símbolos médicos são cruzes brancas em painéis coloridos.

![Ambulância clássica no jogo](../assets/ambulance/classic-native.png)

![Ambulância moderna no jogo](../assets/ambulance/future-native.png)

## Maior raio destrutivo dos mísseis nucleares

O raio destrutivo configurado passa de **3,5 para 7,0**. Dobrar o raio corresponde a aproximadamente **quatro vezes a área geométrica**, embora o dano efetivo ainda dependa das regras do motor, dos alvos e do terreno. A alteração também foi aplicada às bases lançadoras: o motor obtém delas os atributos usados no impacto, e editar somente o projétil não seria suficiente.

O ICBM passa de velocidade **4,7 para 5,64**, aumento de **20%**. O míssil da base do Art of Conquest passa de **2,2 para 2,64**. A aceleração dos dois também cresce 20%. Esses valores são unidades internas do motor; não representam diretamente segundos de viagem. A subida e a trajetória continuam obedecendo ao comportamento original.

O ajuste cobre os objetos `67`, `225`, `749` e `750`, conforme a edição do jogo. A bomba nuclear lançada por aviões, objeto `500`, e os demais armamentos não recebem esse aumento. O tamanho do efeito visual da explosão não foi ampliado globalmente.

## Falas humanas robotizadas

No Art of Conquest, os cidadãos robôs das eras Nano e Espacial recebem **três variantes masculinas e três femininas**, em inglês. As gravações foram geradas com voz humana e receberam tratamento de som metálico. Os perfis deixam de sortear os grunhidos originais compartilhados pelas duas vozes.

| Perfil | Falas |
|---|---|
| Masculino | “Awaiting your command.”; “Coordinates received.”; “Work sequence engaged.” |
| Feminino | “Systems ready for your command.”; “Coordinates confirmed.”; “Beginning the assigned task.” |

Os arquivos são WAV mono de 22.050 Hz, PCM de 8 bits, carregados pelo próprio jogo. Não há síntese nem conexão com serviços de IA durante a partida. Os demais perfis de voz continuam usando seus conjuntos anteriores.

Os 16 arquivos futuros da etapa anterior permanecem armazenados para compatibilidade e retorno, mas os dois perfis robóticos passam a sortear apenas as três variantes novas de cada sexo. Por isso, **226 arquivos armazenados não significam 226 falas ativas ao mesmo tempo**. Empire Earth, que não possui esses cidadãos robôs do AoC, conserva o conjunto anterior.

## Como conferir na partida

1. Comece uma partida nova na Primeira Guerra, conclua um hospital e reúna 500 de ouro e 800 de ferro. Confira a opção Ambulance e produza o veículo.
2. Coloque uma unidade ferida perto da ambulância, deixe o veículo parado por dois segundos e acompanhe seus pontos de vida. Mova a ambulância para conferir a suspensão do atendimento.
3. Avance até a Era Digital e confira a mudança de modelo e ícone no mesmo veículo.
4. No AoC, avance até Nano ou Espacial e selecione os cidadãos dos dois sexos para ouvir as novas respostas.

Uma partida nova é a referência para conferir tecnologias acrescentadas ao banco de dados. O salvamento e a reabertura de uma partida criada com esta etapa são testados separadamente da migração de saves anteriores à inclusão da ambulância. Multiplayer, todas as combinações de bônus e campanhas longas ainda precisam de testes próprios.

## Resultado da validação local

Os dois jogos concluíram a produção da ambulância pelo hospital, com desconto exato de 500 de ouro e 800 de ferro. Antes da Primeira Guerra, a tecnologia ficou indisponível. A unidade ferida passou de 10 para 40 pontos de vida em seis segundos ao lado da ambulância parada; durante o trecho observado em movimento, ficou com 10. Hospital e ambulância juntos não duplicaram o tratamento, e o hospital continuou curando enquanto o veículo se movia.

A troca de modelo na Era Digital, o salvamento e a reabertura da partida passaram nos dois jogos. O hospital e as ambulâncias carregadas do save apresentaram raio 9 e a mesma intensidade de tratamento. As unidades permaneceram selecionáveis nas eras futuras restantes.

No teste de impacto do ICBM `225`, um alvo a cinco unidades do ponto de referência sobreviveu com os atributos antigos e foi destruído com os novos; outro a dez unidades permaneceu intacto. O míssil em voo atingiu velocidade 5,64. O disparo foi iniciado pela rotina nativa da arma em uma cópia isolada; esse roteiro não valida todos os cliques e requisitos da base no jogo normal.

Para a base especial do AoC, `749`, e seu míssil `750`, os novos atributos foram conferidos. O roteiro que tentou lançar um míssil criado separadamente não reproduziu a sequência de produção, armazenamento e disparo e permaneceu parado. **O voo e o impacto desse segundo modelo ainda precisam de uma conferência pela interface normal.** Os resultados desse roteiro não foram contados como aprovação.

As seis gravações passaram pela conferência de formato e pelo reconhecimento de texto. O AoC carregou 226 amostras distintas, contando os arquivos legados, e os cidadãos das eras Nano e Espacial apontaram para os três novos IDs de cada sexo. Esse teste de carregamento não constitui uma avaliação auditiva da interpretação das vozes.

Os relatórios ficam em [reports/local-medical-update](../reports/local-medical-update). O backup anterior à instalação é `backup-new-horizons-medical-20261214-223538`, na raiz do jogo, com `Restore-Previous.ps1`. A restauração foi testada em uma cópia isolada: preservou edições posteriores, restituiu os arquivos anteriores, removeu os novos e aceitou uma segunda execução sem alterações adicionais.

## Instalação e atualização na 2.5.0

O instalador completo inclui todos os modelos, texturas, sons e patches necessários. Instala diretamente sobre o vanilla compatível ou atualiza de 2.0.0, 2.1.0, 2.2.0, 2.3.0 e 2.4.0, sem releases intermediárias. A matriz do EXE passou nesses cinco saltos, com retorno exato, nova atualização, desinstalação aos originais e recuperação de interrupção.

Os jogos instalados pelo próprio pacote passaram pelo carregamento de 220/226 amostras, todas as eras e os controles circulares. A produção da ambulância pelo hospital, o desconto dos recursos, o atendimento e a troca de modelo também foram repetidos nessa instalação, sem copiar arquivos do mod por fora. Os [resultados do pacote](../reports/windows-setup-2.5.0-completion.json) usam o mesmo SHA-256 do EXE distribuído.
