# Diagrama de Classes (UML) — Wagtail (Petsitter de Bairro)

Fábrica de Software I · Modelagem UML · Modelo estrutural completo do sistema **Wagtail — Petsitter de Bairro**, gerado diretamente a partir do esquema vigente [petssiter.sql](../../arquivos/petssiter.sql) (`v5`: **54 tabelas/classes**, **398 atributos**, **99 relacionamentos FK** e **21 triggers**).

> **Versões completas para visualização e impressão:**
> * **Documento interativo (SVG vetorial):** [arquivos/diagrama_uml_classes.html](../../arquivos/diagrama_uml_classes.html)
> * **Documento em PDF (8 páginas A4 paisagem, sem cortes):** [arquivos/diagrama_uml_classes.pdf](../../arquivos/diagrama_uml_classes.pdf)

> **Nota de integridade de escopo (`v2 → v5`):** O fluxo de processamento de pagamentos dentro do aplicativo foi **removido** (9 tabelas financeiras da v2 removidas: `payment_methods`, `payments`, `payout_accounts`, `payouts`, `payment_provider_events`, `cancellation_policies`, `refunds`, `extra_charges` e `service_fee_changes`, além das FKs obsoletas em `disputes` e da trigger antiga de `payouts`). Permanecem mantidas as colunas de valor de referência definidas pelo prestador em `caregiver_services` (`price_cents`, `price_unit`) e `services` (`price_unit`, `unit_price_cents`, `units`, `total_amount_cents`), pois o preço é definido pelo cuidador e o pagamento é combinado diretamente no chat. A tabela `platform_settings` foi realocada para o Domínio 6.

---

## Visão Geral da Arquitetura (6 Domínios · 54 Classes)

![Visão Geral do Modelo de Classes UML — Wagtail (54 tabelas em 6 domínios)](../../img/diagrama_classes.png)

* Vetorial: [uml_00_visao_geral.svg](../../img/uml/uml_00_visao_geral.svg)

---

## Diagramas Detalhados por Domínio

Cada diagrama apresenta PKs, FKs, UKs, tipos resumidos, atributos principais, multiplicidades UML e referências externas (`«ref»`) sem duplicação de escopo.

### 1. Identidade, acesso e termos (`12 classes · 13 FKs`)
Conta única com múltiplos papéis (`users` ↔ `user_roles`), endereços com criptografia LGPD, sessões, códigos de verificação, bloqueios entre usuários, termos versionados com aceites imutáveis, solicitações de exclusão de dados e controle de reincidência por hash de CPF.

![UML Domínio 1 — Identidade, acesso e termos](../../img/uml/uml_01_identidade_acesso_termos.png)

* Vetorial: [uml_01_identidade_acesso_termos.svg](../../img/uml/uml_01_identidade_acesso_termos.svg)

### 2. Pets, busca e favoritos (`8 classes · 14 FKs`)
Catálogo de espécies, cadastro de pets (alergias, medicações, temperamentos, exclusão lógica e memorial), alertas de busca geolocalizados, registro de bloqueios por incompatibilidade e cuidadores favoritos.

![UML Domínio 2 — Pets, busca e favoritos](../../img/uml/uml_02_pets_busca_favoritos.png)

* Vetorial: [uml_02_pets_busca_favoritos.svg](../../img/uml/uml_02_pets_busca_favoritos.svg)

### 3. Cuidador: oferta, disponibilidade e selo (`9 classes · 12 FKs`)
Perfil de cuidador vinculado à role `caregiver`, catálogo de modalidades (`service_types`), oferta de serviços com **preço indicativo definido pelo prestador** (`caregiver_services.price_cents`, `price_unit`), espécies e portes aceitos, disponibilidade semanal, indisponibilidades pontuais e solicitação de selo profissional decidida por `staff_users`.

![UML Domínio 3 — Cuidador: oferta, disponibilidade e selo](../../img/uml/uml_03_cuidador_oferta_selo.png)

* Vetorial: [uml_03_cuidador_oferta_selo.svg](../../img/uml/uml_03_cuidador_oferta_selo.svg)

### 4. Serviço, conversas e mensagens (`8 classes · 23 FKs`)
Conversas 1:1 entre tutor e cuidador, mensagens criptografadas, ciclo de vida do serviço em 8 estados (`services`, mantendo valores indicativos de referência sem fluxo de cobrança/pagamento no app), snapshot imutável dos pets (`service_pets`), aceite bilateral de termos, histórico de transições de status, retorno sobre o pet e log imutável de acesso a endereço exato.

![UML Domínio 4 — Serviço, conversas e mensagens](../../img/uml/uml_04_servico_conversas_mensagens.png)

* Vetorial: [uml_04_servico_conversas_mensagens.svg](../../img/uml/uml_04_servico_conversas_mensagens.svg)

### 5. Avaliações, disputas e moderação (`12 classes · 30 FKs`)
Avaliação mútua com notas de 1 a 5 (cuidador, tutor e pet) e marcadores tipados por escopo (`review_tags`), disputas operacionais (sem `extra_charges`/`refunds`), denúncias com protocolo único e evidências, e bloqueios/suspensões administrativas de conta.

![UML Domínio 5 — Avaliações, disputas e moderação](../../img/uml/uml_05_avaliacoes_disputas_moderacao.png)

* Vetorial: [uml_05_avaliacoes_disputas_moderacao.svg](../../img/uml/uml_05_avaliacoes_disputas_moderacao.svg)

### 6. Notificações e configurações da plataforma (`5 classes · 7 FKs`)
Catálogo de tipos de notificação (com proteção de notificações essenciais), preferências por canal, fila/histórico de notificações, tokens de dispositivos push e parâmetros gerais da plataforma (`platform_settings`).

![UML Domínio 6 — Notificações e configurações da plataforma](../../img/uml/uml_06_notificacoes_plataforma.png)

* Vetorial: [uml_06_notificacoes_plataforma.svg](../../img/uml/uml_06_notificacoes_plataforma.svg)

---

## Resumo Conceitual (Mermaid)

```mermaid
classDiagram
    class Usuario {
        +UUID id
        +String nome
        +String email
        +String telefone
        +Binary cpfHash
        +StatusConta status
        +Papel activeRole
    }
    class PapelUsuario {
        +UUID userId
        +Papel role
    }
    class PerfilCuidador {
        +UUID userId
        +Boolean isActive
        +Boolean acceptsMedicatedPets
        +SmallInt maxSimultaneousPets
        +Boolean offersPickupDelivery
        +DateTime identityVerifiedAt
    }
    class ServicoCuidador {
        +UUID id
        +Int priceCents
        +UnidadePreco priceUnit
        +Granularidade granularity
        +SmallInt minUnits
    }
    class Pet {
        +UUID id
        +String name
        +Porte size
        +Date birthDate
        +DateTime deceasedAt
        +DateTime deletedAt
    }
    class Conversa {
        +UUID id
        +DateTime lastMessageAt
    }
    class Mensagem {
        +UUID id
        +TipoMensagem kind
        +DateTime sentAt
        +DateTime readAt
    }
    class Servico {
        +UUID id
        +StatusServico status
        +OrigemPedido requestOrigin
        +DateTime startAt
        +DateTime endAt
        +ModoEntrega pickupMode
        +UnidadePreco priceUnit
        +Int unitPriceCents
        +SmallInt units
        +Int totalAmountCents
    }
    class AceiteTermoServico {
        +UUID id
        +Parte party
        +DateTime acceptedAt
    }
    class RelatorioPet {
        +UUID id
        +String feedingNotes
        +String behaviorNotes
    }
    class Avaliacao {
        +UUID id
        +SmallInt rating
    }
    class Disputa {
        +UUID id
        +OrigemDisputa origin
        +StatusDisputa status
    }
    class Denuncia {
        +UUID id
        +String protocol
        +MotivoDenuncia reason
        +StatusDenuncia status
    }

    Usuario "1" *-- "1..2" PapelUsuario : possui
    PapelUsuario "1" -- "0..1" PerfilCuidador : papel=caregiver
    PerfilCuidador "1" *-- "0..*" ServicoCuidador : oferece
    Usuario "1" *-- "0..*" Pet : tutor de
    Usuario "1" -- "0..*" Conversa : tutor
    PerfilCuidador "1" -- "0..*" Conversa : cuidador
    Conversa "1" *-- "0..*" Mensagem : contém
    Conversa "1" -- "0..*" Servico : formaliza
    Servico "1" *-- "1..*" Pet : service_pets (snapshot)
    Servico "1" -- "0..2" AceiteTermoServico : confirmado por
    Servico "1" -- "0..1" RelatorioPet : retorno
    Servico "1" -- "0..*" Avaliacao : avaliado em
    Servico "1" -- "0..*" Disputa : contesta
    Usuario "1" -- "0..*" Denuncia : registra/recebe
```

---

## Mapeamento Completo por Domínio (`54 tabelas` · `petssiter.sql`)

| Domínio | Qtd. | Classes / Tabelas (`petssiter.sql`) | FKs |
| :--- | :---: | :--- | :---: |
| **1. Identidade, acesso e termos** | 12 | `users`, `user_roles`, `user_addresses`, `user_sessions`, `verification_codes`, `user_blocks`, `terms_versions`, `terms_sections`, `user_term_acceptances`, `data_deletion_requests`, `banned_cpfs`, `banned_cpf_attempts` | 13 |
| **2. Pets, busca e favoritos** | 8 | `species`, `pets`, `pet_allergies`, `pet_medications`, `pet_temperaments`, `search_alerts`, `compat_block_attempts`, `favorite_caregivers` | 14 |
| **3. Cuidador: oferta, disponibilidade e selo** | 9 | `caregiver_profiles`, `service_types`, `staff_users`, `caregiver_services`, `caregiver_species`, `caregiver_sizes`, `caregiver_unavailability`, `caregiver_weekly_availability`, `badge_requests` | 12 |
| **4. Serviço, conversas e mensagens** | 8 | `conversations`, `services`, `service_pets`, `service_status_history`, `service_term_acceptances`, `service_pet_reports`, `address_access_logs`, `messages` | 23 |
| **5. Avaliações, disputas e moderação** | 12 | `review_tags`, `caregiver_reviews`, `tutor_reviews`, `pet_reviews`, `caregiver_review_tags`, `tutor_review_tags`, `pet_review_tags`, `disputes`, `dispute_entries`, `reports`, `report_evidence`, `account_blocks` | 30 |
| **6. Notificações e configurações da plataforma** | 5 | `notification_types`, `notification_preferences`, `notifications`, `push_devices`, `platform_settings` | 7 |
| **Total vigente (`v5`)** | **54** | **100% aderente a `arquivos/petssiter.sql` (398 colunas)** | **99** |

---

## Regras de Integridade Garantidas em Triggers (`21 triggers`)

* **Notas de avaliação (1 a 5):** `trg_check_caregiver_review`, `trg_check_tutor_review`, `trg_check_pet_review`.
* **Escopo de marcadores e texto obrigatório em "outro":** `trg_check_caregiver_review_tag`, `trg_check_tutor_review_tag`, `trg_check_pet_review_tag`.
* **Validação de tipo e imutabilidade dos aceites de termos:** `trg_check_user_term_acceptance`, `trg_user_term_acceptances_no_update`, `trg_user_term_acceptances_no_delete`, `trg_check_service_term_acceptance`, `trg_term_acceptances_no_update`, `trg_term_acceptances_no_delete`.
* **Imutabilidade do log de acesso a endereço (LGPD):** `trg_address_access_no_update`, `trg_address_access_no_delete`.
* **Restrição de papel em perfil de cuidador (`role = 'caregiver'`):** `trg_check_caregiver_profile_insert`, `trg_check_caregiver_profile_update`.
* **Auditoria automática de transições de `services.status` (ator via `@app_user_id`):** `trg_services_status_history_insert`, `trg_services_status_history_update`.
* **Proteção de notificações essenciais e atualização de conversa:** `trg_guard_essential_notifications_insert`, `trg_guard_essential_notifications_update`, `trg_messages_touch_conversation`.
