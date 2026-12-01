SET FOREIGN_KEY_CHECKS = 0;
DROP SCHEMA IF EXISTS `petssiter`;
CREATE SCHEMA `petssiter` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE `petssiter`;

CREATE TABLE `account_blocks` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `reason` TEXT NOT NULL,
  `report_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `applied_by` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `applied_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `lifted_at` DATETIME DEFAULT NULL,
  `lifted_by` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `lift_reason` TEXT DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`, `lifted_at`),
  KEY `report_id` (`report_id`),
  KEY `applied_by` (`applied_by`),
  KEY `lifted_by` (`lifted_by`),
  CONSTRAINT `account_blocks_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `account_blocks_ibfk_2` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE SET NULL,
  CONSTRAINT `account_blocks_ibfk_3` FOREIGN KEY (`applied_by`) REFERENCES `staff_users` (`id`),
  CONSTRAINT `account_blocks_ibfk_4` FOREIGN KEY (`lifted_by`) REFERENCES `staff_users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `address_access_logs` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `owner_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `viewer_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `service_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `address_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `accessed_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `owner_id` (`owner_id`, `accessed_at`),
  KEY `viewer_id` (`viewer_id`),
  KEY `service_id` (`service_id`),
  KEY `address_id` (`address_id`),
  CONSTRAINT `address_access_logs_ibfk_1` FOREIGN KEY (`owner_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `address_access_logs_ibfk_2` FOREIGN KEY (`viewer_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `address_access_logs_ibfk_3` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `address_access_logs_ibfk_4` FOREIGN KEY (`address_id`) REFERENCES `user_addresses` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `badge_requests` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `document_key` VARCHAR(255) NOT NULL,
  `document_filename` VARCHAR(255) NOT NULL,
  `mime_type` VARCHAR(100) NOT NULL,
  `size_bytes` INT NOT NULL,
  `status` ENUM('under_review', 'approved', 'rejected') NOT NULL DEFAULT 'under_review',
  `submitted_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `review_started_at` DATETIME DEFAULT NULL,
  `decided_at` DATETIME DEFAULT NULL,
  `decided_by` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `decision_summary` TEXT DEFAULT NULL,
  `decision_detail` TEXT DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `caregiver_id` (`caregiver_id`, `status`),
  KEY `decided_by` (`decided_by`),
  KEY `status` (`status`, `submitted_at`),
  CONSTRAINT `badge_requests_ibfk_1` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `badge_requests_ibfk_2` FOREIGN KEY (`decided_by`) REFERENCES `staff_users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `banned_cpf_attempts` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `cpf_hash` VARBINARY(255) NOT NULL,
  `contact_attempted` VARCHAR(255) DEFAULT NULL,
  `ip_address` VARCHAR(45) DEFAULT NULL,
  `attempted_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `cpf_hash` (`cpf_hash`),
  CONSTRAINT `banned_cpf_attempts_ibfk_1` FOREIGN KEY (`cpf_hash`) REFERENCES `banned_cpfs` (`cpf_hash`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `banned_cpfs` (
  `cpf_hash` VARBINARY(255) NOT NULL,
  `source_user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `reason` TEXT DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`cpf_hash`),
  KEY `source_user_id` (`source_user_id`),
  CONSTRAINT `banned_cpfs_ibfk_1` FOREIGN KEY (`source_user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `caregiver_profiles` (
  `user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `role` ENUM('tutor', 'caregiver') NOT NULL DEFAULT 'caregiver',
  `about` TEXT DEFAULT NULL,
  `is_active` TINYINT(1) NOT NULL DEFAULT '1',
  `pause_ends_at` DATETIME DEFAULT NULL,
  `accepts_medicated_pets` TINYINT(1) NOT NULL DEFAULT '0',
  `max_simultaneous_pets` SMALLINT DEFAULT NULL,
  `offers_pickup_delivery` TINYINT(1) NOT NULL DEFAULT '0',
  `identity_verified_at` DATETIME DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`user_id`),
  KEY `user_id` (`user_id`, `role`),
  CONSTRAINT `caregiver_profiles_ibfk_1` FOREIGN KEY (`user_id`, `role`) REFERENCES `user_roles` (`user_id`, `role`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `caregiver_review_tags` (
  `review_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `tag_id` SMALLINT NOT NULL,
  PRIMARY KEY (`review_id`, `tag_id`),
  KEY `tag_id` (`tag_id`),
  CONSTRAINT `caregiver_review_tags_ibfk_1` FOREIGN KEY (`review_id`) REFERENCES `caregiver_reviews` (`id`) ON DELETE CASCADE,
  CONSTRAINT `caregiver_review_tags_ibfk_2` FOREIGN KEY (`tag_id`) REFERENCES `review_tags` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `caregiver_reviews` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `service_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `tutor_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `rating` SMALLINT NOT NULL,
  `comment` TEXT DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `service_id` (`service_id`),
  KEY `tutor_id` (`tutor_id`),
  KEY `caregiver_id` (`caregiver_id`, `created_at`, `rating`),
  CONSTRAINT `caregiver_reviews_ibfk_1` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `caregiver_reviews_ibfk_2` FOREIGN KEY (`tutor_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `caregiver_reviews_ibfk_3` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `caregiver_services` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `service_type_id` SMALLINT NOT NULL,
  `price_cents` INT DEFAULT NULL,
  `price_unit` ENUM('hour', 'day') DEFAULT NULL,
  `granularity` ENUM('hour', 'day', 'week') NOT NULL,
  `min_units` SMALLINT DEFAULT NULL,
  `is_active` TINYINT(1) NOT NULL DEFAULT '1',
  PRIMARY KEY (`id`),
  UNIQUE KEY `caregiver_id` (`caregiver_id`, `service_type_id`),
  KEY `service_type_id` (`service_type_id`),
  CONSTRAINT `caregiver_services_ibfk_1` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `caregiver_services_ibfk_2` FOREIGN KEY (`service_type_id`) REFERENCES `service_types` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `caregiver_sizes` (
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `size` ENUM('small', 'medium', 'large') NOT NULL,
  PRIMARY KEY (`caregiver_id`, `size`),
  CONSTRAINT `caregiver_sizes_ibfk_1` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `caregiver_species` (
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `species_id` SMALLINT NOT NULL,
  `experience_description` TEXT DEFAULT NULL,
  PRIMARY KEY (`caregiver_id`, `species_id`),
  KEY `species_id` (`species_id`),
  CONSTRAINT `caregiver_species_ibfk_1` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `caregiver_species_ibfk_2` FOREIGN KEY (`species_id`) REFERENCES `species` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `caregiver_unavailability` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `service_type_id` SMALLINT DEFAULT NULL,
  `starts_at` DATETIME NOT NULL,
  `ends_at` DATETIME NOT NULL,
  `reason` TEXT DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `caregiver_id` (`caregiver_id`, `starts_at`, `ends_at`),
  KEY `service_type_id` (`service_type_id`),
  CONSTRAINT `caregiver_unavailability_ibfk_1` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `caregiver_unavailability_ibfk_2` FOREIGN KEY (`service_type_id`) REFERENCES `service_types` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `caregiver_weekly_availability` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `service_type_id` SMALLINT DEFAULT NULL,
  `weekday` SMALLINT NOT NULL,
  `start_time` TIME DEFAULT NULL,
  `end_time` TIME DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `caregiver_id` (`caregiver_id`, `weekday`),
  KEY `service_type_id` (`service_type_id`),
  CONSTRAINT `caregiver_weekly_availability_ibfk_1` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `caregiver_weekly_availability_ibfk_2` FOREIGN KEY (`service_type_id`) REFERENCES `service_types` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `compat_block_attempts` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `tutor_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `pet_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `restrictions` JSON NOT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `tutor_id` (`tutor_id`),
  KEY `caregiver_id` (`caregiver_id`),
  KEY `pet_id` (`pet_id`),
  CONSTRAINT `compat_block_attempts_ibfk_1` FOREIGN KEY (`tutor_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `compat_block_attempts_ibfk_2` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `compat_block_attempts_ibfk_3` FOREIGN KEY (`pet_id`) REFERENCES `pets` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `conversations` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `tutor_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `last_message_at` DATETIME DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `tutor_id` (`tutor_id`, `caregiver_id`),
  KEY `caregiver_id` (`caregiver_id`),
  CONSTRAINT `conversations_ibfk_1` FOREIGN KEY (`tutor_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `conversations_ibfk_2` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `data_deletion_requests` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `status` ENUM('pending', 'completed', 'cancelled') NOT NULL DEFAULT 'pending',
  `requested_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `due_at` DATETIME DEFAULT NULL,
  `completed_at` DATETIME DEFAULT NULL,
  `retained_note` TEXT DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `status` (`status`, `due_at`),
  CONSTRAINT `data_deletion_requests_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `dispute_entries` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `dispute_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `author_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `kind` ENUM('statement', 'reply', 'evidence') NOT NULL,
  `body` TEXT DEFAULT NULL,
  `file_key` VARCHAR(255) DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `dispute_id` (`dispute_id`),
  KEY `author_id` (`author_id`),
  CONSTRAINT `dispute_entries_ibfk_1` FOREIGN KEY (`dispute_id`) REFERENCES `disputes` (`id`) ON DELETE CASCADE,
  CONSTRAINT `dispute_entries_ibfk_2` FOREIGN KEY (`author_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `disputes` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `service_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `opened_by` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `origin` ENUM('service_completion', 'other') NOT NULL,
  `statement` TEXT NOT NULL,
  `status` ENUM('open', 'under_review', 'resolved_for_tutor', 'resolved_for_caregiver', 'settled', 'cancelled') NOT NULL DEFAULT 'open',
  `opened_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `decision_due_at` DATETIME DEFAULT NULL,
  `resolved_at` DATETIME DEFAULT NULL,
  `resolved_by` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `resolution_notes` TEXT DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `service_id` (`service_id`, `status`),
  KEY `opened_by` (`opened_by`),
  KEY `resolved_by` (`resolved_by`),
  CONSTRAINT `disputes_ibfk_1` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `disputes_ibfk_2` FOREIGN KEY (`opened_by`) REFERENCES `users` (`id`),
  CONSTRAINT `disputes_ibfk_4` FOREIGN KEY (`resolved_by`) REFERENCES `staff_users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `favorite_caregivers` (
  `tutor_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`tutor_id`, `caregiver_id`),
  KEY `caregiver_id` (`caregiver_id`),
  CONSTRAINT `favorite_caregivers_ibfk_1` FOREIGN KEY (`tutor_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `favorite_caregivers_ibfk_2` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `messages` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `conversation_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `sender_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `kind` ENUM('text', 'photo', 'service_request') NOT NULL DEFAULT 'text',
  `body_encrypted` BLOB DEFAULT NULL,
  `photo_url` VARCHAR(500) DEFAULT NULL,
  `service_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `client_message_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `sent_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `delivered_at` DATETIME DEFAULT NULL,
  `read_at` DATETIME DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_messages_client_id` (`conversation_id`, `sender_id`, `client_message_id`),
  KEY `sender_id` (`sender_id`),
  KEY `service_id` (`service_id`),
  KEY `conversation_id` (`conversation_id`, `sent_at`),
  CONSTRAINT `messages_ibfk_1` FOREIGN KEY (`conversation_id`) REFERENCES `conversations` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `messages_ibfk_2` FOREIGN KEY (`sender_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `messages_ibfk_3` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `notification_preferences` (
  `user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `type_code` VARCHAR(100) NOT NULL,
  `channel` ENUM('push', 'email') NOT NULL DEFAULT 'push',
  `enabled` TINYINT(1) NOT NULL DEFAULT '1',
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`user_id`, `type_code`, `channel`),
  KEY `type_code` (`type_code`),
  CONSTRAINT `notification_preferences_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `notification_preferences_ibfk_2` FOREIGN KEY (`type_code`) REFERENCES `notification_types` (`code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `notification_types` (
  `code` VARCHAR(100) NOT NULL,
  `label_pt` VARCHAR(255) NOT NULL,
  `is_essential` TINYINT(1) NOT NULL DEFAULT '1',
  PRIMARY KEY (`code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `notifications` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `type_code` VARCHAR(100) NOT NULL,
  `title` VARCHAR(255) NOT NULL,
  `body` TEXT DEFAULT NULL,
  `service_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `conversation_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `payload` JSON DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `read_at` DATETIME DEFAULT NULL,
  `push_sent_at` DATETIME DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`, `created_at`),
  KEY `type_code` (`type_code`),
  KEY `service_id` (`service_id`),
  KEY `conversation_id` (`conversation_id`),
  KEY `user_id_2` (`user_id`, `read_at`),
  CONSTRAINT `notifications_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `notifications_ibfk_2` FOREIGN KEY (`type_code`) REFERENCES `notification_types` (`code`),
  CONSTRAINT `notifications_ibfk_3` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`) ON DELETE CASCADE,
  CONSTRAINT `notifications_ibfk_4` FOREIGN KEY (`conversation_id`) REFERENCES `conversations` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `pet_allergies` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `pet_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `description` VARCHAR(500) NOT NULL,
  `position` SMALLINT NOT NULL DEFAULT '0',
  PRIMARY KEY (`id`),
  KEY `pet_id` (`pet_id`),
  CONSTRAINT `pet_allergies_ibfk_1` FOREIGN KEY (`pet_id`) REFERENCES `pets` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `pet_medications` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `pet_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `description` VARCHAR(500) NOT NULL,
  `position` SMALLINT NOT NULL DEFAULT '0',
  PRIMARY KEY (`id`),
  KEY `pet_id` (`pet_id`),
  CONSTRAINT `pet_medications_ibfk_1` FOREIGN KEY (`pet_id`) REFERENCES `pets` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `pet_review_tags` (
  `review_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `tag_id` SMALLINT NOT NULL,
  PRIMARY KEY (`review_id`, `tag_id`),
  KEY `tag_id` (`tag_id`),
  CONSTRAINT `pet_review_tags_ibfk_1` FOREIGN KEY (`review_id`) REFERENCES `pet_reviews` (`id`) ON DELETE CASCADE,
  CONSTRAINT `pet_review_tags_ibfk_2` FOREIGN KEY (`tag_id`) REFERENCES `review_tags` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `pet_reviews` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `service_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `pet_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `rating` SMALLINT NOT NULL,
  `comment` TEXT DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `service_id` (`service_id`, `pet_id`),
  KEY `caregiver_id` (`caregiver_id`, `created_at`),
  CONSTRAINT `pet_reviews_ibfk_1` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE RESTRICT,
  CONSTRAINT `pet_reviews_ibfk_2` FOREIGN KEY (`service_id`, `pet_id`) REFERENCES `service_pets` (`service_id`, `pet_id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `pet_temperaments` (
  `pet_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `temperament` ENUM('fearful', 'aggressive', 'docile', 'playful', 'agitated') NOT NULL,
  PRIMARY KEY (`pet_id`, `temperament`),
  CONSTRAINT `pet_temperaments_ibfk_1` FOREIGN KEY (`pet_id`) REFERENCES `pets` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `pets` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `tutor_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `name` VARCHAR(255) NOT NULL,
  `photo_url` VARCHAR(500) DEFAULT NULL,
  `birth_date` DATE NOT NULL,
  `is_birth_date_estimated` TINYINT(1) NOT NULL DEFAULT '0',
  `species_id` SMALLINT NOT NULL,
  `breed` VARCHAR(255) DEFAULT NULL,
  `size` ENUM('small', 'medium', 'large') NOT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `deceased_at` DATETIME DEFAULT NULL,
  `deleted_at` DATETIME DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tutor_id` (`tutor_id`, `deleted_at`),
  KEY `species_id` (`species_id`),
  CONSTRAINT `pets_ibfk_1` FOREIGN KEY (`tutor_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `pets_ibfk_2` FOREIGN KEY (`species_id`) REFERENCES `species` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `platform_settings` (
  `key` VARCHAR(100) NOT NULL,
  `value` DECIMAL(15,2) DEFAULT NULL,
  `unit` VARCHAR(50) DEFAULT NULL,
  `description` TEXT NOT NULL,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`key`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `push_devices` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `platform` ENUM('ios', 'android', 'web') NOT NULL,
  `token` VARCHAR(500) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `enabled` TINYINT(1) NOT NULL DEFAULT '1',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `last_seen_at` DATETIME DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `token` (`token`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `push_devices_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `report_evidence` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `report_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `message_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `file_key` VARCHAR(255) DEFAULT NULL,
  `mime_type` VARCHAR(100) DEFAULT NULL,
  `size_bytes` INT DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `report_id` (`report_id`),
  KEY `message_id` (`message_id`),
  CONSTRAINT `report_evidence_ibfk_1` FOREIGN KEY (`report_id`) REFERENCES `reports` (`id`) ON DELETE CASCADE,
  CONSTRAINT `report_evidence_ibfk_2` FOREIGN KEY (`message_id`) REFERENCES `messages` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `reports` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `protocol` VARCHAR(50) NOT NULL,
  `reporter_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `reported_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `conversation_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `parent_report_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `reason` ENUM('threat_or_abuse', 'pet_at_risk', 'scam_or_fraud', 'inappropriate_content', 'spam', 'other') NOT NULL,
  `description` TEXT NOT NULL,
  `status` ENUM('under_review', 'upheld', 'dismissed') NOT NULL DEFAULT 'under_review',
  `handled_by` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `handled_at` DATETIME DEFAULT NULL,
  `resolution_notes` TEXT DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `protocol` (`protocol`),
  KEY `reporter_id` (`reporter_id`),
  KEY `reported_id` (`reported_id`, `status`),
  KEY `conversation_id` (`conversation_id`),
  KEY `parent_report_id` (`parent_report_id`),
  KEY `handled_by` (`handled_by`),
  KEY `status` (`status`, `created_at`),
  CONSTRAINT `reports_ibfk_1` FOREIGN KEY (`reporter_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `reports_ibfk_2` FOREIGN KEY (`reported_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `reports_ibfk_3` FOREIGN KEY (`conversation_id`) REFERENCES `conversations` (`id`) ON DELETE SET NULL,
  CONSTRAINT `reports_ibfk_4` FOREIGN KEY (`parent_report_id`) REFERENCES `reports` (`id`) ON DELETE SET NULL,
  CONSTRAINT `reports_ibfk_5` FOREIGN KEY (`handled_by`) REFERENCES `staff_users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `review_tags` (
  `id` SMALLINT NOT NULL AUTO_INCREMENT,
  `scope` ENUM('caregiver_highlight', 'tutor_issue', 'pet_behavior') NOT NULL,
  `code` VARCHAR(100) NOT NULL,
  `label_pt` VARCHAR(255) NOT NULL,
  `requires_text` TINYINT(1) NOT NULL DEFAULT '0',
  `sort_order` SMALLINT NOT NULL DEFAULT '0',
  `active` TINYINT(1) NOT NULL DEFAULT '1',
  PRIMARY KEY (`id`),
  UNIQUE KEY `scope` (`scope`, `code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `service_pet_reports` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `service_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `feeding_notes` TEXT DEFAULT NULL,
  `behavior_notes` TEXT DEFAULT NULL,
  `medication_notes` TEXT DEFAULT NULL,
  `photo_url` VARCHAR(500) DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `service_id` (`service_id`),
  KEY `caregiver_id` (`caregiver_id`),
  CONSTRAINT `service_pet_reports_ibfk_1` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `service_pet_reports_ibfk_2` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `service_pets` (
  `service_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `pet_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `pet_snapshot` JSON NOT NULL,
  PRIMARY KEY (`service_id`, `pet_id`),
  KEY `pet_id` (`pet_id`),
  CONSTRAINT `service_pets_ibfk_1` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`) ON DELETE CASCADE,
  CONSTRAINT `service_pets_ibfk_2` FOREIGN KEY (`pet_id`) REFERENCES `pets` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `service_status_history` (
  `id` BIGINT NOT NULL AUTO_INCREMENT,
  `service_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `from_status` ENUM('pending', 'accepted', 'refused', 'cancelled', 'expired', 'confirmed', 'in_progress', 'completed') DEFAULT NULL,
  `to_status` ENUM('pending', 'accepted', 'refused', 'cancelled', 'expired', 'confirmed', 'in_progress', 'completed') NOT NULL,
  `actor_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `service_id` (`service_id`, `created_at`),
  KEY `actor_id` (`actor_id`),
  CONSTRAINT `service_status_history_ibfk_1` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`) ON DELETE CASCADE,
  CONSTRAINT `service_status_history_ibfk_2` FOREIGN KEY (`actor_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `service_term_acceptances` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `service_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `party` ENUM('tutor', 'caregiver') NOT NULL,
  `terms_version_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `read_completed_at` DATETIME NOT NULL,
  `accepted_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `ip_address` VARCHAR(45) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `service_id` (`service_id`, `party`),
  KEY `user_id` (`user_id`),
  KEY `terms_version_id` (`terms_version_id`),
  CONSTRAINT `service_term_acceptances_ibfk_1` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `service_term_acceptances_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `service_term_acceptances_ibfk_3` FOREIGN KEY (`terms_version_id`) REFERENCES `terms_versions` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `service_types` (
  `id` SMALLINT NOT NULL AUTO_INCREMENT,
  `code` VARCHAR(100) NOT NULL,
  `name_pt` VARCHAR(255) NOT NULL,
  `description` TEXT DEFAULT NULL,
  `default_granularity` ENUM('hour', 'day', 'week') NOT NULL,
  `active` TINYINT(1) NOT NULL DEFAULT '1',
  `sort_order` SMALLINT NOT NULL DEFAULT '0',
  PRIMARY KEY (`id`),
  UNIQUE KEY `code` (`code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `services` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `tutor_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `conversation_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `service_type_id` SMALLINT NOT NULL,
  `status` ENUM('pending', 'accepted', 'refused', 'cancelled', 'expired', 'confirmed', 'in_progress', 'completed') NOT NULL DEFAULT 'pending',
  `request_origin` ENUM('tutor', 'caregiver') NOT NULL DEFAULT 'tutor',
  `start_at` DATETIME NOT NULL,
  `end_at` DATETIME NOT NULL,
  `duration_minutes` SMALLINT DEFAULT NULL,
  `daily_start_time` TIME DEFAULT NULL,
  `price_unit` ENUM('hour', 'day') DEFAULT NULL,
  `unit_price_cents` INT DEFAULT NULL,
  `units` SMALLINT DEFAULT NULL,
  `pickup_mode` ENUM('caregiver_pickup', 'tutor_dropoff') NOT NULL DEFAULT 'tutor_dropoff',
  `total_amount_cents` INT DEFAULT NULL,
  `expires_at` DATETIME DEFAULT NULL,
  `accepted_at` DATETIME DEFAULT NULL,
  `refused_at` DATETIME DEFAULT NULL,
  `refusal_reason_code` ENUM('schedule_full', 'pet_incompatible', 'other') DEFAULT NULL,
  `refusal_note` TEXT DEFAULT NULL,
  `cancelled_at` DATETIME DEFAULT NULL,
  `cancelled_by` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `cancellation_origin` ENUM('tutor', 'caregiver', 'platform') DEFAULT NULL,
  `cancellation_reason_code` ENUM('trip_postponed', 'found_other_caregiver', 'other') DEFAULT NULL,
  `cancellation_reason` TEXT DEFAULT NULL,
  `confirmed_at` DATETIME DEFAULT NULL,
  `pet_received_at` DATETIME DEFAULT NULL,
  `pet_returned_at` DATETIME DEFAULT NULL,
  `caregiver_completed_at` DATETIME DEFAULT NULL,
  `tutor_completed_at` DATETIME DEFAULT NULL,
  `completed_at` DATETIME DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `tutor_id` (`tutor_id`, `status`, `start_at`),
  KEY `caregiver_id` (`caregiver_id`, `status`, `start_at`),
  KEY `conversation_id` (`conversation_id`),
  KEY `service_type_id` (`service_type_id`),
  KEY `cancelled_by` (`cancelled_by`),
  KEY `status` (`status`, `expires_at`),
  CONSTRAINT `services_ibfk_1` FOREIGN KEY (`tutor_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `services_ibfk_2` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE RESTRICT,
  CONSTRAINT `services_ibfk_3` FOREIGN KEY (`conversation_id`) REFERENCES `conversations` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `services_ibfk_4` FOREIGN KEY (`service_type_id`) REFERENCES `service_types` (`id`),
  CONSTRAINT `services_ibfk_5` FOREIGN KEY (`cancelled_by`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `species` (
  `id` SMALLINT NOT NULL AUTO_INCREMENT,
  `code` VARCHAR(100) NOT NULL,
  `name_pt` VARCHAR(255) NOT NULL,
  `active` TINYINT(1) NOT NULL DEFAULT '1',
  PRIMARY KEY (`id`),
  UNIQUE KEY `code` (`code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `staff_users` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `name` VARCHAR(255) NOT NULL,
  `email` VARCHAR(255) NOT NULL,
  `role` ENUM('analyst', 'support', 'admin') NOT NULL DEFAULT 'analyst',
  `active` TINYINT(1) NOT NULL DEFAULT '1',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `terms_sections` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `terms_version_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `position` SMALLINT NOT NULL,
  `title` VARCHAR(255) NOT NULL,
  `body` TEXT NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `terms_version_id` (`terms_version_id`, `position`),
  CONSTRAINT `terms_sections_ibfk_1` FOREIGN KEY (`terms_version_id`) REFERENCES `terms_versions` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `terms_versions` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `kind` ENUM('terms_of_use', 'service') NOT NULL DEFAULT 'service',
  `version_label` VARCHAR(100) NOT NULL,
  `published_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `is_current` TINYINT(1) NOT NULL DEFAULT '0',
  PRIMARY KEY (`id`),
  UNIQUE KEY `kind` (`kind`, `version_label`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `tutor_review_tags` (
  `review_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `tag_id` SMALLINT NOT NULL,
  `free_text` TEXT DEFAULT NULL,
  PRIMARY KEY (`review_id`, `tag_id`),
  KEY `tag_id` (`tag_id`),
  CONSTRAINT `tutor_review_tags_ibfk_1` FOREIGN KEY (`review_id`) REFERENCES `tutor_reviews` (`id`) ON DELETE CASCADE,
  CONSTRAINT `tutor_review_tags_ibfk_2` FOREIGN KEY (`tag_id`) REFERENCES `review_tags` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `tutor_reviews` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `service_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `caregiver_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `tutor_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `rating` SMALLINT NOT NULL,
  `comment` TEXT DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `service_id` (`service_id`),
  KEY `caregiver_id` (`caregiver_id`),
  KEY `tutor_id` (`tutor_id`, `created_at`, `rating`),
  CONSTRAINT `tutor_reviews_ibfk_1` FOREIGN KEY (`service_id`) REFERENCES `services` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `tutor_reviews_ibfk_2` FOREIGN KEY (`caregiver_id`) REFERENCES `caregiver_profiles` (`user_id`) ON DELETE RESTRICT,
  CONSTRAINT `tutor_reviews_ibfk_3` FOREIGN KEY (`tutor_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `user_addresses` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `postal_code_encrypted` BLOB NOT NULL,
  `street_encrypted` BLOB NOT NULL,
  `number_encrypted` BLOB NOT NULL,
  `complement_encrypted` BLOB DEFAULT NULL,
  `neighborhood` VARCHAR(255) NOT NULL,
  `city` VARCHAR(255) NOT NULL,
  `state` CHAR(2) NOT NULL,
  `latitude` DECIMAL(9,6) NOT NULL,
  `longitude` DECIMAL(9,6) NOT NULL,
  `is_reference` TINYINT(1) NOT NULL DEFAULT '0',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `deleted_at` DATETIME DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`, `deleted_at`),
  KEY `latitude` (`latitude`, `longitude`),
  CONSTRAINT `user_addresses_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `user_blocks` (
  `blocker_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `blocked_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`blocker_id`, `blocked_id`),
  KEY `blocked_id` (`blocked_id`),
  CONSTRAINT `user_blocks_ibfk_1` FOREIGN KEY (`blocker_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `user_blocks_ibfk_2` FOREIGN KEY (`blocked_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `user_roles` (
  `user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `role` ENUM('tutor', 'caregiver') NOT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`user_id`, `role`),
  CONSTRAINT `user_roles_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `user_sessions` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `refresh_token_hash` VARBINARY(255) NOT NULL,
  `device_label` VARCHAR(255) DEFAULT NULL,
  `user_agent` TEXT DEFAULT NULL,
  `ip_address` VARCHAR(45) DEFAULT NULL,
  `location_label` VARCHAR(255) DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `last_seen_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `expires_at` DATETIME NOT NULL,
  `revoked_at` DATETIME DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `refresh_token_hash` (`refresh_token_hash`),
  KEY `user_id` (`user_id`, `revoked_at`, `expires_at`),
  CONSTRAINT `user_sessions_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `users` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `name` VARCHAR(255) NOT NULL,
  `email` VARCHAR(255) DEFAULT NULL,
  `phone` VARCHAR(50) NOT NULL,
  `password_hash` VARCHAR(255) NOT NULL,
  `cpf_encrypted` BLOB NOT NULL,
  `cpf_hash` VARBINARY(255) NOT NULL,
  `cpf_last_digits` VARCHAR(4) NOT NULL,
  `photo_url` VARCHAR(500) DEFAULT NULL,
  `avatar_key` VARCHAR(100) DEFAULT NULL,
  `status` ENUM('active', 'blocked', 'deleted') NOT NULL DEFAULT 'active',
  `active_role` ENUM('tutor', 'caregiver') DEFAULT NULL,
  `onboarding_completed` TINYINT(1) NOT NULL DEFAULT '0',
  `default_search_radius_km` DECIMAL(4,1) DEFAULT NULL,
  `last_active_at` DATETIME DEFAULT NULL,
  `email_verified_at` DATETIME DEFAULT NULL,
  `phone_verified_at` DATETIME DEFAULT NULL,
  `password_changed_at` DATETIME DEFAULT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `deleted_at` DATETIME DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `cpf_hash` (`cpf_hash`),
  UNIQUE KEY `email` (`email`),
  UNIQUE KEY `phone` (`phone`),
  KEY `id` (`id`, `active_role`),
  CONSTRAINT `users_ibfk_1` FOREIGN KEY (`id`, `active_role`) REFERENCES `user_roles` (`user_id`, `role`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `verification_codes` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `purpose` ENUM('password_reset', 'password_change', 'contact_change') NOT NULL,
  `channel` ENUM('email', 'sms') NOT NULL,
  `destination` VARCHAR(255) NOT NULL,
  `code_hash` VARBINARY(255) NOT NULL,
  `attempts` SMALLINT NOT NULL DEFAULT '0',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `expires_at` DATETIME NOT NULL,
  `consumed_at` DATETIME DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`, `purpose`, `consumed_at`),
  CONSTRAINT `verification_codes_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `user_term_acceptances` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `user_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `terms_version_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `accepted_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `ip_address` VARCHAR(45) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_id` (`user_id`, `terms_version_id`),
  KEY `terms_version_id` (`terms_version_id`),
  CONSTRAINT `user_term_acceptances_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `user_term_acceptances_ibfk_2` FOREIGN KEY (`terms_version_id`) REFERENCES `terms_versions` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE TABLE `search_alerts` (
  `id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL DEFAULT (uuid()),
  `tutor_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `pet_id` CHAR(36) CHARACTER SET ascii COLLATE ascii_bin DEFAULT NULL,
  `species_id` SMALLINT NOT NULL,
  `service_type_id` SMALLINT DEFAULT NULL,
  `latitude` DECIMAL(9,6) NOT NULL,
  `longitude` DECIMAL(9,6) NOT NULL,
  `radius_km` DECIMAL(4,1) NOT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `notified_at` DATETIME DEFAULT NULL,
  `cancelled_at` DATETIME DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `tutor_id` (`tutor_id`),
  KEY `pet_id` (`pet_id`),
  KEY `species_id` (`species_id`, `cancelled_at`, `notified_at`),
  KEY `service_type_id` (`service_type_id`),
  CONSTRAINT `search_alerts_ibfk_1` FOREIGN KEY (`tutor_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `search_alerts_ibfk_2` FOREIGN KEY (`pet_id`) REFERENCES `pets` (`id`) ON DELETE CASCADE,
  CONSTRAINT `search_alerts_ibfk_3` FOREIGN KEY (`species_id`) REFERENCES `species` (`id`),
  CONSTRAINT `search_alerts_ibfk_4` FOREIGN KEY (`service_type_id`) REFERENCES `service_types` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

SET FOREIGN_KEY_CHECKS = 1;

DELIMITER $$
CREATE
TRIGGER `petssiter`.`trg_address_access_no_delete`
BEFORE DELETE ON `petssiter`.`address_access_logs`
FOR EACH ROW
BEGIN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'A tabela address_access_logs é imutável (DELETE não permitido).';
END$$

CREATE
TRIGGER `petssiter`.`trg_address_access_no_update`
BEFORE UPDATE ON `petssiter`.`address_access_logs`
FOR EACH ROW
BEGIN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'A tabela address_access_logs é imutável (UPDATE não permitido).';
END$$

CREATE
TRIGGER `petssiter`.`trg_check_caregiver_profile_insert`
BEFORE INSERT ON `petssiter`.`caregiver_profiles`
FOR EACH ROW
BEGIN
    IF NEW.role <> 'caregiver' THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'O perfil de cuidador exige o papel caregiver (RF-02).';
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_check_caregiver_profile_update`
BEFORE UPDATE ON `petssiter`.`caregiver_profiles`
FOR EACH ROW
BEGIN
    IF NEW.role <> 'caregiver' THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'O perfil de cuidador exige o papel caregiver (RF-02).';
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_check_caregiver_review_tag`
BEFORE INSERT ON `petssiter`.`caregiver_review_tags`
FOR EACH ROW
BEGIN
    DECLARE tag_scope VARCHAR(50);
    SELECT scope INTO tag_scope FROM review_tags WHERE id = NEW.tag_id;
    IF tag_scope != 'caregiver_highlight' THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Marcador não pertence ao escopo caregiver_highlight.';
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_check_caregiver_review`
BEFORE INSERT ON `petssiter`.`caregiver_reviews`
FOR EACH ROW
BEGIN
    IF NEW.rating NOT BETWEEN 1 AND 5 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'A nota da avaliação vai de 1 a 5 (RF-43).';
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_messages_touch_conversation`
AFTER INSERT ON `petssiter`.`messages`
FOR EACH ROW
BEGIN
    UPDATE conversations SET last_message_at = NEW.sent_at
    WHERE id = NEW.conversation_id AND (last_message_at IS NULL OR last_message_at < NEW.sent_at);
END$$

CREATE
TRIGGER `petssiter`.`trg_guard_essential_notifications_insert`
BEFORE INSERT ON `petssiter`.`notification_preferences`
FOR EACH ROW
BEGIN
    DECLARE is_ess BOOLEAN;
    SELECT is_essential INTO is_ess FROM notification_types WHERE code = NEW.type_code;
    IF NOT NEW.enabled AND is_ess THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'A notificação é essencial e não pode ser desligada (US-097).';
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_guard_essential_notifications_update`
BEFORE UPDATE ON `petssiter`.`notification_preferences`
FOR EACH ROW
BEGIN
    DECLARE is_ess BOOLEAN;
    SELECT is_essential INTO is_ess FROM notification_types WHERE code = NEW.type_code;
    IF NOT NEW.enabled AND is_ess THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'A notificação é essencial e não pode ser desligada (US-097).';
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_check_pet_review_tag`
BEFORE INSERT ON `petssiter`.`pet_review_tags`
FOR EACH ROW
BEGIN
    DECLARE tag_scope VARCHAR(50);
    SELECT scope INTO tag_scope FROM review_tags WHERE id = NEW.tag_id;
    IF tag_scope != 'pet_behavior' THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Marcador não pertence ao escopo pet_behavior.';
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_check_pet_review`
BEFORE INSERT ON `petssiter`.`pet_reviews`
FOR EACH ROW
BEGIN
    IF NEW.rating NOT BETWEEN 1 AND 5 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'A nota da avaliação vai de 1 a 5 (RF-44).';
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_term_acceptances_no_delete`
BEFORE DELETE ON `petssiter`.`service_term_acceptances`
FOR EACH ROW
BEGIN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'A tabela service_term_acceptances é imutável (DELETE não permitido).';
END$$

CREATE
TRIGGER `petssiter`.`trg_term_acceptances_no_update`
BEFORE UPDATE ON `petssiter`.`service_term_acceptances`
FOR EACH ROW
BEGIN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'A tabela service_term_acceptances é imutável (UPDATE não permitido).';
END$$

CREATE
TRIGGER `petssiter`.`trg_check_service_term_acceptance`
BEFORE INSERT ON `petssiter`.`service_term_acceptances`
FOR EACH ROW
BEGIN
    IF (SELECT kind FROM terms_versions WHERE id = NEW.terms_version_id) <> 'service' THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'O aceite do serviço precisa ser de uma versão do termo de serviço (RF-40).';
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_services_status_history_insert`
AFTER INSERT ON `petssiter`.`services`
FOR EACH ROW
BEGIN
    -- No MySQL usamos variável de sessão "@app_user_id" definida pelo backend na hora da query
    INSERT INTO service_status_history (service_id, from_status, to_status, actor_id)
    VALUES (NEW.id, NULL, NEW.status, @app_user_id);
END$$

CREATE
TRIGGER `petssiter`.`trg_services_status_history_update`
AFTER UPDATE ON `petssiter`.`services`
FOR EACH ROW
BEGIN
    IF NEW.status != OLD.status THEN
        INSERT INTO service_status_history (service_id, from_status, to_status, actor_id)
        VALUES (NEW.id, OLD.status, NEW.status, @app_user_id);
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_check_tutor_review_tag`
BEFORE INSERT ON `petssiter`.`tutor_review_tags`
FOR EACH ROW
BEGIN
    DECLARE tag_scope VARCHAR(50);
    DECLARE needs_text BOOLEAN;
   
    SELECT scope, requires_text INTO tag_scope, needs_text
    FROM review_tags WHERE id = NEW.tag_id;
   
    IF tag_scope != 'tutor_issue' THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Marcador não pertence ao escopo tutor_issue.';
    END IF;
   
    IF needs_text AND (NEW.free_text IS NULL OR TRIM(NEW.free_text) = '') THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'O marcador "outro" exige descrição (RF-45).';
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_check_tutor_review`
BEFORE INSERT ON `petssiter`.`tutor_reviews`
FOR EACH ROW
BEGIN
    IF NEW.rating NOT BETWEEN 1 AND 5 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'A nota da avaliação vai de 1 a 5 (RF-44).';
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_check_user_term_acceptance`
BEFORE INSERT ON `petssiter`.`user_term_acceptances`
FOR EACH ROW
BEGIN
    IF (SELECT kind FROM terms_versions WHERE id = NEW.terms_version_id) <> 'terms_of_use' THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'O aceite do cadastro precisa ser de uma versão dos termos de uso (RF-02).';
    END IF;
END$$

CREATE
TRIGGER `petssiter`.`trg_user_term_acceptances_no_update`
BEFORE UPDATE ON `petssiter`.`user_term_acceptances`
FOR EACH ROW
BEGIN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'A tabela user_term_acceptances é imutável (UPDATE não permitido).';
END$$

CREATE
TRIGGER `petssiter`.`trg_user_term_acceptances_no_delete`
BEFORE DELETE ON `petssiter`.`user_term_acceptances`
FOR EACH ROW
BEGIN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'A tabela user_term_acceptances é imutável (DELETE não permitido).';
END$$

DELIMITER ;
