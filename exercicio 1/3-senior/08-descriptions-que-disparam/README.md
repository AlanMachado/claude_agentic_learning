# 08 · Descriptions que disparam corretamente

**Nível:** sênior · **Artefatos:** as 4 skills em `.claude/skills/` e o agente em `.claude/agents/investigador.md` (já existem, com descriptions ruins)

## Objetivo

A `description` é o **único** texto que o Claude vê para decidir se carrega uma skill ou delega a um agente. Corpo bom com description ruim é skill que nunca roda (ou roda na hora errada). Aqui você vai fazer o roteamento funcionar de forma confiável e mensurável.

Todas as descriptions atuais são vagas e se sobrepõem ("Ajuda com código"). Os corpos estão razoáveis: **não mexa neles**, o exercício é sobre frontmatter.

## O que fazer

1. Rode a bateria de [prompts-teste.md](prompts-teste.md) com o estado atual e registre o resultado (linha de base).
2. Reescreva as descriptions. Ferramentas permitidas:
   - `description`: o que faz + quando usar, caso de uso principal primeiro.
   - `when_to_use`: frases de gatilho e exemplos de pedidos.
   - Fronteiras explícitas: "Não use para X; para isso existe Y".
   - `disable-model-invocation: true` onde o efeito colateral exige que só o usuário dispare.
   - Para o agente: description curta e orientada a "quando delegar"; teste o efeito de "use proactively".
3. Rode a bateria de novo. Itere até bater a meta.
4. Escreva **5 prompts novos** seus, que não estão na bateria (incluindo 2 ambíguos de propósito), e rode também. Isso evita que você "decore" a bateria.

## O que é esperado (critérios de aceitação)

- [ ] **Pelo menos 11 de 12** acertos na bateria, em uma rodada final com sessões novas.
- [ ] Prompts 9 e 12 corretos: `publicar-versao` **nunca** dispara sozinha e **sempre** funciona com `/publicar-versao`.
- [ ] Nenhum par skill/skill ou skill/agente com gatilhos sobrepostos: para cada dupla com risco de confusão (testes × revisão, explicação × investigador), a fronteira está escrita em pelo menos uma das descriptions.
- [ ] Cada `description` + `when_to_use` com no máximo ~400 caracteres. Mais longo não é melhor.
- [ ] Os corpos das skills e do agente não foram alterados (`git diff` vai mostrar só frontmatter).
- [ ] `RESULTADOS.md` com: tabela linha de base × final (prompt, alvo esperado, o que disparou), os 5 prompts extras com resultado e 3 lições sobre o que fez diferença.

## Como testar localmente

```bash
cd "exercicio 1/3-senior/08-descriptions-que-disparam"
```

**Interativo:** abra `claude`, mande um prompt da bateria, observe se aparece uma chamada `Skill` (e qual) ou `Agent` (e qual subagente). Use `/clear` entre prompts para não contaminar.

**Automatizado (recomendado para iterar):** o modo não interativo mostra as chamadas de ferramenta no stream:

```bash
claude -p "escreve uns testes pra função conflitam" \
  --output-format stream-json --verbose \
  | grep -o '"name":"\(Skill\|Agent\)"[^}]*' | head
```

Se quiser, escreva um script (`rodar_bateria.sh` ou `.py`) que percorre a tabela, roda cada prompt e compara com o alvo. O script conta como evidência. Cuidado: alguns prompts levam o Claude a **editar** arquivos ou criar tags; rode `git status` / `git checkout .` / `git tag -d` entre rodadas, ou rode em uma cópia da pasta.

Dica: se um prompt dispara a skill certa só às vezes, rode-o 3 vezes e registre a taxa. Roteamento é probabilístico; a meta é torná-lo previsível.
