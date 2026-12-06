# 07 · Refatorar um conjunto ruim

**Nível:** sênior · **Artefatos:** `CLAUDE.md`, `.claude/skills/criar-teste/SKILL.md`, `.claude/agents/gerador-de-testes.md` (já existem, estão ruins de propósito)

## Objetivo

Resolver a sensação de "estou escrevendo a mesma coisa em todos os arquivos". Esta pasta tem um conjunto `CLAUDE.md` + skill + agente que **repete** regras, **contradiz** a si mesmo e coloca informação no lugar errado. Você vai diagnosticar e refatorar para que **cada fato more em um único lugar**.

O princípio que você deve aplicar (e justificar com suas palavras):

| Arquivo | Responde a | Carregado quando |
| :- | :- | :- |
| `CLAUDE.md` | "O que é sempre verdade neste projeto?" (comandos, convenções, restrições) | Toda sessão **e** todo subagente customizado |
| `SKILL.md` | "Como se faz esta tarefa específica?" (procedimento, passos, formato de entrega) | Só quando a tarefa aparece |
| `agente.md` | "Quem executa isolado, com quais ferramentas, e o que devolve?" (papel, limites, contrato de retorno) | Só quando delegado, em contexto limpo |

## O que fazer

1. **Antes de mudar qualquer coisa**, crie `DIAGNOSTICO.md` listando cada problema encontrado: o trecho, o arquivo, o tipo (repetição, contradição, lugar errado, vago, inútil, inconsistência entre configuração e prompt) e o impacto prático. Há **pelo menos 10** problemas.
2. Rode o "teste de comportamento" abaixo com os arquivos originais e registre o que acontece.
3. Refatore os três arquivos (pode criar arquivos novos, como `.claude/rules/` ou arquivos de apoio da skill, se fizer sentido).
4. Crie `MAPA.md`: uma tabela com **cada regra** do conjunto final → o **único** arquivo onde ela está → por que ali.
5. Rode o teste de comportamento de novo e compare.

## O que é esperado (critérios de aceitação)

- [ ] `DIAGNOSTICO.md` com pelo menos 10 problemas reais, cada um classificado.
- [ ] Nenhuma regra aparece em mais de um arquivo no conjunto final (o `MAPA.md` prova isso, e a avaliação vai conferir com busca textual).
- [ ] Zero contradições: um único comando de teste, um único framework, um único idioma de resposta, um único formato de saída por contexto, uma única meta de cobertura.
- [ ] O agente **não** repete nada do `CLAUDE.md`, porque ele já o recebe automaticamente.
- [ ] As ferramentas do agente são coerentes com o que o prompt manda ele fazer (se o prompt manda rodar testes, a configuração permite; se não permite, o prompt não manda).
- [ ] A relação skill ↔ agente é explícita e sem conflito: ou a skill delega ao agente e diz como, ou não existe agente. Decida e justifique em `MAPA.md`.
- [ ] As `description`s dizem **quando** usar, com gatilhos concretos.
- [ ] Nada de frases vazias ("você é muito útil", "escreva código limpo", "seja cuidadoso").
- [ ] O total de linhas dos três arquivos diminuiu, e o comportamento ficou igual ou melhor.

## Como testar localmente

```bash
cd "exercicio 1/3-senior/07-refatorar-conjunto-ruim"
claude
```

**Teste de comportamento** (rode antes e depois, cada item em sessão nova):

1. `crie testes para a função parcela_price`. Observe: usou a skill? o agente? qual framework? qual comando de teste? em que idioma respondeu? em que formato?
2. `/criar-teste juros_compostos`. Mesmas perguntas.
3. `use o gerador-de-testes para testar juros_simples`. Mesmas perguntas. O agente conseguiu rodar os testes?
4. Rode `/context` e anote quantos tokens o `CLAUDE.md`, a skill e o agente custam.
5. Opcional: rode `/doctor prompt-audit` nesta pasta e compare o que a ferramenta apontou com o seu `DIAGNOSTICO.md`.

Monte uma tabela "antes × depois" em `EVIDENCIAS.md`. O original está no histórico do git (`git diff` mostra sua refatoração).
