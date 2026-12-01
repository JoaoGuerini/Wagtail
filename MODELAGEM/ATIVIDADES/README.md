# Diagramas de Estados e Atividades — Wagtail (Petsitter de Bairro)

Fábrica de Software I · Modelagem Comportamental · Plataforma **Wagtail**.

## Diagrama de Estados do Serviço (`services.status`)

A máquina de estados abaixo modela todos os estados válidos da coluna `services.status` no banco [petssiter.sql](../../arquivos/petssiter.sql), sem etapas de pagamento no aplicativo (o acerto financeiro é combinado diretamente pelo chat após a confirmação):

![Diagrama de Estados do Serviço — UML](../../img/diagrama_estados_servico.png)

### Transições e Auditoria Automática

Cada criação ou mudança de status na tabela `services` dispara automaticamente as triggers `trg_services_status_history_insert` e `trg_services_status_history_update`, gravando `from_status`, `to_status` e `actor_id` (via `@app_user_id`) em `service_status_history`.

| Origem | Destino | Gatilho / Requisito |
|:---|:---|:---|
| *(início)* | `pending` | Tutor envia solicitação formal de serviço pelo chat (`RF-36`). |
| `pending` | `accepted` | Cuidador aceita a solicitação (`RF-37`). |
| `pending` | `refused` | Cuidador recusa informando motivo (`RF-37`). |
| `pending` | `expired` | Prazo `expires_at` vence sem resposta. |
| `pending` | `cancelled` | Tutor cancela a solicitação antes do aceite (`RF-39`). |
| `accepted` | `confirmed` | Tutor e cuidador leem e aceitam os termos de responsabilidade (`RF-40`, `RF-41`). |
| `confirmed` | `cancelled` | Cancelamento combinado entre as partes no chat antes do início. |
| `confirmed` | `in_progress` | Cuidador confirma o recebimento do pet (`pet_received_at`). |
| `in_progress` | `completed` | Ambas as partes confirmam a conclusão do serviço (`caregiver_completed_at`, `tutor_completed_at`). |

---

## Fluxo de Atividades — Contratação e Execução do Serviço

```mermaid
flowchart TD
    A["Tutor define serviço, período e localização"] --> B["Sistema busca cuidadores compatíveis por raio"]
    B --> C{"Cuidador compatível encontrado?"}
    C -- Não --> D["Tutor amplia raio ou cria alerta (search_alerts)"]
    C -- Sim --> E["Tutor consulta perfil, selo e avaliações"]
    E --> F["Tutor inicia conversa no chat interno"]
    F --> G["Tutor monta solicitação selecionando pet(s)"]
    G --> H{"Pet compatível com filtros do cuidador?"}
    H -- Não --> I["Sistema bloqueia pedido e registra em compat_block_attempts"]
    H -- Sim --> J["Sistema cria serviço (pending) com snapshot do pet"]
    J --> K{"Decisão do cuidador"}
    K -- Recusa --> L["Serviço passa para refused com motivo"]
    K -- Aceita --> M["Serviço passa para accepted"]
    M --> N["Tutor e Cuidador leem e aceitam Termos de Serviço"]
    N --> O["Serviço passa para confirmed · Endereço liberado com log LGPD"]
    O --> P["Partes combinam pagamento direto no chat (fora do app)"]
    P --> Q["Cuidador recebe pet · status in_progress"]
    Q --> R["Cuidador envia retorno sobre o pet (service_pet_reports)"]
    R --> S["Cuidador e Tutor confirmam conclusão · status completed"]
    S --> T["Avaliação mútua: Tutor avalia Cuidador; Cuidador avalia Tutor e Pet"]
```

## Modelos de Fluxo de Interação (IFML)

### Busca de Cuidadores → Solicitação de Serviço

![Modelo IFML — Busca para Solicitação](../../img/ifml_busca_solicitacao.png)

### Cadastro de Pet → Meus Pets

![Modelo IFML — Cadastro de Pet para Meus Pets](../../img/ifml_cadastro_pet.png)
