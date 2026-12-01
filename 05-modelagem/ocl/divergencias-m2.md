# Divergências e Evoluções da Modelagem (M1 / M2 → M3)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2.

Este documento registra formalmente as mudanças de escopo e divergências conhecidas entre artefatos produzidos nos marcos anteriores (M1 e M2) e o estado vigente no Milestone 3 ([06-banco-de-dados/schema.sql](../../06-banco-de-dados/schema.sql) e página `ML3 - FLUXO - SD` do Figma).

## Registro de divergências e evoluções

| ID | Artefato anterior (M1 / M2) | Estado vigente (M3) | Justificativa / Tratamento |
|---|---|---|---|
| **DIV-01** | Backlog inicial da M1 previa 67 RFs incluindo processamento financeiro no app (`RF-54` a `RF-61`) e 9 tabelas financeiras (`v2`). | Pagamentos no app **removidos**. Valor de referência permanece em `caregiver_services` e `services`, e o pagamento é combinado diretamente pelo chat (`RN-03`). | Registrado em [ADR 0001](../../adr/0001-remocao-pagamentos-no-aplicativo.md) e refletido nos requisitos, UML e `schema.sql` (`54 tabelas`). |
| **DIV-02** | Diagramas EER visuais exportados na M2 ([modelo_logico_bd.png](../../img/modelo_logico_bd.png) e [er_servico_chat.png](../../img/banco/er_servico_chat.png)) exibem **56 tabelas** (incluindo `extra_charges` e `service_fee_changes`). | O script SQL oficial [schema.sql](../../06-banco-de-dados/schema.sql) e o [dicionario-de-dados.md](../../06-banco-de-dados/dicionario-de-dados.md) possuem **54 tabelas** e **21 triggers**. | As duas tabelas transitórias foram removidas após a exportação das imagens da M2; `schema.sql` é a fonte de verdade. |
| **DIV-03** | Regra `RN07` da M1 previa contas separadas para Tutor e Cuidador. | A partir da M2, uma mesma conta pode habilitar ambos os papéis (`user_roles`) e alternar o papel ativo (`users.active_role`) mantendo fluxos e cores distintos. | Registrado em [ADR 0002](../../adr/0002-conta-unica-com-multiplos-papeis.md) e refletido em `RN-02`. |
| **DIV-04** | Diagrama de Casos de Uso (`UC01` a `UC08`) modela os atores finais **Tutor** e **Cuidador**. | O banco de dados e o diagrama de classes incluem `staff_users`, `badge_requests`, `reports`, `account_blocks` e `disputes` para moderação e selo profissional, além de fluxos de cadastro/login e LGPD (`RF-01`–`RF-09`, `RF-50`–`RF-53`). | Registrado como lacuna conhecida em [07-rastreabilidade/lacunas.md](../../07-rastreabilidade/lacunas.md) para eventual expansão de UCs específicos de Autenticação e Staff. |
| **DIV-05** | Tickets de rascunho da M3 (`DC-01` / `DI-001` a `DI-004`) mencionavam `petssiter_v2.sql` (`63 tabelas` e `23 triggers`) e `DI-009` citava *Diagrama de atividades — processo de pagamento*. | O banco oficial v5 ([schema.sql](../../06-banco-de-dados/schema.sql)) possui **54 tabelas** e **21 triggers**; `DI-009` foi adaptado para contratação, termos e execução do serviço sem pagamento no app ([Atividades](../atividades/README.md)). | Reflexo direto da `ADR 0001` sobre os rascunhos históricos de tickets; documentado também em [tickets.md](../../02-processo/tickets.md). |
| **DIV-06** | Textos de rascunho em `DI-012` e no card oculto `DI-019` (*Nota do cliente*) mencionavam o nome *"Daniele"*, além de referência histórica a `UC09`–`UC11` em `RF-54`–`RF-56`. | O cliente oficial do Wagtail é **Matheus** ([Visão do Produto](../../01-visao/README.md)); `UC09`–`UC11` foram arquivados na `ADR 0001` e `DI-019` removida do painel ativo (`319` tickets ativos). | Normalizado nos requisitos, casos de uso e [tickets.md](../../02-processo/tickets.md). |

## Veja também

* [Restrições OCL](README.md)
* [Lacunas de Rastreabilidade](../../07-rastreabilidade/lacunas.md)
* [ADR 0001 — Remoção de pagamentos no app](../../adr/0001-remocao-pagamentos-no-aplicativo.md)
