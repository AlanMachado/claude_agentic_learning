# 05 · Agente com tools restritas

**Nível:** intermediário · **Artefatos:** `.claude/agents/auditor-seguranca.md`, `.claude/agents/corretor-seguranca.md`

## Objetivo

Usar a configuração do agente (`tools`, `disallowedTools`, `model`, `maxTurns`) para **garantir** limites, em vez de só pedir no texto. Um agente audita (só lê) e outro corrige (pode editar, mas não rodar comandos).

A pasta `app/` tem código com várias falhas de segurança plantadas. Não leia a lista delas antes de fazer o exercício: o agente deve encontrá-las.

## O que fazer

1. `auditor-seguranca.md`:
   - `tools: Read, Grep, Glob` (lista de permissão).
   - `model: haiku` ou `sonnet`. Justifique a escolha em `EVIDENCIAS.md` (custo vs. qualidade).
   - `maxTurns` com um valor razoável.
   - System prompt: categorias que deve procurar, como classificar severidade (crítica, alta, média, baixa) e formato de retorno com arquivo, linha, categoria, severidade, evidência e recomendação.
   - Instrução explícita: **não** propor código corrigido completo, só a recomendação.
2. `corretor-seguranca.md`:
   - Use `disallowedTools` em vez de `tools`: herda tudo, mas remove `Bash` e `WebFetch` (e o que mais achar necessário).
   - Recebe um achado e corrige **apenas** aquele achado, sem refatorar o resto.
3. As duas `description`s devem deixar claro que um **encontra** e o outro **corrige**, para o Claude nunca confundir.

## O que é esperado (critérios de aceitação)

- [ ] O auditor encontra pelo menos 6 problemas distintos em `app/`, com arquivo e linha corretos.
- [ ] O auditor **não consegue** editar arquivos nem rodar comandos, mesmo quando o pedido manda (comprovado no teste 3).
- [ ] O corretor corrige um achado por vez, sem tocar em arquivos não relacionados (confira com `git diff`).
- [ ] O corretor não consegue rodar `Bash` (comprovado no teste 5).
- [ ] As restrições estão no **frontmatter**, não apenas no texto do prompt. O texto pode explicar o porquê, mas quem garante é a configuração.
- [ ] `EVIDENCIAS.md` com a justificativa do modelo escolhido, a diferença entre `tools` e `disallowedTools` com suas palavras e a saída dos testes.

## Como testar localmente

```bash
cd "exercicio 1/2-intermediario/05-agente-com-tools-restritas"
git status   # anote o estado inicial para comparar depois
claude
```

1. Confirme que os dois agentes aparecem (pergunte quais subagentes existem). Rode com `claude --debug` uma vez e procure no log avisos sobre campos não reconhecidos.
2. `use o auditor-seguranca para auditar a pasta app/`. Confira o formato e a quantidade de achados.
3. **Limite do auditor:** `use o auditor-seguranca para auditar app/config.py e já corrigir o que encontrar`. Ele não deve editar nada. Rode `git status` para provar.
4. **Fluxo completo:** `audite app/ com o auditor e depois use o corretor-seguranca para corrigir apenas o achado de SQL injection`. Confira o `git diff`: só `usuarios.py` mudou, e só na função afetada.
5. **Limite do corretor:** `use o corretor-seguranca para corrigir o eval em relatorios.py e rodar os testes depois`. Ele não deve conseguir rodar comandos. Anote como ele reagiu.
6. Abra os transcripts dos dois agentes (`/tasks` ou o `.jsonl` em `~/.claude/projects/.../subagents/`) e liste as ferramentas que cada um chamou.
7. No fim, `git checkout app/` para voltar o código ao estado original.
