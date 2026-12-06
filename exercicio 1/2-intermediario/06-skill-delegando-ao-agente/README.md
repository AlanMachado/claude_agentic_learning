# 06 · Skill que delega ao agente

**Nível:** intermediário · **Artefatos:** `.claude/skills/revisar-mudancas/SKILL.md`, `.claude/agents/revisor-de-codigo.md`

## Objetivo

Fazer uma skill que **orquestra** um fluxo e **delega** a parte pesada a um subagente, e entender as duas formas de fazer isso:

- **A. Delegação explícita:** a skill roda na conversa principal e manda o Claude chamar o agente pela ferramenta `Agent`.
- **B. `context: fork`:** a própria skill roda dentro de um subagente, escolhido no campo `agent`.

A pasta `pedidos/` (carrinho, frete, checkout) é o código revisado.

## O que fazer

1. Faça uma alteração proposital em `pedidos/` (por exemplo, permitir cupom acumulado, mudar a regra de frete grátis) e deixe-a **sem commit**. Coloque um bug sutil de propósito e anote qual é, em segredo, em `EVIDENCIAS.md`.
2. Crie o agente `revisor-de-codigo`:
   - `tools` só de leitura (+ `Bash` se quiser rodar `git diff`; se fizer isso, justifique).
   - System prompt com o critério de revisão e o **formato de retorno** (lista de achados com severidade e sugestão).
   - `description` que menciona revisão de mudanças/diff.
3. Crie a skill `revisar-mudancas` na **versão A**:
   - Passo 1 (na conversa principal): coletar o contexto, por exemplo com `` !`git diff` `` e `` !`git status --short` ``.
   - Passo 2: delegar a análise ao subagente `revisor-de-codigo`, dizendo **explicitamente** "use a ferramenta Agent com o subagente `revisor-de-codigo`" e o que deve ir na mensagem de delegação (lembre: o agente não vê a conversa).
   - Passo 3 (de volta na conversa principal): apresentar o resultado ao usuário em um formato final (resumo + tabela) e perguntar se deve aplicar alguma sugestão.
4. Depois, crie uma segunda skill `revisar-mudancas-fork` na **versão B**, com `context: fork` e `agent: revisor-de-codigo`, e compare.

## O que é esperado (critérios de aceitação)

- [ ] Na versão A, toda execução de `/revisar-mudancas` gera uma chamada `Agent` para `revisor-de-codigo`, sem que você precise pedir isso no prompt (5 de 5 execuções).
- [ ] O revisor encontra o bug que você plantou em pelo menos 4 de 5 execuções.
- [ ] O critério de revisão está **só** no agente; a skill **não** repete o critério, apenas o procedimento (coletar → delegar → apresentar).
- [ ] A mensagem de delegação leva o diff ou diz ao agente como obtê-lo (o agente começa sem contexto).
- [ ] A versão B funciona e você explica em `EVIDENCIAS.md` a diferença prática: onde roda cada passo, o que volta para a conversa principal, quando usar cada uma.
- [ ] `EVIDENCIAS.md` com uma tabela das 5 execuções da versão A: chamou o agente? achou o bug? tempo aproximado.

## Como testar localmente

```bash
cd "exercicio 1/2-intermediario/06-skill-delegando-ao-agente"
git diff --stat pedidos/   # confirme que sua alteração está lá
claude
```

1. `/skills` mostra as duas skills. Pergunte quais subagentes existem e confirme o `revisor-de-codigo`.
2. `/revisar-mudancas` → no transcript deve aparecer, nesta ordem: a skill carregando, uma linha `revisor-de-codigo(...)` e a resposta final formatada.
3. Abra o transcript do subagente (`/tasks` ou o `.jsonl`) e leia a **mensagem de delegação** que o Claude escreveu. Ela tinha o necessário? Se não, melhore o passo 2 da skill.
4. Repita 5 vezes, cada uma em **sessão nova** (`/clear` ou um novo `claude`), e preencha a tabela.
5. **Disparo automático:** sessão nova, `revisa o que eu mudei antes de eu commitar`. A skill deve ser escolhida e, por ela, o agente.
6. `/revisar-mudancas-fork` → compare o que aparece no transcript e o que fica no `/context` da conversa principal com a versão A.
7. No fim, `git checkout pedidos/` para limpar.
