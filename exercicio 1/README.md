# Exercício 1: CLAUDE.md, Skills e Agentes no Claude Code

São 12 exercícios em 4 níveis, 3 por nível. Cada um tem **objetivo**, **o que é esperado** (critérios de aceitação, que serão usados na avaliação) e **como testar localmente**.

| Nível | Exercício | Foco |
| :- | :- | :- |
| Iniciante | [01 Primeiro CLAUDE.md](1-iniciante/01-primeiro-claude-md/README.md) | Contexto de projeto enxuto e verificável |
| Iniciante | [02 Primeira skill](1-iniciante/02-primeira-skill/README.md) | `SKILL.md` mínimo, invocação manual e automática |
| Iniciante | [03 Primeiro agente](1-iniciante/03-primeiro-agente/README.md) | Subagente mínimo e como saber que ele rodou |
| Intermediário | [04 Skill com arquivos de apoio](2-intermediario/04-skill-com-arquivos-de-apoio/README.md) | Divulgação progressiva: templates, referências e scripts |
| Intermediário | [05 Agente com tools restritas](2-intermediario/05-agente-com-tools-restritas/README.md) | `tools`, `disallowedTools`, `model` |
| Intermediário | [06 Skill que delega ao agente](2-intermediario/06-skill-delegando-ao-agente/README.md) | Skill orquestra, agente executa |
| Sênior | [07 Refatorar um conjunto ruim](3-senior/07-refatorar-conjunto-ruim/README.md) | Eliminar repetição e contradição entre os 3 arquivos |
| Sênior | [08 Descriptions que disparam certo](3-senior/08-descriptions-que-disparam/README.md) | Roteamento: a skill/agente certo para o prompt certo |
| Sênior | [09 Saída estruturada](3-senior/09-saida-estruturada/README.md) | Contrato JSON entre agente e skill |
| Arquiteto | [10 Orquestração paralela](4-arquiteto/10-orquestracao-paralela/README.md) | Vários agentes em paralelo e consolidação |
| Arquiteto | [11 Skill vs agente: decisão justificada](4-arquiteto/11-decisao-skill-vs-agente/README.md) | ADRs com critérios e medições |
| Arquiteto | [12 Hooks e CLAUDE.md por pasta](4-arquiteto/12-hooks-e-claude-md-por-pasta/README.md) | Regras determinísticas e contexto por diretório |

## Como trabalhar

1. **Rode o Claude Code de dentro da pasta do exercício**, não da raiz do repositório:
   ```bash
   cd "exercicio 1/1-iniciante/01-primeiro-claude-md"   # aspas por causa do espaço
   claude
   ```
   Cada exercício é um "projeto" isolado com sua própria pasta `.claude/`. Se você abrir o Claude na raiz, skills de vários exercícios podem aparecer juntas e confundir o teste. Não crie `.claude/` nem `CLAUDE.md` na raiz do repositório.
2. Se `/skills` ou `/agents` não mostrarem o que você criou, confira se abriu o Claude na pasta certa e rode `/reload-skills`. Se ainda assim não aparecer, copie a pasta do exercício para fora do repositório e teste lá.
3. **Registre evidências** em um arquivo `EVIDENCIAS.md` dentro de cada exercício: os prompts que usou, o que aconteceu (trechos do transcript, saída de `/context`, do log de debug) e o que você mudou depois. A avaliação vai olhar os arquivos **e** as evidências.
4. Não há soluções aqui de propósito. Quando terminar, peça a avaliação.

## Onde cada coisa mora (sintaxe atual, conferida na documentação em dez/2026)

| Artefato | Caminho | Frontmatter obrigatório |
| :- | :- | :- |
| Instruções do projeto | `CLAUDE.md` na raiz do projeto (ou `.claude/CLAUDE.md`); `CLAUDE.local.md` para preferências pessoais não versionadas; `CLAUDE.md` em subpastas carrega sob demanda | Nenhum (Markdown puro). Importa outros arquivos com `@caminho/arquivo.md` |
| Regras por caminho | `.claude/rules/<tema>.md` | Opcional: `paths:` com globs |
| Skill | `.claude/skills/<nome>/SKILL.md` (+ arquivos de apoio na mesma pasta) | Nenhum campo é obrigatório; `description` é o recomendado |
| Subagente | `.claude/agents/<nome>.md` | `name` e `description` |

**Campos de skill mais usados:** `name`, `description`, `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context: fork`, `agent`, `background`, `hooks`, `paths`. Substituições no corpo: `$ARGUMENTS`, `$0`, `$1`, `${CLAUDE_SKILL_DIR}`; contexto dinâmico com `` !`comando` ``.

**Campos de subagente mais usados:** `name`, `description`, `tools`, `disallowedTools`, `model` (`sonnet`, `opus`, `haiku`, `fable`, ID completo ou `inherit`), `permissionMode`, `maxTurns`, `skills` (pré-carrega skills), `mcpServers`, `hooks`, `memory`, `background`, `omitClaudeMd`, `effort`, `isolation: worktree`, `color`.

Atenção à grafia: nas skills os campos usam hífen (`allowed-tools`), nos agentes usam camelCase (`disallowedTools`). Campo com nome errado é **ignorado sem erro**. O `claude --debug` acusa campos não reconhecidos.

## Caixa de ferramentas de verificação

| Quero saber... | Como |
| :- | :- |
| Quais CLAUDE.md/regras foram carregados | `/memory` e `/context` |
| Quais skills existem | `/skills` (e `/context` para ver o custo em tokens) |
| Quais agentes existem | Peça ao Claude "liste os subagentes disponíveis" ou abra `.claude/agents/`; nas versões antigas `/agents` abre um assistente |
| Se uma skill foi usada | No transcript aparece uma chamada da ferramenta `Skill` (ou o `/nome` que você digitou) |
| Se um agente foi usado | No transcript aparece uma chamada da ferramenta `Agent` (antigo `Task`), exibida como `nome-do-agente(descrição da tarefa)` |
| O que o agente fez por dentro | `/tasks` → Enter no agente; ou o arquivo `~/.claude/projects/<projeto>/<sessão>/subagents/agent-<id>.jsonl` |
| Por que algo não carregou | `claude --debug` e leia `~/.claude/debug/<id-da-sessão>.txt` (procure `does not recognize or apply` para campos com nome errado) |
| Testar sem interação, repetidamente | `claude -p "seu prompt" --output-format stream-json --verbose` e procure eventos `tool_use` com `"name":"Skill"` ou `"name":"Agent"` |
| Quais hooks estão ativos | `/hooks` |

## Referências

- Skills: https://code.claude.com/docs/en/skills
- Subagentes: https://code.claude.com/docs/en/sub-agents
- Memória e CLAUDE.md: https://code.claude.com/docs/en/memory
- Hooks: https://code.claude.com/docs/en/hooks
