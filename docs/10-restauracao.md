# Backups, restauração e atualizações

[English](en/10-restauracao.md) | **Português (Brasil)**

## Snapshots locais

Cada etapa importante guardou os arquivos anteriores na raiz local da coleção. Os manifestos registram destinos, backups e se o arquivo já existia.

| Etapa | Pasta registrada |
|---|---|
| Perfil inicial | `ageofai-backup-20261211-231224` |
| 250 cidadãos | `backup-aldeoes-250-20261212-113804` |
| Pontos e veículos | `backup-pontos-veiculos-20261212-121515` |
| Elite inicial | `backup-elite-department-20261212-123303` |
| Atributo reservado | `backup-elite-slot-fix-20261212-124241` |
| Evento de habilitação | `backup-elite-activation-20261212-124926` |
| Aparência especial | `backup-elite-appearance-20261212-125458` |
| Sede única | `backup-elite-single-hq-20261212-193510` |
| Nome sem espaço | `backup-elite-name-spacing-20261212-202707` |
| Vozes AoC | `backup-ee-voice-pack-20261213-123242` |
| Vozes base | `backup-ee-voice-pack-20261213-123243` |
| Atualização 0.3-dev | `backup-update-0.3-dev-20261213-132651` |
| 12 aldeões por mina | `backup-limite-minas-12-20261213-153414` |

Esses são snapshots da instalação documentada. Os backups completos não são publicados. Os nomes refletem os momentos registrados pelo ambiente local; as páginas usam as datas de trabalho no fuso de Fortaleza.

## Retirar apenas as vozes

O script local `Restaurar-vozes-originais.ps1` utiliza os dois manifestos de instalação. Ele recupera o EXE e o `dbsounds.dat` anteriores ao pacote. WAVs que não existiam antes são movidos ao caminho de arquivo desativado indicado pelo manifesto, preservando uma cópia.

Os snapshots de EXE anteriores às vozes já continham cidadãos, pontos, transportes e, no AoC, Elite e sede única. Esse é o ponto de recuperação do pacote de áudio.

## Restauração tem dependências

Um EXE restaurado de uma etapa antiga também perde patches posteriores. Recuperar um EXE anterior ao Elite remove suas seções nativas, mesmo se alguns bancos novos permanecerem soltos. Isso não é uma restauração coerente.

O procedimento é escolher a etapa de retorno, identificar os arquivos e manifestos dessa etapa e restaurar um conjunto compatível. Os jogos devem estar fechados antes de substituir EXEs ou DLLs em uso.

As cópias em `archive/restoration/` são **referências sanitizadas**. `${GAME_ROOT}` e `${WORKSPACE}` são marcadores, não destinos reais. Os scripts operacionais com manifestos completos e backups permanecem nos artefatos locais originais.

## Após uma atualização do mod

1. Guardar cópia coerente e hashes do estado atual.
2. Identificar o que a atualização substitui: DLL, configuração, EXE, bancos ou mapas.
3. Conferir assinaturas do novo EXE antes de reutilizar offsets.
4. Validar separadamente menu de cidadãos e criação pelos mapas.
5. Conferir referências, listas e contadores de produção.
6. Conferir atributos, exibição, sede única e respostas de voz.
7. Repetir carga de mídia, requisitos de época e teste de partida.

Trocar a DLL do mod não valida automaticamente os patches do EXE. O conjunto desta documentação pertence aos hashes registrados, não a qualquer edição de Empire Earth Gold.

## Falhas investigadas e pontos de conferência

| Sintoma | Pontos a verificar |
|---|---|
| Menu aceita 250, partida cria menos | mapa escolhido, scripts iniciais e limite do gerador próprio |
| Veículo não tem botão | construtor na tecnologia, lista e contador do objeto, posição do botão |
| Bônus não libera prédio | civilização, época, tecnologia 1929 e evento 1499 |
| Placeholder ou percentual | formatação da lista e tratamento do atributo 36 |
| Linhas em branco | tokens obrigatórios da serialização |
| Segunda sede permitida | build do EXE, gancho de autorização e objeto 753 na lista do jogador |
| WAV existe, mas resposta muda | registro, caminho e carga sob demanda |

Esses pontos ajudaram a resolver as falhas encontradas no desenvolvimento. Outros problemas podem ter causas diferentes.
## Retorno da mineração animada e recuperação local

Para desfazer somente a continuação do capítulo 17, use o script operacional outputs/Restaurar-antes-mineracao-animacao.ps1 do workspace, com os jogos fechados. O backup é backup-mining-animation-recovery-20261213-172130 na raiz da coleção. Ele restaura as três DLLs anteriores, o Advanced Mining 12 e os bancos existentes; retira os dbgraphics.dat que não existiam antes da etapa. Isso retorna ao Rock Thrower coletor sem animação recebido do Antigravity. A [cópia parametrizada](../archive/restoration/Restaurar-antes-mineracao-animacao.ps1) exige preencher os marcadores; os backups são locais e específicos desta instalação. Um retorno antigo não deve ser aplicado sobre mudanças posteriores sem revisar o que será sobrescrito.
