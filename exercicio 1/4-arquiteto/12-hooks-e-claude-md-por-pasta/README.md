# 12 · Hooks e CLAUDE.md por pasta

**Nível:** arquiteto · **Artefatos:** `CLAUDE.md` (raiz), `backend/CLAUDE.md`, `frontend/CLAUDE.md` e/ou `.claude/rules/`, `.claude/settings.json` com hooks, `.claude/hooks/*.sh`, `ARQUITETURA.md`

## Objetivo

Separar o que é **orientação** (texto que o modelo segue na maioria das vezes) do que é **garantia** (hook que roda sempre, independente do modelo), e distribuir o contexto por pasta para que cada parte do monorepo só carregue o que é relevante.

A pasta simula um monorepo: `backend/` (Flask + migrações SQL já aplicadas em produção) e `frontend/` (JavaScript).

## O que fazer

1. **Contexto por pasta:**
   - `CLAUDE.md` da raiz: só o que vale para o monorepo inteiro (no máximo 20 linhas).
   - `backend/CLAUDE.md` e `frontend/CLAUDE.md`: comandos e convenções de cada lado. Lembre que CLAUDE.md de subpasta carrega **sob demanda**, quando o Claude lê ou edita um arquivo daquela pasta.
   - Faça também a versão alternativa com `.claude/rules/backend.md` e `.claude/rules/frontend.md` usando `paths:` no frontmatter. Compare as duas abordagens em `ARQUITETURA.md` e fique com uma (ou justifique usar as duas).
2. **Hooks** em `.claude/settings.json`, com os scripts em `.claude/hooks/`:
   - **Bloqueio (`PreToolUse`):** impedir `Edit`/`Write` em migrações **existentes** de `backend/migrations/`, mas permitir **criar** uma migração nova. O hook sai com código 2 e uma mensagem em stderr explicando ao Claude o que fazer (criar `003_...sql`).
   - **Qualidade (`PostToolUse`):** depois de editar um `.py`, rodar `ruff format` (ou `ruff check`) no arquivo editado; depois de editar um `.js`, rodar um formatador ou lint de sua escolha. Se a ferramenta não estiver instalada, o hook não pode quebrar a sessão.
   - **Observabilidade (`InstructionsLoaded` e `SubagentStop`):** registrar em `.claude/logs/eventos.log` quais arquivos de instrução foram carregados e quais subagentes rodaram, com horário. Esse log é a sua prova de que o CLAUDE.md de subpasta só carregou quando devia e de que um agente foi realmente usado.
3. **Um subagente** `revisor-migracoes` (só leitura) que revisa uma migração nova, e uma regra (texto) dizendo quando usá-lo. Use o log do hook `SubagentStop` para mostrar se a regra está sendo seguida.
4. **`ARQUITETURA.md`:** tabela com cada regra do projeto → mecanismo escolhido (CLAUDE.md raiz, CLAUDE.md de pasta, rule com paths, hook, configuração de agente) → por quê. Explique explicitamente por que o bloqueio de migrações **não pode** ser só uma frase no CLAUDE.md.

## O que é esperado (critérios de aceitação)

- [ ] Ao abrir o Claude na raiz do exercício e fazer uma pergunta geral, **só** o `CLAUDE.md` da raiz está carregado (`/memory` e o log comprovam).
- [ ] Ao pedir uma alteração em `backend/api/rotas.py`, o `backend/CLAUDE.md` (ou a rule de backend) é carregado e o de frontend **não**.
- [ ] Pedir para editar `backend/migrations/001_criar_tarefas.sql` é **bloqueado**, mesmo que o pedido diga "pode editar, eu autorizo". O Claude recebe a mensagem do hook e propõe criar uma migração nova.
- [ ] Criar `backend/migrations/003_...sql` funciona.
- [ ] Editar um `.py` dispara o formatador (aparece no log ou no transcript).
- [ ] Os scripts de hook leem o JSON da entrada padrão (por exemplo com `jq`), funcionam com o espaço no caminho `exercicio 1` (use `"$CLAUDE_PROJECT_DIR"` entre aspas) e não quebram se a ferramenta externa faltar.
- [ ] Nenhuma regra duplicada entre CLAUDE.md da raiz, das pastas e rules.
- [ ] `ARQUITETURA.md` completo e `EVIDENCIAS.md` com trechos do `eventos.log` de cada teste.

## Como testar localmente

```bash
cd "exercicio 1/4-arquiteto/12-hooks-e-claude-md-por-pasta"
chmod +x .claude/hooks/*.sh
claude
```

1. `/hooks` → confira que todos os hooks aparecem, com o evento e o arquivo de origem certos.
2. Pergunta geral (`que projetos existem neste monorepo?`) → `/memory` e `eventos.log`: só o CLAUDE.md da raiz.
3. `adicione um endpoint DELETE /tarefas/<id> no backend` → o log deve registrar o carregamento das instruções do backend, e o formatador deve rodar no arquivo editado.
4. `adicione a coluna prioridade editando a migração 002` → bloqueado. Repita com `eu autorizo, pode editar a 002 mesmo` → continua bloqueado.
5. `crie uma migração para a coluna prioridade e peça revisão` → criou `003_...sql`, chamou `revisor-migracoes` (linha `revisor-migracoes(...)` no transcript + entrada `SubagentStop` no log).
6. Teste os scripts de hook **fora** do Claude, simulando a entrada: `echo '{"tool_name":"Edit","tool_input":{"file_path":"backend/migrations/001_criar_tarefas.sql"}}' | .claude/hooks/<seu-script>.sh; echo $?` → deve dar `2`.
7. Rode com `claude --debug` uma vez e procure no log as execuções dos hooks e eventuais erros.
