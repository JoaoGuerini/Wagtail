# Matriz de Rastreabilidade Completa (RF / RNF × US × PT/TP × UML × Banco)

Esta matriz cruza **todos os 67 Work Items de Requisitos** (`RF-01` a `RF-61` e `RNF-01` a `RNF-06`) com as **135 Histórias de Usuário** (`US-001` a `US-135`), os **16 Work Items e 80 Tickets de Protótipo** (`PT-01` a `PT-16` / `TP-001` a `TP-080`), as telas da página única `ML3 - FLUXO - SD` no Figma, os **Casos de Uso** (`UC01` a `UC08`) e as **54 tabelas / 21 triggers** de [06-banco-de-dados/schema.sql](../06-banco-de-dados/schema.sql).

![Malha de rastreabilidade do Wagtail](malha-rastreabilidade.svg)

---

## Matriz Integral de Requisitos Funcionais (`RF-01` a `RF-61`)

### 1. Conta e Acesso (`RF-01` a `RF-13`)

| Req. | Nome | Resp. | US | Protótipo (`PT` / `TP`) | Telas (`ML3 - FLUXO - SD`) | UC | Tabelas / Triggers (`schema.sql`) | Status M3 |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| **RF-01** | Criação de conta | Amara | `US-001`, `US-002` | `PT-01` / `TP-003`, `TP-004` | `A05`–`A08`, `BLK01`–`BLK04` | — | `users`, `user_sessions`, `terms_acceptances` | Ativo |
| **RF-02** | Tipo de conta no cadastro | Amara | `US-003`, `US-004` | `PT-01` / `TP-002` | `A04` (`ADR 0002` multi-perfil) | — | `user_roles`, `users.active_role` | Ativo (`ADR 0002`) |
| **RF-03** | Login | Amara | `US-005`, `US-006` | `PT-01` / `TP-005` | `A09`–`A12`, `BLK06` | — | `users`, `user_sessions`, `login_attempts` | Ativo |
| **RF-04** | Recuperação de senha | Amara | `US-007`, `US-008` | `PT-02` / `TP-006`–`TP-008` | `REC01`–`REC04` | — | `password_resets` | Ativo |
| **RF-05** | Logout | Amara | `US-009`, `US-010` | `PT-02` / `TP-009`, `TP-010` | `T_SAIR`, `T_DEV1`, `T_DEV2` | — | `user_sessions` | Ativo |
| **RF-06** | Tela de boas-vindas | Amara | `US-011`, `US-012` | `PT-01` / `TP-001` | `A01`, `A02`, `A03` | — | Onboarding público (`01`) | Ativo |
| **RF-07** | CPF no cadastro | Amara | `US-013`, `US-014` | `PT-01` / `TP-003`, `TP-004` | `A06`, `BLK05` | — | `users.cpf_hash`, `banned_cpfs`, `banned_cpf_attempts` | Ativo |
| **RF-08** | Visualização dos dados da conta | Mariana | `US-104`, `US-105` | `PT-13` / `TP-061` | `T_CONTA`, `T_DADOS1`, `T_DADOS2` | — | `users`, `user_roles` | Ativo |
| **RF-09** | Edição dos dados da conta | Mariana | `US-106`, `US-107` | `PT-13` / `TP-062` | `T_DADOS_EDIT` | — | `users` | Ativo |
| **RF-10** | Foto de perfil | Mariana | `US-108`, `US-109` | `PT-13` / `TP-063` | `T_FOTO` | — | `users.avatar_url` | Ativo |
| **RF-11** | Troca de senha | Mariana | `US-110`, `US-111` | `PT-13` / `TP-064` | `T_SENHA1`, `T_SENHA2` | — | `users.password_hash` | Ativo |
| **RF-12** | Exclusão de conta | Mariana | `US-112`, `US-113` | `PT-13` / `TP-065` | `T_EXCL1`, `T_EXCL2` | — | `data_deletion_requests` | Ativo |
| **RF-13** | Endereço de referência | Mariana | `US-114`, `US-115` | `PT-14` / `TP-066`, `TP-070` | `T_END`, `BUS08` | `UC02` | `user_addresses`, `address_access_logs` | Ativo |

### 2. Meus Pets (`RF-14` a `RF-19`)

| Req. | Nome | Resp. | US | Protótipo (`PT` / `TP`) | Telas (`ML3 - FLUXO - SD`) | UC | Tabelas / Triggers (`schema.sql`) | Status M3 |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| **RF-14** | Cadastro de pet | João G. | `US-070`, `US-071` | `PT-09` / `TP-041`–`TP-045` | `P01` a `P11` (7 passos) | `UC01` | `pets`, `pet_allergies`, `pet_medications`, `pet_vaccinations` | Ativo |
| **RF-15** | Listagem de pets | João G. | `US-072`, `US-073` | `PT-10` / `TP-046` | `PD01` | `UC01` | `pets` | Ativo |
| **RF-16** | Detalhes do pet | João G. | `US-074`, `US-075` | `PT-10` / `TP-047` | `PD02` | `UC01` | `pets`, `pet_allergies`, `pet_medications` | Ativo |
| **RF-17** | Edição de pet | João G. | `US-076`, `US-077` | `PT-10` / `TP-048` | `PD03` | `UC01` | `pets.updated_at` | Ativo |
| **RF-18** | Remoção de pet | João G. | `US-078`, `US-079` | `PT-10` / `TP-049` | `PD04` | `UC01` | `pets.status` | Ativo |
| **RF-19** | Óbito do pet | João G. | `US-080`, `US-081` | `PT-10` / `TP-050` | `PD04` (variação óbito) | `UC01` | `pets.deceased_at` | Ativo |

### 3. Descoberta e Busca (`RF-20` a `RF-24`)

| Req. | Nome | Resp. | US | Protótipo (`PT` / `TP`) | Telas (`ML3 - FLUXO - SD`) | UC | Tabelas / Triggers (`schema.sql`) | Status M3 |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| **RF-20** | Busca por período | Mariana | `US-116`, `US-117` | `PT-14` / `TP-067` | `BUS01`–`BUS03` | `UC02` | `caregiver_weekly_availability`, `caregiver_unavailability` | Ativo |
| **RF-21** | Ordenação por proximidade | Mariana | `US-118`, `US-119` | `PT-14` / `TP-068` | `BUS04`, `BUS05` | `UC02` | `user_addresses` (`latitude`, `longitude`) | Ativo |
| **RF-22** | Filtro de compatibilidade | Mariana | `US-120`, `US-121` | `PT-15` / `TP-071`, `TP-072` | `BUS09`, `BUS10`, `BUS11` | `UC02` | `caregiver_species`, `caregiver_sizes`, `caregiver_profiles` | Ativo |
| **RF-23** | Dados do resultado da busca | Mariana | `US-122`, `US-123` | `PT-15` / `TP-073` | `BUS01`–`BUS05` | `UC02` | `caregiver_profiles`, `caregiver_services` | Ativo |
| **RF-24** | Perfil público do cuidador | Mariana | `US-124`, `US-125` | `PT-15` / `TP-074`, `TP-075` | `PER01`–`PER06` | `UC02` | `caregiver_profiles`, `reviews` | Ativo |

### 4. Oferta, Selo, Negociação e Avaliações (`RF-25` a `RF-47`)

| Req. | Nome | Resp. | US | Protótipo (`PT` / `TP`) | Telas (`ML3 - FLUXO - SD`) | UC | Tabelas / Triggers (`schema.sql`) | Status M3 |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| **RF-25** | Valor do serviço | Amara | `US-015`, `US-016` | `PT-03` / `TP-011` | `C05` | `UC05` | `caregiver_services` | Ativo |
| **RF-26** | Dias de atendimento | Amara | `US-017`, `US-018` | `PT-03` / `TP-012` | `C06`, `C07` | `UC05` | `caregiver_weekly_availability` | Ativo |
| **RF-27** | Filtros de aceite | Amara | `US-019`, `US-020` | `PT-03` / `TP-015` | `C08`–`C10` | `UC05` | `caregiver_profiles`, `caregiver_sizes` | Ativo |
| **RF-28** | Solicitação do selo | Erick | `US-035`, `US-036` | `PT-05` / `TP-021`, `TP-022` | `SELO01`–`SELO06`, `SELO_MOTIVO` | `UC05` | `badge_requests`, `staff_users` | Ativo |
| **RF-29** | Exibição do selo | Erick | `US-037`, `US-038` | `PT-05` / `TP-023` | `BUS*`, `PER01`–`PER06` | `UC02` | `caregiver_profiles.has_verified_badge` | Ativo |
| **RF-30** | Edição do perfil do cuidador | Amara | `US-021`, `US-022` | `PT-04` / `TP-016` | `C04`, `C11` | `UC05` | `caregiver_profiles`, `trg_check_caregiver_profile_*` | Ativo |
| **RF-31** | Espécies atendidas | Amara | `US-023`, `US-024` | `PT-03` / `TP-014` | `C08`, `C09` | `UC02`, `UC05` | `caregiver_species` | Ativo |
| **RF-32** | Granularidade da disponibilidade | Amara | `US-025`, `US-026` | `PT-03` / `TP-013` | `C06`, `C07` | `UC05` | `caregiver_weekly_availability`, `caregiver_unavailability` | Ativo |
| **RF-33** | Tipos de serviço | Amara | `US-027`, `US-028` | `PT-04` / `TP-017` | `C05`, `BUS*`, `REQ01` | `UC02`, `UC05` | `caregiver_services` | Ativo |
| **RF-34** | Taxa de busca e entrega | Amara | `US-029`, `US-030` | `PT-04` / `TP-018` | `C05`, `REQ03` | `UC05` | Combinado informativo em chat (`ADR 0001`) | **Adaptado (`ADR 0001`)** |
| **RF-35** | Chat interno | Erick | `US-039`–`US-041` | `PT-05` / `TP-024`, `TP-025` | `T03`, `C03`, `SV01t`, `SV01c` | `UC03` | `chat_conversations`, `messages` | Ativo |
| **RF-36** | Envio da solicitação | Erick | `US-042`, `US-043` | `PT-06` / `TP-026`, `TP-027` | `REQ01`, `REQ03`, `REQ04` | `UC03` | `services`, `service_pets`, `trg_services_status_history_*` | Ativo |
| **RF-37** | Aceite ou recusa da solicitação | Erick | `US-044`, `US-045` | `PT-06` / `TP-029` | `SV02c`–`SV04c` | `UC06` | `services`, `service_status_history` | Ativo |
| **RF-38** | Indicação de compatibilidade | Erick | `US-046`, `US-047` | `PT-06` / `TP-028` | `REQ02`, `REQ02b` | `UC03` | `compat_block_attempts` | Ativo |
| **RF-39** | Cancelamento da solicitação | Erick | `US-048`, `US-049` | `PT-06` / `TP-030` | `REQ05`, `REQ06`, `SV02t` | `UC03` | `services.cancellation_reason` | Ativo |
| **RF-40** | Aceite dos termos | Erick | `US-050`, `US-051` | `PT-07` / `TP-031`, `TP-032` | `SV04t`–`SV06t`, `SV05c`–`SV06c` | `UC08` | `terms_versions`, `terms_sections`, `service_term_acceptances` | Ativo |
| **RF-41** | Confirmação do serviço | Erick | `US-052`, `US-053` | `PT-07` / `TP-033` | `SV07t`, `SV07c` | `UC08` | `trg_check_service_term_acceptance`, `trg_term_acceptances_no_*` | Ativo |
| **RF-42** | Tela de confirmação | Erick | `US-054`, `US-055` | `PT-07` / `TP-034`, `TP-035` | `SV08t`, `SV08c` | `UC08` | `services`, `address_access_logs` | Ativo |
| **RF-43** | Avaliação do cuidador | João G. | `US-082`, `US-083` | `PT-11` / `TP-051` | `AV01`, `AV02` | `UC04` | `reviews` / `caregiver_reviews`, `trg_check_*_review*` | Ativo |
| **RF-44** | Avaliação do tutor e do pet | João G. | `US-084`, `US-085` | `PT-11` / `TP-052` | `AV03`, `AV04` | `UC07` | `tutor_reviews`, `pet_reviews` | Ativo |
| **RF-45** | Categorias de avaliação | João G. | `US-086`, `US-087` | `PT-11` / `TP-053` | `AV05` | `UC07` | `tutor_review_tags`, `pet_review_tags`, triggers de escopo | Ativo |
| **RF-46** | Reputação do cuidador | João G. | `US-088`, `US-089` | `PT-11` / `TP-054` | `PER01`–`PER06`, `AV06` | `UC04` | `caregiver_profiles.rating_avg` | Ativo |
| **RF-47** | Retorno sobre o pet | João G. | `US-090`, `US-091` | `PT-11` / `TP-055` | `C_RET*` / fluxo em execução | `UC06` | `service_pet_reports` | Ativo |

### 5. Acompanhamento e Conformidade (`RF-48` a `RF-53`)

| Req. | Nome | Resp. | US | Protótipo (`PT` / `TP`) | Telas (`ML3 - FLUXO - SD`) | UC | Tabelas / Triggers (`schema.sql`) | Status M3 |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| **RF-48** | Tela inicial do tutor | João G. | `US-092`, `US-093` | `PT-12` / `TP-056` | `T01` | — | `pets`, `services` | Ativo |
| **RF-49** | Agenda do cuidador | João G. | `US-094`, `US-095` | `PT-12` / `TP-057` | `C01`, `C02` | `UC05` | `services`, `caregiver_weekly_availability` | Ativo |
| **RF-50** | Notificações | João G. | `US-096`, `US-097` | `PT-12` / `TP-058` | `T_NOTIF`, `T_NOTIF_PREF`, `T_NOTIF_ESS` | — | `notifications`, `trg_guard_essential_notifications_*` | Ativo |
| **RF-51** | Denúncia de usuário | Mariana | `US-126`, `US-127` | `PT-16` / `TP-076`, `TP-077` | `SEC_DEN01`–`SEC_DEN03` | — | `reports`, `disputes` | Ativo |
| **RF-52** | Bloqueio de usuário | Mariana | `US-128`, `US-129` | `PT-16` / `TP-078` | `SEC_BLK01`–`SEC_BLK03` | — | `account_blocks`, `banned_cpfs` | Ativo |
| **RF-53** | Proteção de dados sensíveis | Mariana | `US-130`, `US-131` | `PT-16` / `TP-079` | `SEC_ADDR01`, `SEC_ADDR02`, `T_ACESSOS` | — | `address_access_logs`, `trg_address_access_no_*` | Ativo |

### 6. Pagamentos In-App Removidos na Milestone 3 (`RF-54` a `RF-61` — `ADR 0001`)

| Req. | Nome | Resp. | US | Protótipo M2 (`PT` / `TP`) | UC Arquivado | Tratamento M3 |
|:---|:---|:---|:---|:---|:---|:---|
| ~~**RF-54**~~ | Forma de pagamento do tutor | Amara | `US-031`, `US-032` | `PT-04` / `TP-019` | `UC09` | **Removido (`ADR 0001`)** — combinado no chat |
| ~~**RF-55**~~ | Pagamento do serviço | Erick | `US-056`, `US-057` | `PT-08` / `TP-036` | `UC10` | **Removido (`ADR 0001`)** — sem checkout in-app |
| ~~**RF-56**~~ | Repasse ao cuidador | Erick | `US-058`, `US-059` | `PT-08` / `TP-038` | `UC11` | **Removido (`ADR 0001`)** — sem repasse no app |
| ~~**RF-57**~~ | Comprovante de transação | Erick | `US-060`, `US-061` | `PT-08` / `TP-037` | — | **Removido (`ADR 0001`)** |
| ~~**RF-58**~~ | Estorno | Erick | `US-062`, `US-063` | `PT-08` / `TP-039` | — | **Removido (`ADR 0001`)** |
| ~~**RF-59**~~ | Cobrança extra | Erick | `US-064`, `US-065` | `PT-08` / `TP-040` | — | **Removido (`ADR 0001`)** |
| ~~**RF-60**~~ | Histórico financeiro | Erick | `US-066`, `US-067` | `PT-08` / `TP-037` | — | **Removido (`ADR 0001`)** |
| ~~**RF-61**~~ | Dados de recebimento | Amara | `US-033`, `US-034` | `PT-04` / `TP-020` | — | **Removido (`ADR 0001`)** |

---

## Matriz dos Requisitos Não Funcionais (`RNF-01` a `RNF-06`)

| Req. | Nome | Resp. | US | Protótipo (`PT` / `TP`) | Cobertura Arquitetural / Banco (`schema.sql`) | Status M3 |
|:---|:---|:---|:---|:---|:---|:---|
| **RNF-01** | Usabilidade mobile-first | João G. | `US-098`, `US-099` | `PT-12` / `TP-059` | Grid 390px e ergonomia transversal em `ML3 - FLUXO - SD` | Ativo |
| **RNF-02** | Identidade visual | João G. | `US-100`, `US-101` | `PT-12` / `TP-059` | Paleta `#3D6B35` / `#9CB192` e 30 componentes no Figma | Ativo |
| **RNF-03** | Geolocalização | Mariana | `US-132`, `US-133` | `PT-14` / `TP-069`, `TP-070` | GPS com fallback para `user_addresses` | Ativo |
| **RNF-04** | Chat em tempo real | Mariana | `US-134`, `US-135` | `PT-16` / `TP-080` | `chat_conversations`, `messages` (entrega e confirmação de leitura) | Ativo |
| **RNF-05** | Privacidade e LGPD | João G. | `US-102`, `US-103` | `PT-12` / `TP-060` | `address_access_logs`, `data_deletion_requests` + 21 triggers (`ADR 0003` e `ADR 0004`) | Ativo |
| ~~**RNF-06**~~ | Segurança de pagamento | Erick | `US-068`, `US-069` | `PT-08` / `TP-036` | Tokenização / PCI-DSS sem uso após remoção financeira | **Removido (`ADR 0001`)** |

## Veja também

* [Catálogo consolidado de tickets (319 itens)](../02-processo/tickets.md)
* [Histórias de Usuário completas (US-001 a US-135)](../03-requisitos/historias-de-usuario.md)
* [Catálogo de Telas (PT-01 a PT-16 / TP-001 a TP-080)](../04-prototipo/catalogo-telas.md)
* [Lacunas Conhecidas e Divergências](lacunas.md)
