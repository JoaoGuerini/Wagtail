# Processo de Desenvolvimento — Kanban no Wagtail

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestones M1, M2 e M3.

Este documento descreve o processo de trabalho adotado pela equipe do **Wagtail** (Amara Liz, Erik Vinícius, João Guerini e Mariana Zorzi), estruturado em **Kanban** no GitLab, prototipação centralizada no Figma (`ML3 - FLUXO - SD`) e acompanhamento por painéis FSQA/FSLab.

## Por que Kanban

* As entregas de elicitação, prototipação, revisão de banco (`schema.sql`) e modelagem UML chegam em fluxo contínuo de refinamento junto ao cliente (Matheus) e às monitorias da disciplina.
* Todos os 4 integrantes atuam de forma multidisciplinar em elicitação, prototipação, modelagem e documentação, tornando o controle do trabalho em progresso (WIP) e do tempo de ciclo essencial para evitar retrabalho entre telas e banco de dados.
* As métricas de Throughput, Lead Time, Cycle Time e WIP são extraídas diretamente do quadro no GitLab e dos painéis FSQA/FSLab (ver [metricas/README.md](metricas/README.md)).

## Fluxo do processo e colunas do quadro

| Etapa / Coluna | Label no GitLab | Critério de entrada | Critério de saída |
|---|---|---|---|
| **Backlog / To Do** | `workflow::Backlog` / `workflow::Opened` | Tarefa derivada de requisito (`RF`/`RNF`), história (`US`) ou entrega do milestone | Responsável definido e contexto claro |
| **Em andamento (Doing)** | `workflow::Doing` | Card assumido por integrante com escopo definido | Artefato produzido (Figma, UML, SQL ou documentação) |
| **Revisão / Validação** | `workflow::Review` / `workflow::QA` | Artefato concluído e pronto para conferência cruzada (tela × banco × requisito) | Conferência aprovada sem inconsistência de escopo |
| **Concluído (Done)** | `workflow::Closed` | Critério de pronto atendido e referências atualizadas | Issue fechada no milestone correspondente |

![Fluxo do processo Kanban e validação por milestone — Wagtail](fluxo-processo.svg)

## Políticas de trabalho e lições aprendidas

1. **Fonte única de verdade do protótipo:** todas as telas finais sem fluxo financeiro no app ficam centralizadas na página `ML3 - FLUXO - SD` do Figma (159 telas), evitando versões paralelas divergentes (aprendizado registrado no Milestone 2).
2. **Conferência tela × banco:** antes de fechar modelagem ou tela nova, validar colunas, tipos, estados e triggers em [06-banco-de-dados/schema.sql](../06-banco-de-dados/schema.sql).
3. **Atualização contínua das labels:** mover e fechar cards no momento real de conclusão da tarefa para evitar distorção no *Cycle Time* (no M1 e M2 a aplicação em lote de labels gerou Cycle Time mediano artificialmente próximo de 1h).
4. **Refletir mudanças de escopo em toda a malha:** decisões como a remoção dos pagamentos no aplicativo precisam atualizar simultaneamente requisitos, protótipo, diagramas UML e script SQL.

## Marcos de entrega

| Marco | Período / Data | Foco principal | Entrega registrada |
|---|---|---|---|
| **Milestone 1** | 22/06 a 15/09/2026 | PM Canvas, RFP, requisitos, histórias e métricas iniciais | [milestone-1.md](../09-entregas/milestone-1.md) |
| **Milestone 2** | 15/09 a 20/10/2026 | Wireframes, protótipo, Site Map, UML e modelagem inicial do banco | [milestone-2.md](../09-entregas/milestone-2.md) |
| **Milestone 3** | 21/10 a 08/12/2026 | Banco final (`54 tabelas`, `21 triggers`), `ML3 - FLUXO - SD` e rastreabilidade completa | [milestone-3.md](../09-entregas/milestone-3.md) |
| **Avaliação da Fábrica** | 15/12/2026 | Banca final e encerramento da disciplina | Previsto |

## Riscos de processo e mitigação

| Risco identificado | Sintoma observado | Mitigação aplicada |
|---|---|---|
| Protótipo e banco evoluírem em paralelo sem sincronia | Telas de pagamento ou tabelas divergentes (`56` vs `54` tabelas) | Conferência cruzada antes de cada marco e página única `ML3 - FLUXO - SD` |
| Aplicação de labels `workflow::` apenas no fim do marco | *Cycle Time* mediano próximo de 1h no painel FSLab | Movimentação diária dos cards ao iniciar e concluir cada tarefa |
| Divergência entre documentação da matéria e entregas do grupo | Dúvidas sobre escopo de M2 e M3 | Registro explícito de decisões em [adr/](../adr/README.md) e [lacunas.md](../07-rastreabilidade/lacunas.md) |

## Artefatos relacionados

* [Catálogo consolidado de tickets (M1, M2 e M3 — 319 itens ativos)](tickets.md) — Conferência completa de `RF`/`RNF`, `US`, `PT`/`TP` e `DC`/`DI` por responsável e milestone.
* [Processo atual (*as-is*) em BPMN](bpmn/README.md) — Como tutores e cuidadores combinam o serviço hoje sem a plataforma.
* [Métricas do Kanban (M1, M2 e M3)](metricas/README.md) — Indicadores coletados no GitLab e painéis FSQA/FSLab.
* [Como contribuir e fluxo no repositório](../CONTRIBUTING.md)
