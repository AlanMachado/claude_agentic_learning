# 02 · Primeira skill

**Nível:** iniciante · **Artefatos:** `.claude/skills/mensagem-commit/SKILL.md`

## Objetivo

Criar uma skill mínima que escreve mensagens de commit no padrão Conventional Commits em português, e entender as duas formas de ela ser usada: **manual** (`/mensagem-commit`) e **automática** (o Claude decide carregá-la pela `description`).

## O que fazer

1. Crie `.claude/skills/mensagem-commit/SKILL.md` nesta pasta.
2. Frontmatter com `name` e `description`. A `description` deve dizer **o que** a skill faz e **quando** usar, com as palavras que você realmente usaria ao pedir ("mensagem de commit", "commitar", "descrever as mudanças staged").
3. No corpo:
   - Use contexto dinâmico para injetar o diff staged: `` !`git diff --staged` ``.
   - Defina o formato da mensagem: `tipo(escopo): resumo` com tipos permitidos (`feat`, `fix`, `docs`, `refactor`, `test`, `chore`), resumo no imperativo, até 72 caracteres, corpo opcional com o "porquê".
   - Diga o que fazer quando não há nada staged.
   - Diga que a skill **só propõe** a mensagem; não executa `git commit`.
4. Para ter algo staged: altere qualquer arquivo do repositório (pode ser um arquivo de rascunho nesta pasta) e rode `git add` nele.

## O que é esperado (critérios de aceitação)

- [ ] O arquivo está exatamente em `.claude/skills/mensagem-commit/SKILL.md` e aparece em `/skills`.
- [ ] Frontmatter YAML válido entre `---`, com `name: mensagem-commit` e uma `description` de 1 a 3 frases.
- [ ] Corpo com menos de 40 linhas, só com o procedimento (nada sobre o projeto em geral, isso seria papel do `CLAUDE.md`).
- [ ] Usa `` !`git diff --staged` `` em vez de pedir para o Claude "olhar o diff".
- [ ] Trata o caso "nada staged" com uma resposta clara.
- [ ] Funciona nos dois modos (manual e automático), comprovado em `EVIDENCIAS.md`.
- [ ] Em `EVIDENCIAS.md`, uma frase explicando a diferença entre skill e `CLAUDE.md` com suas palavras.

## Como testar localmente

```bash
cd "exercicio 1/1-iniciante/02-primeira-skill"
claude
```

1. `/skills` → a skill deve aparecer com a sua descrição. Se não aparecer, rode `/reload-skills` e confira o caminho e o `---` na primeira linha.
2. **Modo manual:** com algo staged, digite `/mensagem-commit`. Deve vir uma mensagem no formato definido.
3. **Modo automático:** em uma sessão nova, escreva algo como `me sugere uma mensagem pra commitar o que está staged`. No transcript deve aparecer uma chamada da ferramenta `Skill` com `mensagem-commit`. Se o Claude respondeu sem chamar a skill, a `description` não está clara o suficiente: ajuste e repita.
4. **Caso vazio:** rode `git restore --staged .` e invoque de novo. Deve vir a resposta de "nada staged", sem inventar mudanças.
5. **Prova negativa:** pergunte algo sem relação (`o que faz a função celsius_para_kelvin?`). A skill **não** deve ser carregada.
6. Bônus: adicione `disable-model-invocation: true`, repita os passos 2 e 3 e anote o que mudou. Volte ao estado anterior depois.
