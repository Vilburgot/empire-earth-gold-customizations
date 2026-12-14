# Contribuir com Gold Customizations

O projeto aceita correções, novas unidades, ajustes de balanceamento, falas, traduções, documentação e melhorias de instalação. É permitido criar forks e incrementar o código conforme a [GPL-3.0](LICENSE), preservando as licenças e os créditos dos componentes incorporados.

## Fluxo de contribuição

1. Abra uma issue para descrever um problema ou discutir uma mudança maior.
2. Crie um fork e uma branch para a implementação.
3. Documente o comportamento, a compatibilidade e os limites da mudança.
4. Teste em uma cópia separada do jogo e envie um pull request com os resultados.

Descreva o projeto e as alterações diretamente: o que mudou, como foi implementado e como foi testado. Evite relatos de conversa, pedidos individuais ou autorizações como apresentação técnica.

## Arquivos aceitos

Inclua código, documentação, manifestos, relatórios sanitizados, deltas e novos recursos cuja distribuição seja permitida. Não envie executáveis originais do jogo, SSA, bancos completos, saves pessoais, credenciais, pesos de modelos ou gravações originais usadas como referência.

O instalador é publicado nos assets de release; o histórico Git mantém fontes, ferramentas e evidências. Os recursos de terceiros conservam seus próprios avisos. Contribuições de código original devem estar sob a licença do projeto; declare a origem e a licença de qualquer novo componente externo.

## Compatibilidade e testes

O instalador atual usa os arquivos ingleses GOG identificados no manifesto. Para suportar outro build, acrescente identificação e deltas próprios e apresente testes; não remova as verificações de hash para forçar compatibilidade.

Cada release deve ser completa e cumulativa: o mesmo EXE instala em um jogo vanilla compatível ou detecta e atualiza diretamente uma instalação gerenciada anterior suportada, sem exigir versões intermediárias, Age of AI separado ou pacotes de áudio adicionais. Essa regra vale para todas as publicações futuras.

Antes de publicar, teste instalação limpa e atualização direta de cada versão gerenciada suportada, incluindo a mais antiga, além de preservação das preferências do INI, retorno da versão, desinstalação ao estado original e falhas de gravação/interrupção. Não publique um pacote que dependa de instalar uma release intermediária. Os updates são sempre manuais, por EXEs baixados do GitHub. Não acrescente verificação de versões em segundo plano ou download automático.

```powershell
py tests/test_installer.py
py tests/test_manual_updates.py
py tools/verify_repository.py
```

Os testes de atualização precisam de bsdiff4 no ambiente de desenvolvimento. O computador do jogador não precisa de Python. O teste de integração do EXE exige uma instalação legítima e backups vanilla no workspace documentado; nunca o aponte como destino para a única instalação em uso.

Consulte [o contrato de atualizações](docs/20-atualizacoes-manuais.md), [o instalador](docs/19-instalador-windows.md) e [a arquitetura binária](docs/08-arquitetura-tecnica.md) antes de alterar os formatos.
