# Lacunas de rastreabilidade

Fábrica de Software I · Milestone 3 (Final) · Rastreabilidade

Lista gerada a partir da matriz: o que falta ligar e o que precisa de decisão. Cada lacuna tem um ID L-NN.

## Lacunas

| ID | Lacuna | Itens | Encaminhamento |
|:---|:---|:---|:---|
| L-01 | Requisito sem tabela no banco v5 (todos fora do escopo) | RF-54, RF-55, RF-56, RF-57, RF-58, RF-59, RF-60, RF-61 | Marcar como fora do escopo no board e no PM Canvas (P1, ADR-002) |
| L-02 | Requisito sem tela na ML3 (8) | RF-54, RF-55, RF-56, RF-57, RF-58, RF-59, RF-60, RF-61 | Desenhar no Figma ou registrar como fora do escopo |
| L-03 | Requisito sem tela planejada na M2 (5) | RF-01, RF-07, RF-55, RF-57, RF-60 | Conferir no Figma (página TODAS AQUI) |
| L-04 | Caso de uso sem diagrama de sequência (10) | UC-01, UC-02, UC-04, UC-05, UC-07, UC-13, UC-14, UC-15, UC-16, UC-17 | Prioridade sugerida: UC-02 (busca) e UC-17 (moderação) |
| L-05 | Caso de uso sem tela exportada (3) | UC-09, UC-10, UC-11 | UC de pagamento ficam fora (P1); os demais dependem de L-02 |
| L-06 | Tabela do banco que nenhum RF cita (5) | `favorite_caregivers`, `staff_users`, `disputes`, `dispute_entries`, `platform_settings` | **Encerrada.** Todas registradas como suporte operacional (ver abaixo) |
| L-10 | Tela do protótipo sem requisito | T-TUT-98 (SUP01) | **Encerrada.** SUP01 é a entrada da mediação operacional (UC-17, `disputes`), sem RF próprio |
| L-07 | História sem tela exportada (28 de 135) | ver matriz | Mesma ação de L-02 |
| L-08 | Artefato citado em card e ausente no repositório | `alteracoes-banco-v2.md` (DI-004), `alteracoes-banco-v3-performance.md` (DI-005) | **Encerrada.** Os arquivos nunca estiveram no repositório; os 21 triggers e 26 índices da v5 no [README do banco](../06-banco-de-dados/README.md) consolidam as entregas. Sem benchmark medido |
| L-09 | Monitorias, autoavaliação e nota do cliente sem registro | [monitorias.md](../08-qualidade/monitorias.md), [09-entregas](../09-entregas/README.md) | Preencher com as datas e notas reais |

## Tabelas de suporte operacional

Tabelas sem RF próprio que ficam no banco v5 para a operação da plataforma (decisão da equipe em 01/12/2026, sem mudar o `schema.sql`).

| Tabela | Uso | Ligada a |
|:---|:---|:---|
| `disputes` | Mediação operacional de conflitos entre tutor e cuidador pela equipe, aberta pela Central de Suporte (SUP01). Sem campos financeiros. | UC-17, SUP01 |
| `dispute_entries` | Mensagens e evidências de cada mediação. | UC-17, SUP01 |
| `staff_users` | Contas da equipe da plataforma que modera denúncias, selos e mediações. | UC-17 |
| `platform_settings` | Parâmetros da plataforma, como o raio padrão da busca. | RNF-03 |
| `favorite_caregivers` | Cuidadores favoritos do tutor. Sem tela no fluxo final; mantida para evolução da busca. | UC-02 |

## Pendências de consistência com o banco

Pontos em que requisitos e banco v5 não diziam a mesma coisa. P2 e P3 foram decididas pela equipe em 01/12/2026 mantendo o banco; P1, P4 e P5 seguem abertas.

| ID | Pendência | Requisitos | O que o banco v5 faz | Decisão | Situação |
|:---|:---|:---|:---|:---|:---|
| P1 | Pagamento pela plataforma | RF-54 a RF-61, RNF-06, UC-09 a UC-11 | Não há tabelas de pagamento, repasse, estorno, cobrança extra nem dados de recebimento. O pagamento é combinado direto no chat (ADR-002), e o protótipo final (página ML3 - FLUXO - SD) segue essa decisão: as telas de confirmação dizem "Combine o pagamento direto no chat". | Marcar RF-54 a RF-61 e RNF-06 como fora do escopo no board e no PM Canvas, com o cliente. | Aberta (board e PM Canvas) |
| P2 | Contas separadas para tutor e cuidador | RN07, RF-02, US-003, US-004 | Uma conta por CPF (`cpf_hash` único) com os dois papéis em `user_roles` e o papel ativo em `users.active_role`. Não é possível ter duas contas com o mesmo CPF. | Decidido pela equipe: vale o modelo do banco (ADR-001). RN07, RF-02, US-003 e US-004 foram reescritos com a troca de papel na mesma conta; falta só ajustar o texto da tela A04 no Figma. | Encerrada em 01/12/2026 |
| P3 | Taxa de busca e entrega | RF-34, US-029, US-030 | `caregiver_profiles.offers_pickup_delivery` e `services.pickup_mode` indicam se há busca e entrega; o valor fica só em `total_amount_cents`, sem coluna própria para a taxa. | Decidido pela equipe: o banco fica como está. A taxa é um valor de referência combinado no chat e entra no total do serviço; não haverá coluna nova. | Encerrada em 01/12/2026 |
| P4 | Política de cancelamento | RF-39, US-048, US-049 | Guarda quem cancelou, quando e o motivo, mas não há tabela de política (prazos e percentuais). | Definir com o cliente se existe política de cancelamento. | Aberta |
| P5 | RF-43 duplicado no PM Canvas | RF-43 | O Canvas publicado tem duas linhas RF43. O GitLab usa RF-43 só para a avaliação do cuidador; a avaliação mútua ficou em RF-43 e RF-44. | Corrigir o PM Canvas publicado (a cópia em `pm-canvas.html` não tem a duplicata). | Aberta |
