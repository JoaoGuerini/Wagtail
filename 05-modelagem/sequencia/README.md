# Diagramas de Sequência — Wagtail (Petsitter de Bairro)

Fábrica de Software I · Modelagem Comportamental · Interações cronológicas alinhadas ao protótipo `ML3 - FLUXO - SD` e ao banco [schema.sql](../../06-banco-de-dados/schema.sql) (sem fluxo de pagamentos no aplicativo).

## 1. Solicitar Serviço via Chat, Aceitar Termos e Concluir

Fluxo completo entre Tutor, Cuidador, Aplicação Wagtail e Banco de Dados (`petssiter`), contemplando verificação de compatibilidade, aceite mútuo imutável dos termos, liberação auditada de endereço e pagamento combinado externamente no chat.

```mermaid
sequenceDiagram
    actor Tutor
    actor Cuidador
    participant App as App Wagtail
    participant DB as Banco petssiter

    Tutor->>App: Envia mensagem e preenche solicitação (pet, período, serviço)
    App->>DB: Verifica compatibilidade (caregiver_species, caregiver_sizes, medicação)
    alt Pet incompatível
        App->>DB: INSERT compat_block_attempts
        App-->>Tutor: Exibe restrições incompatíveis (RF-38)
    else Pet compatível
        App->>DB: INSERT services (status='pending') + service_pets (pet_snapshot)
        Note over DB: Trigger grava 'pending' em service_status_history
        App->>DB: INSERT messages (kind='service_request')
        Note over DB: Trigger atualiza conversations.last_message_at
        App-->>Cuidador: Notifica nova solicitação (notifications)
    end

    Cuidador->>App: Aceita solicitação (RF-37)
    App->>DB: UPDATE services SET status='accepted', accepted_at=NOW()
    Note over DB: Trigger grava pending -> accepted

    par Aceite do Tutor
        Tutor->>App: Lê termos até o final e aceita (RF-40)
        App->>DB: INSERT service_term_acceptances (party='tutor')
    and Aceite do Cuidador
        Cuidador->>App: Lê termos até o final e aceita (RF-40)
        App->>DB: INSERT service_term_acceptances (party='caregiver')
    end
    Note over DB: Triggers validam kind='service' e bloqueiam UPDATE/DELETE

    App->>DB: UPDATE services SET status='confirmed', confirmed_at=NOW()
    App-->>Tutor: Serviço confirmado · combinar pagamento direto no chat
    App-->>Cuidador: Serviço confirmado · libera visualização de endereço

    Cuidador->>App: Consulta endereço completo para atendimento
    App->>DB: INSERT address_access_logs (imutável · RF-53)

    Cuidador->>App: Confirma recebimento do pet
    App->>DB: UPDATE services SET status='in_progress', pet_received_at=NOW()

    Cuidador->>App: Envia retorno do pet (RF-47) e marca conclusão
    App->>DB: INSERT service_pet_reports + UPDATE caregiver_completed_at
    Tutor->>App: Confirma conclusão do serviço
    App->>DB: UPDATE services SET status='completed', tutor_completed_at=NOW(), completed_at=NOW()

    Tutor->>App: Avalia cuidador (nota 1..5 + tags caregiver_highlight)
    App->>DB: INSERT caregiver_reviews + caregiver_review_tags
    Cuidador->>App: Avalia tutor e pet (notas 1..5 + tags tutor_issue / pet_behavior)
    App->>DB: INSERT tutor_reviews + pet_reviews + tags
```

## 2. Cadastro de Pet e Busca Geolocalizada Compatível

```mermaid
sequenceDiagram
    actor Tutor
    participant App as App Wagtail
    participant DB as Banco petssiter

    Tutor->>App: Preenche cadastro do pet em 7 passos (RF-14)
    App->>DB: INSERT pets + pet_temperaments + pet_allergies + pet_medications
    App-->>Tutor: Exibe ficha na grade Meus Pets (RF-15)

    Tutor->>App: Informa tipo de serviço, período, localização/raio e pet
    App->>DB: Consulta caregiver_profiles ativos + user_addresses (lat/lng)
    App->>DB: Filtra por caregiver_services, species, sizes, agenda e user_blocks
    alt Nenhum cuidador compatível no raio
        App-->>Tutor: Sugere ampliar raio ou criar alerta
        Tutor->>App: Ativa alerta de busca
        App->>DB: INSERT search_alerts
    else Cuidadores encontrados
        App-->>Tutor: Lista cuidadores por distância (bairro aproximado, nota, preço e selo)
    end
```
