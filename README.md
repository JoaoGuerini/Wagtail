# Wagtail — Petsitter de Bairro

Plataforma mobile-first com fluxos separados de **Tutor** e **Cuidador** para serviços locais de hospedagem, passeio, visita e busca/entrega de pets (*Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2*).

> **Escopo atual:** O processamento de pagamentos dentro do aplicativo foi removido do escopo ([ADR 0001](adr/0001-remocao-pagamentos-no-aplicativo.md)) — o valor de referência é exibido no resumo da solicitação e o pagamento é combinado diretamente entre tutor e cuidador pelo chat interno.

---

## Resumo do Projeto

* **Equipe:** Amara Liz, Erik Vinícius, João Guerini e Mariana Zorzi (atuação multidisciplinar em todo o processo)
* **Cliente:** Matheus
* **Objetivo SMART:** Entregar até **08/12/2026** o protótipo do sistema que permita ao tutor cadastrar pets e solicitar serviços junto a cuidadores compatíveis do bairro.
* **Protótipo no Figma:** [Wagtail — Petsitter Flow](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2596-4&p=f&t=j2A3aaDMOKEwH0px-0) (fluxo final sem pagamentos: página `ML3 - FLUXO - SD`, 159 telas em 9 seções)
* **Documento consolidado único:** [projeto.md](projeto.md)

## Atores do Sistema

| Ator | Papel no banco (`user_roles`) | Descrição |
|---|---|---|
| **Tutor** | `tutor` (roxo `#3C0576`) | Cadastra pets, busca cuidadores compatíveis, negocia pelo chat, solicita serviços, aceita termos e avalia o cuidador. |
| **Cuidador** | `caregiver` (verde `#1F3029`) | Configura serviços, preços de referência, agenda, filtros e selo profissional; aceita/recusa pedidos; aceita termos; envia retorno do pet e avalia tutor/pet. |
| **Equipe Interna (Staff)** | `staff_users` | Analisa solicitações de selo (`badge_requests`), modera denúncias (`reports`), aplica bloqueios (`account_blocks`) e resolve disputas (`disputes`). |
| **Visitante** | Não autenticado (amarelo `#FFD85E`) | Visualiza boas-vindas, escolhe perfil inicial, realiza cadastro com CPF obrigatório ou login. |

> Uma mesma conta pode habilitar ambos os papéis (`tutor` e `caregiver`) e alternar o contexto ativo em `users.active_role` ([ADR 0002](adr/0002-conta-unica-com-multiplos-papeis.md)).

---

## Milestones

| Marco | Data / Período | Foco principal | Entrega / Status |
|---|---|---|---|
| **Milestone 1** | 22/06 a 15/09/2026 | PM Canvas, RFP, requisitos, histórias, discovery e métricas iniciais | [milestone-1.md](09-entregas/milestone-1.md) · Concluído |
| **Milestone 2** | 15/09 a 20/10/2026 | Site Map, wireframes, protótipo, IFML, UML, modelo lógico e métricas M2 | [milestone-2.md](09-entregas/milestone-2.md) · Concluído |
| **Milestone 3** | 21/10 a 08/12/2026 | Banco final (`schema.sql`), `ML3 - FLUXO - SD` sem pagamentos, rastreabilidade e qualidade | [milestone-3.md](09-entregas/milestone-3.md) · Em andamento |
| **Avaliação da Fábrica** | 15/12/2026 | Apresentação final e banca da disciplina | Previsto |

---

## Mapa da Documentação

| Pasta / Documento | Conteúdo | Milestone | Status |
|---|---|---|---|
| [01-visao/README.md](01-visao/README.md) | Índice da visão do produto | M1 | Concluído |
| [01-visao/rfp.md](01-visao/rfp.md) | Pedido do cliente (Matheus), necessidades e escopo | M1 | Concluído |
| [01-visao/pm-canvas.md](01-visao/pm-canvas.md) e [pm-canvas.html](01-visao/pm-canvas.html) | Project Model Canvas (13 blocos e versão interativa) | M1 | Concluído |
| [01-visao/glossario.md](01-visao/glossario.md) | Termos do domínio alinhados ao banco | M1 | Concluído |
| [02-processo/README.md](02-processo/README.md), [tickets.md](02-processo/tickets.md) e [fluxo-processo.svg](02-processo/fluxo-processo.svg) | Processo Kanban no GitLab e catálogo de `319` tickets ativos (M1–M3) |
| [02-processo/bpmn/README.md](02-processo/bpmn/README.md) | Processo atual (*as-is*) em BPMN e SVG | M1 | Concluído |
| [02-processo/metricas/README.md](02-processo/metricas/README.md) | Métricas Kanban de M1 e M2 (M3 pendente de fechamento) | M1–M3 | Em andamento |
| [03-requisitos/README.md](03-requisitos/README.md) | Índice de requisitos e descoberta (Personas, Empatia, Experiência, Jornadas) | M1 | Concluído |
| [03-requisitos/requisitos-funcionais.md](03-requisitos/requisitos-funcionais.md) | `RF-01` a `RF-61` (`52` ativos, `RF-34` adaptado, `8` removidos) e `RN-01`–`RN-10` | M1–M3 | Concluído |
| [03-requisitos/requisitos-nao-funcionais.md](03-requisitos/requisitos-nao-funcionais.md) | `RNF-01` a `RNF-06` (`5` ativos + `RNF-06` removido na `ADR 0001`) | M1–M3 | Concluído |
| [03-requisitos/historias-de-usuario.md](03-requisitos/historias-de-usuario.md) e [backlog.md](03-requisitos/backlog.md) | Catálogo integral de `135` histórias (`US-001`–`US-135`) e backlog | M1–M3 | Concluído |
| [04-prototipo/README.md](04-prototipo/README.md), [catalogo-telas.md](04-prototipo/catalogo-telas.md) e [site-map.md](04-prototipo/site-map.md) | Protótipo Figma (`ML3 - FLUXO - SD`), `16 PT / 80 TP` e Site Map | M2–M3 | Concluído |
| [04-prototipo/ifml/README.md](04-prototipo/ifml/README.md) | Modelos IFML (busca/solicitação e cadastro de pet) | M2 | Concluído |
| [04-prototipo/wireframes/README.md](04-prototipo/wireframes/README.md) | Wireframes por perfil ([pub](04-prototipo/wireframes/pub/README.md), [tutor](04-prototipo/wireframes/tutor/README.md), [cuidador](04-prototipo/wireframes/cuidador/README.md)) | M2–M3 | Concluído |
| [05-modelagem/README.md](05-modelagem/README.md) | Índice da modelagem UML e comportamental | M2–M3 | Concluído |
| [05-modelagem/casos-de-uso/README.md](05-modelagem/casos-de-uso/README.md) | Casos de uso `UC01` a `UC08` e especificações | M2 | Concluído |
| [05-modelagem/classes/README.md](05-modelagem/classes/README.md) | 54 classes em 6 domínios ([HTML](05-modelagem/classes/diagrama-uml-classes.html) · [PDF](05-modelagem/classes/diagrama-uml-classes.pdf)) | M2–M3 | Concluído |
| [05-modelagem/atividades/README.md](05-modelagem/atividades/README.md) e [estados/README.md](05-modelagem/estados/README.md) | Fluxo de atividades e máquina de estados (`services.status`) | M2–M3 | Concluído |
| [05-modelagem/sequencia/README.md](05-modelagem/sequencia/README.md) | Diagramas de sequência dos fluxos críticos | M2 | Concluído |
| [05-modelagem/ocl/README.md](05-modelagem/ocl/README.md) e [divergencias-m2.md](05-modelagem/ocl/divergencias-m2.md) | Invariantes OCL mapeadas às triggers e evoluções M2 → M3 | M2–M3 | Concluído |
| [06-banco-de-dados/README.md](06-banco-de-dados/README.md) | Visão do banco `petssiter` (MySQL 8+, 54 tabelas, 21 triggers) | M2–M3 | Concluído |
| [06-banco-de-dados/schema.sql](06-banco-de-dados/schema.sql) e [dicionario-de-dados.md](06-banco-de-dados/dicionario-de-dados.md) | Script SQL completo, dicionário de dados e [modelo-conceitual.svg](06-banco-de-dados/modelo-conceitual.svg) | M3 | Concluído |
| [07-rastreabilidade/matriz.md](07-rastreabilidade/matriz.md) | Matriz completa + [lacunas.md](07-rastreabilidade/lacunas.md) e [malha](07-rastreabilidade/malha-rastreabilidade.svg) | M3 | Concluído |
| [08-qualidade/monitorias.md](08-qualidade/monitorias.md) | Registro de monitorias, [SWEBOK](08-qualidade/retrospectiva-swebok.md) e [retrospectiva final](08-qualidade/retrospectiva-final.md) | M1–M3 | Em andamento |
| [09-entregas/](09-entregas/milestone-3.md) | Checklists de [M1](09-entregas/milestone-1.md), [M2](09-entregas/milestone-2.md) e [M3](09-entregas/milestone-3.md) | M1–M3 | Em andamento |
| [adr/README.md](adr/README.md) e [templates/](templates/adr.md) | Decisões de arquitetura (`0001`–`0004`) e templates padrão | Apoio | Concluído |
| [CHANGELOG.md](CHANGELOG.md) e [CONTRIBUTING.md](CONTRIBUTING.md) | Histórico por milestone e guia de contribuição | Apoio | Concluído |
| [pendencias.md](pendencias.md) | Lista de pendências abertas para a equipe fechar a M3 e a banca | M3 | Em andamento |

---

## Árvore do Repositório

```text
Wagtail/
├── README.md                  este índice principal
├── projeto.md                 documento consolidado completo em página única
├── pendencias.md              checklist de pendências da equipe (M3 e banca)
├── CHANGELOG.md               histórico da documentação por milestone
├── CONTRIBUTING.md            fluxo Kanban, branches e critério de pronto
├── 01-visao/                  RFP, PM Canvas (MD/HTML) e glossário
├── 02-processo/               Kanban, catálogo de 319 tickets, BPMN as-is e métricas (M1, M2 e M3)
├── 03-requisitos/             RF (61), RNF (6), RN (10), 135 US, backlog e Discovery
├── 04-prototipo/              Catálogo PT/TP (96 itens), Site Map, IFML e wireframes
├── 05-modelagem/              UML (casos de uso, classes, atividades, estados, sequência) e OCL
├── 06-banco-de-dados/         schema.sql (54 tabelas / 21 triggers), dicionário e modelo conceitual
├── 07-rastreabilidade/        matriz completa, lacunas e malha de rastreabilidade
├── 08-qualidade/              monitorias e retrospectivas (SWEBOK e final)
├── 09-entregas/               checklists de entrega por milestone (M1, M2 e M3)
├── adr/                       registros de decisão de arquitetura (0001 a 0004)
├── templates/                 modelos de ADR, caso de uso, história e requisito
└── img/                       diagramas exportados, painéis de métricas e telas do protótipo
```

---

## Catálogo de Casos de Uso (`UC01`–`UC08`)

| ID | Caso de uso | Ator principal |
|---|---|---|
| `UC01` | Cadastrar pet | Tutor |
| `UC02` | Buscar cuidadores | Tutor |
| `UC03` | Solicitar serviço via chat | Tutor |
| `UC04` | Avaliar prestação de serviço | Tutor |
| `UC05` | Configurar perfil e agenda | Cuidador |
| `UC06` | Gerenciar solicitações | Cuidador |
| `UC07` | Avaliar tutor e pet | Cuidador |
| `UC08` | Assinar termos de responsabilidade | Tutor e Cuidador |

> **Convenção de IDs:** Requisitos funcionais `RF-01`–`RF-61` (`52` ativos, `RF-34` adaptado, `8` removidos), não funcionais `RNF-01`–`RNF-06` (`5` ativos + `RNF-06` removido), regras de negócio `RN-01`–`RN-10`, histórias `US-001`–`US-135`, protótipos `PT-01`–`PT-16` / `TP-001`–`TP-080`, entregas M3 `DC-01`–`DC-04` / `DI-001`–`DI-018`, invariantes OCL `INV-01`–`INV-08` e telas do Figma (`ML3 - FLUXO - SD`: `A*`, `T*`, `P*`, `B*`, `CH*`, `REQ*`, `SV*`, `AV*`, `C*`, `CO*`, `SELO*`, `RET01`, `SEC*`, `BLK*`). Ver contagem completa em [02-processo/tickets.md](02-processo/tickets.md).

## Project Model Canvas (Visão Rápida)

![Project Model Canvas](img/pm_canvas.png)
