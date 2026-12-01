# Documentação do Wagtail · Petsitter de Bairro

Fábrica de Software I · Milestone 3 (Final) · Índice da documentação

Plataforma que liga tutores de pets a cuidadores do bairro: hospedagem, passeio e busca/entrega, com chat, termo de serviço aceito pelos dois lados e avaliação nos dois sentidos.

**Equipe:** Amara Liz, Erik Vinícius, João Guerini, Mariana Zorzi · **Cliente:** Matheus · **Curso:** Fábrica de Software I, IFRO Campus Vilhena, 2026/2

**Links:** [Protótipo no Figma](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow) · [PM Canvas](https://fspet-kappa.vercel.app/) · [Board Kanban no GitLab](https://gitlab.fslab.dev/fabrica-de-software-i-2026/projeto7)

## Como esta pasta está organizada

| Pasta | Conteúdo | Milestone |
|:---|:---|:---|
| [01-visao](01-visao/README.md) | Visão do produto, pedido do cliente (RFP), PM Canvas e glossário | M1 |
| [02-processo](02-processo/README.md) | Kanban, fluxo do processo, processo atual (BPMN as-is) e métricas | M1 a M3 |
| [03-requisitos](03-requisitos/README.md) | Requisitos funcionais e não funcionais, regras de negócio, histórias de usuário e backlog | M1 |
| [04-prototipo](04-prototipo/README.md) | Wireframes, site map, modelos IFML e guia de uso | M2 |
| [05-modelagem](05-modelagem/README.md) | Diagramas UML, especificação dos casos de uso e restrições OCL | M3 |
| [06-banco-de-dados](06-banco-de-dados/README.md) | Script MySQL, dicionário de dados, modelos conceitual e lógico | M3 |
| [07-rastreabilidade](07-rastreabilidade/README.md) | Matriz RF → UC → US → tabelas → telas → diagramas, lacunas e malha | M3 |
| [08-qualidade](08-qualidade/README.md) | Monitorias e retrospectivas | M1 a M3 |
| [09-entregas](09-entregas/README.md) | Checklist e situação de cada milestone | M1 a M3 |
| [adr](adr/README.md) | Registros de decisão (banco e produto) | M2 e M3 |
| [templates](templates/README.md) | Modelos de issue e de documento | — |

Também nesta pasta: [CHANGELOG.md](CHANGELOG.md) (histórico das versões) e [CONTRIBUTING.md](CONTRIBUTING.md) (como contribuir).

## Atores

| ID | Ator | No banco | Descrição |
|:---|:---|:---|:---|
| ACT-01 | **Tutor** | `tutor` | Dono do pet. Cadastra pets, busca cuidadores, conversa, solicita, aceita o termo e avalia o cuidador. |
| ACT-02 | **Cuidador** | `caregiver` | Pessoa do bairro que hospeda, passeia ou busca e entrega pets. Configura a oferta, aceita ou recusa pedidos e avalia tutor e pet. |
| ACT-03 | **Equipe da plataforma** | `staff_users (analyst, support, admin)` | Analisa pedidos de selo, denúncias e disputas e aplica bloqueios. |
| ACT-04 | **Visitante** | — | Pessoa sem conta. Vê as boas-vindas e cria a conta. |

## Catálogo de casos de uso

UC-01 a UC-08 vêm do PM Canvas, UC-09 a UC-11 são de pagamento (fora do banco v5, pendência P1) e UC-12 a UC-17 foram acrescentados na Milestone 3 para cobrir requisitos que não tinham caso de uso. A especificação de cada um está em [05-modelagem/casos-de-uso.md](05-modelagem/casos-de-uso.md).

| ID | Caso de uso | Atores | Requisitos | Origem |
|:---|:---|:---|:---|:---|
| [UC-01](05-modelagem/casos-de-uso.md#uc-01--cadastrar-pet) | Cadastrar pet | Tutor | RF-14 a RF-19 | Grupo (PM Canvas) |
| [UC-02](05-modelagem/casos-de-uso.md#uc-02--buscar-cuidadores) | Buscar cuidadores | Tutor | RF-20 a RF-24 | Grupo (PM Canvas) |
| [UC-03](05-modelagem/casos-de-uso.md#uc-03--solicitar-serviço-via-chat) | Solicitar serviço via chat | Tutor | RF-33, RF-35, RF-36, RF-38, RF-39 | Grupo (PM Canvas) |
| [UC-04](05-modelagem/casos-de-uso.md#uc-04--avaliar-prestação-de-serviço) | Avaliar prestação de serviço | Tutor | RF-43, RF-46 | Grupo (PM Canvas) |
| [UC-05](05-modelagem/casos-de-uso.md#uc-05--configurar-perfil-e-agenda) | Configurar perfil e agenda | Cuidador | RF-25, RF-26, RF-27, RF-30, RF-31, RF-32 | Grupo (PM Canvas) |
| [UC-06](05-modelagem/casos-de-uso.md#uc-06--gerenciar-solicitações) | Gerenciar solicitações | Cuidador | RF-37, RF-49 | Grupo (PM Canvas) |
| [UC-07](05-modelagem/casos-de-uso.md#uc-07--avaliar-tutor-e-pet) | Avaliar tutor e pet | Cuidador | RF-44, RF-45, RF-47 | Grupo (PM Canvas) |
| [UC-08](05-modelagem/casos-de-uso.md#uc-08--assinar-termos-de-responsabilidade) | Assinar termos de responsabilidade | Tutor, Cuidador | RF-34, RF-40, RF-41, RF-42, RF-53 | Grupo (PM Canvas) |
| [UC-09](05-modelagem/casos-de-uso.md#uc-09--cadastrar-forma-de-pagamento) | Cadastrar forma de pagamento | Tutor | RF-54 | Grupo (issues RF de pagamento) |
| [UC-10](05-modelagem/casos-de-uso.md#uc-10--pagar-serviço-confirmado) | Pagar serviço confirmado | Tutor | RF-55, RF-57, RF-58, RF-59, RF-60 | Grupo (issues RF de pagamento) |
| [UC-11](05-modelagem/casos-de-uso.md#uc-11--liquidar-e-repassar-ao-cuidador) | Liquidar e repassar ao cuidador | Cuidador | RF-56, RF-61 | Grupo (issues RF de pagamento) |
| [UC-12](05-modelagem/casos-de-uso.md#uc-12--criar-conta-e-acessar) | Criar conta e acessar | Visitante, Tutor, Cuidador | RF-01 a RF-07 | Acrescentado na M3 |
| [UC-13](05-modelagem/casos-de-uso.md#uc-13--gerenciar-a-própria-conta) | Gerenciar a própria conta | Tutor, Cuidador | RF-08 a RF-13 | Acrescentado na M3 |
| [UC-14](05-modelagem/casos-de-uso.md#uc-14--pedir-selo-de-profissional) | Pedir selo de profissional | Cuidador | RF-28, RF-29 | Acrescentado na M3 |
| [UC-15](05-modelagem/casos-de-uso.md#uc-15--acompanhar-serviços-e-notificações) | Acompanhar serviços e notificações | Tutor, Cuidador | RF-48, RF-50 | Acrescentado na M3 |
| [UC-16](05-modelagem/casos-de-uso.md#uc-16--denunciar-ou-bloquear-usuário) | Denunciar ou bloquear usuário | Tutor, Cuidador | RF-51 | Acrescentado na M3 |
| [UC-17](05-modelagem/casos-de-uso.md#uc-17--moderar-denúncias-selos-e-disputas) | Moderar denúncias, selos e disputas | Equipe da plataforma | RF-52 | Acrescentado na M3 |

## Convenções de IDs

Os mesmos IDs aparecem em todos os documentos, no board e no Figma.

| Prefixo | O que identifica | Exemplo | Onde está a lista |
|:---|:---|:---|:---|
| ACT-NN | Ator | ACT-01 Tutor | [Atores](#atores) |
| UC-NN | Caso de uso | UC-03 Solicitar serviço via chat | [05-modelagem/casos-de-uso.md](05-modelagem/casos-de-uso.md) |
| RF-NN | Requisito funcional | RF-36 Envio da solicitação | [03-requisitos/requisitos-funcionais.md](03-requisitos/requisitos-funcionais.md) |
| RNF-NN | Requisito não funcional | RNF-05 Privacidade e LGPD | [03-requisitos/requisitos-nao-funcionais.md](03-requisitos/requisitos-nao-funcionais.md) |
| RNNN | Regra de negócio (numeração do PM Canvas, sem hífen) | RN04 Restrição de capacidade e saúde | [03-requisitos/requisitos-funcionais.md](03-requisitos/requisitos-funcionais.md#regras-de-negócio) |
| US-NNN | História de usuário (duas por requisito) | US-042 | [03-requisitos/historias-de-usuario.md](03-requisitos/historias-de-usuario.md) |
| T-PUB-NN, T-TUT-NN, T-CUI-NN | Tela da página ML3 - FLUXO - SD do Figma (público, tutor, cuidador), com o código do Figma ao lado | T-TUT-61 · REQ01 Solicitar serviço | [04-prototipo/wireframes](04-prototipo/wireframes/README.md) |
| PT-NN, TP-NNN | Fluxo e tela de protótipo planejados na M2 (cards do board) | PT-06, TP-026 | [04-prototipo/README.md](04-prototipo/README.md) |
| DC-NN, DI-NNN | Card guarda-chuva e item de trabalho da M3 | DC-01, DI-005 | [03-requisitos/backlog.md](03-requisitos/backlog.md) |
| ADR-NNN | Registro de decisão | ADR-002 Pagamento fora da plataforma | [adr](adr/README.md) |
| P1 a P5 | Pendência de consistência entre requisitos e banco | P1 Pagamento | [07-rastreabilidade/lacunas.md](07-rastreabilidade/lacunas.md) |
| L-NN | Lacuna de rastreabilidade | L-01 | [07-rastreabilidade/lacunas.md](07-rastreabilidade/lacunas.md) |

Cada documento abre com o título e a linha "Fábrica de Software I · Milestone · assunto".

## Divergências conhecidas

Pontos em que as fontes do projeto não batem. Estão registrados para decisão do grupo, sem correção silenciosa.

| Divergência | Situação | Detalhes |
|:---|:---|:---|
| Documentação montada com 35 telas de páginas antigas do Figma; a fonte atual é a página ML3 - FLUXO - SD (159 telas, sem pagamento) | Corrigido em 01/12/2026 | [conferencia-ml3.md](04-prototipo/conferencia-ml3.md) |
| RF-54 a RF-61 e RNF-06 (pagamento) ainda constam como ativos no board e no PM Canvas; banco e protótipo final já não têm pagamento | Pendência P1, ADR-002 | [lacunas.md](07-rastreabilidade/lacunas.md) |
| Contas separadas (RN07 antiga) ou uma conta por CPF com dois papéis | Decidido: uma conta por CPF (ADR-001, P2 encerrada); texto da tela A04 corrigido no Figma | [lacunas.md](07-rastreabilidade/lacunas.md) |
| Rótulos de RF das seções 02 e 04 da página ML3 - FLUXO - SD não batem com as telas | Corrigido no Figma em 01/12/2026 | [conferencia-ml3.md](04-prototipo/conferencia-ml3.md) |
| Numeração antiga dos casos de uso (UC01 a UC21) nos rascunhos da M3 | Diagramas refeitos com UC-01 a UC-17 | [divergencias-m2.md](05-modelagem/ocl/divergencias-m2.md) |
| Cards DC-01 e DI-001 a DI-004 citam o banco v2 (63 tabelas, 116 FKs, 23 triggers); o repositório tem a v5 (54, 99, 21) | Contagens da v5 valem; os 21 triggers e os 26 índices da v5 consolidam DI-004 e DI-005 (L-08 encerrada); arquivos das versões v2 e v3 não estão no repositório | [divergencias-m2.md](05-modelagem/ocl/divergencias-m2.md) |
| Métricas da M2: painel do FSLab (lead time de 10,7 dias) e export das issues (cards criados e fechados em lote em 12 e 13/10) | As duas leituras estão registradas | [metricas](02-processo/metricas/README.md) |
| RF-43 aparece duas vezes no PM Canvas | Pendência P5 | [lacunas.md](07-rastreabilidade/lacunas.md) |
| O export JSON das issues (`tools/gitlab.json`) não traz DC-02 e DI-006 a DI-010, que aparecem no catálogo dos painéis; DI-015 não existe e DI-019 (nota do cliente) foi removido | Incluídos no backlog, sem datas (fora das métricas) | [backlog.md](03-requisitos/backlog.md#cards-da-milestone-3) |
| Dados de exemplo das telas: o tutor do Rex aparece como João Pedro (C03, CH_C01) e como Carlos (RET01, C01); o perfil da Marina Rocha mostra "São Paulo, SP", mas o projeto é de Vilhena | Corrigido no Figma em 01/12/2026 | [conferencia-ml3.md](04-prototipo/conferencia-ml3.md) |
| Rascunho dos cards DI-012 e DI-019 citava "Daniele" como cliente; o cliente é o Matheus | Corrigir no card | [backlog.md](03-requisitos/backlog.md#cards-da-milestone-3) |
| O board é lido desde 22/06/2026 (criação do projeto no GitLab); as aulas e o PM Canvas começam em 21/07/2026 | As duas datas estão registradas | [metricas](02-processo/metricas/README.md) |
| Nome do integrante aparece como "Erick" nos materiais da M1 e como "Erik Vinicius" no Figma e no GitLab (`erik-beatto`) | A documentação usa Erik Vinícius | [09-entregas](09-entregas/README.md) |

## Como os arquivos são gerados

Tabelas, matrizes e diagramas saem dos scripts de [`tools/`](../tools/README.md), a partir do export do board (`gitlab.json`) e do script do banco (`schema.json`). Para refazer tudo: `cd tools && sh build_docs.sh`.
