# Changelog da Documentação — Wagtail

Registro das entregas e evoluções da documentação do **Wagtail — Petsitter de Bairro** por milestone da disciplina **Fábrica de Software I** (IFRO Campus Vilhena · 2026/2).

## [Milestone 3 — Consolidação Final] (21/10 a 08/12/2026 · Em andamento)

* **Reorganização estrutural completa:** adoção da árvore padronizada `01-visao/` a `09-entregas/`, `adr/`, `templates/`, `CHANGELOG.md` e `CONTRIBUTING.md`, preservando [projeto.md](projeto.md) como relatório consolidado.
* **Remoção do processamento de pagamentos no app (`ADR 0001`):** remoção definitiva de `RF-54`–`RF-61` e das tabelas financeiras, mantendo valores de referência e orientando o acerto direto pelo chat.
* **Banco de dados final (`v5`):** consolidação de [06-banco-de-dados/schema.sql](06-banco-de-dados/schema.sql) e [06-banco-de-dados/dicionario-de-dados.md](06-banco-de-dados/dicionario-de-dados.md) com **54 tabelas**, **398 colunas**, **99 FKs** e **21 triggers**, além do [modelo-conceitual.svg](06-banco-de-dados/modelo-conceitual.svg).
* **Modelagem OCL, Rastreabilidade e Qualidade:** formalização de invariantes OCL (`INV-01`–`INV-08`), registro de divergências M2 → M3, matriz de rastreabilidade ponta a ponta, catálogo transparente de lacunas (`L-01`–`L-07`), monitorias e retrospectiva SWEBOK.
* **Pendente para encerramento (08/12 e 15/12/2026):** métricas finais da M3, reexportação visual dos PNGs de EER (`L-02`), registro da monitoria presencial e retrospectiva pós-banca.

## [Milestone 2 — Prototipação, UML e Banco Inicial] (15/09 a 20/10/2026 · Concluído)

* **Evolução de papéis (`ADR 0002`):** substituição da regra inicial `RN07` (contas separadas) por conta única com múltiplos papéis (`user_roles`, `users.active_role`) e temas distintos (roxo/verde).
* **Protótipo e Interação:** Site Map atualizado, 30 componentes reutilizáveis no Figma, wireframes/protótipo para Tutor e Cuidador e modelos IFML.
* **Modelagem UML e Dados:** especificação de `UC01`–`UC08`, diagrama de classes em 6 domínios (HTML/PDF/SVG/PNG), fluxos de atividades, máquina de estados de `services.status`, diagramas de sequência e modelo lógico EER inicial (`56` tabelas na M2).
* **Métricas M2:** Throughput de **147 entregas**, Lead Time médio reduzido para **10,7 dias**.

## [Milestone 1 — Visão, Discovery e Requisitos] (22/06 a 15/09/2026 · Concluído)

* **Concepção e Discovery:** PM Canvas (13 blocos), RFP com validação junto ao cliente (Matheus), Personas, Mapas de Empatia, Mapa de Experiência, Jornadas de Tutor e Cuidador e processo *as-is*.
* **Requisitos e Backlog:** especificação conforme IEEE Std-830-1998 (`RF`, `RNF`, `RN` e histórias `US`).
* **Métricas M1:** **203 issues** lidas no board, **196 entregas**, Lead Time médio de **15,8 dias** (FSLab mediana 10d) e retrabalho de **1%**.
