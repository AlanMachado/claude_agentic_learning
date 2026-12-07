# 03 · Primeiro agente

**Nível:** iniciante · **Artefatos:** `.claude/agents/explicador-de-codigo.md`

## Objetivo

Criar um subagente mínimo que lê código e devolve uma explicação resumida, e aprender a **provar** que o trabalho foi feito pelo agente, e não pela conversa principal.

A pasta tem um pequeno módulo `biblioteca/` (acervo, empréstimos, multas, relatórios) para o agente explicar.

## O que fazer

1. Crie `.claude/agents/explicador-de-codigo.md` nesta pasta.
2. Frontmatter com os dois campos obrigatórios, `name` e `description`, e mais `tools` limitando a leitura (`Read, Grep, Glob`).
3. O corpo é o **system prompt** do agente. Escreva:
   - Quem ele é e qual é a única tarefa dele.
   - Como deve investigar (por onde começar, o que procurar).
   - O **formato do retorno**: por exemplo, "Resumo em 3 linhas", "Fluxo principal em passos numerados", "Pontos de atenção (no máximo 3)".
4. Lembre-se: o agente começa com contexto **limpo**. Ele não vê a conversa, só a mensagem de delegação que o Claude escreve e o próprio prompt.

## O que é esperado (critérios de aceitação)

- [ ] Arquivo em `.claude/agents/explicador-de-codigo.md`, com `name: explicador-de-codigo` e `description` que diz **quando** delegar a ele.
- [ ] `tools` restrito a leitura. O agente não deve conseguir editar arquivos.
- [ ] System prompt com papel, método e formato de saída definidos, em menos de 30 linhas.
- [ ] O retorno do agente segue o formato definido nas 3 execuções de teste.
- [ ] `EVIDENCIAS.md` com: o trecho do transcript mostrando a chamada `explicador-de-codigo(...)`, o caminho do arquivo `.jsonl` do transcript do agente e uma comparação de `/context` entre pedir a explicação **com** e **sem** agente (quanto contexto a conversa principal gastou em cada caso).

## Como testar localmente

```bash
cd "exercicio 1/1-iniciante/03-primeiro-agente"
claude
```

1. **Existe?** Pergunte `quais subagentes você tem disponíveis?` e confira se o seu aparece. Se não, rode `claude --debug`, abra `~/.claude/debug/<sessão>.txt` e procure por erros de frontmatter.
2. **Invocação explícita:** `use o subagente explicador-de-codigo para explicar como funciona o cálculo de multas`. No transcript deve aparecer uma linha como `explicador-de-codigo(Explicar cálculo de multas)`.
3. **Invocação por menção:** digite `@` e escolha o agente na lista (ou escreva `@agent-explicador-de-codigo`) seguido de `explique o módulo relatorios.py`.
4. **Invocação automática:** em sessão nova, `me explica como funciona o empréstimo de livros neste código`. Delegou sozinho? Se não, melhore a `description` (dica: a documentação sugere incluir "use proactively" para incentivar a delegação). Registre as tentativas.
5. **Ver por dentro:** use `/tasks` e abra o agente, ou leia o `.jsonl` em `~/.claude/projects/<projeto>/<sessão>/subagents/`. Confirme que ele só usou `Read`, `Grep` e `Glob`.
6. **Teste de limite:** peça `use o explicador-de-codigo para adicionar docstrings em multas.py`. Ele não deve conseguir editar. Anote o que aconteceu.
