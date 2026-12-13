# Instalação, desempenho, atualização e memória

## Estrutura de instalação

Há dois executáveis independentes: `Empire Earth/Empire Earth.exe` e `Empire Earth - The Art of Conquest/EE-AOC.exe`. Os componentes do Age of AI foram colocados junto a cada um; estarem apenas na raiz da coleção não assegurava o carregamento em ambos.

A preferência de GPU de alto desempenho foi configurada para os dois executáveis no Windows. Trata-se de uma preferência de GPU, sem garantia de taxa de quadros.

## Perfil de efeitos

| Configuração | Valor aplicado |
|---|---|
| `general.skip_intro` | `1` |
| `display.vsync` | `0` |
| `display.shadows` | `game` |
| `antialias`, `antialias_depth`, `ambient_occlusion` | `0` |
| `anisotropy` | `off` |
| `water_look`, `water_reflections`, `water_refraction` | `0` |
| `water_caustics`, `water_caustics_objects` | `0%` |
| `unit_soft_edges`, `unit_transparency`, `unit_silhouettes` | `0` |
| `remains_physics` | `0` |
| `remains_lie_seconds`, `remains_sink_seconds` | `5`, `15` |
| `ground_blend` | `0` |
| `ground_margin`, `object_margin` | `25%`, `5%` |

Foram preservados IA completa, personalidades, D3D11, GPU instancing, GPU animation, mecanismos de texto, compartilhamento e orçamento de rotas, interpolação e desenho durante passos da simulação. VSync desativado pode permitir tearing. **Não foi medido FPS nem feito benchmark de partida longa**; não há percentual de ganho demonstrado.

O limite de população oferecido pelo mod ficou em 4.000 **no total da partida**, dividido entre os jogadores. `draw_limit=16384` é um limite de desenho, não uma garantia de estabilidade ou desempenho com esse número de unidades.

## Verificação de atualização

Em 12/12/2026, a release [Age of AI 0.2](https://github.com/Grille/Empire-Earth-Age-of-AI/releases/tag/v0.2), de 09/12/2026, já correspondia à instalação. Não foi necessário substituir o mod. O SHA-256 registrado para as cópias da DLL foi:

```text
a4c83187d9cca2944ab9b3235403f02fbf56eab4010ef286b937640c36a5a63d
```

O checkout de pesquisa consultado estava no commit `294da535444088b37c7a498ff1f6c20534f0ebc0`. Isso não identifica a DLL instalada: a release informa o commit de build `8d02648a5abdd3125960c59b0f96c41cfd347b43`. Não foi compilada uma DLL substituta a partir do checkout de pesquisa.

Esta é uma verificação histórica, não uma promessa de que 0.2 será a versão mais recente quando alguém ler a documentação.

## Limite de memória

Os dois executáveis permanecem PE x86 (`Machine=0x14c`) e já tinham `IMAGE_FILE_LARGE_ADDRESS_AWARE`. Em Windows de 64 bits, isso permite até **4 GiB de espaço virtual por processo de 32 bits**. Código, DLLs, dados e outros mapeamentos compartilham esse espaço. A flag não reserva 4 GB de RAM física nem obriga o jogo a utilizá-los.

Aumentar a RAM física ou mudar um INI não converte o jogo em 64 bits. **Ultrapassar 4 GB no motor original não foi implementado.** A [documentação da Microsoft](https://learn.microsoft.com/en-us/windows/win32/memory/memory-limits-for-windows-releases) distingue esses limites.

O OpenEE64 foi considerado como uma arquitetura diferente, mas não houve migração experimental. Este projeto não deve ser apresentado como uma versão de 64 bits do Empire Earth.

## Conversação com IA local

A conversa com uma IA local foi mencionada no histórico, mas não foi configurada uma integração de conversação nesta tarefa. Isso é diferente das respostas sonoras das unidades: o pacote de WAVs usa arquivos prontos e não consulta um modelo de linguagem ou sintetizador durante a partida.
