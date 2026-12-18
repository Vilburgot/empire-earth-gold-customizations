# Atualização para o código 772db66 e Staff Car 18–21

[English](en/13-atualizacao-772db66-e-staff-car.md) | **Português (Brasil)**

## Versão adotada

Em 13/12/2026, o Age of AI foi atualizado sem substituir as personalizações existentes. A mesma etapa aumentou a velocidade do Staff Car e acrescentou suas melhorias.

A consulta à página de releases e à API do GitHub mostrou que a release publicada continuava sendo **0.2**, com arquivos de 09/12/2026. Entretanto havia alterações posteriores no ramo principal. O changelog desse código identifica a próxima versão como **0.3, ainda não lançada**.

Por isso a atualização instalada é uma **compilação local de desenvolvimento**, anterior à release oficial 0.3:

```text
commit: 772db66e123b97fc28ab66b9117756e6898ca398
data do commit: 2026-12-13
toolchain: llvm-mingw 20261202, alvo i686
DLL nova SHA-256:
762f7f33c21da679155bb4df7893899e9f490330a7b494f2716279f5137c077a
```

O checkout foi separado do anterior e fixado nesse commit. Foi executado o `build.sh` do projeto, sem o argumento de instalação automática. A compilação e as verificações do projeto terminaram com código zero. A instalação foi feita separadamente, preservando os arquivos locais.

## Backup anterior

Foi criado um snapshot de **434 arquivos, aproximadamente 90,35 MB**, incluindo os componentes do mod, configurações, executáveis personalizados, bancos soltos, scripts de início e vozes. Não foi necessário copiar os arquivos SSA originais inteiros.

```text
backup-update-0.3-dev-20261213-132651
```

O manifesto e a lista dos arquivos acrescentados permitem recuperar o conjunto anterior. O procedimento de restauração também desfaz o novo ajuste de velocidade do carro, retornando ao estado anterior à atualização. Uma referência sanitizada está em `archive/restoration/Restaurar-antes-da-atualizacao-0.3.ps1`; o script operacional e os backups permanecem locais.

## Instalação e migração da configuração

A mesma DLL nova e as novas ferramentas foram instaladas na base, na expansão e na cópia do mod na raiz da coleção. Os arquivos de idioma, personalidades e documentação do mod foram atualizados. A comparação com o ZIP oficial anterior indicou que os arquivos de personalidades da instalação analisada eram os originais; somente o INI tinha alterações locais.

O INI novo foi usado como modelo e recebeu de volta as **281 opções existentes**. Não foram encontradas chaves removidas nesse intervalo. A chave nova, `general.diplomacy_screen`, permaneceu no padrão do projeto: desativada. Assim não foi ativada automaticamente uma interface experimental diferente.

Os arquivos `setup.eeai` e `texfix.eeai` existentes foram preservados. Os EXEs personalizados não foram substituídos: seus SHA-256 continuaram idênticos aos do snapshot anterior. Portanto as seções `.eud`, `.eevox`, o menu de 250 cidadãos e os ganchos de nome e sede única não precisaram ser reaplicados.

## Staff Car: três melhorias de velocidade

O objeto alterado é **397**, `x11 German Staff Car`, que estava com velocidade interna aproximadamente `0.7`, exibida como 14. Sua tabela de melhorias era a entrada zero, sem evolução.

O campo-base passou a aproximadamente `0.9`, exibido como **18**. Foi acrescentada uma tabela exclusiva de melhorias em `dbupgrade.dat`, associada apenas ao Staff Car:

| Parâmetro | Valor |
|---|---|
| Tabela nova na base | ID 69; total de tabelas 70 |
| Tabela nova no AoC | ID 76; total de tabelas 77 |
| Incremento relativo de velocidade | `1/18` por melhoria |
| Máximo de melhorias por atributo | 3 |
| Fator de custo da velocidade | 0,65 |
| Outros atributos oferecidos | nenhum, coeficientes zero |

O sistema nativo usa incrementos aditivos sobre a base, com mínimo de `0.05` interno para velocidade. O resultado padrão é:

| Melhorias compradas | Valor interno observado | Exibição equivalente |
|---:|---:|---:|
| 0 | 0.899999976 | 18 |
| 1 | 0.949999988 | 19 |
| 2 | 1.000000000 | 20 |
| 3 | 1.049999952 | 21 |

O custo segue a mecânica nativa: preço do tipo, nível e fator de custo da tabela. A disponibilidade de melhorias também depende das regras da partida e dos pontos nativos de melhoria. Bônus externos de civilização ou cenário podem modificar estatísticas; não foi criado um limitador global para anular esses bônus.

O Cargo Truck não recebeu essa mudança de velocidade. Sua capacidade de 12 foi mantida. O Staff Car continua na Siege Factory desde WW1.

## Testes com a build nova

| Verificação | Base | AoC |
|---|---:|---:|
| Especificações contra o executável, todas satisfeitas | 4332 | 4295 |
| Personalidades carregadas | 6 | 6 |
| Novos WAVs carregados pelo motor | 140 | 140 |
| Amostras novas distintas | 140 | 140 |
| Progressão nativa do Staff Car | 18–19–20–21 | 18–19–20–21 |
| Máximo da tabela do carro | 3 | 3 |
| Cidadãos no teste de partida | 125 + 125 | 125 + 125 |
| Encerramento programado do teste | código 0 | código 0 |

A progressão foi executada com as funções nativas de estatísticas em uma instância de teste, não apenas calculada em Python. Foram criadas estatísticas privadas temporárias para o tipo do carro e aplicados três incrementos; o teste não alterou unidades de partidas pessoais.

Os testes curtos geraram mapas Continental com um jogador humano e uma IA, 250 cidadãos pedidos, limite total 4000 e encerramento em dois minutos de simulação. A contagem humana foi `32:125 480:125`, além do centro inicial. Os intervalos de autosave existentes eram dez minutos, acima da duração dos testes. Os arquivos de save usados somente para entrar no caminho de geração de mapa tiveram seus hashes preservados.

Isso não representa um benchmark de batalha gigante nem um teste de retomada integral de todo save anterior. Os ganchos de voz e exibição também receberam novamente os testes emulados.

## Relatórios

- [Build, arquivos e hashes da atualização](../reports/update-ageofai-772db66.json).
- [Configuração: chaves antigas e novas](../reports/update-config-key-differences.json).
- [Staff Car nas duas instalações](../reports/staff-car-speed-18-21.json).
- [Carregamento e progressão no AoC](../reports/update-Carregamento-AoC.json).
- [Carregamento e progressão na base](../reports/update-Carregamento-base.json).
- [Partida curta no AoC](../reports/update-Partida-AoC.json).
- [Partida curta na base](../reports/update-Partida-base.json).

O manifesto atual de instalação foi atualizado para 33 arquivos relevantes. Os relatórios anteriores continuam como evidência das etapas anteriores; o ZIP das 140 vozes não mudou, pois os WAVs foram preservados byte a byte.
