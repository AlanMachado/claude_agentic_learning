# 09 · Saída estruturada

**Nível:** sênior · **Artefatos:** `.claude/agents/analisador-dependencias.md`, `.claude/skills/relatorio-dependencias/` (pasta), `validar_saida.py`

## Objetivo

Tratar a comunicação agente → skill como um **contrato**. O agente devolve JSON que obedece a [schema.json](schema.json); a skill valida esse JSON e só então transforma em um relatório legível. Assim o resultado do agente pode ser consumido por código, comparado entre execuções e testado.

O projeto de exemplo tem `requirements.txt` e o pacote `servico/`. Há dependências declaradas e não usadas, e módulos importados que não estão declarados.

## O que fazer

1. **Agente `analisador-dependencias`:**
   - Lê `requirements.txt` e os imports do código e preenche o schema.
   - O system prompt define que a **única** saída é um objeto JSON válido, sem texto antes ou depois e sem cerca de código. Inclua o schema por referência (não copie e cole o schema inteiro no prompt; pense em como o agente vai acessá-lo) e um exemplo mínimo.
   - Define o que fazer em falha: arquivo inexistente, requirements vazio etc. → `status: "erro"` ou `"parcial"` com mensagens em `erros`, **nunca** texto livre.
   - Atenção à armadilha de nomes: pacote no pip ≠ nome do import (`python-dateutil` → `dateutil`, `pyyaml` → `yaml`). Decida onde fica esse conhecimento.
   - `tools` mínimas.
2. **`validar_saida.py`** (na raiz do exercício): lê um JSON da entrada padrão ou de um arquivo, valida contra `schema.json` e sai com código 0 ou 1 com as mensagens de erro. Pode usar a biblioteca `jsonschema`.
3. **Skill `relatorio-dependencias`:**
   - Delega ao agente.
   - Salva a saída bruta do agente em `saida-agente.json`.
   - Roda `validar_saida.py`. Se falhar, pede ao agente que corrija **uma vez** mostrando o erro; se falhar de novo, informa ao usuário e para.
   - Com JSON válido, gera `RELATORIO.md` com uma tabela de dependências (usada sim/não), uma lista de imports não declarados e uma recomendação final (o que remover, o que adicionar).
   - O formato do relatório final mora na skill (ou num template de apoio dela), **não** no agente.

## O que é esperado (critérios de aceitação)

- [ ] Em **3 execuções** seguidas, em sessões novas, `saida-agente.json` passa no validador nas três.
- [ ] O conteúdo está correto: identifica as dependências não usadas e os imports não declarados do projeto de exemplo (a avaliação vai conferir).
- [ ] As três execuções produzem o mesmo conjunto de achados (resultado estável).
- [ ] **Teste de erro:** com `requirements.txt` renomeado, o agente devolve JSON válido com `status: "erro"` e a skill informa o problema sem quebrar.
- [ ] Separação clara: o agente não sabe nada sobre Markdown/relatório; a skill não sabe como analisar imports.
- [ ] `validar_saida.py` funciona sozinho: `python validar_saida.py saida-agente.json; echo $?`.
- [ ] `EVIDENCIAS.md` com as 3 saídas (ou os hashes delas), o teste de erro e a decisão sobre onde ficou o mapeamento pip → import.

## Como testar localmente

```bash
cd "exercicio 1/3-senior/09-saida-estruturada"
pip install jsonschema
claude
```

1. `/relatorio-dependencias` → no transcript: chamada `Agent` para `analisador-dependencias`, escrita de `saida-agente.json`, `Bash` rodando o validador, escrita de `RELATORIO.md`.
2. `python validar_saida.py saida-agente.json; echo $?` → `0`.
3. Repita em sessões novas e compare: `sha256sum saida-agente.json` ou `diff` entre cópias (a ordem dos itens pode variar; se variar, decida se o contrato deve exigir ordenação).
4. **Teste de erro:** `mv requirements.txt requirements.bak`, rode a skill, confira o `status` no JSON e a mensagem ao usuário. Depois desfaça o `mv`.
5. **Teste de robustez do validador:** edite `saida-agente.json` à mão (remova um campo, adicione um campo extra) e confirme que o validador falha com uma mensagem útil.
