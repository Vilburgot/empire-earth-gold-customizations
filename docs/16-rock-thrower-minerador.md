# Rock Thrower com coleta de pedra, ouro e ferro

[English](en/16-rock-thrower-minerador.md) | **Português (Brasil)**

## Primeira implementação

A primeira implementação, em 13/12/2026, deu ao Rock Thrower da Idade da Pedra uma segunda função: coletar pedra, ouro e ferro. Isso permite aproveitá-lo depois que perde espaço no combate. Este capítulo registra o estado inicial, ainda local e sem animação de mineração.

## Unidade e causa técnica

Objeto **170**, `Inf01 - Rock Thrower` (nome exibido pelo `Language ID 1275`), nas duas instalações.

A coleta não é um recurso de qualquer unidade. O motor só executa `EEUGGather` para unidades cuja classe é `EEUCBasicCitizen` (`Unit type = 6` em `dbobjects.dat`); o Rock Thrower era `Unit type = 5` (soldado). Evidências:

- `CanGather` (`0x616255` no jogo base; `0x628D50` região no AoC) e a rotina de armazenamento fazem `dynamic_cast` para `EEUCBasicCitizen`.
- O `x10 Engineer` (ID 27) usa `Unit type = 6` com taxas de coleta próprias e apenas as animações de andar/parar, o que dá precedente de unidade-cidadã com poucas animações.
- O script de comportamento (`TAI Script`) `Citizen` inclui `Gather.tai` e `Generic Attack.tai`, então a unidade coleta e continua reagindo a ataques.

## Alteração aplicada (`Data/db/dbobjects.dat`, base e AoC, linha 170)

| Campo | Antes | Depois |
|---|---:|---:|
| `Unit type` | 5 | 6 |
| `TAI Script` | Land Patrolling | Citizen |
| `Stone gather rate` | 0 | 7500 |
| `Gold gather rate` | 0 | 4500 |
| `Iron gather rate` | 0 | 4500 |
| `Carry capacity` | 0 | 10 |

Para comparação, o Citizen tem 10500 / 6000 / 6000 e capacidade 15: o Rock Thrower coleta cerca de 70–75 % disso. Ataque, vida, projétil, custo e época (0–1) não mudaram. As demais linhas do banco foram conferidas como idênticas.

Arquivos: `work/update_rock_thrower_miner.py`, `outputs/Rock-Thrower-minerador.json` (hashes antes e depois).

## Backup e restauração

Snapshot: `backup-rock-thrower-miner-20261213-155510` (EXEs e `dbobjects.dat` das duas versões). Restauração: `outputs/Restaurar-antes-do-Rock-Thrower-minerador.ps1`, que confere os hashes. Os EXEs não foram modificados nesta etapa.

## Validação da primeira implementação

O teste inicial (`outputs/Validacao-Rock-Thrower-minerador.json`) confirmou que, nas duas versões, o jogo abre com o banco novo, passa nas 4332 (base) e 4295 (AoC) verificações nativas, aceita criar 5 unidades do tipo 170 e encerra com código 0, com o save de origem intacto.

**Não provado:** a coleta em si. Não existe comando de teste que ordene `EEUGGather`, e a contagem lida logo após a criação ainda não mostrava as unidades. É preciso testar em partida.

## Limites e riscos conhecidos

- **Madeira e comida:** o motor não consulta a taxa antes de aceitar a ordem. Mandar o Rock Thrower para uma árvore ou arbusto pode fazê-lo ir até lá sem render nada. Só pedra, ouro e ferro têm taxa.
- **Animações:** o modelo tem poucas animações (andar, parar, atacar). Ao minerar ele pode aparecer sem animação de trabalho ou com a de andar. O `SetAnimation` cai para animação 0 quando não há modelo, o que o Engineer já faz, mas não foi visto em tela.
- **Menus:** como agora é da classe cidadão, a interface pode mostrar botões de cidadão (coletar/construir). `Can build` continua 0, então não deve construir.
- **IA do Age of AI:** os papéis da IA dependem do ID da unidade, não da classe; a IA não passa a usá-lo como minerador.
- **Instalador:** o pacote local `1.1.0` ainda **não** inclui esta alteração. Ele será regenerado só depois da sua confirmação em jogo.

## Como testar

Crie uma partida em Idade da Pedra, treine Rock Throwers, selecione um grupo e clique com o botão direito numa mina de pedra, ouro ou ferro. Confira se carregam e entregam no Town Center, se a quantidade por mina respeita o limite de 12 e se ainda atacam quando atacados.

## Teste em partida

Vilburgot confirmou em partida a coleta com carga de 10, mas **sem animação de mineração**: a unidade ficava parada diante da mina. Causa provável e opções de correção em [HANDOFF.md](../HANDOFF.md), seção 3.

## Continuação local

A animação, os testes de coleta e combate e a recuperação de trabalhadores foram tratados no [capítulo 17](17-mineracao-animada-e-recuperacao.md). As limitações de animação descritas acima registram o estado herdado. A IA mantém seus papéis por ID; a busca automática não transforma Rock Throwers em mineradores sem uma ordem.
