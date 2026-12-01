# Matriz de Rastreabilidade — Wagtail (Petsitter de Bairro)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestone 3.

Esta matriz conecta cada requisito ativo (`RF-01` a `RF-53`, `RNF-01` a `RNF-05`, `RN-01` a `RN-10`) ao ator, caso de uso (`UC01`–`UC08`), histórias de usuário (`US`), telas do Figma (`ML3 - FLUXO - SD`), regras OCL e tabelas/triggers de [06-banco-de-dados/schema.sql](../06-banco-de-dados/schema.sql).

---

## 1. Requisitos Funcionais (`RF-01` a `RF-53`)

| ID | Área | Ator | UC | US (ref.) | Telas Figma (`ML3 - FLUXO - SD`) | Tabelas / Triggers (`schema.sql`) |
|---|---|---|---|---|---|---|
| `RF-01` | Conta e Acesso | Visitante | — *(Lacuna L-01)* | `US-001` | `A01`–`A08` | `users`, `user_term_acceptances`, `trg_check_user_term_acceptance` |
| `RF-02` | Conta e Acesso | Visitante / Ambos | `UC05` (cuidador) | `US-002` | `A04`, `A08c`, `T_CONTA`, `C04` | `user_roles`, `users.active_role`, `trg_check_caregiver_profile_*` |
| `RF-03` | Conta e Acesso | Tutor / Cuidador | — *(Lacuna L-01)* | `US-001`+ | `A09` | `users`, `user_sessions` |
| `RF-04` | Conta e Acesso | Tutor / Cuidador | — *(Lacuna L-01)* | `US-001`+ | `A10`–`A13`, `T_SENHA1/2` | `verification_codes`, `users` |
| `RF-05` | Conta e Acesso | Tutor / Cuidador | — *(Lacuna L-01)* | — | `T_DEV1/2`, `T_SAIR`, `C_SAIR` | `user_sessions` |
| `RF-06` | Conta e Acesso | Visitante | — *(Lacuna L-01)* | — | `A01`–`A04` | — *(onboarding)* |
| `RF-07` | Conta e Acesso | Visitante | — *(Lacuna L-01)* | `US-001` | `A06`, `A06_ERR`, `BLK05` | `users.cpf_hash`, `banned_cpfs`, `banned_cpf_attempts` |
| `RF-08 / RF-09` | Conta e Acesso / LGPD | Tutor / Cuidador | — *(Lacuna L-01)* | `US-096` | `T_CONTA`, `T_FOTO`, `T_DADOS*`, `T_EXCL1/2` | `users`, `data_deletion_requests` |
| `RF-10 / RF-11 / RF-13` | Localização | Tutor | `UC02` | `US-132`, `US-133` | `T_END`, `B02`, `B02b`, `B02c`, `SEC_ADDR*` | `user_addresses`, `address_access_logs`, `trg_address_access_no_*` |
| `RF-14` | Meus Pets | Tutor | `UC01` | `US-071` | `P03`–`P10` | `pets`, `species`, `pet_temperaments`, `pet_allergies`, `pet_medications` |
| `RF-15` | Meus Pets | Tutor | `UC01` | `US-071`+ | `P01` | `pets`, `species` |
| `RF-16` | Meus Pets | Tutor | `UC01` | `US-071`+ | `P02` | `pets`, `pet_*` |
| `RF-17` | Meus Pets | Tutor | `UC01` | `US-074`, `US-075` | `P11`, `P11_REV`, `P12`, `P12_CHAT` | `pets`, `messages` |
| `RF-18` | Meus Pets | Tutor | `UC01` | `US-078` | `P13`–`P16` | `pets.deleted_at`, `service_pets`, `services` |
| `RF-19` | Meus Pets | Tutor | `UC01` | `US-079` | `P17` | `pets.deceased_at` |
| `RF-20 a RF-23` | Descoberta | Tutor | `UC02` | `US-023`, `US-124`, `US-125` | `B00`–`B06`, `B_EMPTY`, `B_PICK_PET`, `MAP01` | `caregiver_profiles`, `caregiver_services`, `caregiver_species`, `caregiver_sizes`, `search_alerts` |
| `RF-24` | Descoberta | Tutor | `UC02` | `US-037`, `US-038` | `B07`, `B07b`, `B08`, `B09` | `caregiver_profiles`, `caregiver_reviews`, `favorite_caregivers` |
| `RF-25` | Oferta de Serviço | Cuidador | `UC05` | `US-015`–`US-036` | `CO01` | `caregiver_services` |
| `RF-26` | Oferta de Serviço | Cuidador | `UC05` | `US-015`–`US-036` | `CO02` | `caregiver_weekly_availability` |
| `RF-27` | Oferta de Serviço | Cuidador | `UC05` | `US-015`–`US-036` | `CO05` | `caregiver_sizes`, `caregiver_profiles` |
| `RF-28` | Confiança | Cuidador / Staff | `UC05` | `US-015`–`US-036` | `SELO01`–`SELO06`, `SELO_MOTIVO` | `badge_requests`, `staff_users` |
| `RF-29` | Confiança | Tutor / Cuidador | `UC02`, `UC05` | `US-037`, `US-038` | `B03_SELO`, `B07b`, `B08` | `badge_requests` |
| `RF-30` | Oferta de Serviço | Cuidador | `UC05` | `US-015`–`US-036` | `C04`, `CO07` | `caregiver_profiles` (`is_active`, `pause_ends_at`) |
| `RF-31` | Oferta de Serviço | Cuidador | `UC02`, `UC05` | `US-015`–`US-036` | `CO04` | `caregiver_species`, `species` |
| `RF-32` | Oferta de Serviço | Cuidador | `UC05` | `US-015`–`US-036` | `CO03`, `CO03b` | `caregiver_profiles`, `caregiver_unavailability` |
| `RF-33 / RF-34` | Oferta de Serviço | Cuidador | `UC02`, `UC05` | `US-015`–`US-036` | `C04`, `B00`, `REQ01` | `service_types`, `caregiver_services`, `caregiver_profiles` |
| `RF-35` | Negociação | Tutor / Cuidador | `UC03` | `US-039` | `CH01`–`CH03`, `CH_OFFLINE`, `CH_C01/02` | `conversations`, `messages`, `trg_messages_touch_conversation` |
| `RF-36` | Negociação | Tutor | `UC03` | `US-042`, `US-043` | `REQ01`, `REQ03`, `REQ_EDIT`, `REQ04` | `services`, `service_pets`, `trg_services_status_history_insert` |
| `RF-37` | Negociação | Cuidador | `UC06` | `US-044` | `SV01c`, `SV02c` | `services`, `service_status_history`, `trg_services_status_history_update` |
| `RF-38` | Negociação | Tutor | `UC03` | `US-046`, `US-047` | `REQ02`, `REQ02b` | `compat_block_attempts` |
| `RF-39` | Negociação | Tutor / Cuidador | `UC03` | `US-048`, `US-049` | `REQ_CANCEL`, `REQ_RECUSAR`, `SV03t`, `SV21c` | `services` (`cancellation_*`), `service_status_history` |
| `RF-40 a RF-42` | Conformidade | Tutor e Cuidador | `UC08` | `US-050`, `US-051` | `SV04t`–`SV08t`, `SV05c`–`SV08c`, `TERM_OK`, `TERM_FULL` | `terms_versions`, `terms_sections`, `service_term_acceptances`, `trg_check_service_term_acceptance`, `trg_term_acceptances_no_*` |
| `RF-43` | Avaliação | Tutor | `UC04` | `US-052` | `SV15t`, `AV01`, `AV02`, `SV16t` | `caregiver_reviews`, `caregiver_review_tags`, `review_tags`, `trg_check_caregiver_review*` |
| `RF-44 / RF-45` | Avaliação | Cuidador | `UC07` | `US-053` | `SV15c`, `AV03`, `AV04`, `AV05`, `SV16c` | `tutor_reviews`, `tutor_review_tags`, `pet_reviews`, `pet_review_tags`, `trg_check_tutor_review*`, `trg_check_pet_review*` |
| `RF-46` | Avaliação | Tutor | `UC04` | `US-037`+ | `B07`, `B09` | `caregiver_reviews` |
| `RF-47` | Acompanhamento | Cuidador | `UC06` | `US-045` | `RET01`, `SV13t`, `SV13c` | `service_pet_reports` |
| `RF-48 / RF-49` | Experiência | Tutor / Cuidador | `UC05`, `UC06` | `US-094` | `T01`–`T03`, `C01`–`C03`, `C02_PEDIDOS` | `services`, `favorite_caregivers`, `caregiver_weekly_availability` |
| `RF-50` | Acompanhamento | Tutor / Cuidador | — *(Lacuna L-01)* | `US-097`, `US-130`, `US-131` | `T_NOTIF`, `T_NOTIF_PREF`, `T_NOTIF_ESS`, `C_NOTIF` | `notification_types`, `notification_preferences`, `notifications`, `push_devices`, `trg_guard_essential_notifications_*` |
| `RF-51` | Confiança | Ambos / Staff | — *(Lacuna L-01)* | `US-126`–`US-129` | `SEC01`–`SEC04`, `SUP01` | `reports`, `report_evidence`, `disputes`, `dispute_entries`, `staff_users` |
| `RF-52` | Confiança | Ambos / Staff | — *(Lacuna L-01)* | `US-126`–`US-129` | `BLK01`–`BLK05`, `SEC_BLK`, `SEC_LIST` | `user_blocks`, `account_blocks`, `banned_cpfs`, `banned_cpf_attempts` |
| `RF-53` | Conformidade / LGPD | Ambos | — *(Lacuna L-01)* | `US-102`, `US-103`, `US-130` | `T_CONTA`, `T_ACESSOS`, `SEC_ADDR01`–`02` | `users`, `user_addresses`, `address_access_logs`, `messages`, `trg_address_access_no_*` |

---

## 2. Requisitos Não Funcionais (`RNF-01` a `RNF-05`) e Regras de Negócio (`RN-01` a `RN-10`)

| ID | Descrição resumida | Onde é verificado |
|---|---|---|
| `RNF-01` | Usabilidade mobile-first (`393×852`, cadastro guiado) | [04-prototipo/wireframes/README.md](../04-prototipo/wireframes/README.md) |
| `RNF-02` | Identidade visual por papel (roxo Tutor, verde Cuidador, amarelo comum) | [04-prototipo/README.md](../04-prototipo/README.md) · [componentes.png](../img/wireframes/componentes.png) |
| `RNF-03` | Geolocalização resiliente (GPS + fallback endereço de referência) | `B02`, `B02b`, `B02c` · [ifml_busca_solicitacao.png](../img/ifml_busca_solicitacao.png) |
| `RNF-04` | Integridade e auditoria garantidas no SGBD MySQL | [06-banco-de-dados/schema.sql](../06-banco-de-dados/schema.sql) (`21 triggers`, `99 FKs`) · [05-modelagem/ocl/README.md](../05-modelagem/ocl/README.md) |
| `RNF-05` | Privacidade e conformidade LGPD | [ADR 0004](../adr/0004-privacidade-lgpd-criptografia-e-auditoria.md) · `SEC_ADDR*`, `T_ACESSOS`, `T_EXCL1/2` |
| `RN-01` a `RN-10` | Regras de negócio do domínio | Mapeadas uma a uma em [05-modelagem/ocl/README.md](../05-modelagem/ocl/README.md) |

## Veja também

* [Malha de Rastreabilidade](malha-rastreabilidade.svg)
* [Lacunas e Órfãos](lacunas.md)
* [Requisitos Funcionais](../03-requisitos/requisitos-funcionais.md)
