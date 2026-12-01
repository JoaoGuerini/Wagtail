# Divergências desde a Milestone 2

Fábrica de Software I · Milestone 3 (Final) · Modelagem

O que mudou no modelo entre a entrega da Milestone 2 e a versão atual (banco v5 e catálogo UC-01 a UC-17), e o que ainda não bate entre as fontes.

## Banco de dados

| Item | Milestone 2 | Agora (v5) | Observação |
|:---|:---|:---|:---|
| Tabelas | 56 | 54 | Saíram `service_fee_changes` e `extra_charges` (pagamento fora da plataforma, ADR-002) |
| Chaves estrangeiras | 104 | 99 | Efeito das tabelas removidas |
| Triggers | — | 21 | Imutabilidade, termo certo, papel de cuidador, avaliações, notificações essenciais, histórico e chat |
| Índices compostos | — | 26 | Documentados em [06-banco-de-dados](../../06-banco-de-dados/README.md#índices-de-performance) |

**Contagens citadas nos cards da M3.** DC-01 e DI-001 a DI-004 falam do script `petssiter_v2.sql` com 63 tabelas, 116 chaves estrangeiras e 23 triggers, e dos ajustes I-01 a I-21 do arquivo `alteracoes-banco-v2.md`. DI-005 cita os ajustes P-01 a P-06 de `alteracoes-banco-v3-performance.md`. Nenhum desses arquivos esteve no repositório; o script versionado é a v5 ([schema.sql](../../06-banco-de-dados/schema.sql)) e as contagens dela são as que valem. Os 21 triggers e os 26 índices da v5, documentados no [README do banco](../../06-banco-de-dados/README.md), consolidam as entregas de DI-004 e DI-005 (L-08 encerrada).

## Casos de uso

Os diagramas feitos no início da M3 usaram a numeração UC01 a UC21. Pela [ADR-009](../../adr/ADR-009-catalogo-de-casos-de-uso.md), vale o catálogo do grupo:

| Antigo | Nome antigo | Agora |
|:---|:---|:---|
| UC01 | Criar conta e entrar | UC-12 |
| UC02 | Gerenciar a própria conta | UC-13 |
| UC03 | Gerenciar pets | UC-01 |
| UC04 | Buscar cuidadores | UC-02 |
| UC05 | Conversar pelo chat | UC-03 |
| UC06 | Solicitar serviço | UC-03 |
| UC07 | Verificar compatibilidade do pet | UC-03 (passo de validação) |
| UC08 | Cancelar solicitação | UC-03 (fluxo alternativo) |
| UC09 | Aceitar termo de serviço | UC-08 |
| UC10 | Avaliar cuidador | UC-04 |
| UC11 | Configurar perfil e agenda | UC-05 |
| UC12 | Pedir selo de profissional | UC-14 |
| UC13 | Aceitar ou recusar solicitação | UC-06 |
| UC14 | Acompanhar agenda e serviços | UC-06 (agenda) e UC-15 (tela inicial do tutor) |
| UC15 | Avaliar tutor e pet | UC-07 |
| UC16 | Enviar retorno sobre o pet | UC-07 (passo final) |
| UC17 | Denunciar ou bloquear usuário | UC-16 |
| UC18 | Receber notificações | UC-15 |
| UC19 | Analisar pedido de selo | UC-17 |
| UC20 | Analisar denúncia e bloquear conta | UC-17 |
| UC21 | Mediar disputa do serviço | UC-17 |

## Regras do modelo

| Regra | Na M2 | Agora | Pendência |
|:---|:---|:---|:---|
| Contas de tutor e cuidador | Separadas (RN07) | Uma conta por CPF com dois papéis (`user_roles`, `active_role`) | ADR-001 (P2 encerrada) |
| Pagamento | Pela plataforma (RF-54 a RF-61) | Combinado no chat; sem tabelas | P1, ADR-002 |
| Taxa de busca e entrega | Valor próprio (RF-34) | Só `pickup_mode` e o total do serviço | P3 encerrada: a taxa entra no total |
| Política de cancelamento | Prevista (RF-39) | Só quem cancelou, quando e o motivo | P4 |
| Aceites e log de endereço | Tabelas comuns | Imutáveis por trigger (OCL-07) | ADR-004 |
| Nota das avaliações | Validada na aplicação | Validada por trigger (OCL-01) | — |

## Protótipo

Na M2 foram planejadas 80 telas (TP-001 a TP-080). A fonte atual é a página ML3 - FLUXO - SD, com 159 telas (T-*), sem pagamento: as telas de pagamento, repasse, estorno, cobrança extra e disputa da página ML3 - FLUXO saíram, de acordo com a ADR-002.
