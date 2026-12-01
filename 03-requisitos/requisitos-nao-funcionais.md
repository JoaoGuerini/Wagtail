# Requisitos Não Funcionais (RNF-01 a RNF-06)

Os **6 Requisitos Não Funcionais** (`RNF-01` a `RNF-06`) definidos nos tickets da Milestone 1 estabelecem critérios de usabilidade, identidade visual, geolocalização, comunicação em tempo real, privacidade/LGPD e segurança financeira (este último removido na Milestone 3 pela `ADR 0001`).

> **Total:** `5 RNF ativos` (`RNF-01` a `RNF-05`) + `1 RNF removido pela ADR 0001` (`RNF-06`). Ver [Catálogo de Tickets](../02-processo/tickets.md).

## RNFs Ativos (`RNF-01` a `RNF-05`)

| ID | Nome (Ticket) | Épico | Prioridade | Tam. | Resp. | Critério Técnico e Mapeamento | Histórias / Protótipo |
|:---|:---|:---|:---|:---:|:---|:---|:---|
| **RNF-01** | **Usabilidade mobile-first** | Experiência | Essencial (`P1`) | M | João G. | Navegação pensada prioritariamente para uso em celular com uma mão só, alvos táteis >= `44px`, tipografia legível e formulários em etapas curtas. | `US-098`, `US-099` · `TP-059` |
| **RNF-02** | **Identidade visual** | Experiência | Desejável (`P3`) | P | João G. | Paleta padronizada (`#3D6B35`, `#9CB192`, `#FAFAFA`, `#2B2B2B`), contraste adequado para leitura e consistência visual entre componentes do `ML3 - FLUXO - SD`. | `US-100`, `US-101` · `TP-059` |
| **RNF-03** | **Geolocalização** | Descoberta | Essencial (`P1`) | M | Mariana | Busca por coordenadas via GPS (`latitude`/`longitude`) com fallback transparente para endereço de referência cadastrado (`user_addresses`) quando a permissão de localização for negada ou o usuário estiver fora de casa. | `US-132`, `US-133` · `TP-069`, `TP-070` |
| **RNF-04** | **Chat em tempo real** | Negociação | Importante (`P2`) | M | Mariana | Entrega e atualização em tempo real das mensagens entre tutor e cuidador (`messages` / `chat_conversations`), com indicação de recebimento e leitura (`read_at`). | `US-134`, `US-135` · `TP-080` |
| **RNF-05** | **Privacidade e LGPD** | Conformidade | Essencial (`P1`) | M | João G. | Proteção de dados pessoais e sensíveis (CPF, endereço, logs de acesso em `sensitive_data_access_logs`), retenção mínima e fluxo formal de solicitação de exclusão de dados (`data_deletion_requests`). Complementado no SGBD pelas 21 triggers de integridade e auditoria da [ADR 0003](../adr/0003-mysql-8-triggers-para-regras-criticas.md) e [schema.sql](../06-banco-de-dados/schema.sql). | `US-102`, `US-103` · `TP-060` |

## RNF Removido na Milestone 3 (`ADR 0001`)

| ID | Nome (Ticket) | Épico | Prioridade | Tam. | Resp. | Motivo e Status | Histórias / Protótipo |
|:---|:---|:---|:---|:---:|:---|:---|:---|
| ~~**RNF-06**~~ | **Segurança de pagamento** | Conformidade | Essencial (`P1`) | L | Erick | **Removido (`ADR 0001`):** exigia tokenização, conformidade PCI-DSS e não armazenamento de cartão em texto puro. Como pagamentos, repasses e estornos foram retirados do aplicativo na Milestone 3, nenhum dado de cartão ou conta bancária é coletado. | `US-068`, `US-069` · `TP-036` (`PT-08`) |

> [!NOTE]
> **Integridade transacional no SGBD:** na documentação inicial da M2, a integridade por triggers em MySQL era resumida informalmente sob um item de banco. Na estrutura oficial dos tickets (`M1`), os critérios de banco e auditoria compõem a proteção de dados de `RNF-05` combinada à decisão arquitetural da [ADR 0003](../adr/0003-mysql-8-triggers-para-regras-criticas.md) (`54 tabelas` e `21 triggers` em [Banco de Dados](../06-banco-de-dados/README.md)).
