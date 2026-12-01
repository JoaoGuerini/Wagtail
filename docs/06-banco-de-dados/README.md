# Banco de dados

Fábrica de Software I · Milestone 3 (Final) · Banco de dados

Banco `petssiter`, MySQL 8.0+ (InnoDB, `utf8mb4`), versão **v5**: **54 tabelas, 398 colunas, 99 chaves estrangeiras e 21 triggers**.

| Arquivo | Conteúdo |
|:---|:---|
| [schema.sql](schema.sql) | Script de criação (cria o schema do zero: `DROP SCHEMA IF EXISTS`) |
| [dicionario-de-dados.md](dicionario-de-dados.md) | Todas as tabelas com tipo, nulidade, padrão, chaves, índices e descrição de cada coluna |
| [modelo-conceitual.svg](modelo-conceitual.svg) | Entidades e relacionamentos principais, sem atributos |
| [modelo-logico.svg](modelo-logico.svg) | Modelo lógico completo (só chaves) |
| modelo-logico-*.svg | Modelo lógico de cada área, com todas as colunas |

Para criar o banco: `mysql -u root -p < schema.sql`.

## Modelo conceitual

![Modelo conceitual](modelo-conceitual.svg)

## Modelo lógico

Notação de engenharia de informação (pé de galinha), no estilo do Astah.

![Modelo lógico completo](modelo-logico.svg)

| Área | Tabelas | Diagrama |
|:---|:---|:---|
| Conta, acesso e termos | 13 | [modelo-logico-conta.svg](modelo-logico-conta.svg) |
| Pets do tutor | 6 | [modelo-logico-pets.svg](modelo-logico-pets.svg) |
| Cuidador e oferta de serviço | 11 | [modelo-logico-cuidador.svg](modelo-logico-cuidador.svg) |
| Serviço e chat | 8 | [modelo-logico-servico.svg](modelo-logico-servico.svg) |
| Avaliações | 7 | [modelo-logico-avaliacao.svg](modelo-logico-avaliacao.svg) |
| Moderação, disputas e notificações | 9 | [modelo-logico-moderacao.svg](modelo-logico-moderacao.svg) |

## Triggers

| Grupo | Triggers | O que garantem |
|:---|:---:|:---|
| Registros imutáveis | 6 | `service_term_acceptances`, `user_term_acceptances` e `address_access_logs` não aceitam UPDATE nem DELETE (prova do aceite e LGPD). |
| Aceite do termo certo | 2 | O aceite do cadastro precisa ser de termos de uso, e o aceite do serviço precisa ser do termo de serviço. |
| Papel de cuidador | 2 | Só quem tem o papel `caregiver` pode ter perfil de cuidador. |
| Avaliações | 6 | Nota de 1 a 5 e marcador do escopo certo (cuidador, tutor ou pet). O marcador "Outro" exige texto. |
| Notificações essenciais | 2 | Notificação essencial não pode ser desligada. |
| Histórico e chat | 3 | Grava cada mudança de status do serviço e atualiza a data da última mensagem da conversa. |

A lista completa, trigger por trigger, está no fim do [dicionário de dados](dicionario-de-dados.md#triggers). As regras em OCL estão em [05-modelagem/ocl](../05-modelagem/ocl/README.md).

## Índices de performance

Além das chaves primárias, das chaves únicas e dos índices que o MySQL cria para cada chave estrangeira, o banco v5 tem **26 índices compostos** para as consultas mais frequentes das telas. A coluna de filtro vem primeiro, e a de data ou ordenação vem por último, para a consulta aproveitar o índice também no `ORDER BY`.

| Tabela | Índice (colunas) | Consulta que atende |
|:---|:---|:---|
| `services` | (tutor_id, status, start_at) | Tela inicial do tutor: solicitações por status e data (RF-48) |
| `services` | (caregiver_id, status, start_at) | Agenda do cuidador por dia (RF-49) |
| `services` | (status, expires_at) | Achar pedidos pendentes que passaram do prazo e marcar como expirados |
| `service_status_history` | (service_id, created_at) | Linha do tempo de um serviço |
| `messages` | (conversation_id, sent_at) | Histórico do chat em ordem de envio (RF-35) |
| `notifications` | (user_id, created_at) | Lista de notificações do usuário, das mais novas para as antigas (RF-50) |
| `notifications` | (user_id, read_at) | Contador de notificações não lidas |
| `caregiver_unavailability` | (caregiver_id, starts_at, ends_at) | Conferir se o cuidador está livre no período buscado (RF-20) |
| `caregiver_weekly_availability` | (caregiver_id, weekday) | Disponibilidade do cuidador em cada dia da semana (RF-26) |
| `user_addresses` | (latitude, longitude) | Busca de cuidadores por raio (RF-21, RNF-03) |
| `user_addresses` | (user_id, deleted_at) | Endereço atual do usuário, sem os excluídos |
| `pets` | (tutor_id, deleted_at) | Meus pets, sem os removidos (RF-15) |
| `caregiver_reviews` | (caregiver_id, created_at, rating) | Nota média e evolução da reputação do cuidador (RF-46, US-089) |
| `tutor_reviews` | (tutor_id, created_at, rating) | Reputação do tutor vista pelos cuidadores (RN11) |
| `pet_reviews` | (caregiver_id, created_at) | Avaliações de pets feitas por um cuidador |
| `badge_requests` | (caregiver_id, status) | Pedido de selo em análise de um cuidador (RF-28) |
| `badge_requests` | (status, submitted_at) | Fila de análise de selos da equipe, por ordem de envio |
| `reports` | (reported_id, status) | Denúncias que procedem contra um usuário, para a política de banimento (RN05) |
| `reports` | (status, created_at) | Fila de denúncias da equipe, por ordem de chegada |
| `account_blocks` | (user_id, lifted_at) | Saber se o usuário tem bloqueio ativo (RF-52) |
| `disputes` | (service_id, status) | Disputa aberta de um serviço |
| `address_access_logs` | (owner_id, accessed_at) | "Quem acessou meus dados", em ordem de data (US-131) |
| `data_deletion_requests` | (status, due_at) | Pedidos de exclusão de dados pendentes, por prazo (LGPD) |
| `user_sessions` | (user_id, revoked_at, expires_at) | Sessões ativas, para sair de todos os aparelhos (US-010) |
| `verification_codes` | (user_id, purpose, consumed_at) | Código de verificação ainda válido para a finalidade |
| `search_alerts` | (species_id, cancelled_at, notified_at) | Alertas de busca ainda pendentes de aviso, por espécie |

Índices únicos que também protegem regras de negócio:

* `messages (conversation_id, sender_id, client_message_id)`: impede mensagem duplicada quando o aparelho reenvia (RNF-04).
* `conversations (tutor_id, caregiver_id)`: uma conversa por par tutor–cuidador.
* `service_term_acceptances (service_id, party)`: um aceite do termo por parte em cada serviço (RN02).
* `caregiver_reviews (service_id)`, `tutor_reviews (service_id)` e `pet_reviews (service_id, pet_id)`: uma avaliação por serviço (e por pet).
* `users (cpf_hash)`: um cadastro por CPF (RN08).

Os índices `caregiver_profiles (user_id, role)` e `users (id, active_role)` sustentam as chaves estrangeiras compostas que garantem o papel do usuário.

## Pendências

* **DI-004 e DI-005:** `alteracoes-banco-v2.md` e `alteracoes-banco-v3-performance.md` nunca estiveram no repositório. As seções [Triggers](#triggers) (21) e [Índices de performance](#índices-de-performance) (26) acima consolidam essas entregas para a v5 (L-08 encerrada). Não houve medição de tempo antes e depois (ver retrospectiva SWEBOK). Ficam para decidir: guardar o UUID como `BINARY(16)` em vez de `CHAR(36)` ([ADR-007](../adr/ADR-007-uuid-char36.md)) e manter a nota média do cuidador já calculada em uma coluna (`rating_avg`).
* **P1 e P4:** pagamento fora do escopo e política de cancelamento seguem abertas. P2 (uma conta por CPF) e P3 (taxa no total do serviço) foram encerradas mantendo o banco como está (ver [lacunas](../07-rastreabilidade/lacunas.md)).
