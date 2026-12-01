# PROJETO DE SOFTWARE

## *Stakeholders*
|NOME|PAPEL|
|:---|:---|
|Matheus|Cliente|
|Orientação da disciplina Fábrica de Software I|Mentoria e avaliação|
|Tutores e cuidadores de Vilhena|Usuários finais|


# Sumário

* [RESUMO DO PROJETO](#resumo-do-projeto)
* [INTRODUÇÃO](#introdução)
  * [PROPÓSITO DESTE DOCUMENTO](#propósito-deste-documento)
  * [CONCEPÇÃO DO SISTEMA](#concepção-do-sistema)
* [DESCRIÇÃO GERAL](#descrição-geral)
  * [USUÁRIOS DO SISTEMA](#usuários-do-sistema)
  * [ABRANGÊNCIA E SISTEMAS SIMILARES](#abrangência-e-sistemas-similares)
  * [SUPOSIÇÕES E DEPENDÊNCIAS](#suposições-e-dependências)
* [ESTUDO DE VIABILIDADE](#estudo-de-viabilidade)
* [PM CANVAS](#pm-canvas)
* [METODOLOGIA ADOTADA NO DESENVOLVIMENTO](#metodologia-adotada-no-desenvolvimento)
  * [MÉTRICAS](#métricas)
  * [DIFICULDADES E APRENDIZADOS](#dificuldades-e-aprendizados)
* [REQUISITOS DO SOFTWARE](#requisitos-do-software)
  * [MINIMUNDO](#minimundo)
  * [REQUISITOS FUNCIONAIS](#requisitos-funcionais)
  * [REQUISITOS NÃO FUNCIONAIS](#requisitos-não-funcionais)
  * [REGRAS DE NEGÓCIO](#regras-de-negócio)
  * [USER STORIES](#user-stories)
  * [PENDÊNCIAS DE CONSISTÊNCIA COM O BANCO DE DADOS](#pendências-de-consistência-com-o-banco-de-dados)
* [PROTOTIPAGEM](#prototipagem)
* [MODELO LÓGICO DO BANCO DE DADOS](#modelo-lógico-do-banco-de-dados)
  * [DICIONÁRIO DE DADOS](#dicionário-de-dados)
  * [TRIGGERS](#triggers)
  * [ÍNDICES DE PERFORMANCE](#índices-de-performance)
* [DIAGRAMA DE ESTADOS](#diagrama-de-estados)
* [DIAGRAMA DE ATIVIDADES](#diagrama-de-atividades)
* [DIAGRAMA DE SEQUÊNCIA](#diagrama-de-sequência)
* [DIAGRAMA DE CLASSES](#diagrama-de-classes)
* [DIAGRAMA DE CASOS DE USO](#diagrama-de-casos-de-uso)
  * [ESPECIFICAÇÃO DOS CASOS DE USO](#especificação-dos-casos-de-uso)
* [REFERÊNCIAS](#referências)


# RESUMO DO PROJETO

|ITEM|DETALHES|
|:---|:---|
|NOME| Wagtail · Petsitter de Bairro |
|MEMBROS DO PROJETO| Amara Liz, Erick, João G. e Mariana |
|CLIENTE| Matheus |
|PRINCIPAL OBJETIVO| Entregar até 08/12/2026 o protótipo de uma plataforma que liga tutores de pets a cuidadores do bairro, em que o tutor cadastra seus pets e solicita serviços de hospedagem, passeio e busca/entrega. |
|BENEFÍCIOS ESPERADOS| Busca rápida por cuidadores capacitados para os tutores, visibilidade e renda extra para os cuidadores, e mais segurança na combinação: termo de responsabilidade, CPF obrigatório, avaliação nos dois sentidos e selo de profissional. |
|INÍCIO E TÉRMINO PREVISTOS| 21/07/2026 - 08/12/2026 |
|ENTREGAS (MILESTONES)| Milestone 1: 15/09/2026 · Milestone 2: 20/10/2026 · Milestone 3 (Final): 08/12/2026 · Avaliação da Fábrica: 15/12/2026 |
|LINKS| [PM Canvas](https://fspet-kappa.vercel.app/) · [Protótipo no Figma](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow) · [Board no GitLab](https://gitlab.fslab.dev/fabrica-de-software-i-2026/projeto7) |


# INTRODUÇÃO

Hoje, quem precisa viajar ou passar o dia fora depende de indicação informal no grupo do bairro para encontrar alguém que cuide do pet. Não dá para comparar avaliações, ver quem está livre no dia, saber se a pessoa aceita aquele animal nem registrar o que foi combinado.

O Wagtail liga o **tutor** a **cuidadores** da vizinhança, do primeiro contato ao fim do serviço. O tutor cadastra os pets com perfil de saúde e temperamento, busca cuidadores compatíveis perto de casa, combina tudo pelo chat e envia uma solicitação formal. O cuidador configura o que oferece (preço, agenda, espécies, portes e filtros de aceite), aceita ou recusa os pedidos e, ao fim, as duas partes se avaliam.

## PROPÓSITO DESTE DOCUMENTO

Este documento descreve o projeto de software do Wagtail: o problema que ele resolve, para quem foi criado, os requisitos levantados, o protótipo, o modelo de dados e os diagramas UML que orientam o desenvolvimento. O escopo da Fábrica de Software I é elicitação e análise. Não há código da aplicação nesta fase.

## CONCEPÇÃO DO SISTEMA

Métodos usados para obter os requisitos:
  * Reuniões com o cliente (Matheus) e mentorias da disciplina.
  * Análise de plataformas existentes (DogHero, PetBacker) e da combinação informal em grupos de bairro.
  * Validação do protótipo e do banco de dados nas entregas de milestone.

[ [INÍCIO](#projeto-de-software) ]


# DESCRIÇÃO GERAL

## Usuários do sistema

| USUÁRIO | DESCRIÇÃO |
|:---|:---|
| **Tutor** | Dono do pet. Cadastra os pets, busca cuidadores, conversa pelo chat, solicita e cancela serviços, aceita o termo de serviço e avalia o cuidador. |
| **Cuidador** | Pessoa do bairro que hospeda, passeia ou busca e entrega pets. Configura preço, agenda, espécies, portes e filtros de aceite, pede o selo de profissional, aceita ou recusa pedidos, envia o retorno sobre o pet e avalia o tutor e o pet. |
| **Equipe da plataforma** | Equipe interna (`staff_users`) que analisa pedidos de selo, denúncias e disputas, e aplica bloqueios de conta. |
| **Visitante** | Pessoa sem cadastro. Vê as telas de boas-vindas e pode criar a conta. |

## Abrangência e sistemas similares

O Wagtail cobre o ciclo do cuidado com o pet: cadastro do pet, busca do cuidador, combinação pelo chat, solicitação, aceite do termo, execução do serviço, retorno sobre o pet, avaliação e moderação (denúncias, bloqueios e disputas).

### Sistemas similares:
* DogHero
* PetBacker
* Hotéis para pets, creches e clínicas veterinárias com hospedagem
* Grupos de WhatsApp e Facebook do bairro (gratuitos, mas sem avaliação nem respaldo)

## Suposições e dependências

* O cliente (Matheus) estará disponível para validar decisões ao longo do projeto.
* Há demanda real de tutores e cuidadores em Vilhena dispostos a usar a plataforma.
* Os usuários têm smartphone com navegador atualizado e GPS habilitado.
* A busca por proximidade depende da geolocalização do navegador ou do endereço de referência.
* O envio de códigos de verificação depende de serviços de e-mail e SMS.


# ESTUDO DE VIABILIDADE

O projeto é viável dentro do calendário da disciplina porque o escopo da Fábrica de Software I é a análise: requisitos, protótipo navegável no Figma e modelo de dados completo, sem implementação. O orçamento fixo é de **R$ 12.613,20**: 4 pessoas × 150 h × R$ 20,00/h = R$ 12.000,00, mais o plano de IA Claude Pro por 6 meses (US$ 20,00/mês) = R$ 613,20.

Os principais riscos técnicos foram tratados já no modelo de dados: o chat em tempo real (mensagens com `client_message_id` para evitar duplicidade), a burla do banimento por CPF (hash único do CPF e registro de tentativas) e a exposição de dados sensíveis (colunas criptografadas e log imutável de acesso ao endereço).


# PM CANVAS

O Project Model Canvas foi elaborado no Milestone 1 e está publicado em [fspet-kappa.vercel.app](https://fspet-kappa.vercel.app/).

## Justificativa

* Tutores não têm com quem deixar o pet ao viajar ou trabalhar.
* A combinação atual é informal (conhecidos, grupos de bairro).
* Não há avaliação, filtro de compatibilidade nem termo de responsabilidade.

## Objetivo SMART

Entregar até 08/12/2026 o protótipo do sistema que permita ao tutor cadastrar pets e solicitar serviços.

## Benefícios

* Facilidade e agilidade na busca por profissionais capacitados, para os tutores.
* Visibilidade e renda extra para os cuidadores.
* Segurança: termos, CPF, avaliação mútua e selo profissional.

## Demais blocos do Canvas

| BLOCO | RESUMO |
|:---|:---|
| Produto | Plataforma com perfis separados de Tutor e Cuidador. Serviços: hospedagem, passeio e busca/entrega. Formato em aberto: app nativo ou site responsivo. |
| Stakeholders e fatores externos | Cliente (Matheus), orientação da disciplina, usuários finais (tutores e cuidadores de Vilhena) e o próximo grupo que pode herdar o projeto. Concorrentes: DogHero, PetBacker, hotéis para pets e grupos informais. |
| Equipe | Amara, Erick, João G. e Mariana, todos atuando na elicitação de requisitos, na modelagem de dados e nos wireframes. |
| Premissas | Cliente disponível para validar decisões, demanda real em Vilhena e usuários com smartphone, navegador atualizado e GPS. |
| Riscos | Complexidade do chat em tempo real, banimento por CPF contornado com documento de terceiro, perda de contexto na troca de grupo e exposição de dados sensíveis (LGPD). |
| Restrições | Prazo limitado ao calendário da disciplina e orçamento fixo de R$ 12.613,20. |
| Entregas | E1 (15/09): PM Canvas, requisitos e métricas · E2 (20/10): wireframes, protótipos e site map no Figma · E3 (08/12): modelagem do banco de dados. |
| Linha do tempo | 21 encontros às terças, de 4 h cada. |
| Custos | R$ 12.000,00 de equipe e R$ 613,20 de ferramenta de IA. Total: R$ 12.613,20. |

[ [INÍCIO](#projeto-de-software) ]


# METODOLOGIA ADOTADA NO DESENVOLVIMENTO

A equipe usa **Kanban** no board do GitLab (`fabrica-de-software-i-2026/projeto7`), com as colunas `workflow::Opened`, `workflow::Doing` e `workflow::Closed` e limite de 1 card em Doing por pessoa. Cards `DC-*` agrupam entregas (guarda-chuva) e cards `DI-*` são os itens de trabalho. O protótipo foi feito no **Figma** e o banco de dados no **MySQL Workbench**.

## Planejamento por marcos

| MARCO | PERÍODO | ENTREGAS | SITUAÇÃO |
|:---|:---|:---|:---|
| Milestone 1 | 21/07 a 15/09/2026 | PM Canvas, requisitos (RF, RNF, RN), histórias de usuário e métricas | Concluído |
| Milestone 2 | 16/09 a 20/10/2026 | Wireframes, protótipo navegável, site map e primeira versão do banco | Concluído |
| Milestone 3 (Final) | 21/10 a 08/12/2026 | Banco de dados final (v5), diagramas UML, processos e documentação do projeto | Em andamento |

## Métricas

**Board completo** (dados de 30/11/2026): 314 issues, 307 em `workflow::Closed`, 5 em Doing e 2 em Opened (98% concluídas).

| RESPONSÁVEL | ISSUES | CONCLUÍDAS |
|:---|:---:|:---:|
| Amara Liz (`amara-liz`) | 81 | 79 |
| João G. (`joao-pasquali`) | 81 | 77 |
| Erick (`erik-beatto`) | 76 | 76 |
| Mariana (`mariana-zorzi`) | 76 | 75 |

### Milestone 2 (15/09 a 20/10/2026)

Números apresentados nos slides da Milestone 2, tirados do painel do FSLab:

| MÉTRICA | VALOR |
|:---|:---|
| Throughput | 147 entregas no Milestone 2 |
| Lead time (média, criação → Closed) | 10,7 dias |
| WIP no dia da apresentação | 6 |
| Cycle time (mediana, Doing → Closed) | menos de 1 hora |

**Leitura:** o painel conta a label de conclusão do quadro. As labels foram aplicadas em lote no fim, por isso o cycle time ficou abaixo de 1 hora e não mostra o tempo real de trabalho.

### Milestone 3 (21/10 a 30/11/2026)

Cards `DC-*` e `DI-*` da Milestone 3, calculados pelos eventos de label do GitLab:

| MÉTRICA | VALOR |
|:---|:---|
| Itens no ciclo | 15 (3 guarda-chuvas `DC` e 12 itens `DI`) |
| Throughput | 9 itens concluídos entre 17/11 e 30/11 (cerca de 4,5 por semana) |
| Lead time (média, criação → Closed) | 15,9 dias |
| Cycle time (média, Doing → Closed) | 7,3 dias |
| WIP em 30/11 | 5 cards em Doing (2 de Amara, 2 de João, 1 de Mariana) |
| Retrabalho (voltou para Doing) | 0 |

**Leitura:** desta vez os cards foram movidos para Doing quando o trabalho começou, e o cycle time passou de menos de 1 hora (M2) para 7,3 dias, um número que reflete o trabalho real. O WIP de 2 cards por pessoa (Amara e João) passa do limite de 1 e mostra entregas sendo fechadas em paralelo perto do prazo.

## Dificuldades e aprendizados

| DIFICULDADES | APRENDIZADOS |
|:---|:---|
| A documentação da matéria listava entregas diferentes para o Milestone 2 | Conferir o template da milestone no GitLab antes de abrir os cards |
| Banco e telas evoluíram em paralelo e divergiram | Conferir cada tela contra o banco antes de fechar o modelo |
| Telas copiadas em várias páginas do Figma, cada uma numa versão | Ter uma página de fluxo padrão como fonte única das telas |
| Mudança de escopo (ex.: pagamento fora da plataforma) não voltou para os RF | Mudança de escopo precisa voltar para o RF e para o board |
| O banco passou por cinco versões até a v5 | Registrar cada ajuste (triggers, índices, tabelas removidas) no card da versão |

[ [INÍCIO](#projeto-de-software) ]


# Requisitos do Software

A especificação segue as recomendações da norma IEEE Std-830-1998. Os requisitos estão registrados como issues no GitLab (RF-01 a RF-61 e RNF-01 a RNF-06), cada um com duas histórias de usuário.

## Minimundo

Uma plataforma conecta tutores de pets a cuidadores do mesmo bairro. Cada pessoa tem uma conta com CPF, telefone e, opcionalmente, e-mail, e atua como tutor, como cuidador ou nos dois papéis. O endereço de referência guarda bairro, cidade e coordenadas abertos para a busca, e rua, número, complemento e CEP criptografados.

O tutor cadastra seus pets com espécie, porte, data de nascimento, alergias, medicações e temperamento. O cuidador informa os serviços que oferece (hospedagem, passeio, visita, busca e entrega), com preço por hora ou diária, as espécies e portes que aceita, quantos animais recebe por vez, se aceita pets medicados, a disponibilidade semanal e os períodos em que não atende. Pode pedir o selo de profissional enviando um comprovante, que é analisado pela equipe.

O tutor busca cuidadores compatíveis por período e raio, conversa pelo chat e envia uma solicitação formal com os pets e o período. Se algum pet não atende aos filtros do cuidador, a tentativa é registrada e o pedido não sai. O cuidador aceita ou recusa. Depois do aceite, tutor e cuidador aceitam o termo de serviço vigente e o serviço fica confirmado. O cuidador recebe o pet, realiza o serviço e devolve o pet, podendo enviar um retorno sobre alimentação, comportamento e medicação. Ao fim, o tutor avalia o cuidador e o cuidador avalia o tutor e cada pet, com nota de 1 a 5 e marcadores.

Qualquer usuário pode denunciar outro. A equipe analisa a denúncia e pode bloquear a conta e banir o CPF. Disputas sobre um serviço são mediadas pela equipe. As notificações avisam sobre mensagens, solicitações e avaliações, e as essenciais não podem ser desligadas.

## Requisitos Funcionais

Os requisitos RF-01 a RF-53 estão no PM Canvas (Milestone 1). RF-34 e RF-54 a RF-61 foram incluídos no GitLab durante a Milestone 2.

{{RF_TABLE}}

## Requisitos Não Funcionais

{{RNF_TABLE}}

## Regras de Negócio

{{RN_TABLE}}

## User Stories

São {{N_US}} histórias de usuário, duas por requisito, registradas como issues no GitLab no formato "RF-xx/US-yyy · título". Cada história segue o formato "Como [perfil], quero [ação], para [benefício]" e tem critérios de aceitação no formato Dado / Quando / Então.

{{US_TABLE}}

## Pendências de consistência com o banco de dados

Pontos em que os requisitos e o banco v5 não dizem a mesma coisa. Precisam de decisão do grupo com o cliente.

| ID | PENDÊNCIA | REQUISITOS | O QUE O BANCO V5 FAZ |
|:---|:---|:---|:---|
| P1 | Pagamento pela plataforma | RF-54 a RF-61, RNF-06, US-031 a US-069 (parte) | Não tem tabelas de pagamento, repasse, estorno, cobrança extra nem dados de recebimento. Nos slides da Milestone 2, o pagamento foi definido como combinado direto no chat, fora da plataforma. Os RF de pagamento precisam ser retirados ou marcados como fora do escopo. |
| P2 | Contas separadas para tutor e cuidador | RN07, RF-02, US-004 | Usa uma conta por CPF (`cpf_hash` único) com os dois papéis em `user_roles` e o papel ativo em `users.active_role`. Não é possível ter duas contas com o mesmo CPF. |
| P3 | Taxa de busca e entrega | RF-34, US-029 | `caregiver_profiles.offers_pickup_delivery` e `services.pickup_mode` existem, mas não há coluna de taxa. O valor fica só em `total_amount_cents`. |
| P4 | Política de cancelamento | RF-39, US-048, US-049 | Guarda quem cancelou, quando e o motivo, mas não há tabela de política (prazos e percentuais). |
| P5 | RF-43 duplicado no PM Canvas | RF-43 | O Canvas tem duas linhas RF43. O GitLab usa RF-43 só para a avaliação do cuidador; a avaliação mútua ficou em RF-43 e RF-44. |

[ [INÍCIO](#projeto-de-software) ]


# Prototipagem

O protótipo navegável está no Figma: [Wagtail — Petsitter Flow](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow). As telas são mobile (393×852), com roxo para o papel de tutor e verde para o de cuidador. A página "FLUXO COMPLETO · MILESTONE 2" reúne o fluxo principal, e as páginas "Site Map · Fluxo principal" e "Site Map · Modelo do professor" trazem o mapa do site.

Mais detalhes em [PROTOTIPO/README.md](PROTOTIPO/README.md).

[ [INÍCIO](#projeto-de-software) ]


# Modelo Lógico do Banco de Dados

Banco `petssiter`, MySQL 8.0+, versão **v5**: **54 tabelas, 99 chaves estrangeiras e 21 triggers**. Script: [arquivos/petssiter_v5.sql](arquivos/petssiter_v5.sql).

Em relação à Milestone 2 (56 tabelas e 104 FKs), saíram `service_fee_changes` e `extra_charges`, porque o pagamento passou a ser combinado fora da plataforma (pendência P1).

Os diagramas seguem a notação de engenharia de informação (pé de galinha), no estilo do Astah. Os arquivos SVG estão em [MODELAGEM/BANCO](MODELAGEM/BANCO).

### Visão geral (só chaves)

![Modelo lógico completo](img/modelo_logico/modelo_logico_bd.png)

### Conta, acesso e termos

![Modelo lógico: conta, acesso e termos](img/modelo_logico/modelo_logico_conta.png)

### Pets do tutor

![Modelo lógico: pets](img/modelo_logico/modelo_logico_pets.png)

### Cuidador e oferta de serviço

![Modelo lógico: cuidador](img/modelo_logico/modelo_logico_cuidador.png)

### Serviço e chat

![Modelo lógico: serviço e chat](img/modelo_logico/modelo_logico_servico.png)

### Avaliações

![Modelo lógico: avaliações](img/modelo_logico/modelo_logico_avaliacao.png)

### Moderação, disputas e notificações

![Modelo lógico: moderação](img/modelo_logico/modelo_logico_moderacao.png)

## Dicionário de Dados

O dicionário completo, com as 54 tabelas, tipos, nulidade, padrão, chaves e descrição de cada coluna, está em [banco_de_dados/dicionario_de_dados.md](banco_de_dados/dicionario_de_dados.md).

## Triggers

| GRUPO | TRIGGERS | O QUE GARANTEM |
|:---|:---:|:---|
| Registros imutáveis | 6 | `service_term_acceptances`, `user_term_acceptances` e `address_access_logs` não aceitam UPDATE nem DELETE (prova do aceite e LGPD). |
| Aceite do termo certo | 2 | O aceite do cadastro precisa ser de termos de uso, e o aceite do serviço precisa ser do termo de serviço. |
| Papel de cuidador | 2 | Só quem tem o papel `caregiver` pode ter perfil de cuidador. |
| Avaliações | 6 | Nota de 1 a 5 e marcador do escopo certo (cuidador, tutor ou pet). O marcador "Outro" exige texto. |
| Notificações essenciais | 2 | Notificação essencial não pode ser desligada. |
| Histórico e chat | 3 | Grava cada mudança de status do serviço e atualiza a data da última mensagem da conversa. |

## Índices de performance

Além das chaves primárias, das chaves únicas e dos índices que o MySQL cria para cada chave estrangeira, o banco v5 tem **26 índices compostos** para as consultas mais frequentes das telas. A coluna de filtro vem primeiro, e a de data ou ordenação vem por último, para a consulta aproveitar o índice também no `ORDER BY`.

| TABELA | ÍNDICE (COLUNAS) | CONSULTA QUE ATENDE |
|:---|:---|:---|
| `services` | (tutor_id, status, start_at) | Tela inicial do tutor: solicitações por status e data (RF-48) |
| `services` | (caregiver_id, status, start_at) | Agenda do cuidador por dia (RF-49) |
| `services` | (status, expires_at) | Achar pedidos pendentes que passaram do prazo e marcar como expirados |
| `service_status_history` | (service_id, created_at) | Linha do tempo de um serviço |
| `messages` | (conversation_id, sent_at) | Histórico do chat em ordem de envio (RF-35) |
| `notifications` | (user_id, created_at) | Lista de notificações do usuário, das mais novas para as antigas (RF-50) |
| `notifications` | (user_id, read_at) | Contador de notificações não lidas |
| `caregiver_unavailability` | (caregiver_id, starts_at, ends_at) | Conferir se o cuidador está livre no período buscado (RF-20) |
| `caregiver_weekly_availability` | (caregiver_id, weekday) | Disponibilidade do cuidador em cada dia da semana (RF-26) |
| `user_addresses` | (latitude, longitude) | Busca de cuidadores por raio (RF-21, RNF-03) |
| `user_addresses` | (user_id, deleted_at) | Endereço atual do usuário, sem os excluídos |
| `pets` | (tutor_id, deleted_at) | Meus pets, sem os removidos (RF-15) |
| `caregiver_reviews` | (caregiver_id, created_at, rating) | Nota média e evolução da reputação do cuidador (RF-46, US-089) |
| `tutor_reviews` | (tutor_id, created_at, rating) | Reputação do tutor vista pelos cuidadores (RN11) |
| `pet_reviews` | (caregiver_id, created_at) | Avaliações de pets feitas por um cuidador |
| `badge_requests` | (caregiver_id, status) | Pedido de selo em análise de um cuidador (RF-28) |
| `badge_requests` | (status, submitted_at) | Fila de análise de selos da equipe, por ordem de envio |
| `reports` | (reported_id, status) | Denúncias que procedem contra um usuário, para a política de banimento (RN05) |
| `reports` | (status, created_at) | Fila de denúncias da equipe, por ordem de chegada |
| `account_blocks` | (user_id, lifted_at) | Saber se o usuário tem bloqueio ativo (RF-52) |
| `disputes` | (service_id, status) | Disputa aberta de um serviço |
| `address_access_logs` | (owner_id, accessed_at) | "Quem acessou meus dados", em ordem de data (US-131) |
| `data_deletion_requests` | (status, due_at) | Pedidos de exclusão de dados pendentes, por prazo (LGPD) |
| `user_sessions` | (user_id, revoked_at, expires_at) | Sessões ativas, para sair de todos os aparelhos (US-010) |
| `verification_codes` | (user_id, purpose, consumed_at) | Código de verificação ainda válido para a finalidade |
| `search_alerts` | (species_id, cancelled_at, notified_at) | Alertas de busca ainda pendentes de aviso, por espécie |

Índices únicos que também protegem regras de negócio:

* `messages (conversation_id, sender_id, client_message_id)`: impede mensagem duplicada quando o aparelho reenvia (RNF-04).
* `conversations (tutor_id, caregiver_id)`: uma conversa por par tutor–cuidador.
* `service_term_acceptances (service_id, party)`: um aceite do termo por parte em cada serviço (RN02).
* `caregiver_reviews (service_id)`, `tutor_reviews (service_id)` e `pet_reviews (service_id, pet_id)`: uma avaliação por serviço (e por pet).
* `users (cpf_hash)`: um cadastro por CPF (RN08).

Os índices `caregiver_profiles (user_id, role)` e `users (id, active_role)` sustentam as chaves estrangeiras compostas que garantem o papel do usuário.

**Pendente (card DI-005):** os ajustes P-01 a P-06 e os tempos medidos antes e depois (em ms) estão no arquivo `alteracoes-banco-v3-performance.md`, que ainda não está no repositório. Ficam para decidir: guardar o UUID como `BINARY(16)` em vez de `CHAR(36)` e manter a nota média do cuidador já calculada em uma coluna (`rating_avg`).

[ [INÍCIO](#projeto-de-software) ]


# Diagrama de Estados

Ciclo de vida do serviço (`services.status`). Cada transição é gravada em `service_status_history` por trigger.

![Diagrama de estados do serviço](img/estados/estados_do_servico.png)


# Diagrama de Atividades

### Ciclo do serviço, da busca à avaliação

![Diagrama de atividades do ciclo do serviço](img/atividades/atividades_ciclo_do_servico.png)

### Denúncia e bloqueio de conta

![Diagrama de atividades da denúncia](img/atividades/atividades_denuncia.png)


# Diagrama de Sequência

### Criar conta com CPF (UC01)

![Diagrama de sequência do cadastro](img/sequencia/sequencia_cadastrar_conta.png)

### Solicitar serviço pelo chat (UC06)

![Diagrama de sequência da solicitação](img/sequencia/sequencia_solicitar_servico.png)

### Aceitar solicitação e confirmar serviço (UC13, UC09)

![Diagrama de sequência da confirmação](img/sequencia/sequencia_confirmar_servico.png)


# Diagrama de Classes

Classes de domínio derivadas do banco v5, uma figura por área. As chaves estrangeiras viraram associações com multiplicidade. Classes de outras áreas aparecem só com o nome.

### Conta, acesso e termos

![Classes: conta](img/classes/classes_conta.png)

### Pets do tutor

![Classes: pets](img/classes/classes_pets.png)

### Cuidador e oferta de serviço

![Classes: cuidador](img/classes/classes_cuidador.png)

### Serviço e chat

![Classes: serviço](img/classes/classes_servico.png)

### Avaliações

![Classes: avaliações](img/classes/classes_avaliacao.png)

### Moderação, disputas e notificações

![Classes: moderação](img/classes/classes_moderacao.png)


# Diagrama de Casos de Uso

### Diagrama geral

![Diagrama geral de casos de uso](img/casos_de_uso/diagrama_casos_de_uso.png)

### Conta e pets

![Casos de uso: conta e pets](img/casos_de_uso/caso_uso_conta_e_pets.png)

### Busca, chat e contratação

![Casos de uso: busca e contratação](img/casos_de_uso/caso_uso_busca_e_contratacao.png)

### Pós-serviço e moderação

![Casos de uso: pós-serviço e moderação](img/casos_de_uso/caso_uso_pos_servico_e_moderacao.png)

## Especificação dos Casos de Uso

{{UC_SPECS}}
[ [INÍCIO](#projeto-de-software) ]


# REFERÊNCIAS

* [UML 2.5](https://www.omg.org/spec/UML/2.5/About-UML/)
* [Práticas para Especificação de Requisitos IEEE-830](https://ieeexplore.ieee.org/document/720574)
* [Lei Geral de Proteção de Dados (Lei nº 13.709/2018)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)
* [Project Model Canvas](https://pmcanvas.com.br/)
* [MySQL 8.0 Reference Manual](https://dev.mysql.com/doc/refman/8.0/en/)
