# Diagramas de Estados — Wagtail (Petsitter de Bairro)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestone 2.

Este documento descreve as máquinas de estado das entidades com coluna `status` em [schema.sql](../../06-banco-de-dados/schema.sql), com destaque para o ciclo de vida do serviço (`services.status`).

---

## 1. Máquina de Estados do Serviço (`services.status`)

Valores possíveis em `schema.sql`: `pending`, `accepted`, `refused`, `cancelled`, `expired`, `confirmed`, `in_progress`, `completed` (sem estados financeiros no aplicativo — o pagamento é combinado diretamente no chat após a confirmação).

![Diagrama de Estados do Serviço — UML](../../img/diagrama_estados_servico.png)

### Transições válidas e auditoria automática

Toda inserção ou alteração de `services.status` dispara as triggers `trg_services_status_history_insert` e `trg_services_status_history_update`, registrando `from_status`, `to_status` e `actor_id` (via `@app_user_id`) na tabela `service_status_history`.

| Origem | Destino | Gatilho / Regra associada |
|---|---|---|
| *(início)* | `pending` | Tutor envia solicitação formal de serviço pelo chat (`RF-36`). |
| `pending` | `accepted` | Cuidador aceita a solicitação (`RF-37`). |
| `pending` | `refused` | Cuidador recusa informando `refusal_reason_code` (`RF-37`). |
| `pending` | `expired` | Prazo `expires_at` vence sem resposta do cuidador. |
| `pending` | `cancelled` | Tutor cancela a solicitação antes do aceite (`RF-39`). |
| `accepted` | `confirmed` | Tutor e cuidador concluem leitura (`read_completed_at`) e aceitam os termos de serviço (`RF-40`, `RF-41`, `RN-05`). |
| `confirmed` | `cancelled` | Cancelamento combinado entre as partes antes da execução (`RF-39`). |
| `confirmed` | `in_progress` | Cuidador confirma o recebimento do pet (`pet_received_at`). |
| `in_progress` | `completed` | Cuidador e tutor confirmam a conclusão do serviço (`caregiver_completed_at`, `tutor_completed_at`), habilitando avaliações mútuas (`RF-43`–`RF-45`). |

---

## 2. Outras Entidades com Ciclo de Estados (`schema.sql`)

| Entidade | Coluna `status` (`ENUM`) | Ciclo resumido |
|---|---|---|
| **`badge_requests`** | `under_review`, `approved`, `rejected` | Cuidador envia comprovação (`under_review`) → Staff aprova (`approved`, liberando exibição do selo) ou recusa (`rejected` com `decision_detail` obrigatório na UI). |
| **`reports`** | `under_review`, `upheld`, `dismissed` | Usuário registra denúncia com evidências (`under_review`) → Staff acolhe (`upheld`, podendo gerar `account_blocks` / `banned_cpfs`) ou arquiva (`dismissed`). |
| **`disputes`** | `open`, `under_review`, `resolved_for_tutor`, `resolved_for_caregiver`, `settled`, `cancelled` | Contestação aberta (`open`) → em análise pelo Staff (`under_review`) → encerrada por decisão ou acordo (`resolved_for_*`, `settled`) ou cancelada (`cancelled`). |
| **`users`** | `active`, `blocked`, `deleted` | Conta criada (`active`) → bloqueada administrativamente (`blocked` via `account_blocks`) ou encerrada por exclusão LGPD (`deleted` via `data_deletion_requests`). |
| **`data_deletion_requests`** | `pending`, `completed`, `cancelled` | Solicitação LGPD aberta (`pending`) → concluída após tratamento (`completed`) ou cancelada pelo usuário (`cancelled`). |

## Veja também

* [Diagramas de Atividades](../atividades/README.md)
* [Restrições OCL](../ocl/README.md)
* [Dicionário de Dados](../../06-banco-de-dados/dicionario-de-dados.md)
