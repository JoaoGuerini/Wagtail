# Retrospectiva por Área do SWEBOK v4 — Wagtail

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestone 3.

Avaliação dos artefatos produzidos pelo **Wagtail** sob a ótica das áreas de conhecimento do **SWEBOK v4**, confrontando evidências concretas do repositório ("Feito") e lacunas verificadas ("Faltou").

## Avaliação por artefato e área SWEBOK

| # | Artefato no repositório | Área SWEBOK v4 | Feito (evidência observada) | Faltou (lacuna verificada) | Ação / Issue sugerida |
|---|---|---|---|---|---|
| 1 | Visão e Concepção ([01-visao/](../01-visao/README.md)) | Engenharia de Requisitos (Concepção) | PM Canvas completo em PNG/HTML/MD, RFP estruturada e glossário alinhado às 54 tabelas. | Separar desde o início requisito de solução na primeira entrevista com o cliente (aprendizado da M1). | Validado; manter atualizado em eventuais ajustes pós-banca. |
| 2 | Especificação e Backlog ([03-requisitos/](../03-requisitos/README.md)) | Engenharia de Requisitos | 53 RFs ativos, 5 RNFs, 10 RNs, critérios IEEE 830, Discovery completo e remoção limpa de `RF-54`–`RF-61`. | Listagem unitária das mais de 100 histórias `US` fora do resumo por épico (`L-06`). | Exportar catálogo completo de US do GitLab se exigido (`L-06`). |
| 3 | Prototipação e Interação ([04-prototipo/](../04-prototipo/README.md)) | Projeto de Software (UI/UX) | Site Map, 30 componentes reutilizáveis, tema por papel (`RNF-02`), IFML e 159 telas consolidadas em `ML3 - FLUXO - SD`. | Telas de administração/moderação interna (`staff_users`) têm fluxo no banco, mas o foco visual foi Tutor/Cuidador. | Documentar se o painel Staff ficará para etapa futura. |
| 4 | Modelagem UML e OCL ([05-modelagem/](../05-modelagem/README.md)) | Projeto de Software (Modelagem) | Casos de uso (`UC01`–`UC08`), Classes em 6 domínios (HTML/PDF/SVG/PNG), Atividades, Estados de `services.status` e 8 invariantes OCL. | Casos de uso formais de Autenticação/LGPD/Staff (`L-01`), sequências extras (`L-03`) e SVGs de estados auxiliares (`L-04`). | Abrir issue para ampliar UCs e sequências conforme `lacunas.md`. |
| 5 | Banco de Dados Relacional ([06-banco-de-dados/](../06-banco-de-dados/README.md)) | Projeto de Dados / Armazenamento | Script `schema.sql` validado em MySQL 8+ com 54 tabelas, 398 colunas, 99 FKs, 21 triggers e dicionário de dados integral. | Os diagramas EER visuais da M2 (`img/modelo_logico_bd.png` e `er_servico_chat.png`) ainda exibem 56 tabelas (`L-02`). | Reexportar os dois PNGs de EER a partir do `schema.sql` de 54 tabelas. |
| 6 | Segurança e Privacidade (LGPD) ([ADR 0004](../adr/0004-privacidade-lgpd-criptografia-e-auditoria.md)) | Qualidade de Software (Segurança) | CPF criptografado + `cpf_hash`, `banned_cpfs`, endereço oculto até `confirmed`, logs e aceites imutáveis via triggers. | Especificação técnica de algoritmo/gestão de chaves ficará para a etapa de implementação (código). | Registrar requisitos criptográficos no handoff de implementação. |
| 7 | Rastreabilidade e Qualidade ([07-rastreabilidade/](../07-rastreabilidade/matriz.md)) | Qualidade e Gestão de Configuração | Matriz completa RF/RNF/RN ↔ UC ↔ Tela ↔ Tabela/Trigger, malha visual e registro honesto de 7 lacunas. | `LICENSE` está vazio (`L-07`). | Definir licença do repositório ou remover `LICENSE` vazio. |
| 8 | Processo e Métricas ([02-processo/](../02-processo/README.md)) | Processo de Engenharia de Software | Kanban no GitLab com métricas reais de M1 (`196` entregas) e M2 (`147` entregas), BPMN *as-is* e ADRs. | Métricas finais da M3 ainda não fechadas (`L-05`) e aplicação em lote de labels `workflow::` distorceu Cycle Time. | Fechar coleta de métricas M3 em 08/12/2026. |

## Veja também

* [Monitorias de Qualidade](monitorias.md)
* [Retrospectiva Final](retrospectiva-final.md)
* [Lacunas de Rastreabilidade](../07-rastreabilidade/lacunas.md)
