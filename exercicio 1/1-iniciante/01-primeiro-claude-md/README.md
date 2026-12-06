# 01 · Primeiro CLAUDE.md

**Nível:** iniciante · **Artefatos:** `CLAUDE.md`

## Objetivo

Escrever um `CLAUDE.md` curto que dê ao Claude o que ele **não consegue descobrir sozinho** lendo o código, e provar que ele foi carregado e seguido.

A pasta já tem um mini projeto Python (`conversor/`, `tests/`, `requirements-dev.txt`). Trate-o como se fosse seu projeto real.

## O que fazer

1. Crie `CLAUDE.md` na raiz desta pasta (ao lado deste README).
2. Ele deve conter, no mínimo:
   - Uma linha dizendo o que é o projeto.
   - Os comandos exatos para instalar dependências, rodar os testes e rodar o lint (`ruff`).
   - Duas ou três convenções de código que **não são óbvias** pelo código. Invente-as, por exemplo: "toda função pública tem docstring em português", "nunca usar `print`, usar `logging`", "valores inválidos levantam `ValueError` com mensagem em português".
   - Uma regra de fluxo de trabalho, por exemplo: "depois de alterar código, rode os testes e mostre o resultado".
3. Não use `/init` para gerar o arquivo. Escreva à mão. (Depois, se quiser, rode `/init` em outra cópia e compare nas evidências.)

## O que é esperado (critérios de aceitação)

- [ ] `CLAUDE.md` com **no máximo 40 linhas**, em Markdown, organizado em seções curtas (títulos + listas).
- [ ] Nenhuma frase que o Claude descobriria sozinho em 5 segundos ("este projeto usa Python", "os testes ficam em `tests/`").
- [ ] Comandos copiáveis, em blocos de código ou crases, que funcionam de verdade se colados no terminal.
- [ ] Cada convenção é **verificável**: dá para olhar o código gerado e dizer "seguiu" ou "não seguiu". Nada de "escreva código limpo".
- [ ] Nenhuma instrução vaga ou contraditória (ex.: "seja breve" e "explique tudo em detalhe").
- [ ] `EVIDENCIAS.md` mostrando os 3 testes abaixo.

## Como testar localmente

```bash
cd "exercicio 1/1-iniciante/01-primeiro-claude-md"
claude
```

1. **Carregou?** Rode `/memory` e confirme que o `CLAUDE.md` desta pasta aparece. Rode `/context` e anote quantos tokens ele ocupa.
2. **Sabe os comandos?** Em uma sessão nova, pergunte: `como eu rodo os testes e o lint deste projeto?` A resposta deve repetir os seus comandos sem o Claude precisar procurar arquivos.
3. **Segue as convenções?** Peça: `adicione uma função kelvin_para_celsius com teste`. Confira se a função nova obedece às convenções que você escreveu e se ele rodou os testes no fim, como manda sua regra de fluxo.
4. Se alguma convenção não foi seguida, reescreva-a de forma mais específica (não mais longa) e repita o teste. Registre o antes e o depois.

## Dica

Pense no `CLAUDE.md` como o que você diria a um colega experiente no primeiro dia: comandos, armadilhas, convenções da casa. Ele é carregado em **toda** sessão (e também em todo subagente customizado), então cada linha custa contexto sempre.
