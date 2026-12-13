# Histórico, requisitos e decisões

## Instalação e desempenho — 11/12/2026

O Age of AI estava na raiz da coleção GOG. Os componentes foram colocados junto aos executáveis do jogo base e da expansão, e as configurações relevantes foram alinhadas. Foi aplicado um perfil de efeitos reduzidos, preservando IA, renderizador e otimizações estruturais do mod.

Os executáveis já eram Large Address Aware. A validação inicial passou por 4.255 especificações de compatibilidade no jogo base e 4.218 na expansão, com D3D11 e seis personalidades carregadas. Esses resultados descrevem a etapa inicial, não um benchmark de FPS nem a validação de todos os patches posteriores.

## Cidadãos, pontos e transportes — 12/12/2026

O primeiro pedido foi iniciar com 100 cidadãos. A diferença entre aumentar a opção do menu e criar a quantidade real levou à ampliação dos scripts de unidades iniciais. Após a confirmação em partida, o usuário pediu 250, e a lista nativa e seis scripts foram ampliados novamente.

A verificação de atualização encontrou a release 0.2 já instalada. As DLLs foram comparadas ao artefato oficial. O pedido de mais de 4 GB foi documentado como uma limitação arquitetural: a instalação permaneceu x86/LAA, sem migração de motor.

O orçamento de civilizações passou de 100 para 1.000 pontos. Para os veículos de cenário, chegou a ser preparada uma concessionária separada. A decisão final do usuário foi produzir **Cargo Truck e Staff Car na Siege Factory desde WW1**, para todos os jogadores. A concessionária foi retirada.

Os primeiros testes sem botões revelaram três relações independentes: produtor no nó tecnológico, tecnologia na lista do produtor e contador dessa lista. Após corrigir todos eles e posicionar os botões, o usuário confirmou os dois veículos na interface. Os ícones originais existiam, dispensando arte nova.

## Elite Units Department

O Cargo Truck passou a ter capacidade para 12 passageiros. Foi criado o bônus de civilização **Elite Units Department**, nome escolhido pelo usuário, para liberar um prédio desde a Idade Média e permitir produção de unidades especiais mediante recursos.

A primeira tentativa usou o poder 61, fora da estrutura fixa de 60 atributos da civilização. A solução final utilizou o atributo reservado 36 e encaminhou acesso, cópia e aplicação às rotinas de poderes especiais. Também faltava um evento de habilitação: a tecnologia do bônus passou a conceder os efeitos que liberam o prédio e os nós clonados.

O usuário confirmou que o prédio funcionava, mas considerou a fábrica visualmente inadequada. A aparência foi substituída pela **Tower of London**, edifício especial de cenário normalmente indisponível para construção. O novo objeto preserva sua identidade e produção próprias.

## Placeholder, linhas em branco e sede única

`1% Placeholder9` vinha do tratamento do atributo reservado como percentual. Havia mais de uma rotina de formatação. Ao retirar o prefixo deixando vazio um campo serializado, a lista perdeu a interpretação correta de algumas linhas. Um espaço restabeleceu a leitura, mas apareceu antes do nome.

A solução final mantém o campo serializado nativo e usa a limpeza visual de prefixo dos poderes especiais **depois da interpretação da linha**. Assim o nome ficou sem percentual, placeholder ou espaço extra. O usuário confirmou a correção.

Separadamente, foi implementada a regra de uma sede construível por jogador. Fundações já contam; o limite consulta a lista do proprietário, em vez de um contador global.

## Ampliação das vozes — 13/12/2026

O usuário escolheu manter o idioma original. O levantamento reuniu 211 unidades e suas respostas, separando fala, grunhidos, animais e efeitos. O lote cobre 28 perfis ingleses, cinco falas por perfil, alcançando 142 registros de unidades e as mudanças históricas de voz dos cidadãos.

Os 140 WAVs foram sintetizados localmente, conferidos por transcrição e convertidos para o formato dos originais. Um resultado ambíguo de tiny.en foi confirmado por base.en.

O teste no motor identificou que registrar o som não carrega automaticamente a mídia de uma variante nova. O código foi completado com carregamento sob demanda e retorno à resposta original em caso de falha. Cada versão carregou os 140 WAVs como amostras distintas. As alterações anteriores foram novamente conferidas.

## Publicação

O usuário solicitou documentação detalhada em seu GitHub, escolheu um repositório público e acrescentou ao escopo os arquivos completos das vozes novas. A publicação reúne documentação, catálogos, relatórios, scripts históricos e 140 WAVs sintéticos. Executáveis, bancos completos, gravações originais e pesos dos modelos permanecem locais.

## Limite de 12 aldeões por mina — 13/12/2026

Em continuidade conjunta entre Codex e Antigravity, o usuário pediu para elevar de 6 para 12 o limite de aldeões por mina de ouro, pedra e ferro, mantendo as alterações locais até decidir o momento de publicar no GitHub. A engenharia reversa identificou o registro `Mining Limit` (`dbworld.dat`, índice 22, offset `636`) compartilhado entre o motor e `table_value(0x16)` do Age of AI, além da sobrescrita direta de `EEPlayer + 0xAE4` pelo poder `Advanced Mining` (`ID 47`, `dbcivpowers.dat`, offset `1492`) no AoC, alinhado de 7 para 12. Os testes nativos confirmaram 12 coletores simultâneos nas minas nos dois jogos, e o pacote local foi atualizado para `1.1.0`.
