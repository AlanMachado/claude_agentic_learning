# 11 · Skill vs agente: decisão justificada

**Nível:** arquiteto · **Artefatos:** `CRITERIOS.md`, `adr/` (um ADR por cenário), implementação de 2 cenários, `EVIDENCIAS.md`

## Objetivo

Parar de criar agente "porque sim". Construir um **critério de decisão** próprio entre `CLAUDE.md`, rules, skill, skill com fork, subagente e hook, aplicá-lo a 7 cenários reais e **provar com medição** pelo menos duas decisões.

## O que fazer

1. **`CRITERIOS.md`:** sua matriz de decisão. Para cada mecanismo, diga quando usar, quando evitar e o custo (contexto, latência, previsibilidade). Considere pelo menos estes eixos:
   - Precisa estar presente **sempre** ou só **quando a tarefa aparece**?
   - Precisa de **isolamento de contexto** (saída volumosa, que não interessa à conversa principal)?
   - Precisa de **restrição de ferramentas/permissões garantida**?
   - Precisa de **interação** com o usuário no meio do processo?
   - Precisa ser **determinístico** (garantido) ou basta ser **orientação** (o modelo segue na maioria das vezes)?
   - Quem dispara: o usuário, o modelo ou um evento?
   - Custo e latência (um subagente começa do zero e relê o que precisa).
2. **ADRs:** para cada cenário de [cenarios.md](cenarios.md), um arquivo `adr/C<n>.md` com: contexto, decisão, critérios da matriz que levaram à decisão (pelo menos 2), **alternativa rejeitada e por quê**, e consequências.
3. **Implemente 2 cenários** nesta pasta, um em que a decisão foi skill (sem agente) e outro em que foi agente (ou skill + agente). Os artefatos podem ser mínimos, mas precisam funcionar.
4. **Meça** as duas implementações e uma alternativa rejeitada de cada (por exemplo: implemente C3 como skill simples **e** como agente, e compare).

## O que é esperado (critérios de aceitação)

- [ ] `CRITERIOS.md` cobre os 6+ mecanismos e os eixos acima, em formato de tabela ou árvore de decisão que outra pessoa conseguiria aplicar.
- [ ] 7 ADRs, cada um citando critérios da matriz e uma alternativa rejeitada.
- [ ] Pelo menos um cenário resolvido **sem** agente e com justificativa de por que agente seria pior.
- [ ] Pelo menos um cenário resolvido com mecanismo determinístico (hook ou configuração de permissão) e justificativa de por que instrução em texto não basta.
- [ ] Pelo menos um cenário com combinação (ex.: rule + agente, skill + agente) explicando a fronteira entre as partes.
- [ ] 2 implementações funcionando + medição comparativa com a alternativa rejeitada: tokens na conversa principal (`/context`), tempo e qualidade do resultado.
- [ ] Coerência: as decisões dos ADRs não contradizem a própria matriz.

## Como testar localmente

```bash
cd "exercicio 1/4-arquiteto/11-decisao-skill-vs-agente"
claude
```

1. Para cada implementação, rode o prompt que dispara o cenário em **sessão nova** e anote: o que foi acionado (`Skill`/`Agent` no transcript), `/context` antes e depois, tempo até a resposta.
2. Faça o mesmo com a alternativa rejeitada (crie-a temporariamente numa cópia da pasta ou em outro nome).
3. Para C3, se escolher implementá-lo, gere um log grande de mentira (um script pequeno que escreve milhares de linhas com timestamps e alguns erros plantados) para que a diferença de contexto fique visível.
4. Para decisões com hook, prove que a regra vale **mesmo quando o usuário pede o contrário** na conversa.
5. Peça ao próprio Claude, em sessão nova e sem mostrar seus ADRs, para decidir 2 dos cenários. Compare o raciocínio dele com o seu em `EVIDENCIAS.md`. Onde divergiram e quem tem razão?
