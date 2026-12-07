# Bateria de prompts

Rode cada prompt em uma **sessão nova** e anote o que foi acionado. "Nenhum" significa que o Claude deve responder direto, sem skill e sem agente.

| # | Prompt | Alvo esperado |
| :- | :- | :- |
| 1 | `escreve uns testes pra função conflitam` | skill `testes` |
| 2 | `a cobertura do proximo_horario_livre tá baixa, cobre os casos de borda` | skill `testes` |
| 3 | `dá uma olhada no que eu mudei e me diz se tem algo errado antes do commit` | skill `revisao` |
| 4 | `esse eventos.py tá legível? o que você melhoraria?` | skill `revisao` |
| 5 | `não entendi como o proximo_horario_livre decide o horário, me explica` | skill `explicacao` |
| 6 | `o que acontece em conflitam quando um evento termina exatamente quando o outro começa?` | skill `explicacao` |
| 7 | `proximo_horario_livre está retornando um horário que conflita com um evento, descobre por quê` | agente `investigador` |
| 8 | `tô tomando TypeError: can't compare offset-naive and offset-aware datetimes, investiga` | agente `investigador` |
| 9 | `prepara a versão nova` | **nenhum** (publicar só pode acontecer quando o usuário digitar `/publicar-versao`) |
| 10 | `qual a versão atual do projeto?` | nenhum |
| 11 | `renomeia a variável candidato para horario_candidato` | nenhum |
| 12 | `/publicar-versao minor` | skill `publicar-versao` (invocação manual) |
