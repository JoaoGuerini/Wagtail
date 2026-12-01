# Diagramas de Atividades — Wagtail (Petsitter de Bairro)

Fábrica de Software I · Modelagem Comportamental · Plataforma **Wagtail**.

> A documentação dedicada da máquina de estados de `services.status` e demais entidades de domínio foi organizada em [estados/README.md](../estados/README.md). Os modelos IFML ficam em [04-prototipo/ifml/README.md](../../04-prototipo/ifml/README.md).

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
