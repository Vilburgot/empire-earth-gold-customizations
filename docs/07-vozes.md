# Vozes: levantamento, geração e integração

[English](en/07-vozes.md) | **Português (Brasil)**

## Escopo e cobertura

O primeiro pacote acrescenta cerca de cinco falas às vozes das unidades comuns, mantendo o idioma original. O levantamento cobriu **211 unidades normais** e seus sons de seleção e ação.

O lote instalado tem **28 perfis ingleses, cinco WAVs por perfil: 140 arquivos completos**. O mapeamento alcança **142 registros de unidades**, incluindo variantes de época. Cidadãos e cidadãs têm três perfis históricos cada, usados conforme a mudança de voz do próprio jogo.

O jogo compartilha atores entre unidades. Portanto não são cinco textos exclusivos para cada uma das 211 entradas: unidades do mesmo perfil compartilham as cinco falas extras. Algumas usam mais de um perfil. Foram preservados o grego original, os grunhidos pré-históricos, os animais e os sons mecânicos. Não se acrescentou voz humana a toda peça de artilharia.

| Família | Perfis |
|---|---|
| Cidadão | `dc1`, `dc2`, `dc3` |
| Cidadã | `nc1`, `nc2`, `nc3` |
| Militares e tripulações | `dv1`, `dv2`, `dv3`, `kv1`, `kv2`, `kv3`, `wv1`, `wv2`, `wv3`, `fv1`, `fv2`, `fv3`, `jv3`, `nv3` |
| Sacerdotes | `dp1`, `dp2`, `dp3` |
| Profetas | `dpr1`, `dpr2`, `dpr3` |
| Médicos | `nm1`, `nm2` |

O [roteiro completo](../catalogs/Frases-adicionais.csv) contém frases como `Ready for the next task.`, `We stand ready.`, `Every life matters.` e `The signs are clear.`. São respostas curtas adequadas à seleção ou confirmação de ordens, sem narrações longas.

## Arquivos e referências originais

Os índices locais de SSA contêm 761 arquivos de áudio na base e 129 no arquivo da expansão. Esses números incluem efeitos e outras mídias, não apenas falas. `dbsounds.dat` tinha 965 registros na base e 1.087 em AoC.

Os objetos indicam dois sons de seleção e dois de ação, com compartilhamentos e alterações por época. As referências foram extraídas localmente e agrupadas por prefixo; grunhidos e gritos foram excluídos dos prompts. O plano registra 305 arquivos de referência e 309 entradas nativas abrangidas.

As gravações extraídas não são publicadas. O inventário mantém nomes e associações, enquanto `audio/generated/` contém integralmente os 140 WAVs sintéticos.

## Geração isolada e local

Foi preparado um ambiente Python 3.11 separado do Python principal. [Chatterbox Nano](https://github.com/resemble-ai/chatterbox), PyTorch CPU e as dependências ficaram nesse ambiente. A geração usou quatro threads de CPU. O modelo não precisa permanecer aberto na partida.

As referências foram concatenadas por perfil, repetidas quando muito curtas para satisfazer o condicionamento e limitadas a 12 segundos. Repetir uma amostra aumenta a duração, mas não acrescenta informação de ator. As novas falas são reproduções sintéticas; o timbre pode variar em relação ao ator original.

Houve condicionamento por locutor, semente por perfil/frase, remoção de silêncio excessivo, pequenas margens de silêncio e ajuste de nível com base nas referências. O formato final é:

```text
WAV / PCM unsigned 8 bits / mono / 22.050 Hz
```

Os 140 arquivos somam **4.034.834 bytes**, aproximadamente 4,03 MB decimais por instalação. Isso é tamanho de arquivo, não medição de RAM máxima do mixer.

## Validação automática

O piloto foi transcrito como `Ready to carry out your orders!`. Todas as 140 falas foram verificadas quanto a formato, duração e texto com faster-whisper tiny.en. `Our destiny awaits.` teve reconhecimento ambíguo no modelo menor e foi confirmada por base.en; o relatório preserva ambos os resultados.

As medidas de embedding ajudam a comparar locutores, mas não medem a semelhança percebida como uma porcentagem. Avaliar a atuação e o timbre das 140 falas exige ouvi-las; a conferência automática não cobre essa avaliação.

## Novos registros de som

| Jogo | Antes | Depois |
|---|---:|---:|
| Empire Earth | 965 | 1105 |
| Art of Conquest | 1087 | 1227 |

Os registros originais permanecem na ordem anterior. Os novos recebem ID e caminho próprios, copiando parâmetros pertinentes do perfil. Os caminhos são `sounds/eevox/<perfil>-<1..5>.wav`, com arquivos soltos em `Data/Sounds/eevox/`.

## Fluxo da alternância

```mermaid
flowchart LR
    A[Resposta local original] --> B{Som está no mapeamento?}
    B -->|não| O[Resposta original]
    B -->|sim| C[Sorteio cosmético por perfil]
    C -->|original| O
    C -->|variante| D{Mídia já carregada?}
    D -->|sim| F[WAV adicional]
    D -->|não| E[LoadMedia nativo]
    E -->|sucesso| F
    E -->|falha| O
```

A intervenção ocorre na rotina de respostas locais, depois da verificação nativa do jogador local. O objeto de som é comparado às 309 entradas conhecidas. Cada grupo aponta para suas cinco variantes.

O sorteio tem sete posições: duas mantêm a resposta original e cinco escolhem as novas. A última posição por perfil é registrada para reduzir repetições imediatas de variantes; as duas posições originais ainda podem levar ao mesmo áudio. O estado cosmético é próprio e não consome o RNG da simulação. A compatibilidade multiplayer não foi testada.

## Correção da mídia não carregada

Na primeira conferência do motor, os 140 objetos novos existiam, mas os IDs de amostra eram zero. Uma variante que não está nas referências de tipos de unidade originais não recebe automaticamente a chamada de carga.

A solução verifica o contador de uso do novo objeto. Se estiver zero, chama `EESoundObject::LoadMedia`, preservando o ponteiro através da chamada. Um ID de amostra inválido retorna à resposta original. As mídias já carregadas não recebem nova carga a cada clique.

O teste real abriu uma instância de cada versão e acionou o carregador nativo para os 140 objetos, **sem reprodução de áudio e sem alteração do volume do sistema**. Cada jogo carregou 140 amostras distintas. As instâncias foram fechadas. A alternância durante uma partida longa ainda não foi auditada manualmente.

## Continuação: cidadãos em todas as épocas

Os números de 140 WAVs e cinco variantes acima descrevem a primeira etapa. A etapa seguinte acrescenta 80 WAVs, oito por dez perfis de cidadãos, totalizando 220. Os seis perfis ingleses anteriores passam a treze variantes sintéticas. Os novos perfis primitivos e finais têm oito. Consulte o [capítulo 18](18-vozes-dos-aldeoes.md) para os roteiros latinos, as correções de efeitos de época e a validação final.
