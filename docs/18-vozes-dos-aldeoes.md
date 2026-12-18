# Oitenta novas falas para aldeões e aldeãs

[English](en/18-vozes-dos-aldeoes.md) | **Português (Brasil)**

## Implementação e resultado

A expansão substitui os grunhidos iniciais por fala articulada, acrescenta oito alternativas antigas sem inglês e amplia os perfis masculinos e femininos das gerações seguintes. São **80 WAVs completos**, além dos 140 anteriores: **220 gravações sintéticas no total**.

O jogo reutiliza os mesmos perfis de voz em várias épocas. Foram cobertos os perfis efetivamente encontrados no motor, incluindo os sons de arroto usados pelos cidadãos das últimas épocas do AoC. Cada perfil novo tem oito gravações; os seis perfis ingleses já ampliados conservam também suas cinco variantes anteriores.

| Perfis masculino / feminino | Épocas internas observadas | Novos WAVs | Idioma |
|---|---|---:|---|
| dc0 / nc0 | 0–2: Paleolítico, Pedra e Cobre | 8 + 8 | Latim |
| dc1 / nc1 | 3–4: Bronze e Idade das Trevas | 8 + 8 | Inglês original |
| dc2 / nc2 | 5–8: Medieval até Industrial | 8 + 8 | Inglês original |
| dc3 / nc3 | 9–13 no base; 9–12 no AoC | 8 + 8 | Inglês original |
| dc4 / nc4 | 13–14 no AoC: Nano e Espacial | 8 + 8 | Inglês, com referências dos cidadãos futuros |

Os arquivos dc4/nc4 acompanham também a cópia base do conjunto, mas as épocas correspondentes e a troca dos arrotos pertencem ao AoC. O roteiro completo e os hashes acompanham o manifesto da expansão.

## Língua antiga e timbre

O latim foi escolhido como ambientação artística. Suas primeiras inscrições pertencem à Antiguidade, conforme a [Biblioteca Apostólica Vaticana](https://spotlight.vatlib.it/en/latin-paleography/feature/3-prima-dei-libri-le-antiche-testimonianze-scritte). Isso não significa que os habitantes do Paleolítico falassem latim, nem que esta síntese reproduza com exatidão uma pronúncia histórica.

| Fala | Sentido em português |
|---|---|
| Adsum. | Estou aqui. |
| Paratus sum. / Parata sum. | Estou pronto. / Estou pronta. |
| Te audio. | Eu ouço você. |
| Quid iubes? | O que ordenas? |
| Ad laborem. | Ao trabalho. |
| Terram colo. | Cultivo a terra. |
| Lapides colligo. | Recolho pedras. |
| Pro vico laboro. | Trabalho pelo povoado. |

São frases curtas compostas para o mod. Formas como adsum e paratus/parata podem ser conferidas no [vocabulário de Imperium, livro 3](https://media.kellenberg.org/Latin/Imperium%20Book%203%20Amended.pdf). A pronúncia final é uma aproximação sintética, que ainda precisa de avaliação por quem ouvir as falas.

As falas inglesas foram sintetizadas localmente com Chatterbox Nano. As primeiras tentativas de gerar latim diretamente no modelo inglês foram substituídas: o texto latino passou pelo pronunciador Latin do **eSpeak NG 1.52.0**, seguido de conversão de voz com **Chatterbox S3Gen**, condicionada pelas referências locais de cidadãos. O [eSpeak NG foi obtido do projeto oficial](https://github.com/espeak-ng/espeak-ng/releases/tag/1.52.0) e extraído em uma pasta de ferramentas do workspace.

Para o perfil primitivo, os grunhidos fornecem referência de timbre, complementada por falas articuladas da família de cidadãos. Para as últimas épocas do AoC, as referências são as vozes futuras masculinas e femininas, em vez de tratar arrotos como frases. O condicionamento não garante reprodução perceptivamente idêntica ao ator original. Nenhuma gravação original ou referência de condicionamento integra o commit; somente as novas falas sintéticas são distribuídas.

## Integração no jogo

Foram acrescentados 80 registros a dbsounds.dat de cada jogo. Os registros anteriores são preservados byte a byte. As quatro referências de ação/seleção dos objetos 32 e 480 apontam para as alternativas primitivas novas; atributos de mineração, combate, movimento e capacidade permanecem iguais.

O teste por épocas identificou dois conjuntos adicionais de efeitos: a troca para as vozes gregas dos cidadãos na Pedra e a troca para arrotos nas últimas épocas do AoC. Foram alterados somente os campos New sound de efeitos direcionados expressamente aos objetos 32 e 480. No base, são oito efeitos em registros de 68 bytes; no AoC, são dezesseis em registros de 88 bytes. Os efeitos do Elite Units Department e os demais alvos são preservados.

O seletor existente na seção .eevox dos EXEs passou a aceitar listas de tamanho variável. Agora tem 32 grupos e 341 associações de origem. Para os seis perfis ingleses de cidadãos, há 13 variantes sintéticas — cinco antigas mais oito novas — e duas posições que mantêm a resposta original. Para os perfis primitivos e os novos perfis finais do AoC, a lista tem oito falas articuladas, sem posições reservadas aos grunhidos/arrotos substituídos.

A última posição por perfil continua sendo lembrada para evitar repetição imediata de variantes. O estado aleatório é cosmético e próprio, separado do RNG da simulação. Os demais perfis do pacote anterior mantêm suas cinco falas e a política anterior. Os grunhidos originais compartilhados com soldados não são globalmente substituídos: o encaminhamento novo ocorre nas referências dos cidadãos e em seus efeitos de época.

O código inclui carregamento de mídia sob demanda, conferência dos limites do vetor, tratamento de som nulo e retorno seguro à referência de origem quando uma alternativa não carrega. Não é necessário executar Python ou um modelo de IA durante a partida. A DLL de mineração permanece inalterada; esta etapa modifica os EXEs somente no seletor de vozes e em seus metadados de seção.

## Formato, testes e limites

Todos os arquivos finais são WAV mono, PCM unsigned de 8 bits, a 22.050 Hz. Foram verificadas duração, nível, pico, unicidade e SHA-256. Uma gravação futura foi refeita após o controle detectar pico excessivo depois da reamostragem; a conversão final preserva margem de amplitude.

As 64 falas inglesas passaram pela conferência de texto com faster-whisper. O reconhecimento das 16 falas latinas é conservado como diagnóstico: um reconhecedor automático multilíngue pequeno não certifica latim nem pronúncia histórica, e suas transcrições não devem ser usadas como prova de fidelidade auditiva.

O seletor preparado passou por **12.987 casos em emulação em cada jogo**, cobrindo os 32 grupos e todas as variantes, a preservação de registradores/pilha, som nulo, vetor incompleto, falha de carga e manutenção dos grunhidos de não cidadãos. O teste nativo carrega as 220 gravações geradas e verifica os quatro sons de ação/seleção dos dois cidadãos ao avançar por todas as épocas. Os resultados finais ficam nos relatórios desta etapa.

Os testes nativos de mídia e referências não reproduzem som nem alteram o volume do sistema. A revisão auditiva da atuação, das transições entre respostas e da pronúncia latina continua sendo uma avaliação humana distinta. Multiplayer e partidas prolongadas não foram testados nessa etapa.

## Recuperação e distribuição

O backup e o script de restauração são gerados antes da escrita, preservando a etapa de mineração validada do commit 6ced707. A restauração deve ser feita com os dois jogos fechados. Ela repõe os arquivos que existiam e remove apenas os arquivos novos desta etapa, incluindo o banco solto de efeitos do jogo base quando ele não existia.

O commit contém os 80 WAVs completos, roteiro, manifesto, fontes dos scripts, relatórios, deltas e um ZIP de mídia. Os ZIPs anteriores são snapshots de etapas anteriores e não instalam esta integração. O commit local dessa etapa precedeu a publicação remota e o instalador completo.
