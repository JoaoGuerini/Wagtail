# Casos de Uso — Wagtail (Petsitter de Bairro)

Fábrica de Software I · Modelagem UML · Plataforma **Wagtail — Petsitter de Bairro** (IFRO Campus Vilhena · 2026/2).

Este documento descreve as interações dos atores com a plataforma **Wagtail**. A fronteira do sistema é a aplicação Wagtail; serviços de envio de e-mail/SMS, push e o acerto financeiro combinado diretamente entre as partes pelo chat ficam fora da fronteira (o fluxo de pagamentos dentro do aplicativo foi removido do escopo).

## Diagrama de Casos de Uso

![Diagrama de Casos de Uso — Wagtail](../../img/diagrama_casos_de_uso.png)

## Atores

| Ator | Descrição |
|:---|:---|
| **Tutor** | Usuário que possui pets e busca cuidadores por proximidade e compatibilidade, negocia pelo chat, formaliza solicitações, aceita os termos de responsabilidade e avalia o cuidador. |
| **Cuidador** | Usuário que configura serviços, preços, agenda e filtros de aceite, solicita selo profissional, gerencia pedidos recebidos, aceita os termos, envia retorno sobre o pet e avalia tutor e pet. |

> Uma mesma conta pode possuir os papéis `tutor` e `caregiver` (`user_roles`) e alternar o papel ativo na interface (`users.active_role`), mantendo fluxos separados e identificação visual por cor (roxo para Tutor, verde para Cuidador).

## Matriz de Casos de Uso

| ID | Caso de Uso | Ator(es) | Relacionamentos | Requisitos Associados |
|:---|:---|:---|:---|:---|
| **UC01** | Cadastrar pet | Tutor | — | RF-14 a RF-19 |
| **UC02** | Buscar cuidadores | Tutor | `«include»` Filtrar por compatibilidade | RF-13, RF-20 a RF-24, RF-29, RF-31, RF-33, RNF-03 |
| **UC03** | Solicitar serviço via chat | Tutor | `«extend»` Cancelar solicitação | RF-35, RF-36, RF-38, RF-39 |
| **UC04** | Avaliar prestação de serviço | Tutor | — | RF-43, RF-46 |
| **UC05** | Configurar perfil e agenda | Cuidador | — | RF-25 a RF-32, RF-34, RF-49 |
| **UC06** | Gerenciar solicitações | Cuidador | — | RF-37, RF-47 |
| **UC07** | Avaliar tutor e pet | Cuidador | — | RF-44, RF-45 |
| **UC08** | Assinar termos de responsabilidade | Tutor, Cuidador | — | RF-40, RF-41, RF-42 |

---

## Especificação dos Casos de Uso

### UC01 — Cadastrar pet
* **Ator principal:** Tutor.
* **Objetivo:** Registrar um pet com dados de identificação, saúde e temperamento para uso em buscas compatíveis e solicitações de serviço.
* **Pré-condições:** Tutor autenticado com conta ativa (`users.status = 'active'`).
* **Fluxo principal:**
  1. O tutor acessa a aba **Pets** e inicia o cadastro em 7 passos.
  2. Informa foto e nome (`pets.name`, `photo_url`), data de nascimento (exata ou estimada) e espécie (`species_id`), raça e porte (`small`, `medium`, `large`).
  3. Seleciona traços de temperamento (`pet_temperaments`), informa alergias (`pet_allergies`) e medicações/cuidados especiais (`pet_medications`).
  4. Revisa a ficha completa e confirma o salvamento.
  5. O sistema persiste o pet e passa a exibi-lo em **Meus Pets**.
* **Fluxos alternativos e exceções:** Edição de ficha com aviso automático no chat em serviços ativos (`RF-17`); remoção bloqueada quando há serviço em aberto (`RF-18`); declaração de óbito preservando memorial (`RF-19`).

### UC02 — Buscar cuidadores
* **Ator principal:** Tutor.
* **Objetivo:** Encontrar cuidadores disponíveis por proximidade geográfica, compatíveis com o pet e o período desejado.
* **Inclusão (`«include»`):** **Filtrar por compatibilidade** — cruza espécie (`caregiver_species`), porte (`caregiver_sizes`), necessidade de medicação (`accepts_medicated_pets`), disponibilidade semanal/indisponibilidades e capacidade simultânea.
* **Pré-condições:** Tutor com endereço de referência cadastrado ou permissão de GPS ativa.
* **Fluxo principal:**
  1. O tutor escolhe tipo de serviço, período, localização (GPS ou endereço de referência) e raio (`default_search_radius_km`).
  2. O sistema aplica os filtros de compatibilidade com o pet selecionado e ordena cuidadores ativos por distância, exibindo nota média, preço de referência e selo profissional (`badge_requests` aprovada).
  3. O tutor abre o perfil público do cuidador (`RF-24`) e consulta avaliações e restrições de aceite.
* **Fluxos alternativos e exceções:** Permissão de GPS negada (usa endereço de referência, `RNF-03`); nenhum cuidador compatível no raio (sugere ampliar raio ou criar alerta em `search_alerts`); endereço completo do cuidador permanece oculto até confirmação (`RF-53`).

### UC03 — Solicitar serviço via chat
* **Ator principal:** Tutor.
* **Objetivo:** Conversar pelo chat interno com o cuidador e formalizar um pedido de serviço com pet, período, modalidade e entrega/busca.
* **Extensão (`«extend»`):** **Cancelar solicitação** (`RF-39`) — permite ao tutor cancelar pedido pendente ou combinado, informando motivo (`cancellation_reason_code` / `cancellation_reason`).
* **Pré-condições:** Tutor autenticado, ao menos um pet cadastrado e cuidador compatível (sem bloqueio em `user_blocks`).
* **Fluxo principal:**
  1. O tutor inicia ou abre a conversa (`conversations`) com o cuidador e troca mensagens (`messages`, texto criptografado ou foto).
  2. Aciona **Solicitar serviço**, seleciona pet(s), modalidade (`service_types`), datas/horários e modo de busca/entrega (`pickup_mode`).
  3. O sistema verifica compatibilidade; se houver restrição violada, bloqueia o envio e registra em `compat_block_attempts` (`RF-38`).
  4. O tutor revisa o resumo (incluindo o aviso de que o pagamento é combinado diretamente no chat) e envia a solicitação.
  5. O sistema cria o registro em `services` com status `pending`, salva o snapshot JSON do(s) pet(s) em `service_pets`, gera mensagem `service_request` no chat e grava o status inicial em `service_status_history`.

### UC04 — Avaliar prestação de serviço
* **Ator principal:** Tutor.
* **Objetivo:** Avaliar o cuidador após a conclusão do serviço.
* **Pré-condições:** Serviço em status `completed` e ainda não avaliado pelo tutor.
* **Fluxo principal:**
  1. O tutor acessa o serviço concluído e abre a tela de avaliação (`RF-43`).
  2. Atribui nota de 1 a 5 (`caregiver_reviews.rating`, validada pela trigger `trg_check_caregiver_review`), seleciona marcadores de destaque (`caregiver_review_tags` com escopo `caregiver_highlight`) e escreve comentário opcional.
  3. O sistema persiste a avaliação (única por `service_id`) e atualiza a reputação exibida no perfil do cuidador (`RF-46`).

### UC05 — Configurar perfil e agenda
* **Ator principal:** Cuidador.
* **Objetivo:** Manter perfil de oferta, serviços, valores de referência, agenda semanal, bloqueios pontuais, filtros de aceite e selo profissional.
* **Pré-condições:** Usuário autenticado com papel `caregiver` em `user_roles` e perfil em `caregiver_profiles`.
* **Fluxo principal:**
  1. O cuidador configura modalidades e preços (`caregiver_services`), espécies atendidas (`caregiver_species`), portes (`caregiver_sizes`), aceite de medicação, capacidade simultânea e busca/entrega.
  2. Define disponibilidade semanal (`caregiver_weekly_availability`) e bloqueios pontuais (`caregiver_unavailability`).
  3. Opcionalmente pausa o perfil (`is_active`, `pause_ends_at`) ou envia comprovante de capacitação para obtenção do selo profissional (`badge_requests`, `RF-28`).

### UC06 — Gerenciar solicitações
* **Ator principal:** Cuidador.
* **Objetivo:** Analisar pedidos recebidos, aceitar ou recusar com motivo, conduzir o atendimento e enviar o retorno sobre o pet.
* **Pré-condições:** Existência de solicitação `pending` ou serviço ativo direcionado ao cuidador.
* **Fluxo principal:**
  1. O cuidador visualiza a solicitação na agenda/home ou notificação (`RF-37`).
  2. Aceita o pedido (transição `pending → accepted`) ou recusa informando motivo (`refusal_reason_code` / `refusal_note`, transição `pending → refused`).
  3. Após confirmação (UC08), inicia o serviço ao receber o pet (`confirmed → in_progress`), combina forma de pagamento fora do app diretamente pelo chat e envia o relatório de retorno sobre o pet (`service_pet_reports`, `RF-47`: alimentação, comportamento, medicação e foto).
  4. Marca o serviço como concluído aguardando confirmação do tutor (`completed`).

### UC07 — Avaliar tutor e pet
* **Ator principal:** Cuidador.
* **Objetivo:** Registrar avaliação do tutor e de cada pet atendido após a conclusão do serviço.
* **Pré-condições:** Serviço em status `completed` e ainda não avaliado pelo cuidador.
* **Fluxo principal:**
  1. Passo 1 — O cuidador atribui nota de 1 a 5 ao tutor (`tutor_reviews`), opcionalmente selecionando marcadores de ocorrência (`tutor_review_tags` com escopo `tutor_issue`; se `requires_text = 1`, exige `free_text` via trigger) e comentário.
  2. Passo 2 — O cuidador avalia cada pet atendido (`pet_reviews`, nota 1 a 5) com marcadores comportamentais (`pet_review_tags` com escopo `pet_behavior`) e comentário.
  3. O sistema valida os escopos e notas via triggers e persiste as avaliações.

### UC08 — Assinar termos de responsabilidade
* **Atores principais:** Tutor e Cuidador.
* **Objetivo:** Registrar o aceite formal e juridicamente imutável do termo de serviço vigente por ambas as partes antes da confirmação definitiva.
* **Pré-condições:** Serviço no status `accepted` e versão vigente de `terms_versions` com `kind = 'service'`.
* **Fluxo principal:**
  1. Cada parte abre o termo de responsabilidade composto pelas seções de `terms_sections` e realiza a leitura integral até o final (`read_completed_at`).
  2. Confirma o aceite; o sistema grava um registro imutável em `service_term_acceptances` (com `party`, `terms_version_id`, `accepted_at` e `ip_address`), validado pelas triggers `trg_check_service_term_acceptance`, `trg_term_acceptances_no_update` e `trg_term_acceptances_no_delete`.
  3. Quando ambos (`tutor` e `caregiver`) tiverem aceitado, o serviço avança automaticamente de `accepted` para `confirmed`, liberando a consulta controlada ao endereço (auditada em `address_access_logs`) e a combinação do pagamento no chat.

---

### Casos de Uso Arquivados na Milestone 3 (`UC09` a `UC11` — `ADR 0001`)

Os tickets originais da Milestone 1 citavam `UC09` (`RF-54 · Forma de pagamento do tutor`), `UC10` (`RF-55 · Pagamento do serviço`) e `UC11` (`RF-56 · Repasse ao cuidador`). Com a aprovação da [ADR 0001](../../adr/0001-remocao-pagamentos-no-aplicativo.md), esses três casos de uso financeiros foram arquivados e não integram o modelo UML vigente (`UC01` a `UC08`).
