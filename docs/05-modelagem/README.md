# Modelagem UML

Fábrica de Software I · Milestone 3 (Final) · Modelagem

Diagramas no estilo do Astah, em SVG (vetorial). Classes, sequência, atividades e estados partem do banco v5; os casos de uso seguem o catálogo do grupo (UC-01 a UC-17). Todos são gerados por [`tools/diagrams.py`](../../tools/diagrams.py).

## Casos de uso

Especificação de cada caso em [casos-de-uso.md](casos-de-uso.md).

![Visão geral dos casos de uso](casos-de-uso.svg)

| Diagrama | Casos de uso |
|:---|:---|
| [casos-de-uso.svg](casos-de-uso.svg) | Visão geral, UC-01 a UC-17 (UC-09 a UC-11 ficam fora: pagamento fora do escopo, ADR-002) |
| [casos-de-uso-conta-e-pets.svg](casos-de-uso-conta-e-pets.svg) | UC-12, UC-13, UC-01 |
| [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg) | UC-02, UC-03, UC-05, UC-06, UC-08, UC-14 |
| [casos-de-uso-pos-servico-e-moderacao.svg](casos-de-uso-pos-servico-e-moderacao.svg) | UC-04, UC-07, UC-15, UC-16, UC-17 |

## Classes

Classes de domínio derivadas do banco v5, uma figura por área. Os atributos usam os nomes das colunas; as chaves estrangeiras viraram associações com multiplicidade (`1`, `0..1`, `*`). Classes de outras áreas aparecem só com o nome, à esquerda.

| Área | Diagrama |
|:---|:---|
| Conta, acesso e termos | [classes-conta.svg](classes-conta.svg) |
| Pets do tutor | [classes-pets.svg](classes-pets.svg) |
| Cuidador e oferta de serviço | [classes-cuidador.svg](classes-cuidador.svg) |
| Serviço e chat | [classes-servico.svg](classes-servico.svg) |
| Avaliações | [classes-avaliacao.svg](classes-avaliacao.svg) |
| Moderação, disputas e notificações | [classes-moderacao.svg](classes-moderacao.svg) |

Versão consolidada para impressão e banca, com as 54 classes nos 6 domínios: [diagrama-uml-classes.html](diagrama-uml-classes.html) e [diagrama-uml-classes.pdf](diagrama-uml-classes.pdf) (feitos à mão na branch `_v01_guerini`, fora do `build_docs.sh`).


## Sequência

| Cenário | Casos de uso | Requisitos | Diagrama |
|:---|:---|:---|:---|
| Criar conta com CPF | UC-12 | RF-01, RF-02, RF-07 | [seq-criar-conta.svg](seq-criar-conta.svg) |
| Solicitar serviço pelo chat | UC-03 | RF-36, RF-38 | [seq-solicitar-servico.svg](seq-solicitar-servico.svg) |
| Aceitar solicitação e confirmar serviço | UC-06, UC-08 | RF-37, RF-40 a RF-42 | [seq-confirmar-servico.svg](seq-confirmar-servico.svg) |

![Sequência: solicitar serviço](seq-solicitar-servico.svg)

## Atividades e estados

| Diagrama | Raias ou objeto | Arquivo |
|:---|:---|:---|
| Ciclo do serviço, da busca à avaliação | Tutor, Sistema e Cuidador | [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg) |
| Denúncia e bloqueio de conta | Usuário, Sistema e Equipe da plataforma | [ativ-denuncia.svg](ativ-denuncia.svg) |
| Estados do serviço | `services.status` (cada transição gravada em `service_status_history` por trigger) | [estado-servico.svg](estado-servico.svg) |

![Estados do serviço](estado-servico.svg)

### Outras entidades com ciclo de status

Valores lidos das colunas `status` do [schema.sql](../06-banco-de-dados/schema.sql) (tabela trazida da branch `_v01_guerini`).

| Entidade | Valores de `status` | Ciclo resumido |
|:---|:---|:---|
| `badge_requests` | `under_review`, `approved`, `rejected` | Cuidador envia o comprovante (`under_review`); a equipe aprova (`approved`, o selo passa a aparecer) ou recusa (`rejected`, com `decision_detail`). |
| `reports` | `under_review`, `upheld`, `dismissed` | Usuário registra a denúncia (`under_review`); a equipe acolhe (`upheld`, podendo gerar `account_blocks` e `banned_cpfs`) ou arquiva (`dismissed`). |
| `disputes` | `open`, `under_review`, `resolved_for_tutor`, `resolved_for_caregiver`, `settled`, `cancelled` | Contestação aberta (`open`), em análise pela equipe (`under_review`) e encerrada por decisão ou acordo (`resolved_for_*`, `settled`) ou cancelada. Sem RF nem tela no fluxo final (lacuna L-06). |
| `users` | `active`, `blocked`, `deleted` | Conta criada (`active`), bloqueada pela moderação (`blocked`, via `account_blocks`) ou encerrada por exclusão LGPD (`deleted`, via `data_deletion_requests`). |
| `data_deletion_requests` | `pending`, `completed`, `cancelled` | Pedido de exclusão aberto (`pending`), concluído depois do tratamento (`completed`) ou cancelado pelo usuário (`cancelled`). |

## Restrições

As regras que o diagrama de classes não mostra estão em OCL em [ocl/README.md](ocl/README.md). As mudanças de modelo desde a Milestone 2 estão em [ocl/divergencias-m2.md](ocl/divergencias-m2.md).
