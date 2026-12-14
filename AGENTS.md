# Regras permanentes de manutenção

## Publicação de versões

- Toda release futura deve ser um pacote completo, cumulativo e offline. O mesmo EXE deve detectar a instalação e instalar sobre o jogo vanilla compatível ou atualizar diretamente versões gerenciadas anteriores suportadas.
- Nunca exigir instalação de releases intermediárias, Age of AI separado, pacotes de voz adicionais ou Python no computador do jogador. Incluir todos os componentes necessários do mod, sem distribuir o jogo original.
- Antes de publicar, validar instalação limpa e salto direto de cada versão gerenciada suportada, incluindo a mais antiga. Preservar preferências, backups originais, rollback, desinstalação e recuperação de operação interrompida. Guardar relatórios por caminho e conferir o SHA-256 do EXE que será publicado.
- Não publicar se algum caminho suportado depender de uma atualização intermediária. Manter manifestos e mecanismos de migração para as versões suportadas. Limitações legadas devem ser explícitas; nunca contornar verificações de integridade para forçar instalação.
- Atualizações continuam manuais: o jogador baixa o EXE no GitHub e o executa. A detecção e aplicação pelo instalador são automáticas; não acrescentar busca de versões, downloads ou updates silenciosos em segundo plano.
- Consultar [o contrato de updates](docs/20-atualizacoes-manuais.md) e [as orientações de contribuição](CONTRIBUTING.md). Aplicar as mesmas regras a correções pequenas e releases maiores.
