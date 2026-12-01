# Banco de Dados — Wagtail (`petssiter`)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestone 3.

Esquema relacional **`petssiter`** em **MySQL 8+** (`InnoDB`, `utf8mb4`, `utf8mb4_0900_ai_ci`), composto por **54 tabelas**, **398 colunas**, **99 chaves estrangeiras** e **21 triggers**, 100% alinhado ao fluxo sem processamento de pagamentos no aplicativo (`ML3 - FLUXO - SD`).

## Artefatos desta pasta

| Arquivo | Descrição |
|---|---|
| [schema.sql](schema.sql) | Script SQL DDL completo (tabelas, índices, FKs e 21 triggers) |
| [dicionario-de-dados.md](dicionario-de-dados.md) | Dicionário completo das 54 tabelas e das 21 triggers |
| [modelo-conceitual.svg](modelo-conceitual.svg) | Visão conceitual das entidades principais do domínio |

---

## Modelo Conceitual

![Modelo Conceitual do Banco de Dados Wagtail](modelo-conceitual.svg)

---

## Grupos de Domínio (`54 tabelas`)

| Grupo | Qtd. | Tabelas |
|---|:---:|---|
| **1. Usuários, Autenticação, Papéis e LGPD** | 10 | `users`, `user_roles`, `user_addresses`, `address_access_logs`, `user_sessions`, `verification_codes`, `data_deletion_requests`, `banned_cpfs`, `banned_cpf_attempts`, `staff_users` |
| **2. Pets, Saúde e Temperamento** | 5 | `species`, `pets`, `pet_allergies`, `pet_medications`, `pet_temperaments` |
| **3. Perfil, Serviços, Agenda e Compatibilidade do Cuidador** | 9 | `caregiver_profiles`, `service_types`, `caregiver_services`, `caregiver_sizes`, `caregiver_species`, `caregiver_weekly_availability`, `caregiver_unavailability`, `badge_requests`, `compat_block_attempts` |
| **4. Busca, Favoritos e Chat** | 4 | `search_alerts`, `favorite_caregivers`, `conversations`, `messages` |
| **5. Contratação de Serviços e Termos** | 8 | `services`, `service_pets`, `service_status_history`, `service_pet_reports`, `terms_versions`, `terms_sections`, `service_term_acceptances`, `user_term_acceptances` |
| **6. Avaliações Mútuas e Marcadores** | 7 | `review_tags`, `caregiver_reviews`, `caregiver_review_tags`, `tutor_reviews`, `tutor_review_tags`, `pet_reviews`, `pet_review_tags` |
| **7. Segurança, Denúncias, Bloqueios e Disputas** | 6 | `user_blocks`, `reports`, `report_evidence`, `account_blocks`, `disputes`, `dispute_entries` |
| **8. Notificações e Configurações da Plataforma** | 5 | `notification_types`, `notification_preferences`, `notifications`, `push_devices`, `platform_settings` |

---

## Convenções de nomenclatura

| Elemento | Padrão adotado | Exemplo |
|---|---|---|
| Tabelas | Inglês, `snake_case`, plural | `user_term_acceptances` |
| Datas / timestamps | Sufixo `_at` | `pause_ends_at`, `confirmed_at` |
| Valores monetários | Inteiro em centavos, sufixo `_cents` | `unit_price_cents`, `total_amount_cents` |
| Booleanos | Prefixo `is_` (ou verbo claro `accepts_`, `offers_`) | `is_birth_date_estimated`, `is_active` |
| Autoria e origem | `_by` para autor; `_origin` para origem | `cancelled_by`, `request_origin` |
| Chaves estrangeiras | `<tabela>_ibfk_<n>` | `users_ibfk_1` |
| Triggers | `trg_check_` / `_no_update` / `_no_delete` / `_guard_` | `trg_check_caregiver_review` |

---

## Modelo Lógico (EER Geral e Visões por Módulo)

> **Nota sobre os diagramas visuais do Milestone 2:** O diagrama EER completo (`img/modelo_logico_bd.png`) e o módulo *Serviço e chat* (`img/banco/er_servico_chat.png`) exportados na M2 (`56 tabelas`) antecederam a remoção final das tabelas `extra_charges` e `service_fee_changes`. O esquema oficial vigente é [schema.sql](schema.sql) (**54 tabelas** e **21 triggers**).

* ![Modelo lógico EER do banco petssiter](../img/modelo_logico_bd.png)
* Módulos por área: [Contas e acesso](../img/banco/er_contas_acesso.png) · [Cuidador e oferta](../img/banco/er_cuidador_oferta.png) · [Pets](../img/banco/er_pets.png) · [Serviço e chat](../img/banco/er_servico_chat.png) · [Avaliações](../img/banco/er_avaliacoes.png) · [Segurança e moderação](../img/banco/er_seguranca_moderacao.png)

## Veja também

* [Diagrama de Classes UML](../05-modelagem/classes/README.md)
* [Restrições OCL e Triggers](../05-modelagem/ocl/README.md)
* [ADR 0003 — MySQL 8+ e triggers](../adr/0003-mysql-8-triggers-para-regras-criticas.md)
