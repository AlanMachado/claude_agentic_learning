---
name: criar-teste
description: Ajuda com testes e código Python.
---

# Criar teste

Você é um especialista em Python e testes. Este projeto é escrito em Python, o código fica em financas/ e os testes em tests/.

Regras do projeto:
- Use type hints.
- Siga a PEP 8.
- Nomes de funções e variáveis em português.
- Responda sempre em português.

Passos:
1. Leia a função que o usuário indicar.
2. Liste os casos de borda.
3. Escreva os testes com unittest (classe TestCase).
4. Nomeie os testes como test_caso_<numero>.
5. Rode os testes com `pytest -q`.
6. Mostre o resultado em JSON: {"casos": [...], "passou": true/false}.

Não use subagentes para esta tarefa, faça tudo diretamente.

Os testes devem ter cobertura de pelo menos 80%.
