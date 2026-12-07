# Cenários

Para cada cenário, decida o mecanismo (ou combinação) e escreva um ADR. Opções possíveis: `CLAUDE.md` (raiz ou de subpasta), `.claude/rules/` com `paths`, skill na conversa principal, skill com `context: fork`, subagente customizado, subagente com `skills` pré-carregadas, hook, ou "nada, a conversa principal resolve".

**C1. Padrão de mensagens de erro.** Toda exceção levantada no código deve ter mensagem em português, começar com letra maiúscula e não terminar com ponto. Vale para qualquer arquivo `.py` do projeto.

**C2. Migração de banco.** Quando alguém pede uma migração, há um procedimento de 7 passos: gerar o arquivo com a ferramenta do ORM, revisar o SQL, conferir índices, escrever o rollback, rodar em banco local, rodar os testes, atualizar o `docs/schema.md`. Acontece algumas vezes por mês e precisa de interação com o desenvolvedor no meio (confirmar nomes, decidir índices).

**C3. Pesquisa em logs.** Investigar um incidente exige ler de 50 a 200 MB de logs, filtrar e correlacionar eventos. O desenvolvedor só quer, no fim, a linha do tempo do incidente e a causa provável.

**C4. Proibição de tocar em `infra/producao/`.** Nenhuma alteração pode ser feita em arquivos dessa pasta por Claude, em hipótese alguma, nem se o usuário pedir na conversa.

**C5. Revisão de acessibilidade do frontend.** Só faz sentido para arquivos em `web/src/components/`. Envolve um checklist de 25 itens (WCAG) e deve ser feita por alguém que **não** pode editar arquivos, apenas reportar.

**C6. Gerar release notes.** Juntar commits desde a última tag e escrever notas para usuários finais em um formato fixo. Leva 1 minuto, o usuário quer ver e ajustar o texto na hora, e só deve acontecer quando ele pedir explicitamente.

**C7. Resumo diário de PRs abertos.** Toda manhã, listar PRs abertos, ler cada diff (podem ser 15 PRs grandes) e produzir um resumo de uma página com riscos.
