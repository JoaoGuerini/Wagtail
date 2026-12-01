# ADR 0003: MySQL 8+ (InnoDB) com 21 triggers para regras críticas e auditoria

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · Decisões de Arquitetura.

| Campo | Valor |
|---|---|
| Status | Aceita |
| Data da decisão | 2026-10 / 2026-11 (Milestone 2 / 3) |
| Data do registro | 2026-12-01 |
| Decisor | Equipe Wagtail |

## Contexto

O **Wagtail** possui invariantes críticas de domínio, conformidade LGPD e auditoria jurídica que não devem depender apenas da camada de interface ou aplicação, tais como: imutabilidade de aceites de termos e logs de endereço, faixa de notas de avaliação, escopo de tags, proteção contra desativação de notificações essenciais e histórico automático de transições de status de serviços.

## Decisão

Adotar **MySQL 8+** (engine `InnoDB`, charset `utf8mb4` / `utf8mb4_0900_ai_ci`) como SGBD relacional do esquema `petssiter` com **21 triggers** dedicadas à proteção de invariantes críticas (`RNF-04`):

* Bloqueio de `UPDATE` e `DELETE` em `address_access_logs`, `service_term_acceptances` e `user_term_acceptances`.
* Validação de `kind = 'service'` / `kind = 'terms_of_use'` nos aceites de termos.
* Validação de papel `'caregiver'` em `caregiver_profiles`.
* Validação de notas (`1` a `5`) e escopos em `caregiver_reviews`, `tutor_reviews`, `pet_reviews` e `*_review_tags` (incluindo `free_text` obrigatório quando `requires_text = 1`).
* Bloqueio de desativação (`enabled = 0`) de tipos essenciais (`is_essential = 1`) em `notification_preferences`.
* Gravação automática em `service_status_history` (com `@app_user_id`) e atualização de `conversations.last_message_at`.

## Alternativas consideradas

| Alternativa | Situação e motivo |
|---|---|
| Validar todas as regras apenas na futura API/aplicação | Rejeitada: permite que scripts externos ou falhas de serviço violem imutabilidade jurídica e histórico. |
| Garantir integridade e auditoria no SGBD via FKs + 21 triggers | Adotada: assegura consistência independente da camada cliente (`RNF-04`). |

## Consequências

* **Positivas:** garantias verificáveis diretamente no esquema DDL; rastreio direto entre OCL (`05-modelagem/ocl/README.md`) e triggers SQL.
* **Negativas:** exige que a futura camada de aplicação defina a variável de sessão `@app_user_id` antes de alterações em `services` para preencher `service_status_history.actor_id`.

## Evidências no repositório

* Definições de tabelas e triggers em [06-banco-de-dados/schema.sql](../06-banco-de-dados/schema.sql).
* Detalhamento completo em [06-banco-de-dados/dicionario-de-dados.md](../06-banco-de-dados/dicionario-de-dados.md#triggers-e-regras-garantidas-pelo-banco).
* Mapeamento OCL em [05-modelagem/ocl/README.md](../05-modelagem/ocl/README.md).

## Veja também

* [Índice de ADRs](README.md)
* [ADR 0004 — Privacidade e LGPD](0004-privacidade-lgpd-criptografia-e-auditoria.md)
