# Catálogo Consolidado de Tickets (Milestones 1, 2 e 3)

Este documento consolida todos os **work items** e **issues** levantados para o projeto **Wagtail** a partir dos três painéis exportados de gestão do projeto (Milestone 1, Milestone 2 e Milestone 3), conciliando os registros históricos com o escopo final da Milestone 3 (`ADR 0001`, `ADR 0002`, `ADR 0003` e `schema.sql` v5).

---

## Verificação Quantitativa (319 itens ativos vs. 314 esperados)

Na conferência integral dos três arquivos HTML de tickets, o total encontrado é de **319 itens ativos** (**87 work items** + **232 issues**), **5 itens acima** da estimativa de **314 itens** (ou **320**, caso se considere o item oculto `DI-019`).

| Milestone | Escopo do Painel | Work Items | Issues | Total Ativo | Observações da Auditoria |
|:---|:---|---:|---:|---:|:---|
| **Milestone 1** | Requisitos e Histórias de Usuário (`RF`, `RNF`, `US`) | 67 (`61 RF + 6 RNF`) | 135 (`US-001` a `US-135`) | **202** | Inclui `RF-54` a `RF-61` e `RNF-06` (removidos na `ADR 0001`) e `RF-34` (adaptado) |
| **Milestone 2** | Protótipos de Alta Fidelidade (`PT`, `TP`) | 16 (`PT-01` a `PT-16`) | 80 (`TP-001` a `TP-080`) | **96** | Inclui `TP-019`, `TP-020` e `TP-036` a `TP-040` (pagamentos removidos na `ADR 0001`) e `TP-018` (adaptado) |
| **Milestone 3** | Documentação e Entregas Finais (`DC`, `DI`) | 4 (`DC-01` a `DC-04`) | 17 (`DI-001` a `DI-014`, `DI-016` a `DI-018`) | **21** | `DI-015` ausente na numeração; `DI-019` (*Nota do cliente*) oculto/removido; badges HTML ainda exibem `4 + 20` |
| **Total Ativo** | **M1 + M2 + M3** | **87** | **232** | **319** | **+5** em relação aos `314` esperados (`320` se contar `DI-019` oculto) |

### Distribuição por Responsável (319 itens ativos)

| Integrante | M1 (`WI + US`) | M2 (`PT + TP`) | M3 (`DC + DI`) | Total WI | Total Issues | Total Geral |
|:---|---:|---:|---:|---:|---:|---:|
| **Amara** | 17 + 34 = 51 | 4 + 20 = 24 | 1 + 5 = 6 | 22 | 59 | **81** |
| **Erick** | 17 + 35 = 52 | 4 + 20 = 24 | 1 + 5 = 6 | 22 | 60 | **82** |
| **João G.** | 17 + 34 = 51 | 4 + 20 = 24 | 1 + 4 = 5 | 22 | 58 | **80** |
| **Mariana** | 16 + 32 = 48 | 4 + 20 = 24 | 1 + 3 = 4 | 21 | 55 | **76** |
| **Total** | **67 + 135 = 202** | **16 + 80 = 96** | **4 + 17 = 21** | **87** | **232** | **319** |

> [!NOTE]
> Sobre a diferença `314` vs. `319`: nos painéis M1 e M2 os valores fecham exatamente (`202` e `96`). No painel M3, há **4 work items** (`DC-01` a `DC-04`) e **17 issues ativas** (`21` itens ativos), sendo que `DI-015` não existe e `DI-019` (*Nota do cliente*) aparece oculto no HTML com `style="display:none"` (*"DI-019 removida a pedido"*), enquanto os contadores estáticos dos filtros do HTML ainda exibem `4 + 20` (`24` nominais).

---

## Milestone 1 — Requisitos e Histórias de Usuário (`202` itens)

* **Work Items (`67`):** `RF-01` a `RF-61` (**61** requisitos funcionais) + `RNF-01` a `RNF-06` (**6** requisitos não funcionais).
* **Issues (`135`):** `US-001` a `US-135` (**135** histórias de usuário vinculadas 1-para-N aos `RF`/`RNF`).
* **Conciliação com a Milestone 3 (`ADR 0001` e `ADR 0002`):**
  * **Ativos sem alteração estrutural:** `58` work items (`RF-01` a `RF-33`, `RF-35` a `RF-53`, `RNF-01` a `RNF-05`) e `115` histórias (`US-001` a `US-028`, `US-035` a `US-055`, `US-070` a `US-135`). Nota: `RF-02`/`US-004` evoluíram para conta única multi-perfil na [ADR 0002](../adr/0002-conta-unica-com-multiplos-papeis.md).
  * **Adaptado (`ADR 0001`):** `RF-34 · Taxa de busca e entrega` (`US-029`, `US-030`) mantido apenas como taxa informativa e combinado em chat, sem cobrança nem repasse no aplicativo.
  * **Removidos (`ADR 0001`):** `8 RF` (`RF-54` a `RF-61`) + `1 RNF` (`RNF-06`) e `18 US` (`US-031` a `US-034`, `US-056` a `US-069`), preservados para rastreabilidade histórica.
* **Artefatos completos:** [Requisitos Funcionais](../03-requisitos/requisitos-funcionais.md), [Requisitos Não Funcionais](../03-requisitos/requisitos-nao-funcionais.md), [Histórias de Usuário (US-001 a US-135)](../03-requisitos/historias-de-usuario.md) e [Backlog](../03-requisitos/backlog.md).

---

## Milestone 2 — Protótipos e Telas (`96` itens)

* **Work Items (`16`):** `PT-01` a `PT-16` (`4` por integrante).
* **Issues (`80`):** `TP-001` a `TP-080` (`20` por integrante; todas classificadas como `type::Design`, `prio::P2`, `size::M`).
* **Conciliação com a Milestone 3 (`ADR 0001`):**
  * **Ativos (`72` issues):** `TP-001` a `TP-017`, `TP-021` a `TP-035`, `TP-041` a `TP-080`.
  * **Adaptada (`1` issue):** `TP-018` (*Taxa de busca e entrega* — `RF-34`), mantida no escopo informativo.
  * **Removidas na M3 (`7` issues):** `TP-019` (`RF-54`), `TP-020` (`RF-61`) e `PT-08` (`TP-036` a `TP-040` — `RF-55` a `RF-60`, `RNF-06`).
* **Artefato completo:** [Catálogo de Telas e Tickets de Protótipo (PT-01 a PT-16 / TP-001 a TP-080)](../04-prototipo/catalogo-telas.md).

---

## Milestone 3 — Documentação e Entregas Finais (`21` itens ativos)

> [!IMPORTANT]
> Observações de auditoria encontradas nos textos de rascunho dos tickets da M3 (registradas também em [Divergências M2 → M3](../05-modelagem/ocl/divergencias-m2.md)):
> 1. `DC-01` / `DI-001` a `DI-004` citavam `63 tabelas / 23 triggers` (`petssiter_v2.sql`); no banco oficial publicado da M3 (`schema.sql` v5), o esquema consolidado possui **54 tabelas** e **21 triggers** após a remoção das tabelas financeiras (`ADR 0001`).
> 2. `DI-009 · Diagrama de atividades — processo de pagamento` foi **adaptado** na M3 para o fluxo de **contratação, termos e execução do serviço sem pagamento no app** ([Atividades](../05-modelagem/atividades/README.md)), conforme `ADR 0001`.
> 3. `DI-012` (e o item oculto `DI-019`) mencionavam *"Daniele"* no rascunho; o cliente oficial do projeto é **Matheus** ([Visão do Produto](../01-visao/README.md)).

### Work Items da Milestone 3 (`DC-01` a `DC-04`)

| ID | Título | Responsável | Prioridade | Tamanho | Peso | Issues Vinculadas |
|:---|:---|:---|:---|:---|:---|:---|
| **DC-01** | Modelagem do banco de dados — DER, modelo relacional e dicionário | Amara | P1 | M | 10 pts | `DI-001` a `DI-005` (5) |
| **DC-02** | Diagramas UML — casos de uso, classes, sequência e atividades | Erick | P1 | L | 20 pts | `DI-006` a `DI-010` (5) |
| **DC-03** | README, requisitos consolidados e guia de uso | João G. | P1 | L | 40 pts (parte 1) | `DI-011` a `DI-014` (4) |
| **DC-04** | Site map, glossário, slides e nota do cliente | Mariana | P1 | L | 40 pts (parte 2) + 15 pts | `DI-016` a `DI-018` (3 ativas; `DI-015` ausente; `DI-019` removida) |

### Issues da Milestone 3 (`DI-001` a `DI-018`)

| ID | Work Item | Título | Responsável | Tam. | Status / Mapeamento no Repositório |
|:---|:---|:---|:---|:---|:---|
| **DI-001** | `DC-01` | DER — Diagrama de Entidade-Relacionamento atualizado | Amara | M | Publicado em [DER / Modelo Conceitual](../06-banco-de-dados/modelo-conceitual.svg) e [Banco de Dados](../06-banco-de-dados/README.md) (`54` tabelas no `schema.sql` v5) |
| **DI-002** | `DC-01` | Modelo relacional completo | Amara | M | Publicado em [DDL e Modelo Relacional](../06-banco-de-dados/schema.sql) e [Banco de Dados](../06-banco-de-dados/README.md) |
| **DI-003** | `DC-01` | Dicionário de dados das tabelas principais | Amara | M | Publicado em [Dicionário de Dados](../06-banco-de-dados/dicionario-de-dados.md) |
| **DI-004** | `DC-01` | Documentação dos triggers e ajustes da v2 | Amara | M | Publicado em [Triggers e Banco](../06-banco-de-dados/README.md), [ADR 0003](../adr/0003-mysql-8-triggers-para-regras-criticas.md) (`21` triggers finais) e [Divergências M2→M3](../05-modelagem/ocl/divergencias-m2.md) |
| **DI-005** | `DC-01` | Índices de performance — documentação dos ajustes da v3 | Amara | M | Coberto em [Banco de Dados](../06-banco-de-dados/README.md) e [schema.sql](../06-banco-de-dados/schema.sql) (revisar detalhamento dedicado em [Pendências](../pendencias.md)) |
| **DI-006** | `DC-02` | Diagrama de casos de uso | Erick | M | Publicado em [Casos de Uso](../05-modelagem/casos-de-uso/README.md) |
| **DI-007** | `DC-02` | Diagrama de classes | Erick | L | Publicado em [Diagrama de Classes](../05-modelagem/classes/README.md) |
| **DI-008** | `DC-02` | Diagrama de sequência — fluxo de contratação de serviço | Erick | M | Publicado em [Diagrama de Sequência](../05-modelagem/sequencia/README.md) |
| **DI-009** | `DC-02` | Diagrama de atividades — processo de pagamento | Erick | M | **Adaptado (`ADR 0001`):** sem pagamento no app; fluxo de contratação e termos em [Diagrama de Atividades](../05-modelagem/atividades/README.md) |
| **DI-010** | `DC-02` | Revisão de consistência dos diagramas UML | Erick | S | Publicado em [Modelagem UML](../05-modelagem/README.md) e [Regras OCL / Divergências](../05-modelagem/ocl/divergencias-m2.md) |
| **DI-011** | `DC-03` | README principal do repositório | João G. | M | Publicado em [README principal](../README.md) |
| **DI-012** | `DC-03` | Requisitos consolidados — RF-01 a RF-61 e RNF-01 a RNF-06 | João G. | L | Publicado em [RF](../03-requisitos/requisitos-funcionais.md), [RNF](../03-requisitos/requisitos-nao-funcionais.md) e [projeto.md](../projeto.md) (cliente oficial: Matheus) |
| **DI-013** | `DC-03` | Guia de uso — fluxos principais do tutor e do cuidador | João G. | M | Publicado em [Guia de Uso / Telas do Tutor](../04-prototipo/wireframes/tutor/README.md), [Cuidador](../04-prototipo/wireframes/cuidador/README.md) e [projeto.md](../projeto.md) |
| **DI-014** | `DC-03` | Documentação dos wireframes e protótipos | João G. | M | Publicado em [Protótipo](../04-prototipo/README.md), [Wireframes](../04-prototipo/wireframes/README.md) e [Catálogo de Telas](../04-prototipo/catalogo-telas.md) |
| **DI-016** | `DC-04` | Site map documentado — versão final publicada no repositório | Mariana | M | Publicado em [Site Map](../04-prototipo/site-map.md) |
| **DI-017** | `DC-04` | Glossário do produto | Mariana | S | Publicado em [Glossário](../01-visao/glossario.md) |
| **DI-018** | `DC-04` | Slides de apresentação — Milestone 3 | Mariana | L | Artefato externo no Figma (seção *"Apresentação · Milestone 3"*, peso 15 pts); pendente registro de entrega em [Pendências](../pendencias.md) |
| ~~`DI-019`~~ | ~~`DC-04`~~ | ~~Nota do cliente~~ | ~~Mariana~~ | ~~—~~ | **Removida a pedido** (`display:none` no painel HTML; não entra nos `319` itens ativos) |
