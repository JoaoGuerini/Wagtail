# Monitorias

Fábrica de Software I · Milestones 1 a 3 · Qualidade

Registro das monitorias previstas nos templates de milestone do GitLab. O que não está no export do board nem nos registros da equipe fica como _a preencher_; nada aqui foi inventado.

| Milestone | Semana prevista | Data | Participantes | Orientações recebidas | O que virou card |
|:---|:---|:---|:---|:---|:---|
| Milestone 1 | 5ª semana | _a preencher_ | _a preencher_ | Priorização e padronização do board (ver registro abaixo) | _a preencher_ |
| Milestone 2 | 10ª semana | _a preencher_ | _a preencher_ | Alinhar Figma e banco; tirar o pagamento (ver registro abaixo) | _a preencher_ |
| Milestone 3 (Final) | 16ª semana | _a preencher_ | _a preencher_ | _a preencher_ | _a preencher_ |

## Registro de verificações

Verificações de qualidade feitas no fechamento de cada milestone (trazidas da branch `_v01_guerini`). Uma linha nova por medição; os registros anteriores não são apagados.

| Data | Verificação | Resultado observado | Encaminhamento |
|:---|:---|:---|:---|
| 15/09/2026 | Revisão de fechamento da Milestone 1 | PM Canvas, RFP, requisitos iniciais, histórias e métricas entregues (196 entregas no board, lead time médio de 15,8 dias). Pendências de priorização e padronização do board. | Atualizar todo dia as labels `workflow::` e manter a rastreabilidade RF → US → card. |
| 20/10/2026 | Revisão de fechamento da Milestone 2 | Wireframes, site map, UML e EER entregues (147 entregas, lead time médio de 10,7 dias). Telas do Figma e banco evoluindo em paralelo; EER visual ainda com 56 tabelas. | Consolidar a página única ML3 - FLUXO - SD no Figma e alinhar o banco à saída do pagamento ([ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md)). |
| 01/12/2026 | Auditoria estrutural da Milestone 3 (`schema.sql` × dicionário × UML × documentação) | `schema.sql` com 54 tabelas e 21 triggers, sem tabelas financeiras; dicionário e classes alinhados ao script. | Lacunas em [lacunas.md](../07-rastreabilidade/lacunas.md) e divergências em [divergencias-m2.md](../05-modelagem/ocl/divergencias-m2.md). |
| _a preencher_ | Monitoria presencial da Milestone 3 com a orientação da disciplina | _a preencher_ (parecer e ajustes pedidos) | Registrar antes do fechamento de [milestone-3.md](../09-entregas/milestone-3.md). |

## Orientações já registradas em outros artefatos

| Orientação | Onde está registrada | Encaminhamento |
|:---|:---|:---|
| Avaliar app nativo em vez de site responsivo | Origem do RNF-01 ("conflito com sugestão da mentoria") | Decisão em aberto ([ADR-008](../adr/ADR-008-site-responsivo-ou-app-nativo.md)) |
| Conferir o template da milestone antes de abrir os cards | Dificuldades da M2 (documentação listava entregas diferentes) | Cards da M3 abertos a partir do template |

## Como registrar

Depois de cada monitoria, preencha a linha da milestone e abra um card para cada orientação que gerar trabalho, citando a monitoria na descrição.
