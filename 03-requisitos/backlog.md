# Backlog Priorizado — Wagtail (Petsitter de Bairro)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2.

Backlog consolidado por épico, prioridade e milestone, já atualizado com a decisão de remoção do fluxo de pagamentos dentro do aplicativo ([ADR 0001](../adr/0001-remocao-pagamentos-no-aplicativo.md)).

## 1. Épicos ativos

| Épico | Requisitos | Casos de uso | Prioridade | Marco principal | Status |
|---|---|---|---|---|---|
| **Conta, Acesso, CPF e Papéis** | `RF-01` a `RF-09` | — *(onboarding / conta)* | Essencial | M1 (especificação) / M2 (protótipo) / M3 (SQL) | Consolidado |
| **Localização e Endereço de Referência** | `RF-10`, `RF-11`, `RF-13`, `RNF-03` | `UC02` | Essencial | M1 / M2 / M3 | Consolidado |
| **Gestão de Pets (Meus Pets)** | `RF-14` a `RF-19` | `UC01` | Essencial / Importante / Desejável | M1 / M2 / M3 | Consolidado |
| **Busca Geolocalizada e Compatibilidade** | `RF-20` a `RF-24` | `UC02` | Essencial | M1 / M2 / M3 | Consolidado |
| **Oferta, Agenda e Filtros do Cuidador** | `RF-25` a `RF-27`, `RF-30` a `RF-34`, `RF-49` | `UC05` | Essencial / Importante | M1 / M2 / M3 | Consolidado |
| **Selo Profissional e Confiança** | `RF-28`, `RF-29` | `UC02`, `UC05` | Importante | M2 / M3 | Consolidado |
| **Chat Interno e Solicitação Formal** | `RF-35` a `RF-39` | `UC03`, `UC06` | Essencial | M1 / M2 / M3 | Consolidado |
| **Termos de Responsabilidade e Confirmação** | `RF-40` a `RF-42` | `UC08` | Essencial | M2 / M3 | Consolidado |
| **Retorno sobre o Pet e Avaliação Mútua** | `RF-43` a `RF-47` | `UC04`, `UC06`, `UC07` | Essencial / Importante | M2 / M3 | Consolidado |
| **Painéis, Notificações, Segurança e LGPD** | `RF-48`, `RF-50` a `RF-53`, `RNF-05` | — *(transversal)* | Essencial / Importante | M1 / M2 / M3 | Consolidado |

---

## 2. Distribuição por Milestone

| Milestone | Foco no Backlog | Situação |
|---|---|---|
| **Milestone 1 (15/09/2026)** | Elicitação do minimundo, definição dos épicos, `RF-01`–`RF-53`, `RNF-01`–`RNF-05`, histórias de usuário, personas, jornadas, PM Canvas e métricas iniciais. | Concluído |
| **Milestone 2 (20/10/2026)** | Evolução de `RN-02` (conta única com múltiplos papéis), Site Map, 30 componentes reutilizáveis, wireframes/protótipo no Figma, IFML, UML (Casos de Uso, Classes, Atividades, Sequência) e modelo lógico inicial. | Concluído |
| **Milestone 3 (08/12/2026)** | Remoção definitiva do épico de pagamentos no app, consolidação das **159 telas** em `ML3 - FLUXO - SD`, refinamento final do banco (`54 tabelas` e `21 triggers` em `schema.sql`), rastreabilidade completa e documentação final. | Em andamento |

---

## 3. Itens removidos do escopo (Milestone 1 → Milestone 3)

Os itens abaixo pertenciam ao épico original de **Pagamentos no App** e foram formalmente retirados do escopo vigente:

| ID Original | Item removido | Substituição no fluxo atual |
|---|---|---|
| `RF-54` | Forma de pagamento do tutor | Pagamento combinado diretamente entre tutor e cuidador no chat interno (`RN-03`). |
| `RF-55` | Pagamento do serviço | Valor de referência exibido no resumo da solicitação (`services.total_amount_cents`), sem transação no app. |
| `RF-56` | Repasse ao cuidador | Removido (sem intermediação financeira pela plataforma). |
| `RF-57` | Comprovante financeiro | Removido. |
| `RF-58` | Estorno / reembolso | Removido. |
| `RF-59` | Cobrança extra (`extra_charges` / `service_fee_changes`) | Removido (tabelas excluídas do `schema.sql` final). |
| `RF-60` | Histórico financeiro | Removido. |
| `RF-61` | Dados de recebimento do cuidador (`payout_accounts`) | Removido. |

## Veja também

* [Requisitos Funcionais](requisitos-funcionais.md)
* [Histórias de Usuário](historias-de-usuario.md)
* [ADR 0001 — Remoção de pagamentos no aplicativo](../adr/0001-remocao-pagamentos-no-aplicativo.md)
* [Entregas por milestone](../09-entregas/milestone-3.md)
