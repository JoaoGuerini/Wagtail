# Milestone 3: Banco Final, Consolidação Sem Pagamentos, Rastreabilidade e Banca

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · **Entrega em 08/12/2026 (Em andamento)** · **Avaliação da Fábrica em 15/12/2026**.

Checklist de entrega final para fechamento do **Milestone 3** (período de 21/10 a 08/12/2026).

## Checklist

| Feito | Entrega | Artefato | Critério de verificação |
|---|---|---|---|
| [x] | Consolidação do protótipo sem pagamentos | [04-prototipo/README.md](../04-prototipo/README.md) | Página única `ML3 - FLUXO - SD` no Figma (159 telas em 9 seções, pagamento combinado no chat) |
| [x] | Banco de dados final (`v5`) | [schema.sql](../06-banco-de-dados/schema.sql), [dicionario-de-dados.md](../06-banco-de-dados/dicionario-de-dados.md), [modelo-conceitual.svg](../06-banco-de-dados/modelo-conceitual.svg) | 54 tabelas, 398 colunas, 99 FKs e 21 triggers sem tabelas financeiras |
| [x] | Restrições OCL e Divergências | [ocl/README.md](../05-modelagem/ocl/README.md), [divergencias-m2.md](../05-modelagem/ocl/divergencias-m2.md) | Invariantes mapeadas às 21 triggers e registro da evolução M2 → M3 |
| [x] | Decisões de Arquitetura (ADRs) | [adr/README.md](../adr/README.md) | ADRs `0001` a `0004` documentados |
| [x] | Rastreabilidade completa e Tickets | [matriz.md](../07-rastreabilidade/matriz.md), [lacunas.md](../07-rastreabilidade/lacunas.md), [malha-rastreabilidade.svg](../07-rastreabilidade/malha-rastreabilidade.svg), [tickets.md](../02-processo/tickets.md) | `319` tickets ativos conciliados (`DC-01`–`DC-04` / `DI-001`–`DI-018`; `L-06` resolvida) |
| [x] | Retrospectiva SWEBOK e Templates | [retrospectiva-swebok.md](../08-qualidade/retrospectiva-swebok.md), [templates/](../templates/adr.md) | Avaliação por área SWEBOK e modelos padronizados |
| [ ] | Atualização visual dos PNGs de EER (`L-02`) | [modelo_logico_bd.png](../img/modelo_logico_bd.png), [er_servico_chat.png](../img/banco/er_servico_chat.png) | Reexportar imagens removendo `extra_charges` e `service_fee_changes` (56 → 54 tabelas) |
| [ ] | Índices de performance v3 (`DI-005`) | [06-banco-de-dados/README.md](../06-banco-de-dados/README.md), [schema.sql](../06-banco-de-dados/schema.sql) | Conferir detalhamento dedicado dos índices de performance da v3 (Amara · `DC-01`) |
| [ ] | Slides de apresentação — M3 (`DI-018`) | Figma (*Apresentação · Milestone 3*) · [tickets.md](../02-processo/tickets.md) | Finalizar e validar slides finais da Milestone 3 (Mariana · `DC-04`, peso 15 pts) |
| [ ] | Métricas finais da Milestone 3 (`L-05`) | [02-processo/metricas/README.md](../02-processo/metricas/README.md) | Exportar e registrar Throughput, Lead Time, Cycle Time e WIP finais da M3 |
| [ ] | Monitoria presencial e Retrospectiva pós-banca | [monitorias.md](../08-qualidade/monitorias.md), [retrospectiva-final.md](../08-qualidade/retrospectiva-final.md) | Registrar parecer da monitoria M3 e resultados da Avaliação da Fábrica (15/12) |

### Pacotes de Documentação da Milestone 3 (`DC-01` a `DC-04`)

| Work Item | Peso | Responsável | Issues Associadas |
|:---|:---|:---|:---|
| **DC-01** · Banco de dados (DER, relacional, dicionário, triggers, índices) | 10 pts | Amara | `DI-001` a `DI-005` |
| **DC-02** · Diagramas UML (casos de uso, classes, sequência, atividades) | 20 pts | Erick | `DI-006` a `DI-010` (`DI-009` adaptado sem pagamento) |
| **DC-03** · README, requisitos consolidados e guia de uso | 40 pts (parte 1) | João G. | `DI-011` a `DI-014` |
| **DC-04** · Site map, glossário e slides M3 | 40 pts (parte 2) + 15 pts | Mariana | `DI-016` a `DI-018` (`DI-015` ausente; `DI-019` removida) |

## Veja também

* [Milestone 1](milestone-1.md)
* [Milestone 2](milestone-2.md)
* [Lacunas de Rastreabilidade](../07-rastreabilidade/lacunas.md)
