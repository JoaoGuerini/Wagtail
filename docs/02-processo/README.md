# Processo de desenvolvimento

Fábrica de Software I · Milestones 1 a 3 · Processo

A equipe usa **Kanban** no [board do GitLab](https://gitlab.fslab.dev/fabrica-de-software-i-2026/projeto7). O protótipo é feito no Figma, o banco no MySQL Workbench e a documentação em Markdown neste repositório.

![Fluxo do processo](fluxo-processo.svg)

## Quadro

| Coluna (label) | Significa | Regra |
|:---|:---|:---|
| `workflow::Opened` | Card aberto, ainda não iniciado | Todo card nasce aqui, com prioridade e tamanho |
| `workflow::Doing` | Trabalho em andamento | Limite de 1 card por pessoa (WIP 1). Cards `DC` guarda-chuva não contam |
| `workflow::Closed` | Concluído | Só com o checklist de Definition of Done completo e revisão de outro integrante |

## Tipos de card

| Formato do título | O que é | Usado em | Cards no board |
|:---|:---|:---|:---|
| RF-xx · nome | Requisito funcional ou não funcional (RNF-xx) | Milestone 1 | 67 |
| RF-xx/US-yyy · título | História de usuário ligada ao requisito | Milestone 1 | 135 |
| PT-xx · fluxo | Fluxo de protótipo (agrupa 5 telas) | Milestone 2 | 16 |
| TP-xxx · tela | Tela de protótipo | Milestone 2 | 80 |
| DC-xx · entrega | Card guarda-chuva de uma entrega (não conta no WIP) | Milestone 3 | 3 |
| DI-xxx · item | Item de trabalho de uma entrega | Milestone 3 | 12 |

## Prioridade e tamanho

| Label | Uso | Cards |
|:---|:---|:---|
| `prio::P1` | Essencial | 93 |
| `prio::P2` | Importante | 187 |
| `prio::P3` | Desejável | 34 |
| `size::XS` | Muito pequeno | 2 |
| `size::S` | Pequeno | 89 |
| `size::M` | Médio | 212 |
| `size::L` | Grande | 9 |

A label de prioridade corresponde sempre à prioridade escrita na issue (P1 = Essencial, P2 = Importante, P3 = Desejável).

Todos os cards têm `type::Documentation`, porque o escopo da disciplina é análise e documentação.

## Definition of Done

Checklist comum aos cards (copiado dos templates em [templates/](../templates/README.md)):

* Entregável publicado no repositório ou no Figma, com link no card.
* Requisito de origem identificado e rastreável.
* Ao menos um cenário de exceção nos critérios de aceite (histórias e telas).
* Labels de prioridade e tamanho aplicadas.
* Revisado por outro integrante do grupo.

## Cadência

* 21 encontros às terças, de 4 h cada, de 21/07 a 08/12/2026.
* Cada milestone tem um card de entrega aberto a partir do template do GitLab, uma monitoria e uma apresentação (ver [09-entregas](../09-entregas/README.md)).

## Nesta pasta

| Arquivo | Conteúdo |
|:---|:---|
| [fluxo-processo.svg](fluxo-processo.svg) | Como um card anda no quadro, da abertura à entrega |
| [bpmn/processo-as-is.bpmn](bpmn/processo-as-is.bpmn) · [.svg](bpmn/processo-as-is.svg) | Processo atual (antes do Wagtail): combinação informal em grupo de bairro, em BPMN 2.0 |
| [metricas/](metricas/README.md) | Lead time, cycle time, throughput, WIP e retrabalho de cada milestone, com os CSV exportados do board |
