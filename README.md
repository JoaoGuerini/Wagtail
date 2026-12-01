# WAGTAIL · Petsitter de Bairro

Plataforma que liga tutores de pets a cuidadores do bairro: hospedagem, passeio e busca/entrega, com chat, termo de serviço aceito pelos dois lados e avaliação nos dois sentidos.

_Fábrica de Software I · IFRO Campus Vilhena · 2026/2_

**Equipe:** Amara Liz, Erik Vinícius, João Guerini e Mariana Zorzi · **Cliente:** Matheus

## Documentação

Toda a documentação está em **[docs/](docs/README.md)**, na estrutura de pastas da disciplina:

| Pasta | Conteúdo |
|:---|:---|
| [01-visao](docs/01-visao/README.md) | Visão do produto, pedido do cliente (RFP), PM Canvas e glossário |
| [02-processo](docs/02-processo/README.md) | Kanban, fluxo do processo, BPMN do processo atual e métricas |
| [03-requisitos](docs/03-requisitos/README.md) | RF-01 a RF-61, RNF-01 a RNF-06, regras de negócio, 135 histórias de usuário, backlog e Design Thinking (personas, mapas de empatia, mapa de experiência e jornadas) |
| [04-prototipo](docs/04-prototipo/README.md) | Wireframes, site map, modelos IFML e guia de uso |
| [05-modelagem](docs/05-modelagem/README.md) | Diagramas UML (UC-01 a UC-17, classes, sequência, atividades, estados) e OCL |
| [06-banco-de-dados](docs/06-banco-de-dados/README.md) | Script MySQL 8 (v5), dicionário de dados, modelos conceitual e lógico |
| [07-rastreabilidade](docs/07-rastreabilidade/README.md) | Matriz RF → UC → US → telas → tabelas → diagramas e lacunas |
| [08-qualidade](docs/08-qualidade/README.md) | Monitorias e retrospectivas |
| [09-entregas](docs/09-entregas/README.md) | Checklist de cada milestone |
| [adr](docs/adr/README.md) · [templates](docs/templates/README.md) | Registros de decisão e modelos de issue e documento |

## Links

* [Protótipo no Figma](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow)
* [PM Canvas](https://fspet-kappa.vercel.app/)
* [Board Kanban no GitLab](https://gitlab.fslab.dev/fabrica-de-software-i-2026/projeto7)

## Metodologia

Kanban no GitLab (`workflow::Opened` → `workflow::Doing` → `workflow::Closed`, WIP de 1 card por pessoa). Métricas e dificuldades de cada milestone estão em [docs/02-processo/metricas](docs/02-processo/metricas/README.md) e [docs/09-entregas](docs/09-entregas/README.md).

## Como regenerar a documentação

Tabelas, matrizes e diagramas de `docs/` são gerados pelos scripts de [tools/](tools/README.md) a partir do export do board e do script do banco:

```bash
cd tools
sh build_docs.sh
```
