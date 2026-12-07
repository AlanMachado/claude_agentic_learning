# 04 · Skill com arquivos de apoio

**Nível:** intermediário · **Artefatos:** `.claude/skills/documentar-modulo/` (pasta inteira)

## Objetivo

Construir uma skill que usa **divulgação progressiva**: o `SKILL.md` é curto e funciona como índice, e o material pesado (template, guia de estilo, script de validação) fica em arquivos separados que o Claude só abre quando precisa.

O alvo é o módulo `estoque/`: a skill gera um `DOCS.md` para um módulo Python seguindo um padrão fixo.

## O que fazer

Monte esta estrutura:

```text
.claude/skills/documentar-modulo/
├── SKILL.md              # visão geral + passos + links para os outros arquivos
├── template.md           # esqueleto do DOCS.md que deve ser gerado
├── guia-de-estilo.md     # regras de redação (tom, tamanho, o que não escrever)
└── scripts/
    └── validar_docs.py   # verifica se o DOCS.md gerado tem as seções obrigatórias
```

Requisitos:

1. `SKILL.md`:
   - `description` que dispara para "documentar módulo", "gerar documentação", "escrever DOCS.md".
   - `argument-hint: [caminho-do-modulo]` e uso de `$ARGUMENTS` para receber o módulo.
   - Passos numerados: ler o módulo → preencher `template.md` → seguir `guia-de-estilo.md` → rodar o script de validação → corrigir até passar.
   - Referencie os arquivos de apoio com links relativos (ex.: `[template.md](template.md)`) e diga **quando** cada um deve ser lido.
   - Para rodar o script use `${CLAUDE_SKILL_DIR}/scripts/validar_docs.py`, para funcionar de qualquer diretório.
   - `allowed-tools` liberando só o necessário para rodar o script sem pedir permissão (ex.: `Bash(python *)`).
2. `template.md`: seções obrigatórias (por exemplo: Visão geral, API pública com uma tabela, Regras de negócio, Erros levantados, Exemplo de uso).
3. `guia-de-estilo.md`: pelo menos 5 regras objetivas de redação.
4. `scripts/validar_docs.py`: recebe o caminho do `DOCS.md`, sai com código 0 se todas as seções existem e código 1 listando o que falta. O script é **executado**, não lido: o Claude não precisa carregar o código dele no contexto.

## O que é esperado (critérios de aceitação)

- [ ] `SKILL.md` com **no máximo 50 linhas**. Nada de template ou regras de estilo copiados dentro dele.
- [ ] Nenhuma informação repetida entre os 4 arquivos. Cada arquivo tem um único papel.
- [ ] `/documentar-modulo estoque` gera `estoque/DOCS.md` que passa no script de validação.
- [ ] O script rodou durante a execução da skill (aparece no transcript) e, se falhou, o Claude corrigiu e rodou de novo.
- [ ] `allowed-tools` funciona: o script roda sem pedir permissão, mas outros comandos ainda pedem.
- [ ] `EVIDENCIAS.md` mostrando, pelo transcript, em que momento cada arquivo de apoio foi lido, e o custo da skill em `/context` antes e depois de ser invocada.

## Como testar localmente

```bash
cd "exercicio 1/2-intermediario/04-skill-com-arquivos-de-apoio"
claude
```

1. `/skills` → confirme que a skill aparece. Rode `/context` e anote quanto ela custa **antes** de ser usada (só a description deve estar no contexto).
2. `/documentar-modulo estoque`. Observe no transcript as chamadas `Read` para `template.md` e `guia-de-estilo.md`, e o `Bash` rodando `validar_docs.py`.
3. Rode o script você mesmo: `python .claude/skills/documentar-modulo/scripts/validar_docs.py estoque/DOCS.md` → deve sair com código 0 (`echo $?`).
4. **Teste de falha:** apague uma seção do `DOCS.md` gerado e peça `revalide a documentação do estoque`. A skill deve rodar o script, detectar a falha e corrigir.
5. **Disparo automático:** sessão nova, `gera a documentação do módulo estoque pra mim`. Deve aparecer a ferramenta `Skill`.
6. Rode `/context` de novo depois do uso e compare com o passo 1.
