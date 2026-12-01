# Métricas do Quadro Kanban — Wagtail

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2.

Este documento consolida as métricas de fluxo coletadas no quadro Kanban do GitLab e nos painéis da disciplina (**FSQA** e **FSLab**) ao longo dos marcos de entrega.

---

## Milestone 1 (22/06 a 15/09/2026)

Leitura direta das colunas do quadro Kanban no GitLab (**203 issues** desde 22/06/2026) e comparativo com os painéis da disciplina (FSQA e FSLab):

![Métricas do processo — Milestone 1](../../img/metricas/metricas_m1.png)

| Métrica (Milestone 1) | Valor observado |
|---|---|
| Issues lidas no board | 203 |
| Throughput (issues entregues no board) | 196 |
| Lead Time (média criação → Closed) | 15,8 dias |
| Lead Time (FSLab · 09/07 a 08/09 · 72 issues) | Mediana 10d (`p50`: 9,9 dias · `p85`: 10,9 dias) |
| Cycle Time (mediana Doing → Closed · FSLab) | 1h |
| Retrabalho (voltaram ao quadro) | 1% |
| WIP ao final do Milestone 1 | 0 |

### Entregas por responsável (Milestone 1)

| Responsável | Issues entregues | Peso somado |
|---|:---:|:---:|
| Erik Vinícius | 52 | 121 |
| Amara Liz | 51 | 110 |
| Mariana Zorzi | 48 | 104 |
| João Guerini (Pasquali) | 45 | 78 |

Painéis da disciplina (FSQA e FSLab):

![Painéis FSQA e FSLab — Milestone 1](../../img/metricas/metricas_m1_paineis.png)

> **Observação sobre leitura do board:** o painel FSQA contabiliza especificamente a label `workflow::` e o fechamento formal da issue, enquanto a equipe movia os cards entre colunas; por isso a leitura direta por coluna refletiu o avanço real das 196 entregas.

---

## Milestone 2 (15/09 a 20/10/2026)

Kanban no GitLab no intervalo de 15/09 a 20/10/2026 (123 dias desde a criação do projeto):

![Métricas do processo — Milestone 2](../../img/metricas/metricas_m2.png)

| Métrica (Milestone 2) | Valor observado |
|---|---|
| Throughput (entregas no Milestone 2) | 147 |
| Lead Time (média criação → Closed) | 10,7 dias |
| WIP | 6 (em andamento há 0,7 dia) |
| Cycle Time (mediana Doing → Closed · FSLab) | < 1h |

### Entregas por responsável (Milestone 2)

| Responsável | Issues entregues | Peso somado |
|---|:---:|:---:|
| Amara Liz | 59 | 145 |
| João Guerini | 56 | 150 |
| Mariana Zorzi | 26 | 74 |
| Erik Vinícius | 6 | 18 |

**Análise M1 → M2:** o Lead Time médio caiu de **15,8 dias** (M1) para **10,7 dias** (M2). O Cycle Time abaixo de 1h decorreu da aplicação em lote das labels de conclusão no final da sprint, ponto mapeado para ajuste contínuo no board.

---

## Milestone 3 (21/10 a 08/12/2026) — *Pendente de fechamento*

> **Status:** Em elaboração. O fechamento da **Milestone 3** está previsto para **08/12/2026**. Os números finais de execução do GitLab (Throughput, Lead Time, Cycle Time, WIP e eventual export CSV das issues da M3) serão registrados aqui após o encerramento do marco, sem estimativas ou dados fabricados.

### Resumo dos tickets planejados nos três painéis (`319` itens ativos)

Para rastreabilidade entre os quadros planejados pela equipe e as entregas consolidadas em [tickets.md](../tickets.md):

| Painel / Milestone | Work Items | Issues | Total Ativo | Observação |
|---|---:|---:|---:|:---|
| **Milestone 1** (Requisitos e US) | 67 (`61 RF + 6 RNF`) | 135 (`US-001` a `US-135`) | **202** | Inclui `8 RF + 1 RNF + 18 US` removidos depois na `ADR 0001` |
| **Milestone 2** (Protótipos) | 16 (`PT-01` a `PT-16`) | 80 (`TP-001` a `TP-080`) | **96** | Inclui `7` telas financeiras removidas na `ADR 0001` |
| **Milestone 3** (Documentação) | 4 (`DC-01` a `DC-04`) | 17 (`DI-001` a `DI-014`, `DI-016` a `DI-018`) | **21** | `DI-015` ausente; `DI-019` oculta/removida |
| **Total planejado** | **87** | **232** | **319** | Detalhamento completo em [tickets.md](../tickets.md) |

## Veja também

* [Catálogo consolidado de tickets (319 itens ativos)](../tickets.md)
* [Processo de desenvolvimento (Kanban)](../README.md)
* [Retrospectiva final e aprendizados](../../08-qualidade/retrospectiva-final.md)
* [Entregas M1](../../09-entregas/milestone-1.md) · [M2](../../09-entregas/milestone-2.md) · [M3](../../09-entregas/milestone-3.md)
