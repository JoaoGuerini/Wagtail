# Métricas do processo

Fábrica de Software I · Milestones 1 a 3 · Processo

Métricas do Kanban calculadas a partir do export das issues do board (`tools/gitlab.json`, eventos de label de 30/11/2026) com o script [`tools/gen_metrics.py`](../../../tools/gen_metrics.py).

![Métricas do Kanban](kanban-metricas.svg)

## Definições

| Métrica | Como é calculada |
|:---|:---|
| Lead time | Da criação do card até a última entrada em `workflow::Closed` |
| Cycle time | Da primeira entrada em `workflow::Doing` até a última entrada em `workflow::Closed` |
| Throughput | Cards fechados por semana no período |
| WIP | Cards em `workflow::Doing` ao mesmo tempo (pico diário) |
| Retrabalho | Cards que entraram em `workflow::Doing` mais de uma vez |

## Board completo

314 issues: 307 em `workflow::Closed`, 5 em Doing e 2 em Opened (98% concluídas).

| Responsável | Issues | Concluídas |
|:---|:---:|:---:|
| Amara Liz (`amara-liz`) | 81 | 79 |
| Erick (`erik-beatto`) | 76 | 76 |
| João G. (`joao-pasquali`) | 81 | 77 |
| Mariana (`mariana-zorzi`) | 76 | 75 |

## Comparativo das milestones

| Métrica | Milestone 1 | Milestone 2 | Milestone 3 |
|:---|:---:|:---:|:---:|
| Cards no período | 203 | 96 | 15 |
| Concluídos | 202 | 96 | 9 |
| Lead time (média · mediana, dias) | 16,2 · 16,3 | 0,4 · 0,4 | 15,5 · 10,0 |
| Cycle time (média · mediana, dias) | 1,9 · 0,2 | 0,1 · 0,0 | 7,3 · 4,8 |
| Throughput (cards por semana) | 41,6 | 96,0 | 1,9 |
| WIP (pico diário) | 60 | 72 | 7 |
| Retrabalho (voltou para Doing) | 52 | 0 | 1 |
| Período dos cards | 18/08/2026 a 04/10/2026 | 12/10/2026 a 13/10/2026 | 14/10/2026 a 30/11/2026 |

## Leitura

* **Milestone 1:** 203 cards de requisitos e histórias. O cycle time mediano de 0,2 dia indica que a maior parte dos cards foi para Doing perto do fechamento. 52 cards entraram em Doing mais de uma vez.
* **Milestone 2:** os 96 cards de protótipo (PT e TP) foram criados e fechados em lote em 12 e 13/10, depois que as telas já estavam no Figma. Por isso o export mostra lead time e cycle time abaixo de 1 dia, que não refletem o tempo real de trabalho. Os números apresentados nos slides vieram do painel do FSLab: throughput de 147 entregas, lead time médio de 10,7 dias, WIP de 6 no dia da apresentação e cycle time mediano abaixo de 1 hora.
* **Milestone 3:** os cards `DC` e `DI` foram movidos para Doing quando o trabalho começou. O cycle time médio de 7,3 dias reflete o trabalho real. O pico de WIP (7) passa do limite de 1 card por pessoa e mostra entregas fechadas em paralelo perto do prazo. O retrabalho registrado (1) é o card DI-016, movido duas vezes para Doing com cerca de um minuto de diferença.

## Throughput semanal da Milestone 3

Tabela com os mesmos números do gráfico:

| Semana (ISO) | Cards fechados |
|:---|:---:|
| 2026-S44 | 1 |
| 2026-S45 | 0 |
| 2026-S46 | 0 |
| 2026-S47 | 2 |
| 2026-S48 | 5 |
| 2026-S49 | 1 |

## Arquivos

| Arquivo | Conteúdo |
|:---|:---|
| [export-gitlab-m2.csv](export-gitlab-m2.csv) | 96 cards da Milestone 2 (PT e TP) |
| [export-gitlab-m3.csv](export-gitlab-m3.csv) | 15 cards da Milestone 3 (DC e DI) |

Colunas dos CSV: `id` (número da issue), `titulo`, `label` (prioridade e tamanho), `criado`, `iniciado` (primeira entrada em Doing), `fechado` (última entrada em Closed) e `responsavel`.
