# Dicionário de Dados — Wagtail (Petsitter)

Banco: `petssiter` (MySQL 8+, InnoDB, `utf8mb4`, `utf8mb4_0900_ai_ci`) — **54 tabelas** e **21 triggers**.
Script de criação: [petssiter.sql](../arquivos/petssiter.sql)

**Legenda**

* **Nulo:** "Não" = `NOT NULL`; "Sim" = aceita `NULL`.
* **Padrão:** valor `DEFAULT` do SQL. "—" = sem valor padrão. `(ON UPDATE)` indica atualização automática com `ON UPDATE CURRENT_TIMESTAMP`.
* **Chave:** `PK` = chave primária; `FK` = chave estrangeira; `UK` = restrição de unicidade (`UNIQUE`, simples ou composta).
* **Identificadores e privacidade (LGPD):** chaves UUID usam `CHAR(36)` (`ascii_bin`) com `DEFAULT (uuid())`. Dados sensíveis (CPF, endereço completo e corpo de mensagens) são armazenados criptografados (`BLOB`) ou em hash (`VARBINARY`).

As tabelas estão listadas na mesma ordem do script SQL.

## Sumário

* [account_blocks](#account_blocks)
* [address_access_logs](#address_access_logs)
* [badge_requests](#badge_requests)
* [banned_cpf_attempts](#banned_cpf_attempts)
* [banned_cpfs](#banned_cpfs)
* [caregiver_profiles](#caregiver_profiles)
* [caregiver_review_tags](#caregiver_review_tags)
* [caregiver_reviews](#caregiver_reviews)
* [caregiver_services](#caregiver_services)
* [caregiver_sizes](#caregiver_sizes)
* [caregiver_species](#caregiver_species)
* [caregiver_unavailability](#caregiver_unavailability)
* [caregiver_weekly_availability](#caregiver_weekly_availability)
* [compat_block_attempts](#compat_block_attempts)
* [conversations](#conversations)
* [data_deletion_requests](#data_deletion_requests)
* [dispute_entries](#dispute_entries)
* [disputes](#disputes)
* [favorite_caregivers](#favorite_caregivers)
* [messages](#messages)
* [notification_preferences](#notification_preferences)
* [notification_types](#notification_types)
* [notifications](#notifications)
* [pet_allergies](#pet_allergies)
* [pet_medications](#pet_medications)
* [pet_review_tags](#pet_review_tags)
* [pet_reviews](#pet_reviews)
* [pet_temperaments](#pet_temperaments)
* [pets](#pets)
* [platform_settings](#platform_settings)
* [push_devices](#push_devices)
* [report_evidence](#report_evidence)
* [reports](#reports)
* [review_tags](#review_tags)
* [service_pet_reports](#service_pet_reports)
* [service_pets](#service_pets)
* [service_status_history](#service_status_history)
* [service_term_acceptances](#service_term_acceptances)
* [service_types](#service_types)
* [services](#services)
* [species](#species)
* [staff_users](#staff_users)
* [terms_sections](#terms_sections)
* [terms_versions](#terms_versions)
* [tutor_review_tags](#tutor_review_tags)
* [tutor_reviews](#tutor_reviews)
* [user_addresses](#user_addresses)
* [user_blocks](#user_blocks)
* [user_roles](#user_roles)
* [user_sessions](#user_sessions)
* [users](#users)
* [verification_codes](#verification_codes)
* [user_term_acceptances](#user_term_acceptances)
* [search_alerts](#search_alerts)
* [Triggers e Regras Garantidas pelo Banco](#triggers-e-regras-garantidas-pelo-banco)

---

## account_blocks

Registros de bloqueios administrativos aplicados a contas de usuários por membros da equipe interna, incluindo eventual vínculo com denúncia e histórico de revogação.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do bloqueio de conta (UUID). |
| `user_id` | `CHAR(36)` | Não | — | FK | Usuário bloqueado (`users.id`, `ON DELETE RESTRICT`). |
| `reason` | `TEXT` | Não | — |  | Justificativa do bloqueio aplicado à conta. |
| `report_id` | `CHAR(36)` | Sim | `NULL` | FK | Denúncia associada ao bloqueio, quando aplicável (`reports.id`, `ON DELETE SET NULL`). |
| `applied_by` | `CHAR(36)` | Não | — | FK | Membro da equipe que aplicou o bloqueio (`staff_users.id`). |
| `applied_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora em que o bloqueio foi aplicado. |
| `lifted_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que o bloqueio foi revogado (`NULL` enquanto ativo). |
| `lifted_by` | `CHAR(36)` | Sim | `NULL` | FK | Membro da equipe que revogou o bloqueio (`staff_users.id`). |
| `lift_reason` | `TEXT` | Sim | `NULL` |  | Justificativa da revogação do bloqueio. |

## address_access_logs

Log imutável de auditoria de acessos a endereços completos de usuários durante a prestação de um serviço. Protegida contra `UPDATE` e `DELETE` por triggers.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do registro de acesso ao endereço (UUID). |
| `owner_id` | `CHAR(36)` | Não | — | FK | Usuário titular do endereço consultado (`users.id`, `ON DELETE RESTRICT`). |
| `viewer_id` | `CHAR(36)` | Não | — | FK | Usuário que visualizou o endereço completo (`users.id`, `ON DELETE RESTRICT`). |
| `service_id` | `CHAR(36)` | Não | — | FK | Serviço que autorizou a consulta ao endereço (`services.id`, `ON DELETE RESTRICT`). |
| `address_id` | `CHAR(36)` | Não | — | FK | Endereço acessado (`user_addresses.id`, `ON DELETE RESTRICT`). |
| `accessed_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora do acesso registrado (tabela imutável). |

## badge_requests

Solicitações de selo profissional/verificação enviadas por cuidadores, com metadados do documento comprobatório e histórico da análise pela equipe.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da solicitação de selo (UUID). |
| `caregiver_id` | `CHAR(36)` | Não | — | FK | Cuidador solicitante do selo (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `document_key` | `VARCHAR(255)` | Não | — |  | Chave/caminho do documento comprobatório no armazenamento de arquivos. |
| `document_filename` | `VARCHAR(255)` | Não | — |  | Nome original do arquivo enviado pelo cuidador. |
| `mime_type` | `VARCHAR(100)` | Não | — |  | Tipo MIME do documento enviado (ex.: `application/pdf`, `image/jpeg`). |
| `size_bytes` | `INT` | Não | — |  | Tamanho do arquivo enviado, em bytes. |
| `status` | `ENUM('under_review', 'approved', 'rejected')` | Não | `'under_review'` |  | Situação da análise: `under_review`, `approved` ou `rejected`. |
| `submitted_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora do envio da solicitação. |
| `review_started_at` | `DATETIME` | Sim | `NULL` |  | Data e hora do início da análise pela equipe. |
| `decided_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da decisão final sobre a solicitação. |
| `decided_by` | `CHAR(36)` | Sim | `NULL` | FK | Membro da equipe que tomou a decisão (`staff_users.id`). |
| `decision_summary` | `TEXT` | Sim | `NULL` |  | Resumo público/curto da decisão da análise. |
| `decision_detail` | `TEXT` | Sim | `NULL` |  | Detalhamento completo da decisão ou motivo de recusa. |

## banned_cpf_attempts

Registro de tentativas de cadastro ou acesso utilizando um CPF previamente banido, para rastreamento de reincidência e prevenção a fraudes.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da tentativa registrada (UUID). |
| `cpf_hash` | `VARBINARY(255)` | Não | — | FK | Hash do CPF banido utilizado na tentativa (`banned_cpfs.cpf_hash`, `ON DELETE CASCADE`). |
| `contact_attempted` | `VARCHAR(255)` | Sim | `NULL` |  | E-mail ou telefone informado na tentativa de cadastro/acesso. |
| `ip_address` | `VARCHAR(45)` | Sim | `NULL` |  | Endereço IP de origem da tentativa (IPv4 ou IPv6). |
| `attempted_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora da tentativa. |

## banned_cpfs

Lista de hashes de CPFs banidos permanentemente da plataforma, vinculando opcionalmente o usuário de origem e o motivo do banimento.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `cpf_hash` | `VARBINARY(255)` | Não | — | PK | Hash criptográfico do CPF banido (chave primária). |
| `source_user_id` | `CHAR(36)` | Sim | `NULL` | FK | Usuário originalmente associado ao banimento, se ainda existir (`users.id`, `ON DELETE SET NULL`). |
| `reason` | `TEXT` | Sim | `NULL` |  | Motivo do banimento permanente do CPF. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora em que o CPF foi inserido na lista de banidos. |

## caregiver_profiles

Perfil específico de usuários com papel de cuidador (`caregiver`), contendo biografia, preferências de aceite, capacidade máxima, oferta de busca/entrega e status de verificação de identidade.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `user_id` | `CHAR(36)` | Não | — | PK, FK | Identificador do usuário cuidador (PK e parte da FK composta para `user_roles`, `ON DELETE RESTRICT`). |
| `role` | `ENUM('tutor', 'caregiver')` | Não | `'caregiver'` | FK | Papel vinculado ao perfil; deve ser obrigatoriamente `caregiver` (validado por triggers e FK composta com `user_roles`). |
| `about` | `TEXT` | Sim | `NULL` |  | Texto de apresentação/biografia do cuidador exibido no perfil. |
| `is_active` | `TINYINT(1)` | Não | `'1'` |  | Indica se o perfil do cuidador está ativo para receber solicitações (`1` = sim, `0` = não). |
| `pause_ends_at` | `DATETIME` | Sim | `NULL` |  | Data e hora prevista para término de pausa temporária do cuidador. |
| `accepts_medicated_pets` | `TINYINT(1)` | Não | `'0'` |  | Indica se o cuidador aceita pets que precisam de medicação (`1` = sim, `0` = não). |
| `max_simultaneous_pets` | `SMALLINT` | Sim | `NULL` |  | Quantidade máxima de pets que o cuidador aceita atender simultaneamente. |
| `offers_pickup_delivery` | `TINYINT(1)` | Não | `'0'` |  | Indica se o cuidador oferece serviço de busca e entrega do pet (`1` = sim, `0` = não). |
| `identity_verified_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da verificação de identidade do cuidador (`NULL` se não verificado). |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de criação do perfil de cuidador. |
| `updated_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` (ON UPDATE) |  | Data e hora da última atualização do perfil (atualizado automaticamente). |

## caregiver_review_tags

Associação N:N entre avaliações recebidas por cuidadores e marcadores positivos (`review_tags` com escopo `caregiver_highlight`, validado por trigger).

**Chave primária composta:** `(review_id, tag_id)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `review_id` | `CHAR(36)` | Não | — | PK, FK | Avaliação do cuidador associada (`caregiver_reviews.id`, `ON DELETE CASCADE`). |
| `tag_id` | `SMALLINT` | Não | — | PK, FK | Marcador aplicado (`review_tags.id`; deve ter escopo `caregiver_highlight`, validado por trigger). |

## caregiver_reviews

Avaliações feitas por tutores sobre cuidadores após um serviço. Cada serviço admite no máximo uma avaliação ao cuidador (`UNIQUE` em `service_id`), com nota de 1 a 5 validada por trigger.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da avaliação ao cuidador (UUID). |
| `service_id` | `CHAR(36)` | Não | — | FK, UK | Serviço avaliado (`services.id`, `UNIQUE`, `ON DELETE RESTRICT`). |
| `tutor_id` | `CHAR(36)` | Não | — | FK | Tutor autor da avaliação (`users.id`, `ON DELETE RESTRICT`). |
| `caregiver_id` | `CHAR(36)` | Não | — | FK | Cuidador avaliado (`caregiver_profiles.user_id`, `ON DELETE RESTRICT`). |
| `rating` | `SMALLINT` | Não | — |  | Nota atribuída ao cuidador, de 1 a 5 (validada pela trigger `trg_check_caregiver_review`). |
| `comment` | `TEXT` | Sim | `NULL` |  | Comentário textual opcional escrito pelo tutor. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora em que a avaliação foi registrada. |

## caregiver_services

Tipos de serviço oferecidos por cada cuidador, com preço em centavos, unidade de cobrança, granularidade, mínimo de unidades e status de ativação.

**Unicidade composta:** `(caregiver_id, service_type_id)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da oferta de serviço do cuidador (UUID). |
| `caregiver_id` | `CHAR(36)` | Não | — | FK, UK | Cuidador que oferece o serviço (`caregiver_profiles.user_id`, `ON DELETE CASCADE`; único por `(caregiver_id, service_type_id)`). |
| `service_type_id` | `SMALLINT` | Não | — | FK, UK | Tipo de serviço oferecido (`service_types.id`; único por `(caregiver_id, service_type_id)`). |
| `price_cents` | `INT` | Sim | `NULL` |  | Valor unitário cobrado pelo serviço, em centavos. |
| `price_unit` | `ENUM('hour', 'day')` | Sim | `NULL` |  | Unidade de preço cobrada: `hour` (hora) ou `day` (diária). |
| `granularity` | `ENUM('hour', 'day', 'week')` | Não | — |  | Granularidade de contratação aceita: `hour`, `day` ou `week`. |
| `min_units` | `SMALLINT` | Sim | `NULL` |  | Quantidade mínima de unidades exigida para contratação. |
| `is_active` | `TINYINT(1)` | Não | `'1'` |  | Indica se esta modalidade está ativa no perfil do cuidador (`1` = sim, `0` = não). |

## caregiver_sizes

Portes de pets aceitos por cada cuidador (`small`, `medium`, `large`). Chave primária composta por cuidador e porte.

**Chave primária composta:** `(caregiver_id, size)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `caregiver_id` | `CHAR(36)` | Não | — | PK, FK | Cuidador associado (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `size` | `ENUM('small', 'medium', 'large')` | Não | — | PK | Porte de pet aceito pelo cuidador: `small`, `medium` ou `large`. |

## caregiver_species

Espécies atendidas por cada cuidador, com descrição opcional de experiência por espécie.

**Chave primária composta:** `(caregiver_id, species_id)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `caregiver_id` | `CHAR(36)` | Não | — | PK, FK | Cuidador associado (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `species_id` | `SMALLINT` | Não | — | PK, FK | Espécie aceita pelo cuidador (`species.id`). |
| `experience_description` | `TEXT` | Sim | `NULL` |  | Descrição opcional da experiência do cuidador com a espécie. |

## caregiver_unavailability

Bloqueios pontuais de indisponibilidade na agenda do cuidador, podendo aplicar-se a todos os serviços ou a um tipo específico.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do bloqueio de agenda (UUID). |
| `caregiver_id` | `CHAR(36)` | Não | — | FK | Cuidador que registrou a indisponibilidade (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `service_type_id` | `SMALLINT` | Sim | `NULL` | FK | Tipo de serviço afetado (`service_types.id`; `NULL` indica todos os serviços). |
| `starts_at` | `DATETIME` | Não | — |  | Data e hora de início da indisponibilidade. |
| `ends_at` | `DATETIME` | Não | — |  | Data e hora de término da indisponibilidade. |
| `reason` | `TEXT` | Sim | `NULL` |  | Motivo opcional do bloqueio de agenda. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora em que o bloqueio foi criado. |

## caregiver_weekly_availability

Grade recorrente de disponibilidade semanal do cuidador, opcionalmente segmentada por tipo de serviço, dia da semana e faixa horária.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da janela de disponibilidade semanal (UUID). |
| `caregiver_id` | `CHAR(36)` | Não | — | FK | Cuidador proprietário da agenda (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `service_type_id` | `SMALLINT` | Sim | `NULL` | FK | Tipo de serviço associado (`service_types.id`; `NULL` aplica-se a todos). |
| `weekday` | `SMALLINT` | Não | — |  | Dia da semana numérico da recorrência. |
| `start_time` | `TIME` | Sim | `NULL` |  | Horário inicial disponível no dia da semana. |
| `end_time` | `TIME` | Sim | `NULL` |  | Horário final disponível no dia da semana. |

## compat_block_attempts

Registro de tentativas bloqueadas por incompatibilidade entre um pet e os filtros de aceite de um cuidador, armazenando os motivos em JSON.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da tentativa bloqueada por compatibilidade (UUID). |
| `tutor_id` | `CHAR(36)` | Não | — | FK | Tutor que tentou solicitar o serviço (`users.id`, `ON DELETE CASCADE`). |
| `caregiver_id` | `CHAR(36)` | Não | — | FK | Cuidador alvo da tentativa (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `pet_id` | `CHAR(36)` | Não | — | FK | Pet incompatível com os filtros do cuidador (`pets.id`, `ON DELETE CASCADE`). |
| `restrictions` | `JSON` | Não | — |  | Objeto/lista JSON detalhando as restrições violadas (ex.: porte, espécie, medicação). |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora da tentativa bloqueada. |

## conversations

Conversas de chat em tempo real entre um tutor e um cuidador. Há no máximo uma conversa por par `(tutor_id, caregiver_id)`.

**Unicidade composta:** `(tutor_id, caregiver_id)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da conversa (UUID). |
| `tutor_id` | `CHAR(36)` | Não | — | FK, UK | Tutor participante da conversa (`users.id`, `ON DELETE RESTRICT`; único com `caregiver_id`). |
| `caregiver_id` | `CHAR(36)` | Não | — | FK, UK | Cuidador participante da conversa (`caregiver_profiles.user_id`, `ON DELETE RESTRICT`; único com `tutor_id`). |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de abertura da conversa. |
| `last_message_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da última mensagem enviada (atualizado pela trigger `trg_messages_touch_conversation`). |

## data_deletion_requests

Solicitações de exclusão de dados pessoais (LGPD) feitas por usuários, com controle de prazo, conclusão e justificativa de eventual retenção legal.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da solicitação de exclusão LGPD (UUID). |
| `user_id` | `CHAR(36)` | Não | — | FK | Usuário solicitante (`users.id`, `ON DELETE RESTRICT`). |
| `status` | `ENUM('pending', 'completed', 'cancelled')` | Não | `'pending'` |  | Situação da solicitação: `pending`, `completed` ou `cancelled`. |
| `requested_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora do pedido de exclusão. |
| `due_at` | `DATETIME` | Sim | `NULL` |  | Prazo limite previsto para atendimento do pedido. |
| `completed_at` | `DATETIME` | Sim | `NULL` |  | Data e hora de conclusão da exclusão. |
| `retained_note` | `TEXT` | Sim | `NULL` |  | Observação sobre dados eventualmente retidos por obrigação legal/auditoria. |

## dispute_entries

Entradas cronológicas de uma disputa (relatos, respostas e evidências) enviadas pelas partes envolvidas.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da entrada na disputa (UUID). |
| `dispute_id` | `CHAR(36)` | Não | — | FK | Disputa à qual a entrada pertence (`disputes.id`, `ON DELETE CASCADE`). |
| `author_id` | `CHAR(36)` | Não | — | FK | Usuário autor da manifestação ou evidência (`users.id`). |
| `kind` | `ENUM('statement', 'reply', 'evidence')` | Não | — |  | Tipo da entrada: `statement` (declaração), `reply` (resposta) ou `evidence` (evidência). |
| `body` | `TEXT` | Sim | `NULL` |  | Conteúdo textual da declaração ou resposta. |
| `file_key` | `VARCHAR(255)` | Sim | `NULL` |  | Chave/caminho do arquivo comprobatório anexado, quando houver. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora do envio da entrada. |

## disputes

Disputas abertas em torno de um serviço (ex.: divergência na conclusão), acompanhando status, prazos e decisão da equipe interna.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da disputa (UUID). |
| `service_id` | `CHAR(36)` | Não | — | FK | Serviço objeto da disputa (`services.id`, `ON DELETE RESTRICT`). |
| `opened_by` | `CHAR(36)` | Não | — | FK | Usuário que abriu a disputa (`users.id`). |
| `origin` | `ENUM('service_completion', 'other')` | Não | — |  | Origem da disputa: `service_completion` (divergência na conclusão) ou `other`. |
| `statement` | `TEXT` | Não | — |  | Relato inicial apresentado na abertura da disputa. |
| `status` | `ENUM('open', 'under_review', 'resolved_for_tutor', 'resolved_for_caregiver', 'settled', 'cancelled')` | Não | `'open'` |  | Situação da disputa: `open`, `under_review`, `resolved_for_tutor`, `resolved_for_caregiver`, `settled` ou `cancelled`. |
| `opened_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de abertura da disputa. |
| `decision_due_at` | `DATETIME` | Sim | `NULL` |  | Prazo previsto para decisão da equipe. |
| `resolved_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da resolução final. |
| `resolved_by` | `CHAR(36)` | Sim | `NULL` | FK | Membro da equipe que resolveu a disputa (`staff_users.id`). |
| `resolution_notes` | `TEXT` | Sim | `NULL` |  | Notas finais e justificativa da resolução. |

## favorite_caregivers

Lista de cuidadores favoritados por tutores (relacionamento N:N).

**Chave primária composta:** `(tutor_id, caregiver_id)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `tutor_id` | `CHAR(36)` | Não | — | PK, FK | Tutor que favoritou o cuidador (`users.id`, `ON DELETE CASCADE`). |
| `caregiver_id` | `CHAR(36)` | Não | — | PK, FK | Cuidador favoritado (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora em que o cuidador foi adicionado aos favoritos. |

## messages

Mensagens trocadas em conversas (texto criptografado, foto ou cartão de solicitação formal de serviço), com idempotência por cliente e recibos de entrega/leitura.

**Unicidade composta:** `(conversation_id, sender_id, client_message_id)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da mensagem (UUID). |
| `conversation_id` | `CHAR(36)` | Não | — | FK, UK | Conversa à qual a mensagem pertence (`conversations.id`, `ON DELETE RESTRICT`). |
| `sender_id` | `CHAR(36)` | Não | — | FK, UK | Usuário remetente da mensagem (`users.id`, `ON DELETE RESTRICT`). |
| `kind` | `ENUM('text', 'photo', 'service_request')` | Não | `'text'` |  | Tipo de mensagem: `text` (texto), `photo` (foto) ou `service_request` (solicitação formal de serviço). |
| `body_encrypted` | `BLOB` | Sim | `NULL` |  | Conteúdo textual da mensagem armazenado de forma criptografada (`BLOB`). |
| `photo_url` | `VARCHAR(500)` | Sim | `NULL` |  | URL da imagem enviada quando `kind = 'photo'`. |
| `service_id` | `CHAR(36)` | Sim | `NULL` | FK | Serviço vinculado quando `kind = 'service_request'` (`services.id`, `ON DELETE RESTRICT`). |
| `client_message_id` | `CHAR(36)` | Sim | `NULL` | UK | UUID gerado pelo cliente para garantir idempotência de envio (`UNIQUE` composto com `conversation_id` e `sender_id`). |
| `sent_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de envio da mensagem (atualiza `conversations.last_message_at` via trigger). |
| `delivered_at` | `DATETIME` | Sim | `NULL` |  | Data e hora de entrega da mensagem ao destinatário. |
| `read_at` | `DATETIME` | Sim | `NULL` |  | Data e hora de leitura da mensagem pelo destinatário. |

## notification_preferences

Preferências de notificação por usuário, tipo e canal (`push` ou `email`). Triggers impedem desativar tipos essenciais (`is_essential = 1`).

**Chave primária composta:** `(user_id, type_code, channel)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `user_id` | `CHAR(36)` | Não | — | PK, FK | Usuário titular da preferência (`users.id`, `ON DELETE CASCADE`). |
| `type_code` | `VARCHAR(100)` | Não | — | PK, FK | Código do tipo de notificação (`notification_types.code`). |
| `channel` | `ENUM('push', 'email')` | Não | `'push'` | PK | Canal de entrega configurado: `push` ou `email`. |
| `enabled` | `TINYINT(1)` | Não | `'1'` |  | Indica se o recebimento está habilitado (`1` = sim, `0` = não; triggers bloqueiam `0` se o tipo for essencial). |
| `updated_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` (ON UPDATE) |  | Data e hora da última alteração da preferência. |

## notification_types

Catálogo de tipos de notificação da plataforma, indicando rótulo em português e se a notificação é essencial (obrigatória).

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `code` | `VARCHAR(100)` | Não | — | PK | Código identificador único do tipo de notificação (PK). |
| `label_pt` | `VARCHAR(255)` | Não | — |  | Descrição legível em português exibida ao usuário nas configurações. |
| `is_essential` | `TINYINT(1)` | Não | `'1'` |  | Indica se a notificação é essencial e não pode ser desativada pelo usuário (`1` = sim, `0` = não). |

## notifications

Notificações geradas para usuários, vinculáveis a serviços ou conversas, com payload JSON, controle de leitura e envio de push.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da notificação (UUID). |
| `user_id` | `CHAR(36)` | Não | — | FK | Usuário destinatário da notificação (`users.id`, `ON DELETE CASCADE`). |
| `type_code` | `VARCHAR(100)` | Não | — | FK | Tipo da notificação (`notification_types.code`). |
| `title` | `VARCHAR(255)` | Não | — |  | Título exibido na notificação. |
| `body` | `TEXT` | Sim | `NULL` |  | Corpo/mensagem detalhada da notificação. |
| `service_id` | `CHAR(36)` | Sim | `NULL` | FK | Serviço relacionado à notificação, quando aplicável (`services.id`, `ON DELETE CASCADE`). |
| `conversation_id` | `CHAR(36)` | Sim | `NULL` | FK | Conversa relacionada à notificação, quando aplicável (`conversations.id`, `ON DELETE CASCADE`). |
| `payload` | `JSON` | Sim | `NULL` |  | Dados estruturados adicionais em JSON para roteamento/exibição no app. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de criação da notificação. |
| `read_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que o usuário leu a notificação. |
| `push_sent_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que o envio push foi disparado. |

## pet_allergies

Alergias cadastradas no perfil de saúde de cada pet, ordenadas por `position`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do registro de alergia (UUID). |
| `pet_id` | `CHAR(36)` | Não | — | FK | Pet ao qual a alergia pertence (`pets.id`, `ON DELETE CASCADE`). |
| `description` | `VARCHAR(500)` | Não | — |  | Descrição da alergia ou restrição alimentar/medicamentosa. |
| `position` | `SMALLINT` | Não | `'0'` |  | Ordem de exibição da alergia no perfil do pet. |

## pet_medications

Medicações cadastradas no perfil de saúde de cada pet, ordenadas por `position`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do registro de medicação (UUID). |
| `pet_id` | `CHAR(36)` | Não | — | FK | Pet ao qual a medicação pertence (`pets.id`, `ON DELETE CASCADE`). |
| `description` | `VARCHAR(500)` | Não | — |  | Descrição do medicamento, posologia e orientações. |
| `position` | `SMALLINT` | Não | `'0'` |  | Ordem de exibição da medicação no perfil do pet. |

## pet_review_tags

Associação N:N entre avaliações de pets e marcadores de comportamento (`review_tags` com escopo `pet_behavior`, validado por trigger).

**Chave primária composta:** `(review_id, tag_id)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `review_id` | `CHAR(36)` | Não | — | PK, FK | Avaliação do pet associada (`pet_reviews.id`, `ON DELETE CASCADE`). |
| `tag_id` | `SMALLINT` | Não | — | PK, FK | Marcador aplicado (`review_tags.id`; deve ter escopo `pet_behavior`, validado por trigger). |

## pet_reviews

Avaliações individuais feitas pelo cuidador sobre cada pet atendido em um serviço (no máximo uma por par `(service_id, pet_id)`), com nota de 1 a 5 validada por trigger.

**Unicidade composta:** `(service_id, pet_id)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da avaliação do pet (UUID). |
| `service_id` | `CHAR(36)` | Não | — | FK, UK | Serviço no qual o pet foi atendido (parte da FK composta para `service_pets` e `UNIQUE` com `pet_id`). |
| `pet_id` | `CHAR(36)` | Não | — | FK, UK | Pet avaliado (parte da FK composta para `service_pets` e `UNIQUE` com `service_id`). |
| `caregiver_id` | `CHAR(36)` | Não | — | FK | Cuidador autor da avaliação (`caregiver_profiles.user_id`, `ON DELETE RESTRICT`). |
| `rating` | `SMALLINT` | Não | — |  | Nota atribuída ao pet, de 1 a 5 (validada pela trigger `trg_check_pet_review`). |
| `comment` | `TEXT` | Sim | `NULL` |  | Comentário opcional sobre o comportamento/adaptação do pet. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de registro da avaliação. |

## pet_temperaments

Traços de temperamento associados ao pet (`fearful`, `aggressive`, `docile`, `playful`, `agitated`).

**Chave primária composta:** `(pet_id, temperament)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `pet_id` | `CHAR(36)` | Não | — | PK, FK | Pet associado (`pets.id`, `ON DELETE CASCADE`). |
| `temperament` | `ENUM('fearful', 'aggressive', 'docile', 'playful', 'agitated')` | Não | — | PK | Traço de temperamento do pet: `fearful`, `aggressive`, `docile`, `playful` ou `agitated`. |

## pets

Cadastro de pets pertencentes aos tutores, contendo identificação, espécie, raça, porte, data de nascimento e controle de óbito ou exclusão lógica.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do pet (UUID). |
| `tutor_id` | `CHAR(36)` | Não | — | FK | Tutor responsável pelo pet (`users.id`, `ON DELETE RESTRICT`). |
| `name` | `VARCHAR(255)` | Não | — |  | Nome do pet. |
| `photo_url` | `VARCHAR(500)` | Sim | `NULL` |  | URL da foto de perfil do pet. |
| `birth_date` | `DATE` | Não | — |  | Data de nascimento do pet. |
| `is_birth_date_estimated` | `TINYINT(1)` | Não | `'0'` |  | Indica se a data de nascimento é estimada (`1` = sim, `0` = exata). |
| `species_id` | `SMALLINT` | Não | — | FK | Espécie do pet (`species.id`). |
| `breed` | `VARCHAR(255)` | Sim | `NULL` |  | Raça do pet (opcional). |
| `size` | `ENUM('small', 'medium', 'large')` | Não | — |  | Porte do pet: `small`, `medium` ou `large`. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de cadastro do pet. |
| `updated_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` (ON UPDATE) |  | Data e hora da última atualização do cadastro. |
| `deceased_at` | `DATETIME` | Sim | `NULL` |  | Data e hora do registro de falecimento do pet, quando aplicável. |
| `deleted_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da exclusão lógica (soft delete) do pet. |

## platform_settings

Parâmetros globais configuráveis da plataforma no formato chave-valor numérico com unidade e descrição.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `key` | `VARCHAR(100)` | Não | — | PK | Chave única identificadora da configuração (PK). |
| `value` | `DECIMAL(15,2)` | Sim | `NULL` |  | Valor numérico da configuração. |
| `unit` | `VARCHAR(50)` | Sim | `NULL` |  | Unidade de medida do valor (ex.: `hours`, `km`, `days`, `%`). |
| `description` | `TEXT` | Não | — |  | Descrição explicando o significado e o efeito do parâmetro. |
| `updated_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` (ON UPDATE) |  | Data e hora da última atualização do parâmetro. |

## push_devices

Dispositivos registrados para recebimento de notificações push (`ios`, `android`, `web`) por usuário.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do dispositivo registrado (UUID). |
| `user_id` | `CHAR(36)` | Não | — | FK | Usuário dono do dispositivo (`users.id`, `ON DELETE CASCADE`). |
| `platform` | `ENUM('ios', 'android', 'web')` | Não | — |  | Plataforma do dispositivo: `ios`, `android` ou `web`. |
| `token` | `VARCHAR(500)` | Não | — | UK | Token único de envio push fornecido pelo serviço de mensageria (`UNIQUE`, `ascii_bin`). |
| `enabled` | `TINYINT(1)` | Não | `'1'` |  | Indica se o dispositivo está ativo para receber push (`1` = sim, `0` = não). |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de registro do dispositivo. |
| `last_seen_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da última atividade confirmada do dispositivo. |

## report_evidence

Evidências anexadas a denúncias, podendo referenciar uma mensagem do chat e/ou arquivo armazenado.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da evidência (UUID). |
| `report_id` | `CHAR(36)` | Não | — | FK | Denúncia à qual a evidência pertence (`reports.id`, `ON DELETE CASCADE`). |
| `message_id` | `CHAR(36)` | Sim | `NULL` | FK | Mensagem do chat citada como prova, quando aplicável (`messages.id`, `ON DELETE RESTRICT`). |
| `file_key` | `VARCHAR(255)` | Sim | `NULL` |  | Chave/caminho do arquivo anexado como evidência no armazenamento. |
| `mime_type` | `VARCHAR(100)` | Sim | `NULL` |  | Tipo MIME do arquivo de evidência. |
| `size_bytes` | `INT` | Sim | `NULL` |  | Tamanho do arquivo de evidência, em bytes. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de inclusão da evidência. |

## reports

Denúncias registradas entre usuários com protocolo único, motivo tipificado, vínculo opcional com conversa ou denúncia anterior e acompanhamento pela equipe interna.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da denúncia (UUID). |
| `protocol` | `VARCHAR(50)` | Não | — | UK | Número de protocolo único da denúncia para acompanhamento (`UNIQUE`). |
| `reporter_id` | `CHAR(36)` | Não | — | FK | Usuário denunciante (`users.id`, `ON DELETE RESTRICT`). |
| `reported_id` | `CHAR(36)` | Não | — | FK | Usuário denunciado (`users.id`, `ON DELETE RESTRICT`). |
| `conversation_id` | `CHAR(36)` | Sim | `NULL` | FK | Conversa vinculada à denúncia, quando aplicável (`conversations.id`, `ON DELETE SET NULL`). |
| `parent_report_id` | `CHAR(36)` | Sim | `NULL` | FK | Denúncia anterior relacionada/agrupada (`reports.id`, `ON DELETE SET NULL`). |
| `reason` | `ENUM('threat_or_abuse', 'pet_at_risk', 'scam_or_fraud', 'inappropriate_content', 'spam', 'other')` | Não | — |  | Categoria do motivo: `threat_or_abuse`, `pet_at_risk`, `scam_or_fraud`, `inappropriate_content`, `spam` ou `other`. |
| `description` | `TEXT` | Não | — |  | Relato detalhado da ocorrência informado pelo denunciante. |
| `status` | `ENUM('under_review', 'upheld', 'dismissed')` | Não | `'under_review'` |  | Situação da análise: `under_review`, `upheld` (procedente) ou `dismissed` (improcedente). |
| `handled_by` | `CHAR(36)` | Sim | `NULL` | FK | Membro da equipe que tratou a denúncia (`staff_users.id`). |
| `handled_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da conclusão do tratamento. |
| `resolution_notes` | `TEXT` | Sim | `NULL` |  | Parecer e medidas tomadas pela moderação. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de registro da denúncia. |

## review_tags

Catálogo de marcadores (tags) utilizados nas avaliações de cuidadores (`caregiver_highlight`), problemas com tutores (`tutor_issue`) e comportamento de pets (`pet_behavior`).

**Unicidade composta:** `(scope, code)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `SMALLINT` | Não | — | PK | Identificador numérico sequencial do marcador (`AUTO_INCREMENT`). |
| `scope` | `ENUM('caregiver_highlight', 'tutor_issue', 'pet_behavior')` | Não | — | UK | Contexto de uso do marcador: `caregiver_highlight`, `tutor_issue` ou `pet_behavior` (`UNIQUE` com `code`). |
| `code` | `VARCHAR(100)` | Não | — | UK | Código interno do marcador (`UNIQUE` com `scope`). |
| `label_pt` | `VARCHAR(255)` | Não | — |  | Texto em português exibido ao usuário. |
| `requires_text` | `TINYINT(1)` | Não | `'0'` |  | Indica se o marcador exige descrição livre complementar (`1` = sim, ex.: opção "outro"; validado por trigger em `tutor_review_tags`). |
| `sort_order` | `SMALLINT` | Não | `'0'` |  | Ordem de exibição do marcador na interface. |
| `active` | `TINYINT(1)` | Não | `'1'` |  | Indica se o marcador está disponível para novas avaliações (`1` = sim, `0` = não). |

## service_pet_reports

Relatório de acompanhamento/retorno sobre o pet enviado pelo cuidador para um serviço (alimentação, comportamento, medicação e foto). Máximo um por serviço.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do relatório do pet no serviço (UUID). |
| `service_id` | `CHAR(36)` | Não | — | FK, UK | Serviço referente ao retorno (`services.id`, `UNIQUE`, `ON DELETE RESTRICT`). |
| `caregiver_id` | `CHAR(36)` | Não | — | FK | Cuidador que preencheu o retorno (`caregiver_profiles.user_id`, `ON DELETE RESTRICT`). |
| `feeding_notes` | `TEXT` | Sim | `NULL` |  | Observações sobre a alimentação do pet durante o serviço. |
| `behavior_notes` | `TEXT` | Sim | `NULL` |  | Observações sobre o comportamento e bem-estar do pet. |
| `medication_notes` | `TEXT` | Sim | `NULL` |  | Observações sobre administração de medicações, quando aplicável. |
| `photo_url` | `VARCHAR(500)` | Sim | `NULL` |  | URL de foto opcional enviada no relatório de retorno. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de envio do relatório. |

## service_pets

Pets vinculados a um serviço contratado, armazenando um snapshot JSON imutável dos dados de saúde/perfil do pet no momento da solicitação.

**Chave primária composta:** `(service_id, pet_id)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `service_id` | `CHAR(36)` | Não | — | PK, FK | Serviço contratado (`services.id`, `ON DELETE CASCADE`). |
| `pet_id` | `CHAR(36)` | Não | — | PK, FK | Pet incluído no serviço (`pets.id`, `ON DELETE RESTRICT`). |
| `pet_snapshot` | `JSON` | Não | — |  | Instantâneo JSON imutável dos dados do pet (saúde, alergias, medicações, temperamento) no momento da contratação. |

## service_status_history

Histórico de auditoria de todas as transições de status dos serviços, populado automaticamente por triggers em `services`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `BIGINT` | Não | — | PK | Identificador numérico sequencial do registro de histórico (`AUTO_INCREMENT`). |
| `service_id` | `CHAR(36)` | Não | — | FK | Serviço cujo status mudou (`services.id`, `ON DELETE CASCADE`). |
| `from_status` | `ENUM('pending', 'accepted', 'refused', 'cancelled', 'expired', 'confirmed', 'in_progress', 'completed')` | Sim | `NULL` |  | Status anterior do serviço (`NULL` na criação inicial). |
| `to_status` | `ENUM('pending', 'accepted', 'refused', 'cancelled', 'expired', 'confirmed', 'in_progress', 'completed')` | Não | — |  | Novo status assumido pelo serviço. |
| `actor_id` | `CHAR(36)` | Sim | `NULL` | FK | Usuário responsável pela transição, preenchido via variável de sessão `@app_user_id` (`users.id`). |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora da mudança de status. |

## service_term_acceptances

Registros imutáveis de aceite do termo de serviço por cada parte (`tutor` e `caregiver`), validando que a versão é do tipo `service` e bloqueando `UPDATE`/`DELETE` por triggers.

**Unicidade composta:** `(service_id, party)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do aceite de termo de serviço (UUID). |
| `service_id` | `CHAR(36)` | Não | — | FK, UK | Serviço ao qual o aceite se refere (`services.id`, `ON DELETE RESTRICT`; único com `party`). |
| `user_id` | `CHAR(36)` | Não | — | FK | Usuário que realizou o aceite (`users.id`, `ON DELETE RESTRICT`). |
| `party` | `ENUM('tutor', 'caregiver')` | Não | — | UK | Parte que aceitou o termo: `tutor` ou `caregiver` (`UNIQUE` com `service_id`). |
| `terms_version_id` | `CHAR(36)` | Não | — | FK | Versão do termo de serviço aceita (`terms_versions.id`, validada como `kind = 'service'` por trigger). |
| `read_completed_at` | `DATETIME` | Não | — |  | Data e hora em que a leitura integral do termo foi concluída antes do aceite. |
| `accepted_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora do aceite registrado (tabela imutável). |
| `ip_address` | `VARCHAR(45)` | Sim | `NULL` |  | Endereço IP de origem do aceite (IPv4 ou IPv6). |

## service_types

Catálogo dos tipos de serviço disponíveis na plataforma (ex.: hospedagem, passeio), com granularidade padrão e ordenação.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `SMALLINT` | Não | — | PK | Identificador numérico sequencial do tipo de serviço (`AUTO_INCREMENT`). |
| `code` | `VARCHAR(100)` | Não | — | UK | Código interno único da modalidade (ex.: hospedagem, passeio). |
| `name_pt` | `VARCHAR(255)` | Não | — |  | Nome da modalidade em português exibido na interface. |
| `description` | `TEXT` | Sim | `NULL` |  | Descrição detalhada da modalidade de serviço. |
| `default_granularity` | `ENUM('hour', 'day', 'week')` | Não | — |  | Granularidade padrão da modalidade: `hour`, `day` ou `week`. |
| `active` | `TINYINT(1)` | Não | `'1'` |  | Indica se a modalidade está ativa na plataforma (`1` = sim, `0` = não). |
| `sort_order` | `SMALLINT` | Não | `'0'` |  | Ordem de exibição da modalidade na interface. |

## services

Solicitações e contratações formais de serviços entre tutor e cuidador, cobrindo todo o ciclo de vida (pendente, aceito, recusado, cancelado, expirado, confirmado, em andamento e concluído), valores, horários e marcos de execução.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do serviço (UUID). |
| `tutor_id` | `CHAR(36)` | Não | — | FK | Tutor contratante (`users.id`, `ON DELETE RESTRICT`). |
| `caregiver_id` | `CHAR(36)` | Não | — | FK | Cuidador prestador (`caregiver_profiles.user_id`, `ON DELETE RESTRICT`). |
| `conversation_id` | `CHAR(36)` | Não | — | FK | Conversa de chat na qual o serviço foi formalizado (`conversations.id`, `ON DELETE RESTRICT`). |
| `service_type_id` | `SMALLINT` | Não | — | FK | Tipo de serviço solicitado (`service_types.id`). |
| `status` | `ENUM('pending', 'accepted', 'refused', 'cancelled', 'expired', 'confirmed', 'in_progress', 'completed')` | Não | `'pending'` |  | Situação atual no ciclo de vida: `pending`, `accepted`, `refused`, `cancelled`, `expired`, `confirmed`, `in_progress` ou `completed`. Alterações são auditadas por triggers em `service_status_history`. |
| `request_origin` | `ENUM('tutor', 'caregiver')` | Não | `'tutor'` |  | Quem originou a proposta formal: `tutor` ou `caregiver`. |
| `start_at` | `DATETIME` | Não | — |  | Data e hora de início previsto do serviço. |
| `end_at` | `DATETIME` | Não | — |  | Data e hora de término previsto do serviço. |
| `duration_minutes` | `SMALLINT` | Sim | `NULL` |  | Duração prevista por sessão/atendimento, em minutos (quando aplicável). |
| `daily_start_time` | `TIME` | Sim | `NULL` |  | Horário diário de início para serviços recorrentes por dia. |
| `price_unit` | `ENUM('hour', 'day')` | Sim | `NULL` |  | Unidade de precificação congelada na solicitação: `hour` ou `day`. |
| `unit_price_cents` | `INT` | Sim | `NULL` |  | Preço unitário acordado na solicitação, em centavos. |
| `units` | `SMALLINT` | Sim | `NULL` |  | Quantidade total de unidades contratadas (horas ou diárias). |
| `pickup_mode` | `ENUM('caregiver_pickup', 'tutor_dropoff')` | Não | `'tutor_dropoff'` |  | Modalidade de entrega/busca do pet: `caregiver_pickup` (cuidador busca) ou `tutor_dropoff` (tutor leva). |
| `total_amount_cents` | `INT` | Sim | `NULL` |  | Valor total acordado para o serviço, em centavos. |
| `expires_at` | `DATETIME` | Sim | `NULL` |  | Data e hora limite para aceite antes da solicitação expirar automaticamente. |
| `accepted_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que a solicitação foi aceita. |
| `refused_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que a solicitação foi recusada. |
| `refusal_reason_code` | `ENUM('schedule_full', 'pet_incompatible', 'other')` | Sim | `NULL` |  | Código do motivo de recusa: `schedule_full`, `pet_incompatible` ou `other`. |
| `refusal_note` | `TEXT` | Sim | `NULL` |  | Observação complementar sobre a recusa. |
| `cancelled_at` | `DATETIME` | Sim | `NULL` |  | Data e hora do cancelamento do serviço. |
| `cancelled_by` | `CHAR(36)` | Sim | `NULL` | FK | Usuário que executou o cancelamento (`users.id`). |
| `cancellation_origin` | `ENUM('tutor', 'caregiver', 'platform')` | Sim | `NULL` |  | Origem do cancelamento: `tutor`, `caregiver` ou `platform`. |
| `cancellation_reason_code` | `ENUM('trip_postponed', 'found_other_caregiver', 'other')` | Sim | `NULL` |  | Código do motivo do cancelamento: `trip_postponed`, `found_other_caregiver` ou `other`. |
| `cancellation_reason` | `TEXT` | Sim | `NULL` |  | Descrição detalhada do motivo do cancelamento. |
| `confirmed_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da confirmação definitiva (após aceite dos termos pelas duas partes). |
| `pet_received_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que o cuidador confirmou o recebimento do pet. |
| `pet_returned_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que o pet foi devolvido ao tutor. |
| `caregiver_completed_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que o cuidador marcou o serviço como concluído. |
| `tutor_completed_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que o tutor confirmou a conclusão do serviço. |
| `completed_at` | `DATETIME` | Sim | `NULL` |  | Data e hora de conclusão definitiva do serviço. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de criação da solicitação. |
| `updated_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` (ON UPDATE) |  | Data e hora da última atualização do registro. |

### Ciclo de status do serviço (`services.status`)

Toda criação e toda alteração de status em `services` grava automaticamente uma linha de auditoria em `service_status_history` por meio das triggers `trg_services_status_history_insert` e `trg_services_status_history_update`.

| Valor | Significado |
|:---|:---|
| `pending` | Solicitação criada e aguardando resposta (valor padrão). |
| `accepted` | Solicitação aceita, aguardando confirmação final e aceite de termos pelas partes. |
| `refused` | Solicitação recusada (`refusal_reason_code` / `refusal_note`). |
| `cancelled` | Serviço cancelado por tutor, cuidador ou plataforma (`cancellation_origin`). |
| `expired` | Solicitação vencida sem resposta após `expires_at`. |
| `confirmed` | Serviço confirmado após aceite dos termos por tutor e cuidador. |
| `in_progress` | Atendimento em andamento (após recebimento do pet). |
| `completed` | Serviço concluído definitivamente, habilitando avaliações mútuas e retorno sobre o pet. |

## species

Catálogo de espécies de pets suportadas pela plataforma.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `SMALLINT` | Não | — | PK | Identificador numérico sequencial da espécie (`AUTO_INCREMENT`). |
| `code` | `VARCHAR(100)` | Não | — | UK | Código interno único da espécie (ex.: `dog`, `cat`). |
| `name_pt` | `VARCHAR(255)` | Não | — |  | Nome da espécie em português. |
| `active` | `TINYINT(1)` | Não | `'1'` |  | Indica se a espécie está ativa para seleção (`1` = sim, `0` = não). |

## staff_users

Usuários da equipe interna da plataforma (`analyst`, `support`, `admin`) responsáveis por análises de selo, denúncias, bloqueios e disputas.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do integrante da equipe interna (UUID). |
| `name` | `VARCHAR(255)` | Não | — |  | Nome completo do membro da equipe. |
| `email` | `VARCHAR(255)` | Não | — | UK | E-mail corporativo único de acesso (`UNIQUE`). |
| `role` | `ENUM('analyst', 'support', 'admin')` | Não | `'analyst'` |  | Função interna: `analyst`, `support` ou `admin`. |
| `active` | `TINYINT(1)` | Não | `'1'` |  | Indica se a conta administrativa está ativa (`1` = sim, `0` = não). |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de criação da conta administrativa. |

## terms_sections

Seções ordenadas que compõem o texto de uma versão de termos (`terms_versions`).

**Unicidade composta:** `(terms_version_id, position)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da seção do termo (UUID). |
| `terms_version_id` | `CHAR(36)` | Não | — | FK, UK | Versão do termo à qual a seção pertence (`terms_versions.id`, `ON DELETE RESTRICT`; único com `position`). |
| `position` | `SMALLINT` | Não | — | UK | Ordem sequencial da seção dentro da versão (`UNIQUE` com `terms_version_id`). |
| `title` | `VARCHAR(255)` | Não | — |  | Título da cláusula ou seção do termo. |
| `body` | `TEXT` | Não | — |  | Texto completo da seção. |

## terms_versions

Versões publicadas dos documentos legais da plataforma: termos de uso do cadastro (`terms_of_use`) e termos de serviço (`service`).

**Unicidade composta:** `(kind, version_label)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da versão do termo (UUID). |
| `kind` | `ENUM('terms_of_use', 'service')` | Não | `'service'` | UK | Tipo de documento: `terms_of_use` (cadastro) ou `service` (contratação de serviço; `UNIQUE` com `version_label`). |
| `version_label` | `VARCHAR(100)` | Não | — | UK | Rótulo da versão (ex.: `1.0`, `2026.1`; `UNIQUE` com `kind`). |
| `published_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de publicação da versão. |
| `is_current` | `TINYINT(1)` | Não | `'0'` |  | Indica se esta é a versão vigente para o tipo (`1` = sim, `0` = não). |

## tutor_review_tags

Associação N:N entre avaliações de tutores e marcadores de ocorrência (`review_tags` com escopo `tutor_issue`), com campo de texto livre obrigatório quando `requires_text = 1`.

**Chave primária composta:** `(review_id, tag_id)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `review_id` | `CHAR(36)` | Não | — | PK, FK | Avaliação do tutor associada (`tutor_reviews.id`, `ON DELETE CASCADE`). |
| `tag_id` | `SMALLINT` | Não | — | PK, FK | Marcador aplicado (`review_tags.id`; deve ter escopo `tutor_issue`, validado por trigger). |
| `free_text` | `TEXT` | Sim | `NULL` |  | Descrição livre complementar (obrigatória via trigger quando o marcador tiver `requires_text = 1`). |

## tutor_reviews

Avaliações feitas pelo cuidador sobre o tutor após um serviço (no máximo uma por serviço), com nota de 1 a 5 validada por trigger.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da avaliação ao tutor (UUID). |
| `service_id` | `CHAR(36)` | Não | — | FK, UK | Serviço avaliado (`services.id`, `UNIQUE`, `ON DELETE RESTRICT`). |
| `caregiver_id` | `CHAR(36)` | Não | — | FK | Cuidador autor da avaliação (`caregiver_profiles.user_id`, `ON DELETE RESTRICT`). |
| `tutor_id` | `CHAR(36)` | Não | — | FK | Tutor avaliado (`users.id`, `ON DELETE RESTRICT`). |
| `rating` | `SMALLINT` | Não | — |  | Nota atribuída ao tutor, de 1 a 5 (validada pela trigger `trg_check_tutor_review`). |
| `comment` | `TEXT` | Sim | `NULL` |  | Comentário opcional escrito pelo cuidador. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de registro da avaliação. |

## user_addresses

Endereços dos usuários com campos identificadores criptografados (CEP, logradouro, número e complemento em `BLOB`) e dados públicos/geolocalização (bairro, cidade, UF, latitude e longitude) para busca por proximidade.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do endereço (UUID). |
| `user_id` | `CHAR(36)` | Não | — | FK | Usuário proprietário do endereço (`users.id`, `ON DELETE CASCADE`). |
| `postal_code_encrypted` | `BLOB` | Não | — |  | CEP criptografado (`BLOB`, proteção LGPD). |
| `street_encrypted` | `BLOB` | Não | — |  | Logradouro criptografado (`BLOB`, proteção LGPD). |
| `number_encrypted` | `BLOB` | Não | — |  | Número do imóvel criptografado (`BLOB`, proteção LGPD). |
| `complement_encrypted` | `BLOB` | Sim | `NULL` |  | Complemento criptografado (`BLOB`, opcional). |
| `neighborhood` | `VARCHAR(255)` | Não | — |  | Bairro em texto aberto para exibição aproximada na busca. |
| `city` | `VARCHAR(255)` | Não | — |  | Cidade do endereço. |
| `state` | `CHAR(2)` | Não | — |  | Sigla do estado (UF, 2 caracteres). |
| `latitude` | `DECIMAL(9,6)` | Não | — |  | Latitude geográfica para cálculo de proximidade. |
| `longitude` | `DECIMAL(9,6)` | Não | — |  | Longitude geográfica para cálculo de proximidade. |
| `is_reference` | `TINYINT(1)` | Não | `'0'` |  | Indica se é o endereço de referência/principal do usuário (`1` = sim, `0` = não). |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de cadastro do endereço. |
| `updated_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` (ON UPDATE) |  | Data e hora da última atualização do endereço. |
| `deleted_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da exclusão lógica (soft delete) do endereço. |

## user_blocks

Bloqueios diretos entre usuários (um usuário bloqueia outro para impedir interações).

**Chave primária composta:** `(blocker_id, blocked_id)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `blocker_id` | `CHAR(36)` | Não | — | PK, FK | Usuário que realizou o bloqueio (`users.id`, `ON DELETE CASCADE`). |
| `blocked_id` | `CHAR(36)` | Não | — | PK, FK | Usuário bloqueado (`users.id`, `ON DELETE CASCADE`). |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora do bloqueio entre usuários. |

## user_roles

Papéis habilitados para cada usuário (`tutor` e/ou `caregiver`), permitindo que a mesma conta atue nos dois fluxos de forma separada.

**Chave primária composta:** `(user_id, role)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `user_id` | `CHAR(36)` | Não | — | PK, FK | Usuário associado (`users.id`, `ON DELETE RESTRICT`). |
| `role` | `ENUM('tutor', 'caregiver')` | Não | — | PK | Papel atribuído ao usuário: `tutor` ou `caregiver`. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora em que o papel foi habilitado para o usuário. |

## user_sessions

Sessões autenticadas dos usuários com hash de refresh token, dados do dispositivo/IP, validade e revogação.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único da sessão autenticada (UUID). |
| `user_id` | `CHAR(36)` | Não | — | FK | Usuário autenticado (`users.id`, `ON DELETE CASCADE`). |
| `refresh_token_hash` | `VARBINARY(255)` | Não | — | UK | Hash único do refresh token da sessão (`UNIQUE`). |
| `device_label` | `VARCHAR(255)` | Sim | `NULL` |  | Rótulo amigável do dispositivo (ex.: modelo do celular/navegador). |
| `user_agent` | `TEXT` | Sim | `NULL` |  | Cabeçalho User-Agent completo do cliente. |
| `ip_address` | `VARCHAR(45)` | Sim | `NULL` |  | Endereço IP da sessão (IPv4 ou IPv6). |
| `location_label` | `VARCHAR(255)` | Sim | `NULL` |  | Localização aproximada exibida ao usuário na gestão de sessões. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de início da sessão. |
| `last_seen_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora da última atividade registrada na sessão. |
| `expires_at` | `DATETIME` | Não | — |  | Data e hora de expiração da sessão. |
| `revoked_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que a sessão foi encerrada/revogada manualmente. |

## users

Contas principais dos usuários da plataforma, contendo credenciais, CPF criptografado e em hash único (LGPD), status da conta, papel ativo, verificações de contato e exclusão lógica.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK, FK | Identificador único da conta de usuário (UUID; parte da FK composta com `active_role` para `user_roles`). |
| `name` | `VARCHAR(255)` | Não | — |  | Nome completo do usuário. |
| `email` | `VARCHAR(255)` | Sim | `NULL` | UK | E-mail único do usuário (`UNIQUE`, opcional caso o cadastro seja por telefone). |
| `phone` | `VARCHAR(50)` | Não | — | UK | Número de telefone/celular único e obrigatório (`UNIQUE`). |
| `password_hash` | `VARCHAR(255)` | Não | — |  | Hash seguro da senha de acesso. |
| `cpf_encrypted` | `BLOB` | Não | — |  | CPF armazenado de forma criptografada (`BLOB`, LGPD). |
| `cpf_hash` | `VARBINARY(255)` | Não | — | UK | Hash determinístico único do CPF para unicidade e conferência de banimento (`UNIQUE`). |
| `cpf_last_digits` | `VARCHAR(4)` | Não | — |  | Últimos 4 dígitos do CPF para exibição mascarada ao titular. |
| `photo_url` | `VARCHAR(500)` | Sim | `NULL` |  | URL da foto de perfil do usuário. |
| `avatar_key` | `VARCHAR(100)` | Sim | `NULL` |  | Identificador de avatar predefinido, quando não há foto personalizada. |
| `status` | `ENUM('active', 'blocked', 'deleted')` | Não | `'active'` |  | Situação da conta: `active`, `blocked` ou `deleted`. |
| `active_role` | `ENUM('tutor', 'caregiver')` | Sim | `NULL` | FK | Papel atualmente selecionado na interface (`tutor` ou `caregiver`), validado por FK composta em `user_roles`. |
| `onboarding_completed` | `TINYINT(1)` | Não | `'0'` |  | Indica se o usuário concluiu o fluxo inicial de cadastro (`1` = sim, `0` = não). |
| `default_search_radius_km` | `DECIMAL(4,1)` | Sim | `NULL` |  | Raio padrão de busca geolocalizada configurado pelo usuário, em quilômetros. |
| `last_active_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da última atividade registrada na plataforma. |
| `email_verified_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da verificação do e-mail. |
| `phone_verified_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da verificação do telefone. |
| `password_changed_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da última alteração de senha. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de criação da conta. |
| `updated_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` (ON UPDATE) |  | Data e hora da última atualização cadastral. |
| `deleted_at` | `DATETIME` | Sim | `NULL` |  | Data e hora da exclusão lógica (soft delete) da conta. |

## verification_codes

Códigos temporários de verificação enviados por e-mail ou SMS para redefinição/troca de senha ou alteração de contato.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do código de verificação (UUID). |
| `user_id` | `CHAR(36)` | Não | — | FK | Usuário solicitante do código (`users.id`, `ON DELETE CASCADE`). |
| `purpose` | `ENUM('password_reset', 'password_change', 'contact_change')` | Não | — |  | Finalidade do código: `password_reset`, `password_change` ou `contact_change`. |
| `channel` | `ENUM('email', 'sms')` | Não | — |  | Canal de envio: `email` ou `sms`. |
| `destination` | `VARCHAR(255)` | Não | — |  | Endereço de e-mail ou telefone de destino do envio. |
| `code_hash` | `VARBINARY(255)` | Não | — |  | Hash do código de verificação enviado. |
| `attempts` | `SMALLINT` | Não | `'0'` |  | Quantidade de tentativas de validação já realizadas. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de geração do código. |
| `expires_at` | `DATETIME` | Não | — |  | Data e hora de expiração do código. |
| `consumed_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que o código foi validado e consumido (`NULL` se ainda não utilizado). |

## user_term_acceptances

Registros imutáveis de aceite dos termos de uso do cadastro (`terms_of_use`) pelos usuários. Validada e protegida contra `UPDATE`/`DELETE` por triggers.

**Unicidade composta:** `(user_id, terms_version_id)`.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do aceite de termos de uso (UUID). |
| `user_id` | `CHAR(36)` | Não | — | FK, UK | Usuário que aceitou os termos (`users.id`, `ON DELETE RESTRICT`; único com `terms_version_id`). |
| `terms_version_id` | `CHAR(36)` | Não | — | FK, UK | Versão dos termos aceita (`terms_versions.id`, `ON DELETE RESTRICT`; validada como `kind = 'terms_of_use'` por trigger). |
| `accepted_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora do aceite registrado (tabela imutável). |
| `ip_address` | `VARCHAR(45)` | Sim | `NULL` |  | Endereço IP de origem do aceite (IPv4 ou IPv6). |

## search_alerts

Alertas de busca geolocalizada criados por tutores quando desejam ser notificados sobre cuidadores compatíveis disponíveis em um raio.

| Campo | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | Não | `(uuid())` | PK | Identificador único do alerta de busca (UUID). |
| `tutor_id` | `CHAR(36)` | Não | — | FK | Tutor que criou o alerta (`users.id`, `ON DELETE CASCADE`). |
| `pet_id` | `CHAR(36)` | Sim | `NULL` | FK | Pet específico considerado na compatibilidade do alerta (`pets.id`, `ON DELETE CASCADE`). |
| `species_id` | `SMALLINT` | Não | — | FK | Espécie buscada (`species.id`). |
| `service_type_id` | `SMALLINT` | Sim | `NULL` | FK | Tipo de serviço desejado (`service_types.id`; opcional). |
| `latitude` | `DECIMAL(9,6)` | Não | — |  | Latitude do ponto central da busca geolocalizada. |
| `longitude` | `DECIMAL(9,6)` | Não | — |  | Longitude do ponto central da busca geolocalizada. |
| `radius_km` | `DECIMAL(4,1)` | Não | — |  | Raio máximo da busca, em quilômetros. |
| `created_at` | `DATETIME` | Não | `CURRENT_TIMESTAMP` |  | Data e hora de criação do alerta. |
| `notified_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que o tutor foi notificado sobre correspondência encontrada. |
| `cancelled_at` | `DATETIME` | Sim | `NULL` |  | Data e hora em que o alerta foi cancelado pelo tutor. |

## Triggers e Regras Garantidas pelo Banco

O esquema `petssiter` define **21 triggers** para garantir integridade de domínio, imutabilidade jurídica/auditoria e histórico automático diretamente no SGBD:

| Trigger | Tabela | Evento | Regra aplicada |
|:---|:---|:---|:---|
| `trg_address_access_no_delete` | `address_access_logs` | `BEFORE DELETE` | Garante imutabilidade de auditoria bloqueando `DELETE` em `address_access_logs`. |
| `trg_address_access_no_update` | `address_access_logs` | `BEFORE UPDATE` | Garante imutabilidade de auditoria bloqueando `UPDATE` em `address_access_logs`. |
| `trg_check_caregiver_profile_insert` | `caregiver_profiles` | `BEFORE INSERT` | Exige que `role = 'caregiver'` ao inserir um registro em `caregiver_profiles` (RF-02). |
| `trg_check_caregiver_profile_update` | `caregiver_profiles` | `BEFORE UPDATE` | Impede alterar `role` para valor diferente de `'caregiver'` em `caregiver_profiles` (RF-02). |
| `trg_check_caregiver_review_tag` | `caregiver_review_tags` | `BEFORE INSERT` | Valida que o marcador associado em `caregiver_review_tags` pertence ao escopo `caregiver_highlight`. |
| `trg_check_caregiver_review` | `caregiver_reviews` | `BEFORE INSERT` | Valida que `rating` está entre 1 e 5 ao inserir em `caregiver_reviews` (RF-43). |
| `trg_messages_touch_conversation` | `messages` | `AFTER INSERT` | Atualiza automaticamente `conversations.last_message_at` com `NEW.sent_at` ao inserir nova mensagem. |
| `trg_guard_essential_notifications_insert` | `notification_preferences` | `BEFORE INSERT` | Impede inserir preferência desabilitada (`enabled = 0`) para tipos de notificação essenciais (`is_essential = 1`, US-097). |
| `trg_guard_essential_notifications_update` | `notification_preferences` | `BEFORE UPDATE` | Impede desativar (`enabled = 0`) um tipo de notificação essencial já existente (US-097). |
| `trg_check_pet_review_tag` | `pet_review_tags` | `BEFORE INSERT` | Valida que o marcador associado em `pet_review_tags` pertence ao escopo `pet_behavior`. |
| `trg_check_pet_review` | `pet_reviews` | `BEFORE INSERT` | Valida que `rating` está entre 1 e 5 ao inserir em `pet_reviews` (RF-44). |
| `trg_term_acceptances_no_delete` | `service_term_acceptances` | `BEFORE DELETE` | Garante imutabilidade jurídica bloqueando `DELETE` em `service_term_acceptances`. |
| `trg_term_acceptances_no_update` | `service_term_acceptances` | `BEFORE UPDATE` | Garante imutabilidade jurídica bloqueando `UPDATE` em `service_term_acceptances`. |
| `trg_check_service_term_acceptance` | `service_term_acceptances` | `BEFORE INSERT` | Garante que o aceite em `service_term_acceptances` referencia uma versão de `terms_versions` com `kind = 'service'` (RF-40). |
| `trg_services_status_history_insert` | `services` | `AFTER INSERT` | Registra automaticamente o status inicial do serviço em `service_status_history` (usando `@app_user_id` como `actor_id`). |
| `trg_services_status_history_update` | `services` | `AFTER UPDATE` | Registra automaticamente cada mudança de `status` em `service_status_history` quando `NEW.status != OLD.status`. |
| `trg_check_tutor_review_tag` | `tutor_review_tags` | `BEFORE INSERT` | Valida que o marcador em `tutor_review_tags` pertence ao escopo `tutor_issue` e exige `free_text` preenchido quando `requires_text = 1` (RF-45). |
| `trg_check_tutor_review` | `tutor_reviews` | `BEFORE INSERT` | Valida que `rating` está entre 1 e 5 ao inserir em `tutor_reviews` (RF-44). |
| `trg_check_user_term_acceptance` | `user_term_acceptances` | `BEFORE INSERT` | Garante que o aceite de cadastro em `user_term_acceptances` referencia uma versão de `terms_versions` com `kind = 'terms_of_use'` (RF-02). |
| `trg_user_term_acceptances_no_update` | `user_term_acceptances` | `BEFORE UPDATE` | Garante imutabilidade jurídica bloqueando `UPDATE` em `user_term_acceptances`. |
| `trg_user_term_acceptances_no_delete` | `user_term_acceptances` | `BEFORE DELETE` | Garante imutabilidade jurídica bloqueando `DELETE` em `user_term_acceptances`. |
