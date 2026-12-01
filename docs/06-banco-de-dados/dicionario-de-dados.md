# Dicionário de dados

Fábrica de Software I · Milestone 3 (Final) · Banco de dados

Banco: `petssiter` (MySQL 8.0+, InnoDB, `utf8mb4`). Versão do modelo: **v5**.  
Script de criação: [schema.sql](schema.sql)

**Resumo:** 54 tabelas · 398 colunas · 99 chaves estrangeiras · 21 triggers.

**Legenda**

* **Nulo:** "Não" = `NOT NULL`; "Sim" = aceita `NULL`.
* **Padrão:** valor `DEFAULT` do SQL. "—" = sem valor padrão.
* **Chave:** PK = chave primária; FK = chave estrangeira; UK = valor único (`UNIQUE`); UK* = faz parte de um `UNIQUE` composto.
* Os identificadores são UUID (`CHAR(36)`, gerados com `uuid()`), exceto nas tabelas de catálogo, que usam `SMALLINT` autoincremento.
* Dados sensíveis (CPF, endereço exato, texto do chat) ficam em colunas `*_encrypted` (RNF-05 / LGPD).

As tabelas estão agrupadas por área do sistema.

## Sumário

* **Conta, acesso e termos**: [users](#users), [user_roles](#user_roles), [user_sessions](#user_sessions), [verification_codes](#verification_codes), [user_addresses](#user_addresses), [push_devices](#push_devices), [data_deletion_requests](#data_deletion_requests), [terms_versions](#terms_versions), [terms_sections](#terms_sections), [user_term_acceptances](#user_term_acceptances), [user_blocks](#user_blocks), [banned_cpfs](#banned_cpfs), [banned_cpf_attempts](#banned_cpf_attempts)
* **Pets do tutor**: [pets](#pets), [pet_temperaments](#pet_temperaments), [pet_allergies](#pet_allergies), [pet_medications](#pet_medications), [species](#species), [search_alerts](#search_alerts)
* **Cuidador e oferta de serviço**: [caregiver_profiles](#caregiver_profiles), [caregiver_services](#caregiver_services), [caregiver_species](#caregiver_species), [caregiver_sizes](#caregiver_sizes), [caregiver_weekly_availability](#caregiver_weekly_availability), [caregiver_unavailability](#caregiver_unavailability), [badge_requests](#badge_requests), [favorite_caregivers](#favorite_caregivers), [compat_block_attempts](#compat_block_attempts), [service_types](#service_types), [staff_users](#staff_users)
* **Serviço e chat**: [conversations](#conversations), [messages](#messages), [services](#services), [service_pets](#service_pets), [service_status_history](#service_status_history), [service_term_acceptances](#service_term_acceptances), [service_pet_reports](#service_pet_reports), [address_access_logs](#address_access_logs)
* **Avaliações**: [caregiver_reviews](#caregiver_reviews), [caregiver_review_tags](#caregiver_review_tags), [tutor_reviews](#tutor_reviews), [tutor_review_tags](#tutor_review_tags), [pet_reviews](#pet_reviews), [pet_review_tags](#pet_review_tags), [review_tags](#review_tags)
* **Moderação, disputas e notificações**: [reports](#reports), [report_evidence](#report_evidence), [account_blocks](#account_blocks), [disputes](#disputes), [dispute_entries](#dispute_entries), [notifications](#notifications), [notification_types](#notification_types), [notification_preferences](#notification_preferences), [platform_settings](#platform_settings)
* [Triggers](#triggers)

## Conta, acesso e termos

### users

Conta única de cada pessoa na plataforma, com dados de contato, CPF criptografado e papel ativo (tutor ou cuidador).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK, FK | Referência a `user_roles.user_id` |
| `name` | VARCHAR(255) | Não | — | — | Nome |
| `email` | VARCHAR(255) | Sim | NULL | UK | E-mail |
| `phone` | VARCHAR(50) | Não | — | UK | Telefone |
| `password_hash` | VARCHAR(255) | Não | — | — | Hash da senha |
| `cpf_encrypted` | BLOB | Não | — | — | CPF criptografado |
| `cpf_hash` | VARBINARY(255) | Não | — | UK | Hash do CPF, usado para impedir duplicidade e banimento |
| `cpf_last_digits` | VARCHAR(4) | Não | — | — | Últimos dígitos do CPF, para exibição |
| `photo_url` | VARCHAR(500) | Sim | NULL | — | Endereço (URL) da foto |
| `avatar_key` | VARCHAR(100) | Sim | NULL | — | Avatar ilustrado escolhido no lugar da foto |
| `status` | ENUM('active', 'blocked', 'deleted') | Não | active | — | Situação do registro |
| `active_role` | ENUM('tutor', 'caregiver') | Sim | NULL | FK | Referência a `user_roles.role` |
| `onboarding_completed` | BOOLEAN (TINYINT(1)) | Não | 0 | — | Concluiu as telas de boas-vindas |
| `default_search_radius_km` | DECIMAL(4,1) | Sim | NULL | — | Raio padrão de busca em km (passos de 0,5) |
| `last_active_at` | DATETIME | Sim | NULL | — | Último acesso |
| `email_verified_at` | DATETIME | Sim | NULL | — | Quando o e-mail foi confirmado |
| `phone_verified_at` | DATETIME | Sim | NULL | — | Quando o telefone foi confirmado |
| `password_changed_at` | DATETIME | Sim | NULL | — | Última troca de senha |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |
| `updated_at` | DATETIME | Não | CURRENT_TIMESTAMP (atualiza sozinho) | — | Data e hora da última alteração |
| `deleted_at` | DATETIME | Sim | NULL | — | Data e hora da exclusão lógica (nulo = ativo) |

* Índice `id` (id, active_role).
* FK (id, active_role) → `user_roles` (user_id, role), ao excluir: RESTRICT.

### user_roles

Papéis que a conta possui (tutor, cuidador ou os dois). A troca de papel usa o campo users.active_role.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `user_id` | CHAR(36) | Não | — | PK, FK | Referência a `users.id` |
| `role` | ENUM('tutor', 'caregiver') | Não | — | PK | Papel |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Chave primária composta: (user_id, role).
* FK (user_id) → `users` (id), ao excluir: RESTRICT.

### user_sessions

Sessões de login abertas por dispositivo, com token de renovação guardado só como hash.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `user_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `refresh_token_hash` | VARBINARY(255) | Não | — | UK | Hash do token de renovação da sessão |
| `device_label` | VARCHAR(255) | Sim | NULL | — | Nome do aparelho |
| `user_agent` | TEXT | Sim | NULL | — | Navegador ou app usado |
| `ip_address` | VARCHAR(45) | Sim | NULL | — | Endereço IP de origem |
| `location_label` | VARCHAR(255) | Sim | NULL | — | Local aproximado da sessão |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |
| `last_seen_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Último uso registrado |
| `expires_at` | DATETIME | Não | — | — | Data e hora de expiração |
| `revoked_at` | DATETIME | Sim | NULL | — | Quando a sessão foi encerrada |

* Índice `user_id` (user_id, revoked_at, expires_at).
* FK (user_id) → `users` (id), ao excluir: CASCADE.

### verification_codes

Códigos de verificação enviados por e-mail ou SMS para recuperar senha, trocar senha ou trocar contato.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `user_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `purpose` | ENUM('password_reset', 'password_change', 'contact_change') | Não | — | — | Finalidade do código |
| `channel` | ENUM('email', 'sms') | Não | — | — | Canal de envio |
| `destination` | VARCHAR(255) | Não | — | — | E-mail ou telefone de destino |
| `code_hash` | VARBINARY(255) | Não | — | — | Hash do código enviado |
| `attempts` | SMALLINT | Não | 0 | — | Tentativas de validação |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |
| `expires_at` | DATETIME | Não | — | — | Data e hora de expiração |
| `consumed_at` | DATETIME | Sim | NULL | — | Quando o código foi usado |

* Índice `user_id` (user_id, purpose, consumed_at).
* FK (user_id) → `users` (id), ao excluir: CASCADE.

### user_addresses

Endereços do usuário. Rua, número, complemento e CEP ficam criptografados; bairro e cidade ficam abertos para a busca.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `user_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `postal_code_encrypted` | BLOB | Não | — | — | CEP (criptografado) |
| `street_encrypted` | BLOB | Não | — | — | Rua (criptografada) |
| `number_encrypted` | BLOB | Não | — | — | Número (criptografado) |
| `complement_encrypted` | BLOB | Sim | NULL | — | Complemento (criptografado) |
| `neighborhood` | VARCHAR(255) | Não | — | — | Bairro |
| `city` | VARCHAR(255) | Não | — | — | Cidade |
| `state` | CHAR(2) | Não | — | — | UF |
| `latitude` | DECIMAL(9,6) | Não | — | — | Latitude |
| `longitude` | DECIMAL(9,6) | Não | — | — | Longitude |
| `is_reference` | BOOLEAN (TINYINT(1)) | Não | 0 | — | Endereço usado como referência de localização |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |
| `updated_at` | DATETIME | Não | CURRENT_TIMESTAMP (atualiza sozinho) | — | Data e hora da última alteração |
| `deleted_at` | DATETIME | Sim | NULL | — | Data e hora da exclusão lógica (nulo = ativo) |

* Índice `user_id` (user_id, deleted_at).
* Índice `latitude` (latitude, longitude).
* FK (user_id) → `users` (id), ao excluir: CASCADE.

### push_devices

Aparelhos cadastrados para receber notificações push.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `user_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `platform` | ENUM('ios', 'android', 'web') | Não | — | — | Sistema do aparelho |
| `token` | VARCHAR(500) | Não | — | UK | Token do aparelho |
| `enabled` | BOOLEAN (TINYINT(1)) | Não | 1 | — | Indica se está ligado |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |
| `last_seen_at` | DATETIME | Sim | NULL | — | Último uso registrado |

* Índice `user_id` (user_id).
* FK (user_id) → `users` (id), ao excluir: CASCADE.

### data_deletion_requests

Pedidos de exclusão de conta e de dados (LGPD), com prazo e o que precisou ser retido.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `user_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `status` | ENUM('pending', 'completed', 'cancelled') | Não | pending | — | Situação do registro |
| `requested_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora do pedido |
| `due_at` | DATETIME | Sim | NULL | — | Prazo para concluir o pedido |
| `completed_at` | DATETIME | Sim | NULL | — | Data e hora da conclusão |
| `retained_note` | TEXT | Sim | NULL | — | Dados que precisaram ser mantidos e por quê |

* Índice `user_id` (user_id).
* Índice `status` (status, due_at).
* FK (user_id) → `users` (id), ao excluir: RESTRICT.

### terms_versions

Versões publicadas dos termos de uso (cadastro) e do termo de serviço (cada contratação).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `kind` | ENUM('terms_of_use', 'service') | Não | service | UK* | Tipo do registro |
| `version_label` | VARCHAR(100) | Não | — | UK* | Identificação da versão |
| `published_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data de publicação |
| `is_current` | BOOLEAN (TINYINT(1)) | Não | 0 | — | Versão vigente |

* Único composto: (kind, version_label).

### terms_sections

Seções numeradas do texto de cada versão dos termos.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `terms_version_id` | CHAR(36) | Não | — | FK, UK* | Referência a `terms_versions.id` |
| `position` | SMALLINT | Não | — | UK* | Ordem de exibição na lista |
| `title` | VARCHAR(255) | Não | — | — | Título |
| `body` | TEXT | Não | — | — | Texto do conteúdo |

* Único composto: (terms_version_id, position).
* FK (terms_version_id) → `terms_versions` (id), ao excluir: RESTRICT.

### user_term_acceptances

Aceite dos termos de uso no cadastro. Registro imutável.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `user_id` | CHAR(36) | Não | — | FK, UK* | Referência a `users.id` |
| `terms_version_id` | CHAR(36) | Não | — | FK, UK* | Referência a `terms_versions.id` |
| `accepted_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora do aceite |
| `ip_address` | VARCHAR(45) | Sim | NULL | — | Endereço IP de origem |

* Único composto: (user_id, terms_version_id).
* Índice `terms_version_id` (terms_version_id).
* FK (user_id) → `users` (id), ao excluir: RESTRICT.
* FK (terms_version_id) → `terms_versions` (id), ao excluir: RESTRICT.
* Trigger `trg_check_user_term_acceptance` (BEFORE INSERT).
* Trigger `trg_user_term_acceptances_no_update` (BEFORE UPDATE).
* Trigger `trg_user_term_acceptances_no_delete` (BEFORE DELETE).

### user_blocks

Bloqueios feitos por um usuário contra outro (um não vê nem fala mais com o outro).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `blocker_id` | CHAR(36) | Não | — | PK, FK | Referência a `users.id` |
| `blocked_id` | CHAR(36) | Não | — | PK, FK | Referência a `users.id` |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Chave primária composta: (blocker_id, blocked_id).
* Índice `blocked_id` (blocked_id).
* FK (blocker_id) → `users` (id), ao excluir: CASCADE.
* FK (blocked_id) → `users` (id), ao excluir: CASCADE.

### banned_cpfs

CPFs banidos pela política de banimento (RN05), guardados só como hash.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `cpf_hash` | VARBINARY(255) | Não | — | PK | Hash do CPF, usado para impedir duplicidade e banimento |
| `source_user_id` | CHAR(36) | Sim | NULL | FK | Referência a `users.id` |
| `reason` | TEXT | Sim | NULL | — | Motivo |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Índice `source_user_id` (source_user_id).
* FK (source_user_id) → `users` (id), ao excluir: SET NULL.

### banned_cpf_attempts

Tentativas de cadastro com CPF banido (RN08).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `cpf_hash` | VARBINARY(255) | Não | — | FK | Referência a `banned_cpfs.cpf_hash` |
| `contact_attempted` | VARCHAR(255) | Sim | NULL | — | E-mail ou telefone usado na tentativa |
| `ip_address` | VARCHAR(45) | Sim | NULL | — | Endereço IP de origem |
| `attempted_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora da tentativa |

* Índice `cpf_hash` (cpf_hash).
* FK (cpf_hash) → `banned_cpfs` (cpf_hash), ao excluir: CASCADE.

## Pets do tutor

### pets

Pets cadastrados pelo tutor. Óbito e exclusão são marcados por data, sem apagar o registro.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `tutor_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `name` | VARCHAR(255) | Não | — | — | Nome |
| `photo_url` | VARCHAR(500) | Sim | NULL | — | Endereço (URL) da foto |
| `birth_date` | DATE | Não | — | — | Data de nascimento |
| `is_birth_date_estimated` | BOOLEAN (TINYINT(1)) | Não | 0 | — | Data de nascimento estimada (pet adotado) |
| `species_id` | SMALLINT | Não | — | FK | Referência a `species.id` |
| `breed` | VARCHAR(255) | Sim | NULL | — | Raça |
| `size` | ENUM('small', 'medium', 'large') | Não | — | — | Porte do animal |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |
| `updated_at` | DATETIME | Não | CURRENT_TIMESTAMP (atualiza sozinho) | — | Data e hora da última alteração |
| `deceased_at` | DATETIME | Sim | NULL | — | Data do óbito declarado (perfil arquivado, RF19) |
| `deleted_at` | DATETIME | Sim | NULL | — | Data e hora da exclusão lógica (nulo = ativo) |

* Índice `tutor_id` (tutor_id, deleted_at).
* Índice `species_id` (species_id).
* FK (tutor_id) → `users` (id), ao excluir: RESTRICT.
* FK (species_id) → `species` (id), ao excluir: RESTRICT (padrão).

### pet_temperaments

Temperamentos marcados para o pet (medroso, agressivo, dócil, brincalhão, agitado).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `pet_id` | CHAR(36) | Não | — | PK, FK | Referência a `pets.id` |
| `temperament` | ENUM('fearful', 'aggressive', 'docile', 'playful', 'agitated') | Não | — | PK | Temperamento |

* Chave primária composta: (pet_id, temperament).
* FK (pet_id) → `pets` (id), ao excluir: CASCADE.

### pet_allergies

Alergias do pet, em lista ordenada.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `pet_id` | CHAR(36) | Não | — | FK | Referência a `pets.id` |
| `description` | VARCHAR(500) | Não | — | — | Descrição |
| `position` | SMALLINT | Não | 0 | — | Ordem de exibição na lista |

* Índice `pet_id` (pet_id).
* FK (pet_id) → `pets` (id), ao excluir: CASCADE.

### pet_medications

Medicações de uso do pet, em lista ordenada.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `pet_id` | CHAR(36) | Não | — | FK | Referência a `pets.id` |
| `description` | VARCHAR(500) | Não | — | — | Descrição |
| `position` | SMALLINT | Não | 0 | — | Ordem de exibição na lista |

* Índice `pet_id` (pet_id).
* FK (pet_id) → `pets` (id), ao excluir: CASCADE.

### species

Espécies atendidas pela plataforma (cão, gato, coelho, ave etc.).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | SMALLINT | Não | — | PK | Identificador único (autoincremento) |
| `code` | VARCHAR(100) | Não | — | UK | Código interno único |
| `name_pt` | VARCHAR(255) | Não | — | — | Nome exibido em português |
| `active` | BOOLEAN (TINYINT(1)) | Não | 1 | — | Indica se está ativo |

### search_alerts

Alertas de busca: o tutor pede para ser avisado quando aparecer cuidador compatível na região.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `tutor_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `pet_id` | CHAR(36) | Sim | NULL | FK | Referência a `pets.id` |
| `species_id` | SMALLINT | Não | — | FK | Referência a `species.id` |
| `service_type_id` | SMALLINT | Sim | NULL | FK | Referência a `service_types.id` |
| `latitude` | DECIMAL(9,6) | Não | — | — | Latitude |
| `longitude` | DECIMAL(9,6) | Não | — | — | Longitude |
| `radius_km` | DECIMAL(4,1) | Não | — | — | Raio da busca em km |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |
| `notified_at` | DATETIME | Sim | NULL | — | Quando o tutor foi avisado |
| `cancelled_at` | DATETIME | Sim | NULL | — | Data e hora do cancelamento |

* Índice `tutor_id` (tutor_id).
* Índice `pet_id` (pet_id).
* Índice `species_id` (species_id, cancelled_at, notified_at).
* Índice `service_type_id` (service_type_id).
* FK (tutor_id) → `users` (id), ao excluir: CASCADE.
* FK (pet_id) → `pets` (id), ao excluir: CASCADE.
* FK (species_id) → `species` (id), ao excluir: RESTRICT (padrão).
* FK (service_type_id) → `service_types` (id), ao excluir: RESTRICT (padrão).

## Cuidador e oferta de serviço

### caregiver_profiles

Perfil de oferta do cuidador: apresentação, pausa, filtros de aceite e busca/entrega.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `user_id` | CHAR(36) | Não | — | PK, FK | Referência a `user_roles.user_id` |
| `role` | ENUM('tutor', 'caregiver') | Não | caregiver | FK | Referência a `user_roles.role` |
| `about` | TEXT | Sim | NULL | — | Texto de apresentação do cuidador |
| `is_active` | BOOLEAN (TINYINT(1)) | Não | 1 | — | Indica se está ativo |
| `pause_ends_at` | DATETIME | Sim | NULL | — | Fim da pausa do perfil (perfil oculto até esta data) |
| `accepts_medicated_pets` | BOOLEAN (TINYINT(1)) | Não | 0 | — | Aceita pets que tomam medicação |
| `max_simultaneous_pets` | SMALLINT | Sim | NULL | — | Máximo de pets ao mesmo tempo |
| `offers_pickup_delivery` | BOOLEAN (TINYINT(1)) | Não | 0 | — | Oferece busca e entrega do pet |
| `identity_verified_at` | DATETIME | Sim | NULL | — | Quando a identidade do cuidador foi verificada |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |
| `updated_at` | DATETIME | Não | CURRENT_TIMESTAMP (atualiza sozinho) | — | Data e hora da última alteração |

* Índice `user_id` (user_id, role).
* FK (user_id, role) → `user_roles` (user_id, role), ao excluir: RESTRICT.
* Trigger `trg_check_caregiver_profile_insert` (BEFORE INSERT).
* Trigger `trg_check_caregiver_profile_update` (BEFORE UPDATE).

### caregiver_services

Serviços que o cuidador oferece, com preço, unidade de cobrança e granularidade da agenda.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `caregiver_id` | CHAR(36) | Não | — | FK, UK* | Referência a `caregiver_profiles.user_id` |
| `service_type_id` | SMALLINT | Não | — | FK, UK* | Referência a `service_types.id` |
| `price_cents` | INT | Sim | NULL | — | Preço em centavos |
| `price_unit` | ENUM('hour', 'day') | Sim | NULL | — | Unidade de cobrança (hora ou diária) |
| `granularity` | ENUM('hour', 'day', 'week') | Não | — | — | Granularidade da agenda (hora, dia ou semana) |
| `min_units` | SMALLINT | Sim | NULL | — | Quantidade mínima de unidades por pedido |
| `is_active` | BOOLEAN (TINYINT(1)) | Não | 1 | — | Indica se está ativo |

* Único composto: (caregiver_id, service_type_id).
* Índice `service_type_id` (service_type_id).
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: CASCADE.
* FK (service_type_id) → `service_types` (id), ao excluir: RESTRICT (padrão).

### caregiver_species

Espécies que o cuidador aceita, com descrição da experiência.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `caregiver_id` | CHAR(36) | Não | — | PK, FK | Referência a `caregiver_profiles.user_id` |
| `species_id` | SMALLINT | Não | — | PK, FK | Referência a `species.id` |
| `experience_description` | TEXT | Sim | NULL | — | Experiência do cuidador com a espécie |

* Chave primária composta: (caregiver_id, species_id).
* Índice `species_id` (species_id).
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: CASCADE.
* FK (species_id) → `species` (id), ao excluir: RESTRICT (padrão).

### caregiver_sizes

Portes de animal que o cuidador aceita.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `caregiver_id` | CHAR(36) | Não | — | PK, FK | Referência a `caregiver_profiles.user_id` |
| `size` | ENUM('small', 'medium', 'large') | Não | — | PK | Porte do animal |

* Chave primária composta: (caregiver_id, size).
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: CASCADE.

### caregiver_weekly_availability

Disponibilidade semanal do cuidador por dia da semana e faixa de horário.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `caregiver_id` | CHAR(36) | Não | — | FK | Referência a `caregiver_profiles.user_id` |
| `service_type_id` | SMALLINT | Sim | NULL | FK | Referência a `service_types.id` |
| `weekday` | SMALLINT | Não | — | — | Dia da semana (1 = domingo ... 7 = sábado) |
| `start_time` | TIME | Sim | NULL | — | Horário de início |
| `end_time` | TIME | Sim | NULL | — | Horário de término |

* Índice `caregiver_id` (caregiver_id, weekday).
* Índice `service_type_id` (service_type_id).
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: CASCADE.
* FK (service_type_id) → `service_types` (id), ao excluir: RESTRICT (padrão).

### caregiver_unavailability

Períodos em que o cuidador fica indisponível (férias, compromissos).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `caregiver_id` | CHAR(36) | Não | — | FK | Referência a `caregiver_profiles.user_id` |
| `service_type_id` | SMALLINT | Sim | NULL | FK | Referência a `service_types.id` |
| `starts_at` | DATETIME | Não | — | — | Início do período |
| `ends_at` | DATETIME | Não | — | — | Fim do período |
| `reason` | TEXT | Sim | NULL | — | Motivo |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Índice `caregiver_id` (caregiver_id, starts_at, ends_at).
* Índice `service_type_id` (service_type_id).
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: CASCADE.
* FK (service_type_id) → `service_types` (id), ao excluir: RESTRICT (padrão).

### badge_requests

Pedidos de selo de profissional capacitado, com documento enviado e decisão da equipe (RN06).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `caregiver_id` | CHAR(36) | Não | — | FK | Referência a `caregiver_profiles.user_id` |
| `document_key` | VARCHAR(255) | Não | — | — | Chave do documento no armazenamento |
| `document_filename` | VARCHAR(255) | Não | — | — | Nome original do arquivo enviado |
| `mime_type` | VARCHAR(100) | Não | — | — | Tipo do arquivo (PDF, JPEG ou PNG) |
| `size_bytes` | INT | Não | — | — | Tamanho do arquivo em bytes |
| `status` | ENUM('under_review', 'approved', 'rejected') | Não | under_review | — | Situação do registro |
| `submitted_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora do envio |
| `review_started_at` | DATETIME | Sim | NULL | — | Quando a análise começou |
| `decided_at` | DATETIME | Sim | NULL | — | Data e hora da decisão |
| `decided_by` | CHAR(36) | Sim | NULL | FK | Referência a `staff_users.id` |
| `decision_summary` | TEXT | Sim | NULL | — | Resumo da decisão |
| `decision_detail` | TEXT | Sim | NULL | — | Detalhe da decisão para o cuidador |

* Índice `caregiver_id` (caregiver_id, status).
* Índice `decided_by` (decided_by).
* Índice `status` (status, submitted_at).
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: CASCADE.
* FK (decided_by) → `staff_users` (id), ao excluir: RESTRICT (padrão).

### favorite_caregivers

Cuidadores favoritados pelo tutor.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `tutor_id` | CHAR(36) | Não | — | PK, FK | Referência a `users.id` |
| `caregiver_id` | CHAR(36) | Não | — | PK, FK | Referência a `caregiver_profiles.user_id` |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Chave primária composta: (tutor_id, caregiver_id).
* Índice `caregiver_id` (caregiver_id).
* FK (tutor_id) → `users` (id), ao excluir: CASCADE.
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: CASCADE.

### compat_block_attempts

Tentativas de solicitação barradas por incompatibilidade do pet com os filtros do cuidador (RN04).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `tutor_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `caregiver_id` | CHAR(36) | Não | — | FK | Referência a `caregiver_profiles.user_id` |
| `pet_id` | CHAR(36) | Não | — | FK | Referência a `pets.id` |
| `restrictions` | JSON | Não | — | — | Filtros que barraram o pedido (JSON) |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Índice `tutor_id` (tutor_id).
* Índice `caregiver_id` (caregiver_id).
* Índice `pet_id` (pet_id).
* FK (tutor_id) → `users` (id), ao excluir: CASCADE.
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: CASCADE.
* FK (pet_id) → `pets` (id), ao excluir: CASCADE.

### service_types

Tipos de serviço oferecidos (hospedagem, passeio, visita, busca e entrega).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | SMALLINT | Não | — | PK | Identificador único (autoincremento) |
| `code` | VARCHAR(100) | Não | — | UK | Código interno único |
| `name_pt` | VARCHAR(255) | Não | — | — | Nome exibido em português |
| `description` | TEXT | Sim | NULL | — | Descrição |
| `default_granularity` | ENUM('hour', 'day', 'week') | Não | — | — | Granularidade padrão da agenda |
| `active` | BOOLEAN (TINYINT(1)) | Não | 1 | — | Indica se está ativo |
| `sort_order` | SMALLINT | Não | 0 | — | Ordem de exibição |

### staff_users

Equipe interna da plataforma que analisa selos, denúncias e disputas.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `name` | VARCHAR(255) | Não | — | — | Nome |
| `email` | VARCHAR(255) | Não | — | UK | E-mail |
| `role` | ENUM('analyst', 'support', 'admin') | Não | analyst | — | Papel |
| `active` | BOOLEAN (TINYINT(1)) | Não | 1 | — | Indica se está ativo |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

## Serviço e chat

### conversations

Conversa do chat entre um tutor e um cuidador (uma por par).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `tutor_id` | CHAR(36) | Não | — | FK, UK* | Referência a `users.id` |
| `caregiver_id` | CHAR(36) | Não | — | FK, UK* | Referência a `caregiver_profiles.user_id` |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |
| `last_message_at` | DATETIME | Sim | NULL | — | Data da última mensagem (atualizada por trigger) |

* Único composto: (tutor_id, caregiver_id).
* Índice `caregiver_id` (caregiver_id).
* FK (tutor_id) → `users` (id), ao excluir: RESTRICT.
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: RESTRICT.

### messages

Mensagens do chat: texto (criptografado), foto ou cartão de solicitação de serviço.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `conversation_id` | CHAR(36) | Não | — | FK, UK* | Referência a `conversations.id` |
| `sender_id` | CHAR(36) | Não | — | FK, UK* | Referência a `users.id` |
| `kind` | ENUM('text', 'photo', 'service_request') | Não | text | — | Tipo do registro |
| `body_encrypted` | BLOB | Sim | NULL | — | Texto da mensagem (criptografado) |
| `photo_url` | VARCHAR(500) | Sim | NULL | — | Endereço (URL) da foto |
| `service_id` | CHAR(36) | Sim | NULL | FK | Referência a `services.id` |
| `client_message_id` | CHAR(36) | Sim | NULL | UK* | Identificador gerado no aparelho, evita mensagem duplicada no reenvio |
| `sent_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora do envio |
| `delivered_at` | DATETIME | Sim | NULL | — | Quando a mensagem foi entregue |
| `read_at` | DATETIME | Sim | NULL | — | Quando foi lida |

* Único composto: (conversation_id, sender_id, client_message_id).
* Índice `sender_id` (sender_id).
* Índice `service_id` (service_id).
* Índice `conversation_id` (conversation_id, sent_at).
* FK (conversation_id) → `conversations` (id), ao excluir: RESTRICT.
* FK (sender_id) → `users` (id), ao excluir: RESTRICT.
* FK (service_id) → `services` (id), ao excluir: RESTRICT.
* Trigger `trg_messages_touch_conversation` (AFTER INSERT).

### services

Solicitação de serviço e todo o seu ciclo de vida, do pedido à conclusão.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `tutor_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `caregiver_id` | CHAR(36) | Não | — | FK | Referência a `caregiver_profiles.user_id` |
| `conversation_id` | CHAR(36) | Não | — | FK | Referência a `conversations.id` |
| `service_type_id` | SMALLINT | Não | — | FK | Referência a `service_types.id` |
| `status` | ENUM('pending', 'accepted', 'refused', 'cancelled', 'expired', 'confirmed', 'in_progress', 'completed') | Não | pending | — | Situação do registro |
| `request_origin` | ENUM('tutor', 'caregiver') | Não | tutor | — | Quem iniciou o pedido (tutor ou cuidador) |
| `start_at` | DATETIME | Não | — | — | Início do serviço |
| `end_at` | DATETIME | Não | — | — | Fim do serviço |
| `duration_minutes` | SMALLINT | Sim | NULL | — | Duração em minutos (passeio ou visita) |
| `daily_start_time` | TIME | Sim | NULL | — | Horário diário de início (passeio ou visita) |
| `price_unit` | ENUM('hour', 'day') | Sim | NULL | — | Unidade de cobrança (hora ou diária) |
| `unit_price_cents` | INT | Sim | NULL | — | Preço da unidade em centavos |
| `units` | SMALLINT | Sim | NULL | — | Quantidade de unidades (horas ou diárias) |
| `pickup_mode` | ENUM('caregiver_pickup', 'tutor_dropoff') | Não | tutor_dropoff | — | Quem leva o pet (cuidador busca ou tutor entrega) |
| `total_amount_cents` | INT | Sim | NULL | — | Valor total combinado, em centavos |
| `expires_at` | DATETIME | Sim | NULL | — | Data e hora de expiração |
| `accepted_at` | DATETIME | Sim | NULL | — | Data e hora do aceite |
| `refused_at` | DATETIME | Sim | NULL | — | Data e hora da recusa |
| `refusal_reason_code` | ENUM('schedule_full', 'pet_incompatible', 'other') | Sim | NULL | — | Motivo da recusa (lista fechada) |
| `refusal_note` | TEXT | Sim | NULL | — | Observação da recusa |
| `cancelled_at` | DATETIME | Sim | NULL | — | Data e hora do cancelamento |
| `cancelled_by` | CHAR(36) | Sim | NULL | FK | Referência a `users.id` |
| `cancellation_origin` | ENUM('tutor', 'caregiver', 'platform') | Sim | NULL | — | Quem cancelou (tutor, cuidador ou plataforma) |
| `cancellation_reason_code` | ENUM('trip_postponed', 'found_other_caregiver', 'other') | Sim | NULL | — | Motivo do cancelamento (lista fechada) |
| `cancellation_reason` | TEXT | Sim | NULL | — | Motivo do cancelamento em texto livre |
| `confirmed_at` | DATETIME | Sim | NULL | — | Data e hora da confirmação (após os dois aceites do termo) |
| `pet_received_at` | DATETIME | Sim | NULL | — | Quando o cuidador recebeu o pet |
| `pet_returned_at` | DATETIME | Sim | NULL | — | Quando o pet foi devolvido |
| `caregiver_completed_at` | DATETIME | Sim | NULL | — | Quando o cuidador marcou o serviço como concluído |
| `tutor_completed_at` | DATETIME | Sim | NULL | — | Quando o tutor confirmou a conclusão |
| `completed_at` | DATETIME | Sim | NULL | — | Data e hora da conclusão |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |
| `updated_at` | DATETIME | Não | CURRENT_TIMESTAMP (atualiza sozinho) | — | Data e hora da última alteração |

* Índice `tutor_id` (tutor_id, status, start_at).
* Índice `caregiver_id` (caregiver_id, status, start_at).
* Índice `conversation_id` (conversation_id).
* Índice `service_type_id` (service_type_id).
* Índice `cancelled_by` (cancelled_by).
* Índice `status` (status, expires_at).
* FK (tutor_id) → `users` (id), ao excluir: RESTRICT.
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: RESTRICT.
* FK (conversation_id) → `conversations` (id), ao excluir: RESTRICT.
* FK (service_type_id) → `service_types` (id), ao excluir: RESTRICT (padrão).
* FK (cancelled_by) → `users` (id), ao excluir: RESTRICT (padrão).
* Trigger `trg_services_status_history_insert` (AFTER INSERT).
* Trigger `trg_services_status_history_update` (AFTER UPDATE).

### service_pets

Pets incluídos em cada serviço, com uma cópia (snapshot) dos dados do pet no momento do pedido.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `service_id` | CHAR(36) | Não | — | PK, FK | Referência a `services.id` |
| `pet_id` | CHAR(36) | Não | — | PK, FK | Referência a `pets.id` |
| `pet_snapshot` | JSON | Não | — | — | Cópia dos dados do pet no momento do pedido (JSON) |

* Chave primária composta: (service_id, pet_id).
* Índice `pet_id` (pet_id).
* FK (service_id) → `services` (id), ao excluir: CASCADE.
* FK (pet_id) → `pets` (id), ao excluir: RESTRICT.

### service_status_history

Histórico de mudanças de status do serviço, gravado por trigger.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | BIGINT | Não | — | PK | Identificador único (autoincremento) |
| `service_id` | CHAR(36) | Não | — | FK | Referência a `services.id` |
| `from_status` | ENUM('pending', 'accepted', 'refused', 'cancelled', 'expired', 'confirmed', 'in_progress', 'completed') | Sim | NULL | — | Status anterior |
| `to_status` | ENUM('pending', 'accepted', 'refused', 'cancelled', 'expired', 'confirmed', 'in_progress', 'completed') | Não | — | — | Novo status |
| `actor_id` | CHAR(36) | Sim | NULL | FK | Referência a `users.id` |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Índice `service_id` (service_id, created_at).
* Índice `actor_id` (actor_id).
* FK (service_id) → `services` (id), ao excluir: CASCADE.
* FK (actor_id) → `users` (id), ao excluir: RESTRICT (padrão).

### service_term_acceptances

Aceite do termo de serviço por tutor e cuidador antes da confirmação (RN02). Registro imutável.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `service_id` | CHAR(36) | Não | — | FK, UK* | Referência a `services.id` |
| `user_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `party` | ENUM('tutor', 'caregiver') | Não | — | UK* | Parte que aceitou (tutor ou cuidador) |
| `terms_version_id` | CHAR(36) | Não | — | FK | Referência a `terms_versions.id` |
| `read_completed_at` | DATETIME | Não | — | — | Quando a pessoa terminou de rolar o texto do termo |
| `accepted_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora do aceite |
| `ip_address` | VARCHAR(45) | Sim | NULL | — | Endereço IP de origem |

* Único composto: (service_id, party).
* Índice `user_id` (user_id).
* Índice `terms_version_id` (terms_version_id).
* FK (service_id) → `services` (id), ao excluir: RESTRICT.
* FK (user_id) → `users` (id), ao excluir: RESTRICT.
* FK (terms_version_id) → `terms_versions` (id), ao excluir: RESTRICT (padrão).
* Trigger `trg_term_acceptances_no_delete` (BEFORE DELETE).
* Trigger `trg_term_acceptances_no_update` (BEFORE UPDATE).
* Trigger `trg_check_service_term_acceptance` (BEFORE INSERT).

### service_pet_reports

Retorno do cuidador sobre o pet ao fim do serviço: alimentação, comportamento e medicação (RF47).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `service_id` | CHAR(36) | Não | — | FK, UK | Referência a `services.id` |
| `caregiver_id` | CHAR(36) | Não | — | FK | Referência a `caregiver_profiles.user_id` |
| `feeding_notes` | TEXT | Sim | NULL | — | Observações sobre a alimentação |
| `behavior_notes` | TEXT | Sim | NULL | — | Observações sobre o comportamento do pet |
| `medication_notes` | TEXT | Sim | NULL | — | Observações sobre a medicação |
| `photo_url` | VARCHAR(500) | Sim | NULL | — | Endereço (URL) da foto |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Índice `caregiver_id` (caregiver_id).
* FK (service_id) → `services` (id), ao excluir: RESTRICT.
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: RESTRICT.

### address_access_logs

Registro de quem viu o endereço exato de quem, em qual serviço (LGPD). Registro imutável.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `owner_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `viewer_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `service_id` | CHAR(36) | Não | — | FK | Referência a `services.id` |
| `address_id` | CHAR(36) | Não | — | FK | Referência a `user_addresses.id` |
| `accessed_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora em que o endereço foi visto |

* Índice `owner_id` (owner_id, accessed_at).
* Índice `viewer_id` (viewer_id).
* Índice `service_id` (service_id).
* Índice `address_id` (address_id).
* FK (owner_id) → `users` (id), ao excluir: RESTRICT.
* FK (viewer_id) → `users` (id), ao excluir: RESTRICT.
* FK (service_id) → `services` (id), ao excluir: RESTRICT.
* FK (address_id) → `user_addresses` (id), ao excluir: RESTRICT.
* Trigger `trg_address_access_no_delete` (BEFORE DELETE).
* Trigger `trg_address_access_no_update` (BEFORE UPDATE).

## Avaliações

### caregiver_reviews

Avaliação do cuidador feita pelo tutor (nota de 1 a 5 e comentário).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `service_id` | CHAR(36) | Não | — | FK, UK | Referência a `services.id` |
| `tutor_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `caregiver_id` | CHAR(36) | Não | — | FK | Referência a `caregiver_profiles.user_id` |
| `rating` | SMALLINT | Não | — | — | Nota de 1 a 5 |
| `comment` | TEXT | Sim | NULL | — | Comentário livre |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Índice `tutor_id` (tutor_id).
* Índice `caregiver_id` (caregiver_id, created_at, rating).
* FK (service_id) → `services` (id), ao excluir: RESTRICT.
* FK (tutor_id) → `users` (id), ao excluir: RESTRICT.
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: RESTRICT.
* Trigger `trg_check_caregiver_review` (BEFORE INSERT).

### caregiver_review_tags

Marcadores de destaque escolhidos na avaliação do cuidador.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `review_id` | CHAR(36) | Não | — | PK, FK | Referência a `caregiver_reviews.id` |
| `tag_id` | SMALLINT | Não | — | PK, FK | Referência a `review_tags.id` |

* Chave primária composta: (review_id, tag_id).
* Índice `tag_id` (tag_id).
* FK (review_id) → `caregiver_reviews` (id), ao excluir: CASCADE.
* FK (tag_id) → `review_tags` (id), ao excluir: RESTRICT (padrão).
* Trigger `trg_check_caregiver_review_tag` (BEFORE INSERT).

### tutor_reviews

Avaliação do tutor feita pelo cuidador.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `service_id` | CHAR(36) | Não | — | FK, UK | Referência a `services.id` |
| `caregiver_id` | CHAR(36) | Não | — | FK | Referência a `caregiver_profiles.user_id` |
| `tutor_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `rating` | SMALLINT | Não | — | — | Nota de 1 a 5 |
| `comment` | TEXT | Sim | NULL | — | Comentário livre |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Índice `caregiver_id` (caregiver_id).
* Índice `tutor_id` (tutor_id, created_at, rating).
* FK (service_id) → `services` (id), ao excluir: RESTRICT.
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: RESTRICT.
* FK (tutor_id) → `users` (id), ao excluir: RESTRICT.
* Trigger `trg_check_tutor_review` (BEFORE INSERT).

### tutor_review_tags

Categorias de problema marcadas na avaliação do tutor (RF45), com texto livre quando é "Outro".

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `review_id` | CHAR(36) | Não | — | PK, FK | Referência a `tutor_reviews.id` |
| `tag_id` | SMALLINT | Não | — | PK, FK | Referência a `review_tags.id` |
| `free_text` | TEXT | Sim | NULL | — | Texto livre (obrigatório no marcador "Outro") |

* Chave primária composta: (review_id, tag_id).
* Índice `tag_id` (tag_id).
* FK (review_id) → `tutor_reviews` (id), ao excluir: CASCADE.
* FK (tag_id) → `review_tags` (id), ao excluir: RESTRICT (padrão).
* Trigger `trg_check_tutor_review_tag` (BEFORE INSERT).

### pet_reviews

Avaliação do comportamento de cada pet do serviço, feita pelo cuidador.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `service_id` | CHAR(36) | Não | — | FK, UK* | Referência a `service_pets.service_id` |
| `pet_id` | CHAR(36) | Não | — | FK, UK* | Referência a `service_pets.pet_id` |
| `caregiver_id` | CHAR(36) | Não | — | FK | Referência a `caregiver_profiles.user_id` |
| `rating` | SMALLINT | Não | — | — | Nota de 1 a 5 |
| `comment` | TEXT | Sim | NULL | — | Comentário livre |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Único composto: (service_id, pet_id).
* Índice `caregiver_id` (caregiver_id, created_at).
* FK (caregiver_id) → `caregiver_profiles` (user_id), ao excluir: RESTRICT.
* FK (service_id, pet_id) → `service_pets` (service_id, pet_id), ao excluir: RESTRICT.
* Trigger `trg_check_pet_review` (BEFORE INSERT).

### pet_review_tags

Marcadores de comportamento escolhidos na avaliação do pet.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `review_id` | CHAR(36) | Não | — | PK, FK | Referência a `pet_reviews.id` |
| `tag_id` | SMALLINT | Não | — | PK, FK | Referência a `review_tags.id` |

* Chave primária composta: (review_id, tag_id).
* Índice `tag_id` (tag_id).
* FK (review_id) → `pet_reviews` (id), ao excluir: CASCADE.
* FK (tag_id) → `review_tags` (id), ao excluir: RESTRICT (padrão).
* Trigger `trg_check_pet_review_tag` (BEFORE INSERT).

### review_tags

Catálogo de marcadores de avaliação, separados por escopo (cuidador, tutor ou pet).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | SMALLINT | Não | — | PK | Identificador único (autoincremento) |
| `scope` | ENUM('caregiver_highlight', 'tutor_issue', 'pet_behavior') | Não | — | UK* | Escopo de uso do marcador |
| `code` | VARCHAR(100) | Não | — | UK* | Código interno único |
| `label_pt` | VARCHAR(255) | Não | — | — | Rótulo exibido em português |
| `requires_text` | BOOLEAN (TINYINT(1)) | Não | 0 | — | Exige texto livre quando escolhido |
| `sort_order` | SMALLINT | Não | 0 | — | Ordem de exibição |
| `active` | BOOLEAN (TINYINT(1)) | Não | 1 | — | Indica se está ativo |

* Único composto: (scope, code).

## Moderação, disputas e notificações

### reports

Denúncias de um usuário contra outro, com protocolo e decisão da equipe (RF51).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `protocol` | VARCHAR(50) | Não | — | UK | Número de protocolo exibido ao usuário |
| `reporter_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `reported_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `conversation_id` | CHAR(36) | Sim | NULL | FK | Referência a `conversations.id` |
| `parent_report_id` | CHAR(36) | Sim | NULL | FK | Referência a `reports.id` |
| `reason` | ENUM('threat_or_abuse', 'pet_at_risk', 'scam_or_fraud', 'inappropriate_content', 'spam', 'other') | Não | — | — | Motivo |
| `description` | TEXT | Não | — | — | Descrição |
| `status` | ENUM('under_review', 'upheld', 'dismissed') | Não | under_review | — | Situação do registro |
| `handled_by` | CHAR(36) | Sim | NULL | FK | Referência a `staff_users.id` |
| `handled_at` | DATETIME | Sim | NULL | — | Quando a equipe tratou a denúncia |
| `resolution_notes` | TEXT | Sim | NULL | — | Anotações da decisão |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Índice `reporter_id` (reporter_id).
* Índice `reported_id` (reported_id, status).
* Índice `conversation_id` (conversation_id).
* Índice `parent_report_id` (parent_report_id).
* Índice `handled_by` (handled_by).
* Índice `status` (status, created_at).
* FK (reporter_id) → `users` (id), ao excluir: RESTRICT.
* FK (reported_id) → `users` (id), ao excluir: RESTRICT.
* FK (conversation_id) → `conversations` (id), ao excluir: SET NULL.
* FK (parent_report_id) → `reports` (id), ao excluir: SET NULL.
* FK (handled_by) → `staff_users` (id), ao excluir: RESTRICT (padrão).

### report_evidence

Provas anexadas à denúncia: mensagem do chat ou arquivo.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `report_id` | CHAR(36) | Não | — | FK | Referência a `reports.id` |
| `message_id` | CHAR(36) | Sim | NULL | FK | Referência a `messages.id` |
| `file_key` | VARCHAR(255) | Sim | NULL | — | Chave do arquivo no armazenamento |
| `mime_type` | VARCHAR(100) | Sim | NULL | — | Tipo do arquivo (PDF, JPEG ou PNG) |
| `size_bytes` | INT | Sim | NULL | — | Tamanho do arquivo em bytes |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Índice `report_id` (report_id).
* Índice `message_id` (message_id).
* FK (report_id) → `reports` (id), ao excluir: CASCADE.
* FK (message_id) → `messages` (id), ao excluir: RESTRICT.

### account_blocks

Bloqueios de conta aplicados pela equipe e a eventual liberação (RF52).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `user_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `reason` | TEXT | Não | — | — | Motivo |
| `report_id` | CHAR(36) | Sim | NULL | FK | Referência a `reports.id` |
| `applied_by` | CHAR(36) | Não | — | FK | Referência a `staff_users.id` |
| `applied_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora em que o bloqueio foi aplicado |
| `lifted_at` | DATETIME | Sim | NULL | — | Quando o bloqueio foi retirado |
| `lifted_by` | CHAR(36) | Sim | NULL | FK | Referência a `staff_users.id` |
| `lift_reason` | TEXT | Sim | NULL | — | Motivo da liberação |

* Índice `user_id` (user_id, lifted_at).
* Índice `report_id` (report_id).
* Índice `applied_by` (applied_by).
* Índice `lifted_by` (lifted_by).
* FK (user_id) → `users` (id), ao excluir: RESTRICT.
* FK (report_id) → `reports` (id), ao excluir: SET NULL.
* FK (applied_by) → `staff_users` (id), ao excluir: RESTRICT (padrão).
* FK (lifted_by) → `staff_users` (id), ao excluir: RESTRICT (padrão).

### disputes

Disputas abertas sobre um serviço, com prazo de decisão e resultado.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `service_id` | CHAR(36) | Não | — | FK | Referência a `services.id` |
| `opened_by` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `origin` | ENUM('service_completion', 'other') | Não | — | — | Origem da disputa |
| `statement` | TEXT | Não | — | — | Relato inicial |
| `status` | ENUM('open', 'under_review', 'resolved_for_tutor', 'resolved_for_caregiver', 'settled', 'cancelled') | Não | open | — | Situação do registro |
| `opened_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de abertura |
| `decision_due_at` | DATETIME | Sim | NULL | — | Prazo para a equipe decidir |
| `resolved_at` | DATETIME | Sim | NULL | — | Data e hora da decisão |
| `resolved_by` | CHAR(36) | Sim | NULL | FK | Referência a `staff_users.id` |
| `resolution_notes` | TEXT | Sim | NULL | — | Anotações da decisão |

* Índice `service_id` (service_id, status).
* Índice `opened_by` (opened_by).
* Índice `resolved_by` (resolved_by).
* FK (service_id) → `services` (id), ao excluir: RESTRICT.
* FK (opened_by) → `users` (id), ao excluir: RESTRICT (padrão).
* FK (resolved_by) → `staff_users` (id), ao excluir: RESTRICT (padrão).

### dispute_entries

Manifestações, respostas e provas enviadas dentro de uma disputa.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `dispute_id` | CHAR(36) | Não | — | FK | Referência a `disputes.id` |
| `author_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `kind` | ENUM('statement', 'reply', 'evidence') | Não | — | — | Tipo do registro |
| `body` | TEXT | Sim | NULL | — | Texto do conteúdo |
| `file_key` | VARCHAR(255) | Sim | NULL | — | Chave do arquivo no armazenamento |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |

* Índice `dispute_id` (dispute_id).
* Índice `author_id` (author_id).
* FK (dispute_id) → `disputes` (id), ao excluir: CASCADE.
* FK (author_id) → `users` (id), ao excluir: RESTRICT (padrão).

### notifications

Notificações enviadas ao usuário (mensagens, aceite/recusa, avaliações).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `id` | CHAR(36) | Não | uuid() | PK | Identificador único (UUID) |
| `user_id` | CHAR(36) | Não | — | FK | Referência a `users.id` |
| `type_code` | VARCHAR(100) | Não | — | FK | Referência a `notification_types.code` |
| `title` | VARCHAR(255) | Não | — | — | Título |
| `body` | TEXT | Sim | NULL | — | Texto do conteúdo |
| `service_id` | CHAR(36) | Sim | NULL | FK | Referência a `services.id` |
| `conversation_id` | CHAR(36) | Sim | NULL | FK | Referência a `conversations.id` |
| `payload` | JSON | Sim | NULL | — | Dados complementares em JSON |
| `created_at` | DATETIME | Não | CURRENT_TIMESTAMP | — | Data e hora de criação do registro |
| `read_at` | DATETIME | Sim | NULL | — | Quando foi lida |
| `push_sent_at` | DATETIME | Sim | NULL | — | Quando o push foi enviado |

* Índice `user_id` (user_id, created_at).
* Índice `type_code` (type_code).
* Índice `service_id` (service_id).
* Índice `conversation_id` (conversation_id).
* Índice `user_id_2` (user_id, read_at).
* FK (user_id) → `users` (id), ao excluir: CASCADE.
* FK (type_code) → `notification_types` (code), ao excluir: RESTRICT (padrão).
* FK (service_id) → `services` (id), ao excluir: CASCADE.
* FK (conversation_id) → `conversations` (id), ao excluir: CASCADE.

### notification_types

Catálogo de tipos de notificação, marcando quais são essenciais.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `code` | VARCHAR(100) | Não | — | PK | Código interno único |
| `label_pt` | VARCHAR(255) | Não | — | — | Rótulo exibido em português |
| `is_essential` | BOOLEAN (TINYINT(1)) | Não | 1 | — | Notificação essencial (não pode ser desligada) |

### notification_preferences

Preferências do usuário por tipo e canal de notificação. As essenciais não podem ser desligadas.

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `user_id` | CHAR(36) | Não | — | PK, FK | Referência a `users.id` |
| `type_code` | VARCHAR(100) | Não | — | PK, FK | Referência a `notification_types.code` |
| `channel` | ENUM('push', 'email') | Não | push | PK | Canal de envio |
| `enabled` | BOOLEAN (TINYINT(1)) | Não | 1 | — | Indica se está ligado |
| `updated_at` | DATETIME | Não | CURRENT_TIMESTAMP (atualiza sozinho) | — | Data e hora da última alteração |

* Chave primária composta: (user_id, type_code, channel).
* Índice `type_code` (type_code).
* FK (user_id) → `users` (id), ao excluir: CASCADE.
* FK (type_code) → `notification_types` (code), ao excluir: RESTRICT (padrão).
* Trigger `trg_guard_essential_notifications_insert` (BEFORE INSERT).
* Trigger `trg_guard_essential_notifications_update` (BEFORE UPDATE).

### platform_settings

Parâmetros numéricos da plataforma (prazos, limites, raios padrão).

| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |
|:---|:---|:---:|:---|:---:|:---|
| `key` | VARCHAR(100) | Não | — | PK | Nome do parâmetro |
| `value` | DECIMAL(15,2) | Sim | NULL | — | Valor numérico do parâmetro |
| `unit` | VARCHAR(50) | Sim | NULL | — | Unidade do valor |
| `description` | TEXT | Não | — | — | Descrição |
| `updated_at` | DATETIME | Não | CURRENT_TIMESTAMP (atualiza sozinho) | — | Data e hora da última alteração |

## Triggers

Regras que o banco garante sozinho, mesmo se a aplicação falhar.

| Trigger | Quando | Tabela | O que faz |
|:---|:---|:---|:---|
| `trg_address_access_no_delete` | BEFORE DELETE | `address_access_logs` | Bloqueia a operação: "A tabela address_access_logs é imutável (DELETE não permitido)." |
| `trg_address_access_no_update` | BEFORE UPDATE | `address_access_logs` | Bloqueia a operação: "A tabela address_access_logs é imutável (UPDATE não permitido)." |
| `trg_check_caregiver_profile_insert` | BEFORE INSERT | `caregiver_profiles` | Bloqueia a operação: "O perfil de cuidador exige o papel caregiver (RF-02)." |
| `trg_check_caregiver_profile_update` | BEFORE UPDATE | `caregiver_profiles` | Bloqueia a operação: "O perfil de cuidador exige o papel caregiver (RF-02)." |
| `trg_check_caregiver_review_tag` | BEFORE INSERT | `caregiver_review_tags` | Bloqueia a operação: "Marcador não pertence ao escopo caregiver_highlight." |
| `trg_check_caregiver_review` | BEFORE INSERT | `caregiver_reviews` | Bloqueia a operação: "A nota da avaliação vai de 1 a 5 (RF-43)." |
| `trg_messages_touch_conversation` | AFTER INSERT | `messages` | Atualiza `conversations.last_message_at` com a data da nova mensagem. |
| `trg_guard_essential_notifications_insert` | BEFORE INSERT | `notification_preferences` | Bloqueia a operação: "A notificação é essencial e não pode ser desligada (US-097)." |
| `trg_guard_essential_notifications_update` | BEFORE UPDATE | `notification_preferences` | Bloqueia a operação: "A notificação é essencial e não pode ser desligada (US-097)." |
| `trg_check_pet_review_tag` | BEFORE INSERT | `pet_review_tags` | Bloqueia a operação: "Marcador não pertence ao escopo pet_behavior." |
| `trg_check_pet_review` | BEFORE INSERT | `pet_reviews` | Bloqueia a operação: "A nota da avaliação vai de 1 a 5 (RF-44)." |
| `trg_term_acceptances_no_delete` | BEFORE DELETE | `service_term_acceptances` | Bloqueia a operação: "A tabela service_term_acceptances é imutável (DELETE não permitido)." |
| `trg_term_acceptances_no_update` | BEFORE UPDATE | `service_term_acceptances` | Bloqueia a operação: "A tabela service_term_acceptances é imutável (UPDATE não permitido)." |
| `trg_check_service_term_acceptance` | BEFORE INSERT | `service_term_acceptances` | Bloqueia a operação: "O aceite do serviço precisa ser de uma versão do termo de serviço (RF-40)." |
| `trg_services_status_history_insert` | AFTER INSERT | `services` | Grava a mudança de status em `service_status_history`. |
| `trg_services_status_history_update` | AFTER UPDATE | `services` | Grava a mudança de status em `service_status_history`. |
| `trg_check_tutor_review_tag` | BEFORE INSERT | `tutor_review_tags` | Bloqueia a operação: "Marcador não pertence ao escopo tutor_issue." |
| `trg_check_tutor_review` | BEFORE INSERT | `tutor_reviews` | Bloqueia a operação: "A nota da avaliação vai de 1 a 5 (RF-44)." |
| `trg_check_user_term_acceptance` | BEFORE INSERT | `user_term_acceptances` | Bloqueia a operação: "O aceite do cadastro precisa ser de uma versão dos termos de uso (RF-02)." |
| `trg_user_term_acceptances_no_update` | BEFORE UPDATE | `user_term_acceptances` | Bloqueia a operação: "A tabela user_term_acceptances é imutável (UPDATE não permitido)." |
| `trg_user_term_acceptances_no_delete` | BEFORE DELETE | `user_term_acceptances` | Bloqueia a operação: "A tabela user_term_acceptances é imutável (DELETE não permitido)." |
