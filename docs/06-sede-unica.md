# Uma sede construível por jogador

[English](en/06-sede-unica.md) | **Português (Brasil)**

## Regra

Uma sede existente do Elite Units Department, inclusive como fundação, bloqueia uma segunda construção pelo mesmo jogador. Quando ela deixa a lista de unidades desse jogador, o requisito de unicidade deixa de bloquear. Os requisitos normais de bônus, época e recursos continuam necessários.

```mermaid
stateDiagram-v2
    [*] --> SemSede
    SemSede --> Fundacao: primeira fundação
    Fundacao --> SedePronta: construção concluída
    Fundacao --> SemSede: fundação removida
    SedePronta --> SemSede: sede removida após destruição ou demolição
    Fundacao --> Fundacao: segunda construção recusada
    SedePronta --> SedePronta: segunda construção recusada
```

## Integração nativa

O gancho fica na função AoC de autorização de produção, entrada `0x563A25`. A verificação adicional só se aplica à tecnologia **6901**. Outras tecnologias continuam pelo prólogo e caminho originais.

| Campo do build analisado | Deslocamento |
|---|---:|
| Cabeça da lista de unidades do jogador | `+0x450` |
| Próxima unidade | `+0x0C` |
| Ponteiro para o tipo da unidade | `+0x2C` |
| ID do tipo no registro AoC | `+0x1BC` |

A lista é a do proprietário consultado, sem contador global. Encontrar o objeto **753** retorna falso, respeitando a convenção da função e seus 24 bytes de argumentos. Não encontrar a sede mantém a autorização original. Uma guarda de 65.536 passos evita percorrer indefinidamente uma lista corrompida; atingir a guarda recusa a nova construção.

O auxiliar foi colocado em `.eud`, no endereço `0xA7B200` dessa instalação. Prólogo, pilha e registradores não voláteis foram conferidos nos caminhos testados.

## Casos emulados

1. Lista vazia: segue a verificação original.
2. Fundação presente: segunda construção recusada.
3. Apenas outros prédios: segue a verificação original.
4. Sede no meio de outras unidades: recusada.
5. Outra tecnologia, mesmo com sede existente: caminho original.
6. Sede removida da lista: requisito de unicidade liberado.

O [manifesto](../reports/Elite-Units-Department-sede-unica.json) registra os casos. Não houve uma auditoria manual de todas as situações possíveis em partida.

## Alcance

A regra limita **nova construção**. Ela não remove sedes duplicadas de saves antigos, não altera o editor e não foi concebida para impedir adquirir outra sede por uma mecânica externa de captura. A liberação após destruição depende da remoção do objeto da lista do proprietário, não apenas da aparência visual de sua destruição.

As IAs que consultam essa autorização passam pelo mesmo requisito, mas não foi acrescentada uma decisão estratégica automática de construir a sede. Criações diretas de objetos por cenários ou ferramentas não são equivalentes a uma ordem normal de construção.
