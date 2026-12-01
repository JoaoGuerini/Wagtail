# Backlog Priorizado e Épicos do Wagtail

Visão consolidada do backlog oficial da **Milestone 1** (**67 work items**: `61 RF` + `6 RNF`; **135 issues**: `US-001` a `US-135`), conciliada com as decisões arquiteturais da **Milestone 3** (`ADR 0001` e `ADR 0002`). Ver detalhes em [Catálogo de Tickets](../02-processo/tickets.md).

## Estrutura por Épicos (Tickets M1)

| Épico | Work Items (`RF` / `RNF`) | Histórias (`US`) | Qtd. Ativa M3 | Status na Milestone 3 |
|:---|:---|:---|---:|:---|
| **1. Conta e Acesso** | `RF-01` a `RF-13` (13) | `US-001`–`US-014`, `US-104`–`US-115` (26) | 13 WI / 26 US | Ativo (`RF-02`/`US-004` evoluíram para conta única `ADR 0002`) |
| **2. Meus Pets** | `RF-14` a `RF-19` (6) | `US-070`–`US-081` (12) | 6 WI / 12 US | Ativo integralmente |
| **3. Descoberta** | `RF-20` a `RF-24`, `RNF-03` (6) | `US-116`–`US-125`, `US-132`–`US-133` (12) | 6 WI / 12 US | Ativo integralmente |
| **4. Oferta de Serviço** | `RF-25` a `RF-27`, `RF-30` a `RF-32` (6) | `US-015`–`US-026` (12) | 6 WI / 12 US | Ativo integralmente |
| **5. Confiança** | `RF-28`, `RF-29`, `RF-43` a `RF-47` (7) | `US-035`–`US-038`, `US-082`–`US-091` (14) | 7 WI / 14 US | Ativo integralmente |
| **6. Negociação** | `RF-33`, `RF-35` a `RF-42`, `RNF-04` (10) | `US-027`–`US-028`, `US-039`–`US-055`, `US-134`–`US-135` (21) | 10 WI / 21 US | Ativo integralmente |
| **7. Acompanhamento** | `RF-48` a `RF-50` (3) | `US-092`–`US-097` (6) | 3 WI / 6 US | Ativo integralmente |
| **8. Experiência** | `RNF-01`, `RNF-02` (2) | `US-098`–`US-101` (4) | 2 WI / 4 US | Ativo integralmente |
| **9. Conformidade** | `RF-51` a `RF-53`, `RNF-05`, ~~`RNF-06`~~ (5) | `US-102`–`US-103`, `US-126`–`US-131`, ~~`US-068`–`US-069`~~ (10) | 4 WI / 8 US | Ativo exceto `RNF-06` (`US-068`, `US-069`) removido na `ADR 0001` |
| **10. Pagamentos (`ADR 0001`)** | `RF-34` *(Adaptado)*, ~~`RF-54` a `RF-61`~~ (9) | `US-029`–`US-030` *(Adapt.)*, ~~`US-031`–`US-034`, `US-056`–`US-067`~~ (18) | 1 WI adaptado / 2 US | `RF-34` adaptado para referência; `RF-54` a `RF-61` removidos |
| **Total M1** | **67 WI (`61 RF + 6 RNF`)** | **135 US (`US-001` a `US-135`)** | **58 WI / 117 US ativas** | `9 WI` + `18 US` removidos na `ADR 0001` |

## Distribuição de Responsabilidade no Backlog (M1)

| Integrante | Requisitos (`RF` + `RNF`) | Histórias (`US`) | Total M1 |
|:---|---:|---:|---:|
| **Amara** | 17 (`RF-01`–`07`, `RF-25`–`27`, `RF-30`–`34`, `RF-54`, `RF-61`) | 34 (`US-001`–`US-034`) | **51** |
| **Erick** | 17 (`RF-28`–`29`, `RF-35`–`42`, `RF-55`–`60`, `RNF-06`) | 35 (`US-035`–`US-069`) | **52** |
| **João G.** | 17 (`RF-14`–`19`, `RF-43`–`50`, `RNF-01`, `RNF-02`, `RNF-05`) | 34 (`US-070`–`US-103`) | **51** |
| **Mariana** | 16 (`RF-08`–`13`, `RF-20`–`24`, `RF-51`–`53`, `RNF-03`, `RNF-04`) | 32 (`US-104`–`US-135`) | **48** |
| **Total** | **67** | **135** | **202** |

## Marcos de Execução e Evolução do Escopo

1. **Milestone 1 (22/06 a 15/09/2026) — Concepção e Requisitos:** PM Canvas, RFP, `67` work items (`RF-01`–`RF-61` e `RNF-01`–`RNF-06`), `135` histórias de usuário (`US-001`–`US-135`), backlog e BPMN *as-is*.
2. **Milestone 2 (15/09 a 20/10/2026) — Prototipação e Modelagem Inicial:** `16` work items (`PT-01`–`PT-16`), `80` telas/tickets (`TP-001`–`TP-080`), wireframes iniciais, Site Map, UML e `schema_v2` (incluiu telas de pagamento depois descontinuadas).
3. **Milestone 3 (21/10 a 08/12/2026) — Consolidação sem Pagamento in-app:**
   * Remoção de `RF-54` a `RF-61` e `RNF-06` (`18 US`, `7 TP` e `UC09`–`UC11`) conforme [ADR 0001](../adr/0001-remocao-pagamentos-no-aplicativo.md).
   * Adaptação de `RF-34` (`US-029`, `US-030`, `TP-018`) apenas como referência combinada no chat.
   * Evolução de `RF-02`/`US-004` para conta única multi-perfil (`user_roles`) conforme [ADR 0002](../adr/0002-conta-unica-com-multiplos-papeis.md).
   * Consolidação do protótipo único (`ML3 - FLUXO - SD` — 159 telas), banco MySQL v5 (`54 tabelas`, `21 triggers`) e entrega final `DC-01` a `DC-04` (`DI-001` a `DI-018`).
