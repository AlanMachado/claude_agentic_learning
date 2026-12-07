# 10 · Orquestração de múltiplos agentes em paralelo

**Nível:** arquiteto · **Artefatos:** 3 ou mais agentes em `.claude/agents/`, skill orquestradora `.claude/skills/auditoria-completa/`, `ARQUITETURA.md`

## Objetivo

Projetar um fluxo em que uma skill dispara **vários especialistas em paralelo**, cada um com contexto isolado e ferramentas próprias, e depois **consolida** os resultados em um relatório único, sem duplicatas e com prioridades.

O alvo é o pacote `loja/` (catálogo, pedidos, usuários, relatórios), que tem problemas de segurança, de desempenho e falta de testes espalhados pelos módulos.

## O que fazer

1. **Especialistas** (no mínimo 3), por exemplo `especialista-seguranca`, `especialista-desempenho`, `especialista-testes`:
   - Cada um com `tools` mínimas e coerentes com a função. Decida se algum pode rodar comandos (ex.: `pytest --cov`) e justifique.
   - Cada um com `model` escolhido conscientemente (nem todos precisam do modelo mais caro).
   - **Todos devolvem o mesmo formato de achado** (defina um contrato comum: id, arquivo, linha, categoria, severidade, descrição, recomendação). Pense onde esse contrato deve morar para não ser copiado em 3 arquivos (dica: arquivo de apoio da skill passado na delegação, ou uma skill pré-carregada pelo campo `skills` dos agentes).
2. **Skill `auditoria-completa`:**
   - Instrui o Claude a disparar os especialistas **na mesma resposta** (várias chamadas `Agent` no mesmo turno), para rodarem em paralelo.
   - Define o que cada delegação leva (escopo, contrato de saída).
   - **Consolida:** junta os achados, remove duplicatas (o mesmo problema visto por dois especialistas vira um item com as duas categorias), ordena por severidade e gera `AUDITORIA.md`.
   - Trata falha parcial: se um especialista falhar ou estourar `maxTurns`, o relatório sai mesmo assim, marcando a lacuna.
3. **`ARQUITETURA.md`:** um diagrama (Mermaid ou ASCII) do fluxo, a justificativa de cada fronteira (por que estes especialistas e não outros, por que a consolidação fica na skill e não em um 4º agente, ou o contrário) e a análise de custo (tokens e tempo).

## O que é esperado (critérios de aceitação)

- [ ] As chamadas aos especialistas acontecem **em paralelo** (no mesmo turno), comprovado pelo transcript ou por timestamps.
- [ ] Cada especialista usou só as ferramentas permitidas (comprovado pelos transcripts dos subagentes).
- [ ] O contrato de achado existe em **um único lugar**.
- [ ] `AUDITORIA.md` sem duplicatas, ordenado por severidade, com pelo menos 4 achados de segurança, 3 de desempenho e um plano de testes para os módulos sem cobertura.
- [ ] Teste de falha parcial documentado: com um especialista quebrado de propósito (ex.: `maxTurns: 1`), a auditoria ainda sai, indicando o que faltou.
- [ ] Comparação **paralelo × sequencial**: rode uma vez forçando sequencial ("um de cada vez") e compare tempo total e contexto da conversa principal (`/context`).
- [ ] `ARQUITETURA.md` com diagrama, justificativas e números.

## Como testar localmente

```bash
cd "exercicio 1/4-arquiteto/10-orquestracao-paralela"
claude
```

1. Confirme que os agentes existem (pergunte ao Claude) e que `/skills` lista `auditoria-completa`.
2. `/auditoria-completa` → no transcript devem aparecer as linhas dos especialistas **juntas**, antes de qualquer resposta de consolidação. `/tasks` mostra quais estão rodando ao mesmo tempo.
3. Confira os transcripts em `~/.claude/projects/<projeto>/<sessão>/subagents/agent-*.jsonl`: compare horários de início e fim para provar o paralelismo e liste as ferramentas usadas por cada um.
4. Opcional, mais rigoroso: configure um hook `SubagentStart`/`SubagentStop` em `.claude/settings.json` que anota `agent_type` e horário em um arquivo de log (`date` + o JSON da entrada padrão). Use o log como evidência de paralelismo.
5. **Falha parcial:** coloque `maxTurns: 1` em um especialista, rode de novo e confira o relatório. Depois volte o valor.
6. **Sequencial:** `rode a auditoria-completa, mas chame um especialista por vez, esperando cada um terminar`. Compare os números.
