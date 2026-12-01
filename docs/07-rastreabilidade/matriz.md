# Matriz de rastreabilidade

Fábrica de Software I · Milestone 3 (Final) · Rastreabilidade

Uma linha por requisito. Diagramas ficam em [05-modelagem](../05-modelagem/README.md); telas em [04-prototipo/wireframes](../04-prototipo/wireframes/README.md); tabelas no [dicionário de dados](../06-banco-de-dados/dicionario-de-dados.md).

## Requisito → artefatos

| Requisito | Nome | UC | Histórias | Telas | Telas M2 (TP) | Tabelas | Diagramas |
|:---|:---|:---|:---|:---|:---|:---|:---|
| **RF-01** | Criação de conta | UC-12 | US-001, US-002 | T-PUB-05, T-PUB-07, T-PUB-08, T-PUB-16, T-PUB-17 | — | `users`, `user_term_acceptances` | casos-de-uso-conta-e-pets.svg, seq-criar-conta.svg, classes-conta.svg |
| **RF-02** | Tipo de conta no cadastro | UC-12 | US-003, US-004 | T-PUB-04, T-PUB-17 | TP-002 | `user_roles`, `users` | casos-de-uso-conta-e-pets.svg, seq-criar-conta.svg, classes-conta.svg |
| **RF-03** | Login | UC-12 | US-005, US-006 | T-PUB-09 | TP-005 | `users`, `user_sessions` | casos-de-uso-conta-e-pets.svg, seq-criar-conta.svg, classes-conta.svg |
| **RF-04** | Recuperação de senha | UC-12 | US-007, US-008 | T-PUB-10, T-PUB-11, T-PUB-12, T-PUB-13 | TP-006, TP-007, TP-008 | `verification_codes` | casos-de-uso-conta-e-pets.svg, seq-criar-conta.svg, classes-conta.svg |
| **RF-05** | Logout | UC-12 | US-009, US-010 | T-TUT-17, T-TUT-18, T-TUT-19, T-CUI-19 | TP-009, TP-010 | `user_sessions` | casos-de-uso-conta-e-pets.svg, seq-criar-conta.svg, classes-conta.svg |
| **RF-06** | Tela de boas-vindas | UC-12 | US-011, US-012 | T-PUB-01, T-PUB-02, T-PUB-03, T-PUB-04 | TP-001 | `users` | casos-de-uso-conta-e-pets.svg, seq-criar-conta.svg, classes-conta.svg |
| **RF-07** | CPF no cadastro | UC-12 | US-013, US-014 | T-PUB-06, T-PUB-14, T-PUB-15 | — | `users`, `banned_cpfs`, `banned_cpf_attempts` | casos-de-uso-conta-e-pets.svg, seq-criar-conta.svg, classes-conta.svg |
| **RF-08** | Visualização dos dados da conta | UC-13 | US-104, US-105 | T-TUT-04, T-TUT-09 | TP-061 | `users`, `user_roles` | casos-de-uso-conta-e-pets.svg, classes-conta.svg |
| **RF-09** | Edição dos dados da conta | UC-13 | US-106, US-107 | T-TUT-10, T-TUT-22 | TP-062 | `users`, `verification_codes` | casos-de-uso-conta-e-pets.svg, classes-conta.svg |
| **RF-10** | Foto de perfil | UC-13 | US-108, US-109 | T-TUT-08 | TP-063 | `users` | casos-de-uso-conta-e-pets.svg, classes-conta.svg |
| **RF-11** | Troca de senha | UC-13 | US-110, US-111 | T-TUT-15, T-TUT-16 | TP-064 | `users`, `verification_codes` | casos-de-uso-conta-e-pets.svg, classes-conta.svg |
| **RF-12** | Exclusão de conta | UC-13 | US-112, US-113 | T-TUT-20, T-TUT-21, T-TUT-62 | TP-065 | `users`, `data_deletion_requests` | casos-de-uso-conta-e-pets.svg, classes-conta.svg |
| **RF-13** | Endereço de referência | UC-13 | US-114, US-115 | T-TUT-11, T-TUT-46 | TP-066 | `user_addresses` | casos-de-uso-conta-e-pets.svg, classes-conta.svg |
| **RF-14** | Cadastro de pet | UC-01 | US-070, US-071 | T-TUT-25, T-TUT-26, T-TUT-27, T-TUT-28, T-TUT-29, T-TUT-30, T-TUT-31, T-TUT-32 | TP-041, TP-042, TP-043, TP-044, TP-045 | `pets`, `pet_temperaments`, `pet_allergies`, `pet_medications`, `species` | casos-de-uso-conta-e-pets.svg, classes-pets.svg |
| **RF-15** | Listagem de pets | UC-01 | US-072, US-073 | T-TUT-23 | TP-046 | `pets` | casos-de-uso-conta-e-pets.svg, classes-pets.svg |
| **RF-16** | Detalhes do pet | UC-01 | US-074, US-075 | T-TUT-24 | TP-047 | `pets`, `pet_allergies`, `pet_medications`, `pet_temperaments` | casos-de-uso-conta-e-pets.svg, classes-pets.svg |
| **RF-17** | Edição de pet | UC-01 | US-076, US-077 | T-TUT-33, T-TUT-34, T-TUT-35, T-TUT-36 | TP-048 | `pets` | casos-de-uso-conta-e-pets.svg, classes-pets.svg |
| **RF-18** | Remoção de pet | UC-01 | US-078, US-079 | T-TUT-37, T-TUT-38, T-TUT-39 | TP-049 | `pets`, `service_pets` | casos-de-uso-conta-e-pets.svg, classes-pets.svg, classes-servico.svg |
| **RF-19** | Óbito do pet | UC-01 | US-080, US-081 | T-TUT-37, T-TUT-40, T-TUT-41 | TP-050 | `pets` | casos-de-uso-conta-e-pets.svg, classes-pets.svg |
| **RF-20** | Busca por período | UC-02 | US-116, US-117 | T-TUT-44 | TP-067 | `caregiver_weekly_availability`, `caregiver_unavailability`, `search_alerts` | casos-de-uso-busca-e-contratacao.svg, ativ-ciclo-do-servico.svg, classes-cuidador.svg, classes-pets.svg |
| **RF-21** | Ordenação por proximidade | UC-02 | US-118, US-119 | T-TUT-45, T-TUT-48, T-TUT-50, T-TUT-59 | TP-068 | `user_addresses` | casos-de-uso-busca-e-contratacao.svg, ativ-ciclo-do-servico.svg, classes-conta.svg |
| **RF-22** | Filtro de compatibilidade | UC-02 | US-120, US-121 | T-TUT-51, T-TUT-52, T-TUT-57, T-TUT-58 | TP-071, TP-072 | `caregiver_species`, `caregiver_sizes`, `caregiver_profiles` | casos-de-uso-busca-e-contratacao.svg, ativ-ciclo-do-servico.svg, classes-cuidador.svg |
| **RF-23** | Dados do resultado da busca | UC-02 | US-122, US-123 | T-TUT-48, T-TUT-49, T-TUT-52 | TP-073 | `caregiver_services`, `caregiver_reviews`, `badge_requests` | casos-de-uso-busca-e-contratacao.svg, ativ-ciclo-do-servico.svg, classes-cuidador.svg, classes-avaliacao.svg |
| **RF-24** | Perfil público do cuidador | UC-02 | US-124, US-125 | T-TUT-53, T-TUT-54, T-TUT-56 | TP-074, TP-075 | `caregiver_profiles`, `caregiver_reviews`, `caregiver_services` | casos-de-uso-busca-e-contratacao.svg, ativ-ciclo-do-servico.svg, classes-cuidador.svg, classes-avaliacao.svg |
| **RF-25** | Valor do serviço | UC-05 | US-015, US-016 | T-CUI-11 | TP-011 | `caregiver_services` | casos-de-uso-busca-e-contratacao.svg, classes-cuidador.svg |
| **RF-26** | Dias de atendimento | UC-05 | US-017, US-018 | T-CUI-12 | TP-012 | `caregiver_weekly_availability` | casos-de-uso-busca-e-contratacao.svg, classes-cuidador.svg |
| **RF-27** | Filtros de aceite | UC-05 | US-019, US-020 | T-CUI-16 | TP-015 | `caregiver_profiles`, `caregiver_sizes`, `caregiver_species` | casos-de-uso-busca-e-contratacao.svg, classes-cuidador.svg |
| **RF-28** | Solicitação do selo | UC-14 | US-035, US-036 | T-CUI-20, T-CUI-21, T-CUI-22, T-CUI-23, T-CUI-25, T-CUI-30 | TP-021, TP-022 | `badge_requests` | casos-de-uso-busca-e-contratacao.svg, classes-cuidador.svg |
| **RF-29** | Exibição do selo | UC-14 | US-037, US-038 | T-TUT-49, T-TUT-54, T-TUT-55, T-CUI-24 | TP-023 | `badge_requests` | casos-de-uso-busca-e-contratacao.svg, classes-cuidador.svg |
| **RF-30** | Edição do perfil do cuidador | UC-05 | US-021, US-022 | T-CUI-10, T-CUI-18 | TP-016 | `caregiver_profiles`, `caregiver_unavailability` | casos-de-uso-busca-e-contratacao.svg, classes-cuidador.svg |
| **RF-31** | Espécies atendidas | UC-05 | US-023, US-024 | T-CUI-15 | TP-014 | `caregiver_species`, `species` | casos-de-uso-busca-e-contratacao.svg, classes-cuidador.svg, classes-pets.svg |
| **RF-32** | Granularidade da disponibilidade | UC-05 | US-025, US-026 | T-CUI-13, T-CUI-14 | TP-013 | `caregiver_services`, `caregiver_unavailability` | casos-de-uso-busca-e-contratacao.svg, classes-cuidador.svg |
| **RF-33** | Tipos de serviço | UC-03 | US-027, US-028 | T-TUT-42, T-TUT-43, T-TUT-63 | TP-017 | `service_types`, `services` | casos-de-uso-busca-e-contratacao.svg, seq-solicitar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg, classes-cuidador.svg, classes-servico.svg |
| **RF-34** | Taxa de busca e entrega | UC-10 | US-029, US-030 | T-TUT-79, T-TUT-80 | TP-018 | `caregiver_profiles`, `services` | casos-de-uso-pagamento.svg, classes-cuidador.svg, classes-servico.svg |
| **RF-35** | Chat interno | UC-03 | US-039, US-040, US-041 | T-TUT-03, T-TUT-36, T-TUT-60, T-TUT-61, T-TUT-62, T-CUI-06, T-CUI-07, T-CUI-08 | TP-024, TP-025 | `conversations`, `messages` | casos-de-uso-busca-e-contratacao.svg, seq-solicitar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg, classes-servico.svg |
| **RF-36** | Envio da solicitação | UC-03 | US-042, US-043 | T-TUT-63, T-TUT-66, T-TUT-67, T-TUT-70, T-TUT-71 | TP-026, TP-027 | `services`, `service_pets`, `messages` | casos-de-uso-busca-e-contratacao.svg, seq-solicitar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg, classes-servico.svg |
| **RF-37** | Aceite ou recusa da solicitação | UC-06 | US-044, US-045 | T-TUT-72, T-CUI-29, T-CUI-31, T-CUI-32, T-CUI-33 | TP-029 | `services`, `service_status_history` | casos-de-uso-busca-e-contratacao.svg, seq-confirmar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg, classes-servico.svg |
| **RF-38** | Indicação de compatibilidade | UC-03 | US-046, US-047 | T-TUT-64, T-TUT-65 | TP-028 | `compat_block_attempts` | casos-de-uso-busca-e-contratacao.svg, seq-solicitar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg, classes-cuidador.svg |
| **RF-39** | Cancelamento da solicitação | UC-03 | US-048, US-049 | T-TUT-68, T-TUT-73, T-CUI-52 | TP-030 | `services`, `service_status_history` | casos-de-uso-busca-e-contratacao.svg, seq-solicitar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg, classes-servico.svg |
| **RF-40** | Aceite dos termos | UC-08 | US-050, US-051 | T-TUT-74, T-TUT-75, T-TUT-76, T-TUT-77, T-TUT-102, T-CUI-34, T-CUI-35, T-CUI-36 | TP-031, TP-032 | `service_term_acceptances`, `terms_versions`, `terms_sections` | casos-de-uso-busca-e-contratacao.svg, seq-confirmar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg, classes-servico.svg, classes-conta.svg |
| **RF-41** | Confirmação do serviço | UC-08 | US-052, US-053 | T-TUT-74, T-TUT-78, T-CUI-34, T-CUI-37 | TP-033 | `services`, `service_term_acceptances` | casos-de-uso-busca-e-contratacao.svg, seq-confirmar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg, classes-servico.svg |
| **RF-42** | Tela de confirmação | UC-08 | US-054, US-055 | T-TUT-78, T-TUT-100 | TP-034, TP-035 | `services` | casos-de-uso-busca-e-contratacao.svg, seq-confirmar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg, classes-servico.svg |
| **RF-43** | Avaliação do cuidador | UC-04 | US-082, US-083 | T-TUT-86, T-TUT-87, T-TUT-88, T-TUT-89 | TP-051 | `caregiver_reviews`, `caregiver_review_tags`, `review_tags` | casos-de-uso-pos-servico-e-moderacao.svg, ativ-ciclo-do-servico.svg, classes-avaliacao.svg |
| **RF-44** | Avaliação do tutor e do pet | UC-07 | US-084, US-085 | T-CUI-43, T-CUI-44, T-CUI-45 | TP-052 | `tutor_reviews`, `pet_reviews` | casos-de-uso-pos-servico-e-moderacao.svg, ativ-ciclo-do-servico.svg, classes-avaliacao.svg |
| **RF-45** | Categorias de avaliação | UC-07 | US-086, US-087 | T-CUI-43, T-CUI-44 | TP-053 | `tutor_review_tags`, `review_tags` | casos-de-uso-pos-servico-e-moderacao.svg, ativ-ciclo-do-servico.svg, classes-avaliacao.svg |
| **RF-46** | Reputação do cuidador | UC-04 | US-088, US-089 | T-TUT-53, T-TUT-56 | TP-054 | `caregiver_reviews` | casos-de-uso-pos-servico-e-moderacao.svg, ativ-ciclo-do-servico.svg, classes-avaliacao.svg |
| **RF-47** | Retorno sobre o pet | UC-07 | US-090, US-091 | T-CUI-41 | TP-055 | `service_pet_reports` | casos-de-uso-pos-servico-e-moderacao.svg, ativ-ciclo-do-servico.svg, classes-servico.svg |
| **RF-48** | Tela inicial do tutor | UC-15 | US-092, US-093 | T-TUT-01, T-TUT-02, T-TUT-71, T-TUT-84, T-TUT-85 | TP-056 | `pets`, `services` | casos-de-uso-pos-servico-e-moderacao.svg, classes-pets.svg, classes-servico.svg |
| **RF-49** | Agenda do cuidador | UC-06 | US-094, US-095 | T-CUI-01, T-CUI-02, T-CUI-03, T-CUI-04, T-CUI-05, T-CUI-29, T-CUI-39, T-CUI-40 | TP-057 | `services` | casos-de-uso-busca-e-contratacao.svg, seq-confirmar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg, classes-servico.svg |
| **RF-50** | Notificações | UC-15 | US-096, US-097 | T-TUT-05, T-TUT-06, T-TUT-07, T-CUI-09 | TP-058 | `notifications`, `notification_types`, `notification_preferences`, `push_devices` | casos-de-uso-pos-servico-e-moderacao.svg, classes-moderacao.svg, classes-conta.svg |
| **RF-51** | Denúncia de usuário | UC-16 | US-126, US-127 | T-TUT-105, T-TUT-106, T-TUT-107, T-TUT-108, T-TUT-117, T-TUT-118 | TP-076, TP-077 | `reports`, `report_evidence`, `user_blocks` | casos-de-uso-pos-servico-e-moderacao.svg, ativ-denuncia.svg, classes-moderacao.svg, classes-conta.svg |
| **RF-52** | Bloqueio de usuário | UC-17 | US-128, US-129 | T-PUB-15, T-TUT-112, T-TUT-113, T-TUT-114, T-TUT-115, T-CUI-08 | TP-078 | `account_blocks`, `banned_cpfs`, `reports` | casos-de-uso-pos-servico-e-moderacao.svg, ativ-denuncia.svg, classes-moderacao.svg, classes-conta.svg |
| **RF-53** | Proteção de dados sensíveis | UC-08 | US-130, US-131 | T-TUT-14, T-TUT-109, T-TUT-110, T-TUT-111 | TP-079 | `user_addresses`, `address_access_logs`, `messages`, `users` | casos-de-uso-busca-e-contratacao.svg, seq-confirmar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg, classes-conta.svg, classes-servico.svg |
| **RF-54** | Forma de pagamento do tutor | UC-09 | US-031, US-032 | T-TUT-12, T-TUT-13 | TP-019 | **sem tabela (P1)** | casos-de-uso-pagamento.svg |
| **RF-55** | Pagamento do serviço | UC-10 | US-056, US-057 | T-TUT-81, T-TUT-82, T-TUT-83, T-TUT-101, T-CUI-38 | — | **sem tabela (P1)** | casos-de-uso-pagamento.svg |
| **RF-56** | Repasse ao cuidador | UC-11 | US-058, US-059 | T-CUI-42, T-CUI-46, T-CUI-47, T-CUI-54 | TP-038 | **sem tabela (P1)** | casos-de-uso-pagamento.svg |
| **RF-57** | Comprovante de transação | UC-10 | US-060, US-061 | T-TUT-83, T-TUT-97, T-TUT-98, T-TUT-99, T-CUI-54 | — | **sem tabela (P1)** | casos-de-uso-pagamento.svg |
| **RF-58** | Estorno | UC-10 | US-062, US-063 | T-TUT-95, T-TUT-96, T-TUT-98, T-TUT-113, T-CUI-53 | TP-039 | **sem tabela (P1)** | casos-de-uso-pagamento.svg |
| **RF-59** | Cobrança extra | UC-10 | US-064, US-065 | T-TUT-91, T-TUT-92, T-TUT-93, T-TUT-94, T-CUI-48, T-CUI-49, T-CUI-50, T-CUI-51 | TP-040 | **sem tabela (P1)** | casos-de-uso-pagamento.svg |
| **RF-60** | Histórico financeiro | UC-10 | US-066, US-067 | T-CUI-26, T-CUI-27, T-CUI-28 | — | **sem tabela (P1)** | casos-de-uso-pagamento.svg |
| **RF-61** | Dados de recebimento | UC-11 | US-033, US-034 | T-CUI-17 | TP-020 | **sem tabela (P1)** | casos-de-uso-pagamento.svg |
| **RNF-01** | Usabilidade mobile-first | — | US-098, US-099 | — | — | — | — |
| **RNF-02** | Identidade visual | — | US-100, US-101 | — | — | — | — |
| **RNF-03** | Geolocalização | — | US-132, US-133 | T-TUT-45, T-TUT-46, T-TUT-47, T-TUT-59 | TP-069 | — | — |
| **RNF-04** | Chat em tempo real | — | US-134, US-135 | T-TUT-69 | TP-080 | — | — |
| **RNF-05** | Privacidade e LGPD | — | US-102, US-103 | — | TP-060 | — | — |
| **RNF-06** | Segurança de pagamento | — | US-068, US-069 | T-TUT-12 | — | — | — |

## Caso de uso → artefatos

| UC | Nome | Atores | Requisitos | Histórias | Telas | Tabelas | Diagramas |
|:---|:---|:---|:---|:---|:---|:---|:---|
| **UC-01** | Cadastrar pet | Tutor | RF-14 a RF-19 | 12 | T-TUT-23, T-TUT-24, T-TUT-25, T-TUT-26, T-TUT-27, T-TUT-28, T-TUT-29, T-TUT-30, T-TUT-31, T-TUT-32, T-TUT-33, T-TUT-34, T-TUT-35, T-TUT-36, T-TUT-37, T-TUT-38, T-TUT-39, T-TUT-40, T-TUT-41 | 6 | casos-de-uso-conta-e-pets.svg |
| **UC-02** | Buscar cuidadores | Tutor | RF-20 a RF-24 | 10 | T-TUT-44, T-TUT-45, T-TUT-48, T-TUT-49, T-TUT-50, T-TUT-51, T-TUT-52, T-TUT-53, T-TUT-54, T-TUT-56, T-TUT-57, T-TUT-58, T-TUT-59 | 10 | casos-de-uso-busca-e-contratacao.svg, ativ-ciclo-do-servico.svg |
| **UC-03** | Solicitar serviço via chat | Tutor | RF-33, RF-35, RF-36, RF-38, RF-39 | 11 | T-CUI-06, T-CUI-07, T-CUI-08, T-CUI-52, T-TUT-03, T-TUT-36, T-TUT-42, T-TUT-43, T-TUT-60, T-TUT-61, T-TUT-62, T-TUT-63, T-TUT-64, T-TUT-65, T-TUT-66, T-TUT-67, T-TUT-68, T-TUT-70, T-TUT-71, T-TUT-73 | 7 | casos-de-uso-busca-e-contratacao.svg, seq-solicitar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg |
| **UC-04** | Avaliar prestação de serviço | Tutor | RF-43, RF-46 | 4 | T-TUT-53, T-TUT-56, T-TUT-86, T-TUT-87, T-TUT-88, T-TUT-89 | 3 | casos-de-uso-pos-servico-e-moderacao.svg, ativ-ciclo-do-servico.svg |
| **UC-05** | Configurar perfil e agenda | Cuidador | RF-25, RF-26, RF-27, RF-30, RF-31, RF-32 | 12 | T-CUI-10, T-CUI-11, T-CUI-12, T-CUI-13, T-CUI-14, T-CUI-15, T-CUI-16, T-CUI-18 | 7 | casos-de-uso-busca-e-contratacao.svg |
| **UC-06** | Gerenciar solicitações | Cuidador | RF-37, RF-49 | 4 | T-CUI-01, T-CUI-02, T-CUI-03, T-CUI-04, T-CUI-05, T-CUI-29, T-CUI-31, T-CUI-32, T-CUI-33, T-CUI-39, T-CUI-40, T-TUT-72 | 2 | casos-de-uso-busca-e-contratacao.svg, seq-confirmar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg |
| **UC-07** | Avaliar tutor e pet | Cuidador | RF-44, RF-45, RF-47 | 6 | T-CUI-41, T-CUI-43, T-CUI-44, T-CUI-45 | 5 | casos-de-uso-pos-servico-e-moderacao.svg, ativ-ciclo-do-servico.svg |
| **UC-08** | Assinar termos de responsabilidade | Tutor, Cuidador | RF-40, RF-41, RF-42, RF-53 | 8 | T-CUI-34, T-CUI-35, T-CUI-36, T-CUI-37, T-TUT-100, T-TUT-102, T-TUT-109, T-TUT-110, T-TUT-111, T-TUT-14, T-TUT-74, T-TUT-75, T-TUT-76, T-TUT-77, T-TUT-78 | 8 | casos-de-uso-busca-e-contratacao.svg, seq-confirmar-servico.svg, ativ-ciclo-do-servico.svg, estado-servico.svg |
| **UC-09** | Cadastrar forma de pagamento | Tutor | RF-54 | 2 | T-TUT-12, T-TUT-13 | 0 | casos-de-uso-pagamento.svg |
| **UC-10** | Pagar serviço confirmado | Tutor | RF-34, RF-55, RF-57, RF-58, RF-59, RF-60 | 12 | T-CUI-26, T-CUI-27, T-CUI-28, T-CUI-38, T-CUI-48, T-CUI-49, T-CUI-50, T-CUI-51, T-CUI-53, T-CUI-54, T-TUT-101, T-TUT-113, T-TUT-79, T-TUT-80, T-TUT-81, T-TUT-82, T-TUT-83, T-TUT-91, T-TUT-92, T-TUT-93, T-TUT-94, T-TUT-95, T-TUT-96, T-TUT-97, T-TUT-98, T-TUT-99 | 2 | casos-de-uso-pagamento.svg |
| **UC-11** | Liquidar e repassar ao cuidador | Cuidador | RF-56, RF-61 | 4 | T-CUI-17, T-CUI-42, T-CUI-46, T-CUI-47, T-CUI-54 | 0 | casos-de-uso-pagamento.svg |
| **UC-12** | Criar conta e acessar | Visitante, Tutor, Cuidador | RF-01 a RF-07 | 14 | T-CUI-19, T-PUB-01, T-PUB-02, T-PUB-03, T-PUB-04, T-PUB-05, T-PUB-06, T-PUB-07, T-PUB-08, T-PUB-09, T-PUB-10, T-PUB-11, T-PUB-12, T-PUB-13, T-PUB-14, T-PUB-15, T-PUB-16, T-PUB-17, T-TUT-17, T-TUT-18, T-TUT-19 | 7 | casos-de-uso-conta-e-pets.svg, seq-criar-conta.svg |
| **UC-13** | Gerenciar a própria conta | Tutor, Cuidador | RF-08 a RF-13 | 12 | T-TUT-04, T-TUT-08, T-TUT-09, T-TUT-10, T-TUT-11, T-TUT-15, T-TUT-16, T-TUT-20, T-TUT-21, T-TUT-22, T-TUT-46, T-TUT-62 | 5 | casos-de-uso-conta-e-pets.svg |
| **UC-14** | Pedir selo de profissional | Cuidador | RF-28, RF-29 | 4 | T-CUI-20, T-CUI-21, T-CUI-22, T-CUI-23, T-CUI-24, T-CUI-25, T-CUI-30, T-TUT-49, T-TUT-54, T-TUT-55 | 1 | casos-de-uso-busca-e-contratacao.svg |
| **UC-15** | Acompanhar serviços e notificações | Tutor, Cuidador | RF-48, RF-50 | 4 | T-CUI-09, T-TUT-01, T-TUT-02, T-TUT-05, T-TUT-06, T-TUT-07, T-TUT-71, T-TUT-84, T-TUT-85 | 6 | casos-de-uso-pos-servico-e-moderacao.svg |
| **UC-16** | Denunciar ou bloquear usuário | Tutor, Cuidador | RF-51 | 2 | T-TUT-105, T-TUT-106, T-TUT-107, T-TUT-108, T-TUT-117, T-TUT-118 | 3 | casos-de-uso-pos-servico-e-moderacao.svg, ativ-denuncia.svg |
| **UC-17** | Moderar denúncias, selos e disputas | Equipe da plataforma | RF-52 | 2 | T-CUI-08, T-PUB-15, T-TUT-112, T-TUT-113, T-TUT-114, T-TUT-115 | 3 | casos-de-uso-pos-servico-e-moderacao.svg, ativ-denuncia.svg |

## Regra de negócio → artefatos

| Regra | Requisitos | Tabelas e triggers | Restrição OCL |
|:---|:---|:---|:---|
| RN02 Aceite do termo de responsabilidade | RF-40, RF-41 | service_term_acceptances (imutável por trigger) | OCL-05, OCL-06, OCL-07, OCL-08 |
| RN04 Restrição de capacidade e saúde | RF-22, RF-27, RF-38 | caregiver_species, caregiver_sizes, caregiver_profiles, compat_block_attempts | OCL-09 |
| RN05 Política de banimento | RF-07, RF-52 | reports, account_blocks, banned_cpfs | OCL-12 |
| RN06 Selo de profissional capacitado | RF-28, RF-29 | badge_requests | — |
| RN07 Fluxos de conta separados | RF-02 | user_roles, users.active_role (ver pendência P2) | OCL-04 |
| RN08 CPF obrigatório | RF-07 | users.cpf_hash (único), banned_cpf_attempts | OCL-12 |
| RN11 Reputação do tutor | RF-44, RF-45 | tutor_reviews, tutor_review_tags | — |
