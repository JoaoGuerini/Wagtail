# PROJETO DE SOFTWARE

## *Stakeholders*

| NOME | CARGO | OBSERVAÇÃO |
|:---|:---|:---|
| Orientação da disciplina | Professor / Mentoria e Avaliação | Fábrica de Software I · IFRO Campus Vilhena |
| Matheus | Cliente do projeto | Validação de escopo, requisitos e entregas |
| Amara Liz | Integrante da equipe | Elicitação, prototipação e modelagem (ADS · IFRO Vilhena) |
| Erik Vinícius | Integrante da equipe | Elicitação, prototipação e modelagem (ADS · IFRO Vilhena) |
| João Guerini | Integrante da equipe | Elicitação, prototipação e modelagem (ADS · IFRO Vilhena) |
| Mariana Zorzi | Integrante da equipe | Elicitação, prototipação e modelagem (ADS · IFRO Vilhena) |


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
  * [RASTREABILIDADE](#rastreabilidade)
  * [USER STORIES](#user-stories)
  * [ALINHAMENTO COM O BANCO DE DADOS](#alinhamento-com-o-banco-de-dados)
* [PROTOTIPAGEM](#prototipagem)
* [MODELO LÓGICO DO BANCO DE DADOS](#modelo-lógico-do-banco-de-dados)
  * [DICIONÁRIO DE DADOS](#dicionário-de-dados)
* [DIAGRAMA DE ESTADOS E ATIVIDADES](#diagrama-de-estados-e-atividades)
* [DIAGRAMA DE SEQUÊNCIA](#diagrama-de-sequência)
* [DIAGRAMA DE CLASSES](#diagrama-de-classes)
* [DIAGRAMA DE CASOS DE USO](#diagrama-de-casos-de-uso)
  * [ESPECIFICAÇÃO DOS CASOS DE USO](#especificação-dos-casos-de-uso)
* [REFERÊNCIAS](#referências)


# RESUMO DO PROJETO

| ITEM | DETALHES |
|:---|:---|
| NOME | **Wagtail — Petsitter de Bairro** |
| DISCIPLINA / INSTITUIÇÃO | Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 |
| MEMBROS DO PROJETO | Amara Liz, Erik Vinícius, João Guerini e Mariana Zorzi (todos atuando em todo o processo) |
| CLIENTE | Matheus |
| PRINCIPAL OBJETIVO | Entregar até 08/12/2026 o protótipo do sistema que permita ao tutor cadastrar pets e solicitar serviços (hospedagem, passeio, visita e busca/entrega) junto a cuidadores compatíveis do bairro. |
| BENEFÍCIOS ESPERADOS | Facilidade e agilidade na busca por profissionais capacitados para tutores; visibilidade e renda extra para cuidadores; segurança por meio de CPF obrigatório, termos de responsabilidade, avaliação mútua e selo profissional. |
| ESCOPO DA DISCIPLINA | Elicitação de requisitos, prototipação no Figma, diagramas UML e modelagem do banco de dados (`petssiter.sql`). O fluxo de pagamento dentro do aplicativo foi removido do escopo: o valor é combinado diretamente entre tutor e cuidador pelo chat. |
| ENTREGAS (MILESTONES) | Milestone 1 (15/09/2026): PM Canvas, requisitos e métricas · Milestone 2 (20/10/2026): wireframes, protótipos, site map, UML e modelagem do banco · Milestone 3 (08/12/2026): modelagem final do banco e consolidação do protótipo sem pagamentos · Avaliação da Fábrica: 15/12/2026 |


# INTRODUÇÃO

Atualmente, tutores que precisam viajar ou passar o dia fora trabalhando dependem de combinações informais com conhecidos ou grupos de bairro em redes sociais (WhatsApp e Facebook) para deixar seus pets. Esse processo não oferece histórico de avaliações, filtro de compatibilidade com a saúde e o temperamento do animal, controle de agenda nem termo de responsabilidade formal entre as partes.

O **Wagtail — Petsitter de Bairro** é uma plataforma mobile-first que conecta tutores a cuidadores da vizinhança (com foco inicial em Vilhena/RO), cobrindo desde o cadastro com CPF e ficha completa do pet até a busca geolocalizada compatível, negociação pelo chat interno, aceite mútuo de termos de responsabilidade, acompanhamento com retorno sobre o pet e avaliação nos dois sentidos. O pagamento é combinado diretamente entre as partes no chat, fora da plataforma.


## PROPÓSITO DESTE DOCUMENTO

Este documento consolida a especificação completa do projeto **Wagtail**: concepção (Project Model Canvas), metodologia e métricas de processo, requisitos funcionais, não funcionais e regras de negócio, protótipo no Figma (`ML3 - FLUXO - SD`), modelo lógico e dicionário de dados do banco `petssiter` (54 tabelas e 21 triggers) e diagramas UML que servirão de base para implementação nas fases seguintes.


## CONCEPÇÃO DO SISTEMA

Métodos utilizados para elicitação e validação:

* Reuniões de elicitação e validação contínua com o cliente do projeto (**Matheus**).
* Estruturação da visão de produto com **Project Model Canvas** (José Finocchio Júnior).
* Análise de concorrentes nacionais, locais e canais informais.
* Rastreabilidade ponta a ponta entre requisitos (`RF`/`RNF`), histórias de usuário (`US`), issues no GitLab, telas no Figma e tabelas/triggers do banco MySQL.
* Revisões periódicas nas monitorias e apresentações de Milestone da disciplina Fábrica de Software I.


# DESCRIÇÃO GERAL


## Usuários do sistema

| USUÁRIO | DESCRIÇÃO |
|:---|:---|
| **Tutor** | Pessoa que possui pets e busca cuidadores por proximidade e compatibilidade. Cadastra pets (saúde, alergias, medicações e temperamento), busca cuidadores, negocia pelo chat, solicita serviços, aceita termos de responsabilidade, acompanha o atendimento e avalia o cuidador. Identidade visual: **roxo**. |
| **Cuidador** | Profissional ou cuidador local que oferece hospedagem, passeio, visita e/ou busca e entrega. Configura preços de referência, agenda semanal, indisponibilidades, filtros de aceite e selo profissional, gerencia pedidos recebidos, aceita termos, envia retorno sobre o pet e avalia tutor e pet. Identidade visual: **verde**. |
| **Equipe Interna (Staff)** | Analistas, suporte e administradores (`staff_users`) responsáveis por analisar solicitações de selo profissional (`badge_requests`), moderar denúncias (`reports`), aplicar/revogar bloqueios (`account_blocks`) e resolver disputas (`disputes`). |
| **Visitante** | Usuário ainda não autenticado. Visualiza as telas de boas-vindas, escolhe o perfil inicial e realiza cadastro com CPF obrigatório ou login. |

> **Nota sobre papéis:** No Milestone 1, a regra inicial (`RN07`) previa contas separadas para tutor e cuidador. A partir do Milestone 2, o escopo evoluiu para permitir que uma mesma conta possua os dois papéis (`user_roles`) e alterne entre eles na interface (`users.active_role`), mantendo fluxos separados e cores distintas para evitar ambiguidade.


## Abrangência e sistemas similares

O Wagtail abrange todo o ciclo de conexão e cuidado de pets no bairro: cadastro com CPF, perfil do pet, oferta e agenda do cuidador, busca geolocalizada compatível, chat interno, solicitação formal, termos de responsabilidade imutáveis, retorno de acompanhamento, avaliação mútua e moderação/LGPD. O processamento de pagamentos dentro do aplicativo foi removido do escopo: o valor de referência é exibido no resumo e o pagamento é acertado diretamente pelo chat.

### Sistemas similares e concorrentes

* **Plataformas nacionais:** DogHero e PetBacker.
* **Alternativas locais:** hotéis para pets, creches e clínicas veterinárias com hospedagem em Vilhena.
* **Canais informais:** grupos de WhatsApp/Facebook e indicações de conhecidos (gratuitos, porém sem avaliação, filtro de compatibilidade ou respaldo formal).


## Suposições e dependências

* O cliente (**Matheus**) estará disponível para validar decisões de negócio ao longo do projeto.
* Há demanda real de tutores e cuidadores em Vilhena dispostos a utilizar a plataforma.
* Os usuários finais utilizam smartphone com navegador atualizado (ou app nativo, formato em aberto) e GPS habilitado; caso a permissão de GPS seja negada, o sistema usa o endereço de referência cadastrado (`RNF-03`).
* O envio de códigos de verificação (`verification_codes`) e notificações push (`push_devices`) depende de provedores externos de e-mail, SMS e mensageria push.


# ESTUDO DE VIABILIDADE

O projeto é viável dentro do calendário da disciplina (21 encontros · terças · 4h, orçamento de referência de R$ 12.613,20) por concentrar a fase de Fábrica de Software I em descoberta, especificação, prototipação clicável no Figma e modelagem física/lógica validada em MySQL (`petssiter.sql`). A remoção do gateway de pagamentos no aplicativo reduziu riscos regulatórios e técnicos nesta etapa, permitindo aprofundar os fluxos essenciais de segurança (LGPD, criptografia de CPF e endereços, log imutável de acesso ao endereço, aceite de termos e prevenção de reincidência por CPF banido).


# PM CANVAS

O Project Model Canvas foi elaborado no Milestone 1 para organizar a concepção do projeto em uma única página. Ele reúne as justificativas, o objetivo SMART, os benefícios, o produto, os requisitos, os stakeholders externos e fatores externos, a equipe, as premissas, os riscos, as restrições, o grupo de entregas, a linha do tempo e os custos.

![PM Canvas do projeto Wagtail (Petsitter)](img/pm_canvas.png)

Versão interativa: [arquivos/pm_canvas.html](01-visao/pm-canvas.html)

## Justificativas

*Passado*

* Tutores não têm com quem deixar o pet ao viajar ou trabalhar.
* Combinação atual é informal (conhecidos, grupos de bairro).
* Sem avaliação, filtro de compatibilidade ou termo de responsabilidade.

## Objetivo SMART

* Entregar até 08/12/2026 o protótipo do sistema que permita ao tutor cadastrar pets e solicitar serviços.

## Benefícios

*Futuro*

* Facilidade e agilidade na busca por profissionais capacitados, para os tutores.
* Visibilidade e renda extra para os cuidadores.
* Segurança: termos, CPF, avaliação mútua e selo profissional.

## Demais blocos do Canvas

| BLOCO | RESUMO |
|:---|:---|
| Produto | Plataforma com perfis separados de Tutor e Cuidador · Serviços: hospedagem, passeio e busca/entrega · *Formato em aberto: app nativo ou site responsivo*. |
| Requisitos | Cadastro com CPF obrigatório, em fluxos separados de Tutor e Cuidador (RF01–RF07) · Cadastro de pets com perfil de saúde e temperamento (RF14) · Busca geolocalizada por proximidade, filtrada por compatibilidade com o pet (RF20–RF24) · Configuração de perfil, agenda e filtros de aceite do cuidador (RF25–RF32) · Chat em tempo real com solicitação formal de serviço (RF35–RF36) · Aceite de termos pelos dois lados antes da confirmação (RF40–RF42) · Avaliação mútua com categorias e retorno sobre o pet (RF43–RF47) · Denúncia e bloqueio de usuários com histórico grave (RF51–RF52). |
| Stakeholders externos e fatores externos | Cliente do projeto: Matheus · Orientação da disciplina (mentoria e avaliação) · Usuários finais: tutores e cuidadores de Vilhena · Próximo grupo que pode herdar o projeto. **Concorrentes:** Plataformas nacionais: DogHero e PetBacker · Locais: hotéis pra pets, creches e veterinárias com hospedagem · Informais: grupos de WhatsApp/Facebook e conhecidos (grátis, mas sem avaliação nem respaldo). |
| Equipe | Amara, Erick, João G. e Mariana · **Papéis:** Todos atuando na elicitação de requisitos, modelagem de dados e produção de wireframes. |
| Premissas | Cliente (Matheus) estará disponível para validar decisões ao longo do projeto · Há demanda real de tutores e cuidadores em Vilhena dispostos a usar a plataforma · Usuários finais têm smartphone com navegador atualizado e GPS habilitado. |
| Riscos | Complexidade do chat em tempo real · Banimento por CPF contornado com documento de terceiro · Troca de grupo entre fases perder contexto · Exposição de dados sensíveis (LGPD). |
| Restrições | Prazo limitado ao calendário da disciplina · Orçamento fixo de R$ 12.613,20 para equipe e ferramenta de IA. |
| Grupo de entregas | E1: PM Canvas, requisitos e métricas · E2: wireframes, protótipos e site map no Figma · E3: modelagem do banco de dados. |
| Linha do tempo | *21 encontros · terças · 4h* — 15/09 · Milestone 1 — PM Canvas, requisitos e métricas · 20/10 · Milestone 2 — wireframes, protótipos e site map · 08/12 · Milestone 3 — modelagem do banco · 15/12 · Avaliação da Fábrica. |
| Custos | *6 meses · elicitação de requisitos e prototipação · média 6h/semana* — R$ 3.000,00 por colaborador (4 pessoas) — 150h a R$ 20,00/hora = R$ 12.000,00 · Plano de IA: Claude Pro, 6 meses (US$ 20,00/mês): R$ 613,20 · Total do projeto: R$ 12.613,20. |

[ [INÍCIO](#projeto-de-software) ]


# METODOLOGIA ADOTADA NO DESENVOLVIMENTO

A equipe utiliza o método **Kanban** no GitLab, acompanhando o fluxo por meio de Throughput, Lead Time, Cycle Time e WIP (via painéis FSQA/FSLab e leitura direta das colunas do board). A prototipação e a apresentação das entregas são centralizadas no **Figma** ([Wagtail — Petsitter Flow](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2596-4&p=f&t=j2A3aaDMOKEwH0px-0)).

## Planejamento por marcos

| MARCO | DATA / PERÍODO | ENTREGAS | SITUAÇÃO |
|:---|:---|:---|:---|
| **Milestone 1** | 22/06 a 15/09/2026 | PM Canvas, requisitos funcionais e não funcionais, histórias de usuário, Site Map inicial, wireframes e métricas | Concluído |
| **Milestone 2** | 15/09 a 20/10/2026 | Wireframes padronizados, protótipo clicável, Site Map revisado, diagramas UML, modelagem do banco e métricas | Concluído |
| **Milestone 3 (Final)** | 21/10 a 08/12/2026 | Consolidação do banco `petssiter.sql` (54 tabelas e 21 triggers sem pagamentos), fluxo final `ML3 - FLUXO - SD` (159 telas) e documentação completa | Em andamento |
| **Avaliação da Fábrica** | 15/12/2026 | Banca e encerramento da Fábrica de Software I | Previsto |

## Métricas

### Milestone 1 (22/06 a 15/09/2026)

Leitura direta das colunas do quadro Kanban no GitLab (**203 issues** desde 22/06/2026) e comparativo com os painéis da disciplina (FSQA e FSLab):

![Métricas do processo — Milestone 1](img/metricas/metricas_m1.png)

| MÉTRICA (MILESTONE 1) | VALOR |
|:---|:---|
| Issues lidas no board | 203 |
| Throughput (issues entregues no board) | 196 |
| Lead Time (média criação → Closed) | 15,8 dias |
| Lead Time (FSLab · 09/07 a 08/09 · 72 issues) | Mediana 10d (p50: 9,9 dias · p85: 10,9 dias) |
| Cycle Time (mediana Doing → Closed · FSLab) | 1h |
| Retrabalho (voltaram ao quadro) | 1% |
| WIP ao final do Milestone 1 | 0 |

Entregas por responsável no Milestone 1:

| RESPONSÁVEL | ISSUES ENTREGUES | PESO SOMADO |
|:---|:---:|:---:|
| Erik Vinícius | 52 | 121 |
| Amara Liz | 51 | 110 |
| Mariana Zorzi | 48 | 104 |
| João Guerini (Pasquali) | 45 | 78 |

Painéis da disciplina (FSQA e FSLab):

![Painéis FSQA e FSLab — Milestone 1](img/metricas/metricas_m1_paineis.png)

**Observação sobre leitura do board:** o painel FSQA contabiliza especificamente a label `workflow::` e o fechamento formal da issue, enquanto a equipe movia os cards entre colunas; por isso a leitura direta por coluna refletiu o avanço real das 196 entregas.

### Milestone 2 (15/09 a 20/10/2026)

Kanban no GitLab no intervalo de 15/09 a 20/10/2026 (123 dias desde a criação do projeto):

![Métricas do processo — Milestone 2](img/metricas/metricas_m2.png)

| MÉTRICA (MILESTONE 2) | VALOR |
|:---|:---|
| Throughput (entregas no Milestone 2) | 147 |
| Lead Time (média criação → Closed) | 10,7 dias |
| WIP | 6 (em andamento há 0,7 dia) |
| Cycle Time (mediana Doing → Closed · FSLab) | < 1h |

Entregas por responsável no Milestone 2:

| RESPONSÁVEL | ISSUES ENTREGUES | PESO SOMADO |
|:---|:---:|:---:|
| Amara Liz | 59 | 145 |
| João Guerini | 56 | 150 |
| Mariana Zorzi | 26 | 74 |
| Erik Vinícius | 6 | 18 |

**Análise:** o Lead Time médio caiu de 15,8 dias (M1) para 10,7 dias (M2). O Cycle Time abaixo de 1h decorre da aplicação em lote das labels de conclusão no final da sprint, ponto mapeado para ajuste contínuo no board.

## Dificuldades e aprendizados

| FASE | O QUE TRAVOU (DIFICULDADES) | O QUE APRENDEMOS (APRENDIZADOS) |
|:---|:---|:---|
| **Milestone 1** | Separar requisito de solução na conversa com o cliente; prioridades pendentes de validação; manter o board atualizado durante o trabalho. | A RFP traz a oportunidade, não as regras de negócio; rastreabilidade `RF → US → issue` organiza e divide o trabalho; métrica sem período de coleta não gera leitura confiável. |
| **Milestone 2** | Documentação da matéria listava entregas divergentes para o M2; banco e telas evoluíram em paralelo e divergiram; telas copiadas em várias páginas do Figma em versões distintas. | Conferir cada tela contra o banco antes de fechar o modelo; manter uma página de fluxo padrão como fonte única das telas (`ML3 - FLUXO - SD`); toda mudança de escopo (como a remoção dos pagamentos no app) precisa refletir nos RFs, no banco e no protótipo. |

[ [INÍCIO](#projeto-de-software) ]


# Requisitos do Software

A especificação dos requisitos segue as recomendações da norma **IEEE Std-830-1998** e o documento de [características dos requisitos](03-requisitos/caracteristicas-requisitos.md).

## Minimundo

O **Wagtail — Petsitter de Bairro** é uma plataforma que conecta tutores de pets a cuidadores da vizinhança (com foco inicial em Vilhena/RO) para contratação de serviços de hospedagem, passeio, visita e busca/entrega. Hoje, tutores que viajam ou trabalham dependem de indicações informais em grupos de bairro sem histórico de avaliações, sem validação de compatibilidade com a saúde e o temperamento do pet e sem termo de responsabilidade.

Para solucionar esse cenário, o sistema permite cadastro obrigatório com CPF (armazenado criptografado e em hash único conforme a LGPD), permitindo que um mesmo usuário atue nos papéis de **Tutor** e/ou **Cuidador** em interfaces visualmente separadas. Tutores cadastram fichas completas de seus pets (espécie, raça, porte, data de nascimento, temperamentos, alergias e medicações) e buscam cuidadores por proximidade geográfica e compatibilidade. Cuidadores configuram modalidades, preços de referência, disponibilidade semanal, indisponibilidades pontuais, filtros de aceite e podem solicitar selo profissional mediante comprovação analisada pela equipe interna.

A negociação ocorre em chat interno criptografado, onde o tutor formaliza a solicitação de serviço com snapshot imutável dos dados do pet. Após o aceite do cuidador, ambas as partes precisam ler integralmente e aceitar o termo de responsabilidade vigente (registro imutável) para que o serviço seja confirmado, liberando a visualização auditada do endereço completo. O **pagamento não é processado dentro do aplicativo**: é combinado diretamente entre tutor e cuidador no chat. Durante ou ao final do atendimento, o cuidador registra retorno estruturado sobre o pet e, após a confirmação de conclusão por ambos, ocorre avaliação mútua (tutor avalia cuidador; cuidador avalia tutor e cada pet atendido com marcadores validados). A plataforma conta ainda com notificações configuráveis (com proteção a alertas essenciais), denúncias com protocolo e evidências, bloqueio entre usuários, bloqueio administrativo de contas, lista de CPFs banidos, disputas e solicitações de exclusão de dados (LGPD).

## Requisitos Funcionais

> **Mudança de escopo (remoção do fluxo de pagamentos no app):** O backlog inicial do Milestone 1 previa 67 requisitos (incluindo o épico de Pagamentos: `RF-54` Forma de pagamento do tutor, `RF-55` Pagamento do serviço, `RF-56` Repasse ao cuidador, `RF-57` Comprovante, `RF-58` Estorno, `RF-59` Cobrança extra, `RF-60` Histórico financeiro e `RF-61` Dados de recebimento). Por decisão de produto, o processamento financeiro dentro do aplicativo foi **removido**: o acerto do pagamento passa a ser combinado diretamente no chat entre tutor e cuidador, e a conclusão mútua permanece no ciclo do serviço (`services`). A tabela abaixo consolida os requisitos funcionais ativos alinhados ao protótipo final (`ML3 - FLUXO - SD`) e ao banco `petssiter.sql`.

| IDENTIFICADOR | ÁREA / ÉPICO | NOME E DESCRIÇÃO | PRIORIDADE |
|:---|:---|:---|:---|
| **RF-01** | Conta e Acesso | **Criar conta:** permitir cadastro com nome, e-mail/telefone, senha e aceite dos termos de uso vigentes (`user_term_acceptances`). | Essencial |
| **RF-02** | Conta e Acesso | **Papéis de Tutor e Cuidador:** permitir escolher o papel inicial no cadastro e habilitar/alternar entre os papéis `tutor` e `caregiver` na mesma conta (`user_roles`, `users.active_role`), mantendo fluxos separados. | Essencial |
| **RF-03** | Conta e Acesso | **Login:** autenticar usuário com e-mail ou telefone e senha, mantendo sessões rastreáveis (`user_sessions`). | Essencial |
| **RF-04** | Conta e Acesso | **Recuperação e alteração de senha:** permitir redefinição de senha via código/link temporário de uso único enviado por e-mail ou SMS (`verification_codes`). | Essencial |
| **RF-05** | Conta e Acesso | **Logout e gestão de sessões:** permitir sair da conta, consultar aparelhos conectados e revogar sessões ativas. | Essencial |
| **RF-06** | Conta e Acesso | **Boas-vindas e onboarding:** apresentar telas introdutórias explicando os papéis de Tutor e Cuidador antes do cadastro. | Importante |
| **RF-07** | Conta e Acesso | **Validação e unicidade de CPF:** exigir CPF válido e único no cadastro (armazenado criptografado e por `cpf_hash`), impedindo reingresso de CPFs banidos (`banned_cpfs`). | Essencial |
| **RF-08 / RF-09 / RF-10 / RF-11** | Conta e Acesso | **Gestão de conta:** permitir visualizar/editar dados pessoais (`users`), foto/avatar (`avatar_url`) e trocar a senha autenticado com verificação de força. | Importante |
| **RF-12** | Conta e Acesso | **Exclusão de conta (LGPD):** permitir solicitar exclusão da conta e dos dados pessoais informando impactos e gravando pedido formal em `data_deletion_requests`. | Importante |
| **RF-13** | Conta e Acesso | **Endereço de referência:** cadastrar e atualizar endereço de referência com coordenadas (`user_addresses`) mantendo o endereço exato oculto até confirmação do serviço. | Essencial |
| **RF-14** | Meus Pets | **Cadastrar pet:** registrar pet em fluxo guiado de 7 passos (foto, nome, nascimento exato/estimado, espécie, raça, porte, temperamento, alergias e medicações). | Essencial |
| **RF-15** | Meus Pets | **Listar pets:** exibir os pets cadastrados pelo tutor em grade com resumo de espécie, idade e alertas médicos. | Essencial |
| **RF-16** | Meus Pets | **Detalhes do pet:** apresentar ficha completa com temperamento, alergias e necessidades médicas. | Essencial |
| **RF-17** | Meus Pets | **Editar pet:** atualizar dados do pet e emitir aviso automático no chat caso haja serviço ativo. | Importante |
| **RF-18** | Meus Pets | **Remover pet:** permitir exclusão lógica (`deleted_at`), bloqueando remoção enquanto houver serviço pendente, aceito, confirmado ou em andamento. | Importante |
| **RF-19** | Meus Pets | **Declarar óbito (memorial):** registrar falecimento do pet (`deceased_at`), preservando seu histórico em modo memorial. | Desejável |
| **RF-20 a RF-23** | Descoberta | **Busca geolocalizada e compatibilidade:** buscar cuidadores ativos por proximidade (`latitude`/`longitude` e raio em km), filtrando por serviço, período, espécie, porte, medicação e capacidade, com opção de alerta de busca (`search_alerts`). | Essencial |
| **RF-24** | Descoberta | **Perfil público do cuidador:** exibir apresentação, serviços, preços de referência, disponibilidade, restrições de aceite, localização aproximada, selo e avaliações. | Essencial |
| **RF-25** | Oferta de Serviço | **Valor de referência do serviço:** permitir ao cuidador definir preço em centavos e unidade (`hour`/`day`) por modalidade (`caregiver_services`). | Essencial |
| **RF-26** | Oferta de Serviço | **Agenda semanal:** configurar dias da semana e faixas horárias recorrentes de atendimento (`caregiver_weekly_availability`). | Essencial |
| **RF-27** | Oferta de Serviço | **Filtros de aceite do cuidador:** configurar portes aceitos (`caregiver_sizes`), aceite de pets medicados e quantidade máxima de pets simultâneos. | Essencial |
| **RF-28** | Confiança | **Solicitar selo profissional:** enviar comprovante de capacitação (`badge_requests`) e acompanhar análise (`under_review`, `approved`, `rejected` com motivo detalhado). | Importante |
| **RF-29** | Confiança | **Exibir selo profissional:** destacar cuidadores com selo aprovado nos resultados da busca e no perfil, com explicação do significado do selo. | Importante |
| **RF-30** | Oferta de Serviço | **Editar e pausar perfil:** atualizar biografia/configurações e pausar temporariamente o recebimento de novos pedidos (`is_active`, `pause_ends_at`). | Importante |
| **RF-31** | Oferta de Serviço | **Espécies atendidas:** definir quais espécies o cuidador aceita e descrever experiência específica (`caregiver_species`). | Essencial |
| **RF-32** | Oferta de Serviço | **Granularidade e bloqueios de agenda:** definir granularidade (`hour`, `day`, `week`), mínimo de unidades e bloqueios pontuais de indisponibilidade (`caregiver_unavailability`). | Importante |
| **RF-33 / RF-34** | Negociação / Pagamentos | **Tipos de serviço e busca/entrega (`RF-34` adaptado — `ADR 0001`):** oferecer hospedagem, creche, passeio e visita (`service_types`) e indicar disponibilidade/valor de referência de busca e entrega (`offers_pickup_delivery`, `pickup_mode`) combinados no chat, sem cobrança in-app. *(Nota: os antigos `RF-54` a `RF-61` de pagamentos in-app foram removidos na `ADR 0001`; ver [tickets](02-processo/tickets.md)).* | Essencial |
| **RF-35** | Negociação | **Chat interno em tempo real:** trocar mensagens de texto criptografadas e fotos (`conversations`, `messages`) com histórico, tratamento de falha offline e sem expor telefone pessoal. | Essencial |
| **RF-36** | Negociação | **Solicitação formal de serviço:** montar, revisar e enviar proposta de serviço vinculada ao chat com pet(s), período, serviço, busca/entrega e valor estimado (`services`, `service_pets`). | Essencial |
| **RF-37** | Negociação | **Aceite ou recusa da solicitação:** permitir ao cuidador aceitar o pedido ou recusar informando motivo (`schedule_full`, `pet_incompatible`, `other`). | Essencial |
| **RF-38** | Negociação | **Bloqueio de incompatibilidade:** impedir envio de solicitação quando o pet violar restrições do cuidador, explicando o motivo e registrando em `compat_block_attempts`. | Essencial |
| **RF-39** | Negociação | **Cancelamento de solicitação:** permitir cancelar pedido informando origem e motivo (`cancellation_origin`, `cancellation_reason_code`). | Essencial |
| **RF-40 a RF-42** | Conformidade | **Termos de responsabilidade e confirmação:** exigir leitura completa (`read_completed_at`) e aceite imutável do termo de serviço vigente por tutor e cuidador (`service_term_acceptances`) antes de confirmar o serviço (`confirmed`) e exibir a tela de confirmação (com orientação de combinar o pagamento direto no chat). | Essencial |
| **RF-43** | Avaliação | **Avaliar cuidador:** permitir ao tutor avaliar o serviço concluído com nota de 1 a 5, marcadores positivos (`caregiver_highlight`) e comentário (`caregiver_reviews`). | Essencial |
| **RF-44 / RF-45** | Avaliação | **Avaliar tutor e pet com categorias:** permitir ao cuidador avaliar o tutor (`tutor_reviews` + tags `tutor_issue`, exigindo texto quando `requires_text = 1`) e cada pet atendido (`pet_reviews` + tags `pet_behavior`). | Essencial |
| **RF-46** | Avaliação | **Reputação do cuidador:** consolidar e exibir média de avaliações, total de serviços e histórico de comentários no perfil público. | Importante |
| **RF-47** | Acompanhamento | **Retorno sobre o pet:** permitir ao cuidador enviar relatório de alimentação, comportamento, medicação e foto (`service_pet_reports`). | Importante |
| **RF-48 / RF-49** | Experiência | **Tela inicial do Tutor e Agenda do Cuidador:** apresentar painel do tutor com busca rápida/favoritos/serviço em andamento e agenda do cuidador por dia, mês e ano. | Essencial |
| **RF-50** | Acompanhamento | **Notificações e preferências:** entregar notificações de eventos de serviço/chat (`notifications`, `push_devices`) e permitir configurar preferências sem desabilitar alertas essenciais (`notification_preferences`). | Importante |
| **RF-51** | Confiança | **Denúncia de usuário:** registrar denúncia com motivo, descrição, evidências (mensagens/arquivos) e protocolo único (`reports`, `report_evidence`), além de abertura de disputas (`disputes`). | Essencial |
| **RF-52** | Confiança | **Bloqueio e banimento:** permitir bloqueio direto entre usuários (`user_blocks`), bloqueio administrativo de conta (`account_blocks`) e banimento de CPF com registro de tentativas (`banned_cpfs`, `banned_cpf_attempts`). | Essencial |
| **RF-53** | Conformidade | **Proteção de dados sensíveis (LGPD):** manter CPF, endereço exato e corpo de mensagens criptografados; ocultar endereço até confirmação e gravar log imutável de cada consulta (`address_access_logs`). | Essencial |

## Requisitos Não Funcionais

| IDENTIFICADOR | NOME | DESCRIÇÃO |
|:---|:---|:---|
| **RNF-01** | Usabilidade mobile-first | Interface projetada para smartphones (`393×852`), com alvos de toque adequados, passos guiados para cadastros longos e feedback claro de validação e estados vazios (`US-098`, `US-099`). |
| **RNF-02** | Identidade visual por papel | Diferenciação visual inequívoca entre papéis na mesma estrutura de componentes: roxo (`#3C0576`) para Tutor, verde (`#1F3029`) para Cuidador e amarelo/neutros (`#FFD85E`) para área comum (`US-100`, `US-101`). |
| **RNF-03** | Geolocalização resiliente | A busca por proximidade deve utilizar GPS quando autorizado e aplicar fallback automático para o endereço de referência cadastrado quando a permissão for negada, informando qual referência está ativa (`US-132`, `US-133`). |
| **RNF-04** | Chat em tempo real | Entrega e atualização em tempo real das mensagens entre tutor e cuidador (`conversations`, `messages`), com status de recebimento e leitura (`US-134`, `US-135`). |
| **RNF-05** | Privacidade e conformidade LGPD | Senhas armazenadas em hash; CPF, endereço completo e mensagens criptografados (`BLOB`/`VARBINARY`); registro de aceite de termos com IP, suporte a solicitação de exclusão de dados (`US-102`, `US-103`, Lei nº 13.709/2018) e integridade/auditoria garantidas no MySQL por 21 triggers (`06-banco-de-dados/schema.sql`, `ADR 0003`). |
| ~~**RNF-06**~~ | Segurança de pagamento *(Removido — `ADR 0001`)* | Tokenização e conformidade PCI-DSS para cartão (`US-068`, `US-069`), **removido** após a retirada de pagamentos internos na Milestone 3. |

## Regras de Negócio

| ID | REGRA DE NEGÓCIO |
|:---|:---|
| **RN-01** | **CPF obrigatório e único:** todo usuário precisa informar um CPF válido no cadastro; CPFs presentes em `banned_cpfs` têm novo cadastro bloqueado e a tentativa é registrada em `banned_cpf_attempts`. |
| **RN-02** | **Papéis separados na mesma conta (evolução da antiga RN07):** uma mesma conta pode habilitar os papéis `tutor` e `caregiver` (`user_roles`), mas o perfil de cuidador exige explicitamente o papel `caregiver` (validado por FK composta e triggers). |
| **RN-03** | **Pagamento fora do aplicativo:** o Wagtail exibe valores de referência no resumo do serviço, mas não cobra, não retém nem repassa valores; o pagamento é combinado diretamente no chat entre tutor e cuidador. |
| **RN-04** | **Compatibilidade obrigatória:** um tutor não pode enviar solicitação para um cuidador cujo perfil não aceite a espécie, o porte ou a necessidade de medicação do pet; tentativas bloqueadas são auditadas em `compat_block_attempts`. |
| **RN-05** | **Aceite bilateral e imutável de termos:** o serviço só passa para `confirmed` após leitura completa (`read_completed_at`) e aceite da versão vigente do termo de serviço (`kind = 'service'`) tanto pelo tutor quanto pelo cuidador. |
| **RN-06** | **Selo profissional auditável:** o selo exige envio de documento comprobatório e aprovação pela equipe interna (`staff_users`); em caso de recusa, o motivo detalhado é registrado (`decision_detail`). |
| **RN-07** | **Avaliação única e validada:** cada serviço concluído permite no máximo uma avaliação do tutor ao cuidador, uma do cuidador ao tutor e uma do cuidador por pet atendido, sempre com nota de 1 a 5 e marcadores compatíveis com o escopo. |
| **RN-08** | **Notificações essenciais obrigatórias:** notificações marcadas com `is_essential = 1` não podem ser desativadas pelo usuário (garantido por triggers em `notification_preferences`). |
| **RN-09** | **Exposição controlada de endereço:** o endereço completo permanece oculto durante busca e chat, sendo liberado apenas após confirmação do serviço, com gravação imutável em `address_access_logs`. |
| **RN-10** | **Histórico imutável de serviço e pet:** toda solicitação armazena um snapshot JSON do pet (`service_pets.pet_snapshot`), e toda transição de `services.status` gera registro automático em `service_status_history`. |

## Rastreabilidade

> Consolidação integral dos **319 tickets ativos** (`61 RF` + `6 RNF` + `135 US` + `16 PT` + `80 TP` + `4 DC` + `17 DI`) em [02-processo/tickets.md](02-processo/tickets.md), [04-prototipo/catalogo-telas.md](04-prototipo/catalogo-telas.md) e [07-rastreabilidade/matriz.md](07-rastreabilidade/matriz.md).

| ÁREA DO SITE MAP | PERFIL | REQUISITOS | HISTÓRIAS DE USUÁRIO (EXEMPLOS) | SEÇÃO NO PROTÓTIPO (`ML3 - FLUXO - SD`) | TABELAS PRINCIPAIS (`06-banco-de-dados/schema.sql`) |
|:---|:---|:---|:---|:---|:---|
| Entrada e Acesso | Visitante / Ambos | RF-01 a RF-07 | US-001 a US-014 | `01 · Boas-vindas, Cadastro e Login` | `users`, `user_roles`, `user_sessions`, `verification_codes`, `user_term_acceptances` |
| Conta, Notificações e LGPD | Ambos | RF-08 a RF-12, RF-48, RF-50, RF-53 | US-096, US-097, US-104 a US-113, US-130, US-131 | `02 · Hubs do Tutor, Conta, Notificações e Privacidade` | `user_addresses`, `address_access_logs`, `notifications`, `notification_preferences`, `data_deletion_requests` |
| Meus Pets | Tutor | RF-14 a RF-19 | US-070 a US-081 | `03 · Meus Pets` | `pets`, `species`, `pet_allergies`, `pet_medications`, `pet_temperaments` |
| Busca e Perfil do Cuidador | Tutor | RF-13, RF-20 a RF-24, RF-29, RNF-03 | US-037, US-038, US-114 a US-125, US-132, US-133 | `04 · Busca, Localização, Filtros e Perfil` | `caregiver_profiles`, `caregiver_services`, `search_alerts`, `favorite_caregivers` |
| Chat e Solicitação | Ambos | RF-35 a RF-39, RNF-04 | US-039 a US-049, US-134, US-135 | `05 · Chat Interno e Solicitação de Serviço` | `conversations`, `messages`, `services`, `service_pets`, `compat_block_attempts` |
| Ciclo de Vida, Termos e Avaliação | Tutor e Cuidador | RF-40 a RF-47 | US-050 a US-055, US-082 a US-091 | `06 · Ciclo Tutor (5 Fases)` e `07 · Ciclo Cuidador (5 Fases)` | `service_status_history`, `service_term_acceptances`, `service_pet_reports`, `caregiver_reviews`, `tutor_reviews`, `pet_reviews` |
| Oferta, Agenda e Selo | Cuidador | RF-25 a RF-34, RF-49 | US-015 a US-030, US-035, US-036, US-094, US-095 | `08 · Hubs do Cuidador, Agenda, Oferta e Selo` | `caregiver_weekly_availability`, `caregiver_unavailability`, `caregiver_species`, `caregiver_sizes`, `badge_requests` |
| Segurança e Moderação | Ambos / Staff | RF-51, RF-52, RF-53, RNF-05 | US-102, US-103, US-126 a US-131 | `09 · Segurança, Denúncia, Bloqueio e LGPD` | `reports`, `report_evidence`, `user_blocks`, `account_blocks`, `banned_cpfs`, `disputes` |

## User Stories

Principais histórias de usuário representativas do fluxo do **Wagtail** — catálogo integral com todas as **135 histórias** (`US-001` a `US-135`, sendo `115` ativas, `2` adaptadas em `US-029`/`US-030` e `18` removidas pela `ADR 0001` em `US-031`–`US-034` e `US-056`–`US-069`) publicado em [03-requisitos/historias-de-usuario.md](03-requisitos/historias-de-usuario.md):

* **US-001 (RF-01 / RF-07) — Criar conta com CPF:** Como visitante, quero me cadastrar com nome, contato, CPF válido e senha para acessar a plataforma com segurança.
  * *Critério de aceite:* Dado um CPF não cadastrado e não presente em `banned_cpfs`, quando concluo os 3 passos e aceito os termos de uso, então minha conta é criada com CPF criptografado e aceite registrado em `user_term_acceptances`.
* **US-071 (RF-14) — Cadastrar pet com saúde e temperamento:** Como tutor, quero registrar meu pet informando espécie, porte, temperamento, alergias e medicações para encontrar cuidadores compatíveis.
  * *Critério de aceite:* Dado que preenchi os 7 passos da ficha do pet e confirmei na revisão, então o pet é salvo e exibido na grade **Meus Pets**.
* **US-132 (RNF-03) — Buscar sem liberar a localização:** Como tutor, quero buscar cuidadores mesmo sem conceder permissão de GPS usando meu endereço de referência.
  * *Critério de aceite:* Dado que nego o acesso à localização, quando faço a busca, então os resultados usam meu endereço de referência e vejo qual referência está sendo usada.
* **US-039 / US-042 / US-043 (RF-35 / RF-36) — Conversar no chat e solicitar serviço:** Como tutor, quero conversar pelo chat interno e enviar uma solicitação formal revisando pet, datas, busca/entrega e valor de referência.
  * *Critério de aceite:* Dado que o pet atende aos filtros do cuidador, quando confirmo a solicitação, então o pedido é criado como `pending` com snapshot do pet e aviso de pagamento combinado no chat.
* **US-046 / US-047 (RF-38) — Bloqueio de pet incompatível:** Como tutor, quero saber exatamente qual restrição impede meu pedido quando meu pet não é aceito pelo cuidador.
  * *Critério de aceite:* Dado que o cuidador não aceita pets medicados ou o porte do meu pet, quando tento solicitar, então o envio é bloqueado com explicação da restrição e registro em `compat_block_attempts`.
* **US-050 / US-051 (RF-40 / RF-41) — Ler e aceitar termos de responsabilidade:** Como tutor ou cuidador, quero ler integralmente o termo de serviço antes de aceitá-lo e consultá-lo após a confirmação.
  * *Critério de aceite:* Dado um pedido `accepted`, quando concluo a leitura até o fim e confirmo o aceite, então o aceite imutável é salvo em `service_term_acceptances`; ao completar ambos os lados, o serviço passa para `confirmed`.
* **US-044 / RF-47 — Gerenciar pedidos e enviar retorno sobre o pet:** Como cuidador, quero aceitar ou recusar solicitações com motivo e enviar um retorno de alimentação, comportamento, medicação e foto durante/ao fim do serviço.
* **RF-43 / RF-44 / RF-45 — Avaliação mútua:** Como tutor, quero avaliar o cuidador ao fim do serviço; como cuidador, quero avaliar o tutor e cada pet atendido com nota de 1 a 5 e categorias específicas.
* **US-097 (RF-50) — Proteção a notificações essenciais:** Como usuário, posso ajustar notificações opcionais, mas o sistema impede desativar alertas essenciais de segurança e status de serviço.
* **US-126 a US-131 (RF-51 / RF-52 / RF-53) — Denúncia, bloqueio e auditoria de endereço:** Como usuário, quero denunciar condutas graves com evidências e protocolo, bloquear usuários indesejados e visualizar o log de quem acessou meu endereço completo.

## Alinhamento com o banco de dados

O banco de dados **`petssiter`** ([arquivos/petssiter.sql](06-banco-de-dados/schema.sql), **54 tabelas** e **21 triggers**) está 100% alinhado ao fluxo final sem processamento de pagamentos no app (`ML3 - FLUXO - SD`):

* Todas as tabelas de pagamento dentro do app (`payments`, `payouts`, `refunds`, `payment_methods`, `payout_accounts`, `extra_charges` e `service_fee_changes`) foram removidas do script final `petssiter.sql`.
* As 21 triggers garantem no próprio MySQL as regras críticas de negócio: imutabilidade de `address_access_logs`, `service_term_acceptances` e `user_term_acceptances`; validação de papel `caregiver`; notas de 1 a 5; escopos de `review_tags`; bloqueio de desativação de notificações essenciais; atualização de `conversations.last_message_at`; e histórico automático em `service_status_history`.
* Os diagramas visuais de EER exportados dos slides do Milestone 2 (`img/modelo_logico_bd.png` e `img/banco/er_servico_chat.png`) ainda retratam as duas tabelas transitórias `extra_charges` e `service_fee_changes` (56 tabelas no M2 → 54 tabelas finais em `petssiter.sql`), conforme registrado na seção de [Modelo Lógico do Banco de Dados](#modelo-lógico-do-banco-de-dados).

[ [INÍCIO](#projeto-de-software) ]


# Prototipagem

O protótipo mobile-first (`393×852`) foi desenvolvido no Figma: [Wagtail — Petsitter Flow](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2596-4&p=f&t=j2A3aaDMOKEwH0px-0).

A paleta diferencia imediatamente o papel ativo dentro do mesmo aplicativo: **roxo (`#3C0576`)** para Tutor, **verde (`#1F3029`)** para Cuidador e **amarelo/neutros (`#FFD85E`)** para entrada e telas compartilhadas.

## Site map

![Site Map — Wagtail (Milestone 2, sem pagamentos no app)](img/wireframes/site_map.png)

## Componentes reutilizáveis e fluxo principal

30 componentes reutilizáveis no Figma com variantes por papel (`Tutor`, `Cuidador` e `Neutro`):

![Componentes do Wireframe — Wagtail](img/wireframes/componentes.png)

Fluxo principal do aplicativo (da busca ao pedido confirmado com pagamento combinado no chat):

![Fluxo principal do aplicativo — Wagtail](img/wireframes/fluxo_principal.png)

## Wireframes de média fidelidade — Cadastro do pet (7 passos)

![Cadastro do pet em 7 passos](img/wireframes/cadastro_pet_7_passos.png)

## Fluxo Completo do Protótipo (`ML3 - FLUXO - SD`)

A página **`ML3 - FLUXO - SD`** consolida **159 telas** em 9 seções já adaptadas à remoção do fluxo de pagamentos dentro do aplicativo (ciclo de serviço em 5 fases com pagamento combinado diretamente pelo chat). A catalogação completa por perfil está em [04-prototipo/wireframes/tutor/README.md](04-prototipo/wireframes/tutor/README.md) e [04-prototipo/wireframes/cuidador/README.md](04-prototipo/wireframes/cuidador/README.md).

### 01 · Boas-vindas, Cadastro e Login (`RF-01` a `RF-07` · 16 telas)

| Boas-vindas (`A01`) | Escolha do perfil (`A04`) | Cadastro — CPF (`A06`) | Login (`A09`) |
|:---:|:---:|:---:|:---:|
| ![Boas-vindas](img/prototipo/01_boas_vindas.png) | ![Escolha do perfil](img/prototipo/02_escolha_perfil.png) | ![Cadastro CPF](img/prototipo/03_cadastro_cpf.png) | ![Login](img/prototipo/04_login.png) |

### 02 · Hubs do Tutor, Conta e Privacidade (`RF-48`, `RF-50`, `RF-53` · 20 telas)

| Início Tutor (`T01`) | Minha Conta e Privacidade (`T_CONTA`) |
|:---:|:---:|
| ![Início Tutor](img/prototipo/05_home_tutor.png) | ![Conta e Privacidade](img/prototipo/06_conta_privacidade.png) |

### 03 · Meus Pets (`RF-14` a `RF-19` · 19 telas)

| Meus Pets (`P01`) | Detalhes do Pet (`P02`) | Revisão do Cadastro (`P09`) |
|:---:|:---:|:---:|
| ![Meus Pets](img/prototipo/07_meus_pets.png) | ![Detalhes do Pet](img/prototipo/08_detalhes_pet.png) | ![Revisão do Cadastro](img/prototipo/09_cadastro_pet_revisao.png) |

### 04 · Busca, Filtros e Perfil do Cuidador (`RF-13`, `RF-20` a `RF-24`, `RF-29`, `RF-33`, `RF-38`, `RNF-03` · 18 telas)

| Cuidadores Disponíveis (`B03`) | Perfil com Selo (`B07b`) |
|:---:|:---:|
| ![Cuidadores disponíveis](img/prototipo/10_busca_cuidadores.png) | ![Perfil com selo](img/prototipo/11_perfil_cuidador_selo.png) |

### 05 · Chat Interno e Solicitação de Serviço (`RF-35` a `RF-39` · 12 telas)

| Chat Interno (`CH01`) | Solicitar Serviço (`REQ01`) | Pet Incompatível (`REQ02`) |
|:---:|:---:|:---:|
| ![Chat Interno](img/prototipo/12_chat_interno.png) | ![Solicitar Serviço](img/prototipo/13_solicitar_servico.png) | ![Pet Incompatível](img/prototipo/14_pet_incompativel.png) |

### 06 · Ciclo de Vida do Serviço — Tutor (5 Fases · Pagamento no Chat · 18 telas)

| Aceite de Termos (`SV04t`) | Confirmado — Chat (`SV08t`) | Em Andamento (`SV13t`) | Avaliar Cuidador (`AV01`) |
|:---:|:---:|:---:|:---:|
| ![Aceite de termos](img/prototipo/15_aceite_termos_tutor.png) | ![Confirmado no chat](img/prototipo/16_servico_confirmado_chat.png) | ![Em andamento](img/prototipo/17_servico_em_andamento.png) | ![Avaliar cuidador](img/prototipo/18_avaliar_cuidador.png) |

### 07 e 08 · Área do Cuidador: Agenda, Oferta, Selo, Retorno e Avaliação (41 telas)

| Home Cuidador (`C01`) | Minha Agenda (`C02`) | Meus Preços (`CO01`) | Filtros de Aceite (`CO05`) |
|:---:|:---:|:---:|:---:|
| ![Home Cuidador](img/prototipo/19_home_cuidador.png) | ![Agenda Cuidador](img/prototipo/20_agenda_cuidador.png) | ![Meus Preços](img/prototipo/21_precos_cuidador.png) | ![Filtros de Aceite](img/prototipo/22_filtros_aceite_cuidador.png) |

| Análise do Selo (`SELO04`) | Retorno sobre o Pet (`RET01`) | Avaliar Tutor (`AV03`) |
|:---:|:---:|:---:|
| ![Análise do Selo](img/prototipo/23_selo_profissional.png) | ![Retorno sobre o Pet](img/prototipo/24_retorno_pet.png) | ![Avaliar Tutor](img/prototipo/25_avaliar_tutor.png) |

### 09 · Segurança, Denúncia, Bloqueio e LGPD (`RF-51`, `RF-52`, `RF-53` · 15 telas)

| Motivo da Denúncia (`SEC02`) | Endereço Liberado + Log (`SEC_ADDR02`) | CPF Banido (`BLK05`) |
|:---:|:---:|:---:|
| ![Motivo da denúncia](img/prototipo/26_denuncia_usuario.png) | ![Endereço liberado + log](img/prototipo/27_endereco_log_lgpd.png) | ![CPF impedido](img/prototipo/28_cpf_banido.png) |

[ [INÍCIO](#projeto-de-software) ]


# Modelo Lógico do Banco de Dados

O banco de dados **`petssiter`** (MySQL 8+, InnoDB, `utf8mb4`, `utf8mb4_0900_ai_ci`) é composto por **54 tabelas** e **21 triggers**, organizadas em 8 grupos de domínio (sem tabelas de processamento de pagamentos):

* **Usuários, Autenticação, Papéis e LGPD (10):** `users`, `user_roles`, `user_addresses`, `address_access_logs`, `user_sessions`, `verification_codes`, `data_deletion_requests`, `banned_cpfs`, `banned_cpf_attempts`, `staff_users`.
* **Pets, Saúde e Temperamento (5):** `species`, `pets`, `pet_allergies`, `pet_medications`, `pet_temperaments`.
* **Perfil, Serviços, Agenda e Compatibilidade do Cuidador (9):** `caregiver_profiles`, `service_types`, `caregiver_services`, `caregiver_sizes`, `caregiver_species`, `caregiver_weekly_availability`, `caregiver_unavailability`, `badge_requests`, `compat_block_attempts`.
* **Busca, Favoritos e Chat (4):** `search_alerts`, `favorite_caregivers`, `conversations`, `messages`.
* **Contratação de Serviços e Termos (8):** `services`, `service_pets`, `service_status_history`, `service_pet_reports`, `terms_versions`, `terms_sections`, `service_term_acceptances`, `user_term_acceptances`.
* **Avaliações Mútuas e Marcadores (7):** `review_tags`, `caregiver_reviews`, `caregiver_review_tags`, `tutor_reviews`, `tutor_review_tags`, `pet_reviews`, `pet_review_tags`.
* **Segurança, Denúncias, Bloqueios e Disputas (6):** `user_blocks`, `reports`, `report_evidence`, `account_blocks`, `disputes`, `dispute_entries`.
* **Notificações e Configurações da Plataforma (5):** `notification_types`, `notification_preferences`, `notifications`, `push_devices`, `platform_settings`.

Script de criação do banco (tabelas, índices, chaves estrangeiras e triggers): [petssiter.sql](06-banco-de-dados/schema.sql)

Dicionário de dados completo (tipo, nulidade, valor padrão, chaves e detalhamento das 21 triggers): [dicionario_de_dados.md](06-banco-de-dados/dicionario-de-dados.md)

## Convenções de nomenclatura do banco

| ELEMENTO | PADRÃO ADOTADO | EXEMPLO |
|:---|:---|:---|
| Tabelas | Inglês, `snake_case`, plural | `user_term_acceptances` |
| Datas / timestamps | Sufixo `_at` | `pause_ends_at`, `confirmed_at` |
| Valores monetários | Inteiro em centavos, sufixo `_cents` | `unit_price_cents`, `total_amount_cents` |
| Booleanos | Prefixo `is_` (ou verbo claro `accepts_`, `offers_`) | `is_birth_date_estimated`, `is_active` |
| Autoria e origem | `_by` para autor da ação; `_origin` para origem do pedido/cancelamento | `cancelled_by`, `request_origin` |
| Chaves estrangeiras | `<tabela>_ibfk_<n>` em sequência | `users_ibfk_1` |
| Triggers | `trg_check_` para validação; `_no_update` / `_no_delete` para imutabilidade | `trg_check_caregiver_review` |

## Diagrama EER Geral e Visões por Módulo

> **Nota sobre o diagrama visual do Milestone 2:** O diagrama EER completo e o módulo *Serviço e chat* exportados dos slides do Milestone 2 (`56 tabelas`) antecederam a remoção final das tabelas `extra_charges` e `service_fee_changes`. O esquema oficial vigente é o script [petssiter.sql](06-banco-de-dados/schema.sql) (**54 tabelas** e **21 triggers**), documentado integralmente no Dicionário de Dados abaixo.

![Modelo lógico EER do banco petssiter](img/modelo_logico_bd.png)

### Contas e acesso
![ER — Contas e acesso](img/banco/er_contas_acesso.png)

### Cuidador e oferta
![ER — Cuidador e oferta](img/banco/er_cuidador_oferta.png)

### Pets
![ER — Pets](img/banco/er_pets.png)

### Serviço e chat
![ER — Serviço e chat](img/banco/er_servico_chat.png)

### Avaliações
![ER — Avaliações](img/banco/er_avaliacoes.png)

### Segurança e moderação
![ER — Segurança e moderação](img/banco/er_seguranca_moderacao.png)

## Dicionário de Dados

### Usuários, Autenticação, Papéis e LGPD

#### users

Contas principais dos usuários da plataforma, contendo credenciais, CPF criptografado e em hash único (LGPD), status da conta, papel ativo, verificações de contato e exclusão lógica.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK / FK | NOT NULL, DEFAULT (uuid()) | Identificador único da conta de usuário (UUID; parte da FK composta com `active_role` para `user_roles`). |
| `name` | `VARCHAR(255)` | Simples | NOT NULL | Nome completo do usuário. |
| `email` | `VARCHAR(255)` | UK | NULL | E-mail único do usuário (`UNIQUE`, opcional caso o cadastro seja por telefone). |
| `phone` | `VARCHAR(50)` | UK | NOT NULL | Número de telefone/celular único e obrigatório (`UNIQUE`). |
| `password_hash` | `VARCHAR(255)` | Simples | NOT NULL | Hash seguro da senha de acesso. |
| `cpf_encrypted` | `BLOB` | Simples | NOT NULL | CPF armazenado de forma criptografada (`BLOB`, LGPD). |
| `cpf_hash` | `VARBINARY(255)` | UK | NOT NULL | Hash determinístico único do CPF para unicidade e conferência de banimento (`UNIQUE`). |
| `cpf_last_digits` | `VARCHAR(4)` | Simples | NOT NULL | Últimos 4 dígitos do CPF para exibição mascarada ao titular. |
| `photo_url` | `VARCHAR(500)` | Simples | NULL | URL da foto de perfil do usuário. |
| `avatar_key` | `VARCHAR(100)` | Simples | NULL | Identificador de avatar predefinido, quando não há foto personalizada. |
| `status` | `ENUM('active', 'blocked', 'deleted')` | Simples | NOT NULL, DEFAULT 'active' | Situação da conta: `active`, `blocked` ou `deleted`. |
| `active_role` | `ENUM('tutor', 'caregiver')` | FK | NULL | Papel atualmente selecionado na interface (`tutor` ou `caregiver`), validado por FK composta em `user_roles`. |
| `onboarding_completed` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '0' | Indica se o usuário concluiu o fluxo inicial de cadastro (`1` = sim, `0` = não). |
| `default_search_radius_km` | `DECIMAL(4,1)` | Simples | NULL | Raio padrão de busca geolocalizada configurado pelo usuário, em quilômetros. |
| `last_active_at` | `DATETIME` | Simples | NULL | Data e hora da última atividade registrada na plataforma. |
| `email_verified_at` | `DATETIME` | Simples | NULL | Data e hora da verificação do e-mail. |
| `phone_verified_at` | `DATETIME` | Simples | NULL | Data e hora da verificação do telefone. |
| `password_changed_at` | `DATETIME` | Simples | NULL | Data e hora da última alteração de senha. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de criação da conta. |
| `updated_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP, ON UPDATE CURRENT_TIMESTAMP | Data e hora da última atualização cadastral. |
| `deleted_at` | `DATETIME` | Simples | NULL | Data e hora da exclusão lógica (soft delete) da conta. |

#### user_roles

Papéis habilitados para cada usuário (`tutor` e/ou `caregiver`), permitindo que a mesma conta atue nos dois fluxos de forma separada.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `user_id` | `CHAR(36)` | PK / FK | NOT NULL | Usuário associado (`users.id`, `ON DELETE RESTRICT`). |
| `role` | `ENUM('tutor', 'caregiver')` | PK | NOT NULL | Papel atribuído ao usuário: `tutor` ou `caregiver`. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora em que o papel foi habilitado para o usuário. |

#### user_addresses

Endereços dos usuários com campos identificadores criptografados (CEP, logradouro, número e complemento em `BLOB`) e dados públicos/geolocalização (bairro, cidade, UF, latitude e longitude) para busca por proximidade.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do endereço (UUID). |
| `user_id` | `CHAR(36)` | FK | NOT NULL | Usuário proprietário do endereço (`users.id`, `ON DELETE CASCADE`). |
| `postal_code_encrypted` | `BLOB` | Simples | NOT NULL | CEP criptografado (`BLOB`, proteção LGPD). |
| `street_encrypted` | `BLOB` | Simples | NOT NULL | Logradouro criptografado (`BLOB`, proteção LGPD). |
| `number_encrypted` | `BLOB` | Simples | NOT NULL | Número do imóvel criptografado (`BLOB`, proteção LGPD). |
| `complement_encrypted` | `BLOB` | Simples | NULL | Complemento criptografado (`BLOB`, opcional). |
| `neighborhood` | `VARCHAR(255)` | Simples | NOT NULL | Bairro em texto aberto para exibição aproximada na busca. |
| `city` | `VARCHAR(255)` | Simples | NOT NULL | Cidade do endereço. |
| `state` | `CHAR(2)` | Simples | NOT NULL | Sigla do estado (UF, 2 caracteres). |
| `latitude` | `DECIMAL(9,6)` | Simples | NOT NULL | Latitude geográfica para cálculo de proximidade. |
| `longitude` | `DECIMAL(9,6)` | Simples | NOT NULL | Longitude geográfica para cálculo de proximidade. |
| `is_reference` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '0' | Indica se é o endereço de referência/principal do usuário (`1` = sim, `0` = não). |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de cadastro do endereço. |
| `updated_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP, ON UPDATE CURRENT_TIMESTAMP | Data e hora da última atualização do endereço. |
| `deleted_at` | `DATETIME` | Simples | NULL | Data e hora da exclusão lógica (soft delete) do endereço. |

#### address_access_logs

Log imutável de auditoria de acessos a endereços completos de usuários durante a prestação de um serviço. Protegida contra `UPDATE` e `DELETE` por triggers.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do registro de acesso ao endereço (UUID). |
| `owner_id` | `CHAR(36)` | FK | NOT NULL | Usuário titular do endereço consultado (`users.id`, `ON DELETE RESTRICT`). |
| `viewer_id` | `CHAR(36)` | FK | NOT NULL | Usuário que visualizou o endereço completo (`users.id`, `ON DELETE RESTRICT`). |
| `service_id` | `CHAR(36)` | FK | NOT NULL | Serviço que autorizou a consulta ao endereço (`services.id`, `ON DELETE RESTRICT`). |
| `address_id` | `CHAR(36)` | FK | NOT NULL | Endereço acessado (`user_addresses.id`, `ON DELETE RESTRICT`). |
| `accessed_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora do acesso registrado (tabela imutável). |

#### user_sessions

Sessões autenticadas dos usuários com hash de refresh token, dados do dispositivo/IP, validade e revogação.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da sessão autenticada (UUID). |
| `user_id` | `CHAR(36)` | FK | NOT NULL | Usuário autenticado (`users.id`, `ON DELETE CASCADE`). |
| `refresh_token_hash` | `VARBINARY(255)` | UK | NOT NULL | Hash único do refresh token da sessão (`UNIQUE`). |
| `device_label` | `VARCHAR(255)` | Simples | NULL | Rótulo amigável do dispositivo (ex.: modelo do celular/navegador). |
| `user_agent` | `TEXT` | Simples | NULL | Cabeçalho User-Agent completo do cliente. |
| `ip_address` | `VARCHAR(45)` | Simples | NULL | Endereço IP da sessão (IPv4 ou IPv6). |
| `location_label` | `VARCHAR(255)` | Simples | NULL | Localização aproximada exibida ao usuário na gestão de sessões. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de início da sessão. |
| `last_seen_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora da última atividade registrada na sessão. |
| `expires_at` | `DATETIME` | Simples | NOT NULL | Data e hora de expiração da sessão. |
| `revoked_at` | `DATETIME` | Simples | NULL | Data e hora em que a sessão foi encerrada/revogada manualmente. |

#### verification_codes

Códigos temporários de verificação enviados por e-mail ou SMS para redefinição/troca de senha ou alteração de contato.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do código de verificação (UUID). |
| `user_id` | `CHAR(36)` | FK | NOT NULL | Usuário solicitante do código (`users.id`, `ON DELETE CASCADE`). |
| `purpose` | `ENUM('password_reset', 'password_change', 'contact_change')` | Simples | NOT NULL | Finalidade do código: `password_reset`, `password_change` ou `contact_change`. |
| `channel` | `ENUM('email', 'sms')` | Simples | NOT NULL | Canal de envio: `email` ou `sms`. |
| `destination` | `VARCHAR(255)` | Simples | NOT NULL | Endereço de e-mail ou telefone de destino do envio. |
| `code_hash` | `VARBINARY(255)` | Simples | NOT NULL | Hash do código de verificação enviado. |
| `attempts` | `SMALLINT` | Simples | NOT NULL, DEFAULT '0' | Quantidade de tentativas de validação já realizadas. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de geração do código. |
| `expires_at` | `DATETIME` | Simples | NOT NULL | Data e hora de expiração do código. |
| `consumed_at` | `DATETIME` | Simples | NULL | Data e hora em que o código foi validado e consumido (`NULL` se ainda não utilizado). |

#### data_deletion_requests

Solicitações de exclusão de dados pessoais (LGPD) feitas por usuários, com controle de prazo, conclusão e justificativa de eventual retenção legal.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da solicitação de exclusão LGPD (UUID). |
| `user_id` | `CHAR(36)` | FK | NOT NULL | Usuário solicitante (`users.id`, `ON DELETE RESTRICT`). |
| `status` | `ENUM('pending', 'completed', 'cancelled')` | Simples | NOT NULL, DEFAULT 'pending' | Situação da solicitação: `pending`, `completed` ou `cancelled`. |
| `requested_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora do pedido de exclusão. |
| `due_at` | `DATETIME` | Simples | NULL | Prazo limite previsto para atendimento do pedido. |
| `completed_at` | `DATETIME` | Simples | NULL | Data e hora de conclusão da exclusão. |
| `retained_note` | `TEXT` | Simples | NULL | Observação sobre dados eventualmente retidos por obrigação legal/auditoria. |

#### banned_cpfs

Lista de hashes de CPFs banidos permanentemente da plataforma, vinculando opcionalmente o usuário de origem e o motivo do banimento.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `cpf_hash` | `VARBINARY(255)` | PK | NOT NULL | Hash criptográfico do CPF banido (chave primária). |
| `source_user_id` | `CHAR(36)` | FK | NULL | Usuário originalmente associado ao banimento, se ainda existir (`users.id`, `ON DELETE SET NULL`). |
| `reason` | `TEXT` | Simples | NULL | Motivo do banimento permanente do CPF. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora em que o CPF foi inserido na lista de banidos. |

#### banned_cpf_attempts

Registro de tentativas de cadastro ou acesso utilizando um CPF previamente banido, para rastreamento de reincidência e prevenção a fraudes.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da tentativa registrada (UUID). |
| `cpf_hash` | `VARBINARY(255)` | FK | NOT NULL | Hash do CPF banido utilizado na tentativa (`banned_cpfs.cpf_hash`, `ON DELETE CASCADE`). |
| `contact_attempted` | `VARCHAR(255)` | Simples | NULL | E-mail ou telefone informado na tentativa de cadastro/acesso. |
| `ip_address` | `VARCHAR(45)` | Simples | NULL | Endereço IP de origem da tentativa (IPv4 ou IPv6). |
| `attempted_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora da tentativa. |

#### staff_users

Usuários da equipe interna da plataforma (`analyst`, `support`, `admin`) responsáveis por análises de selo, denúncias, bloqueios e disputas.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do integrante da equipe interna (UUID). |
| `name` | `VARCHAR(255)` | Simples | NOT NULL | Nome completo do membro da equipe. |
| `email` | `VARCHAR(255)` | UK | NOT NULL | E-mail corporativo único de acesso (`UNIQUE`). |
| `role` | `ENUM('analyst', 'support', 'admin')` | Simples | NOT NULL, DEFAULT 'analyst' | Função interna: `analyst`, `support` ou `admin`. |
| `active` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '1' | Indica se a conta administrativa está ativa (`1` = sim, `0` = não). |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de criação da conta administrativa. |

### Pets, Saúde e Temperamento

#### species

Catálogo de espécies de pets suportadas pela plataforma.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `SMALLINT` | PK | NOT NULL, AUTO_INCREMENT | Identificador numérico sequencial da espécie (`AUTO_INCREMENT`). |
| `code` | `VARCHAR(100)` | UK | NOT NULL | Código interno único da espécie (ex.: `dog`, `cat`). |
| `name_pt` | `VARCHAR(255)` | Simples | NOT NULL | Nome da espécie em português. |
| `active` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '1' | Indica se a espécie está ativa para seleção (`1` = sim, `0` = não). |

#### pets

Cadastro de pets pertencentes aos tutores, contendo identificação, espécie, raça, porte, data de nascimento e controle de óbito ou exclusão lógica.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do pet (UUID). |
| `tutor_id` | `CHAR(36)` | FK | NOT NULL | Tutor responsável pelo pet (`users.id`, `ON DELETE RESTRICT`). |
| `name` | `VARCHAR(255)` | Simples | NOT NULL | Nome do pet. |
| `photo_url` | `VARCHAR(500)` | Simples | NULL | URL da foto de perfil do pet. |
| `birth_date` | `DATE` | Simples | NOT NULL | Data de nascimento do pet. |
| `is_birth_date_estimated` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '0' | Indica se a data de nascimento é estimada (`1` = sim, `0` = exata). |
| `species_id` | `SMALLINT` | FK | NOT NULL | Espécie do pet (`species.id`). |
| `breed` | `VARCHAR(255)` | Simples | NULL | Raça do pet (opcional). |
| `size` | `ENUM('small', 'medium', 'large')` | Simples | NOT NULL | Porte do pet: `small`, `medium` ou `large`. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de cadastro do pet. |
| `updated_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP, ON UPDATE CURRENT_TIMESTAMP | Data e hora da última atualização do cadastro. |
| `deceased_at` | `DATETIME` | Simples | NULL | Data e hora do registro de falecimento do pet, quando aplicável. |
| `deleted_at` | `DATETIME` | Simples | NULL | Data e hora da exclusão lógica (soft delete) do pet. |

#### pet_allergies

Alergias cadastradas no perfil de saúde de cada pet, ordenadas por `position`.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do registro de alergia (UUID). |
| `pet_id` | `CHAR(36)` | FK | NOT NULL | Pet ao qual a alergia pertence (`pets.id`, `ON DELETE CASCADE`). |
| `description` | `VARCHAR(500)` | Simples | NOT NULL | Descrição da alergia ou restrição alimentar/medicamentosa. |
| `position` | `SMALLINT` | Simples | NOT NULL, DEFAULT '0' | Ordem de exibição da alergia no perfil do pet. |

#### pet_medications

Medicações cadastradas no perfil de saúde de cada pet, ordenadas por `position`.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do registro de medicação (UUID). |
| `pet_id` | `CHAR(36)` | FK | NOT NULL | Pet ao qual a medicação pertence (`pets.id`, `ON DELETE CASCADE`). |
| `description` | `VARCHAR(500)` | Simples | NOT NULL | Descrição do medicamento, posologia e orientações. |
| `position` | `SMALLINT` | Simples | NOT NULL, DEFAULT '0' | Ordem de exibição da medicação no perfil do pet. |

#### pet_temperaments

Traços de temperamento associados ao pet (`fearful`, `aggressive`, `docile`, `playful`, `agitated`).

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `pet_id` | `CHAR(36)` | PK / FK | NOT NULL | Pet associado (`pets.id`, `ON DELETE CASCADE`). |
| `temperament` | `ENUM('fearful', 'aggressive', 'docile', 'playful', 'agitated')` | PK | NOT NULL | Traço de temperamento do pet: `fearful`, `aggressive`, `docile`, `playful` ou `agitated`. |

### Perfil, Serviços, Agenda e Compatibilidade do Cuidador

#### caregiver_profiles

Perfil específico de usuários com papel de cuidador (`caregiver`), contendo biografia, preferências de aceite, capacidade máxima, oferta de busca/entrega e status de verificação de identidade.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `user_id` | `CHAR(36)` | PK / FK | NOT NULL | Identificador do usuário cuidador (PK e parte da FK composta para `user_roles`, `ON DELETE RESTRICT`). |
| `role` | `ENUM('tutor', 'caregiver')` | FK | NOT NULL, DEFAULT 'caregiver' | Papel vinculado ao perfil; deve ser obrigatoriamente `caregiver` (validado por triggers e FK composta com `user_roles`). |
| `about` | `TEXT` | Simples | NULL | Texto de apresentação/biografia do cuidador exibido no perfil. |
| `is_active` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '1' | Indica se o perfil do cuidador está ativo para receber solicitações (`1` = sim, `0` = não). |
| `pause_ends_at` | `DATETIME` | Simples | NULL | Data e hora prevista para término de pausa temporária do cuidador. |
| `accepts_medicated_pets` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '0' | Indica se o cuidador aceita pets que precisam de medicação (`1` = sim, `0` = não). |
| `max_simultaneous_pets` | `SMALLINT` | Simples | NULL | Quantidade máxima de pets que o cuidador aceita atender simultaneamente. |
| `offers_pickup_delivery` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '0' | Indica se o cuidador oferece serviço de busca e entrega do pet (`1` = sim, `0` = não). |
| `identity_verified_at` | `DATETIME` | Simples | NULL | Data e hora da verificação de identidade do cuidador (`NULL` se não verificado). |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de criação do perfil de cuidador. |
| `updated_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP, ON UPDATE CURRENT_TIMESTAMP | Data e hora da última atualização do perfil (atualizado automaticamente). |

#### service_types

Catálogo dos tipos de serviço disponíveis na plataforma (ex.: hospedagem, passeio), com granularidade padrão e ordenação.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `SMALLINT` | PK | NOT NULL, AUTO_INCREMENT | Identificador numérico sequencial do tipo de serviço (`AUTO_INCREMENT`). |
| `code` | `VARCHAR(100)` | UK | NOT NULL | Código interno único da modalidade (ex.: hospedagem, passeio). |
| `name_pt` | `VARCHAR(255)` | Simples | NOT NULL | Nome da modalidade em português exibido na interface. |
| `description` | `TEXT` | Simples | NULL | Descrição detalhada da modalidade de serviço. |
| `default_granularity` | `ENUM('hour', 'day', 'week')` | Simples | NOT NULL | Granularidade padrão da modalidade: `hour`, `day` ou `week`. |
| `active` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '1' | Indica se a modalidade está ativa na plataforma (`1` = sim, `0` = não). |
| `sort_order` | `SMALLINT` | Simples | NOT NULL, DEFAULT '0' | Ordem de exibição da modalidade na interface. |

#### caregiver_services

Tipos de serviço oferecidos por cada cuidador, com preço em centavos, unidade de cobrança, granularidade, mínimo de unidades e status de ativação.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da oferta de serviço do cuidador (UUID). |
| `caregiver_id` | `CHAR(36)` | FK / UK | NOT NULL | Cuidador que oferece o serviço (`caregiver_profiles.user_id`, `ON DELETE CASCADE`; único por `(caregiver_id, service_type_id)`). |
| `service_type_id` | `SMALLINT` | FK / UK | NOT NULL | Tipo de serviço oferecido (`service_types.id`; único por `(caregiver_id, service_type_id)`). |
| `price_cents` | `INT` | Simples | NULL | Valor unitário cobrado pelo serviço, em centavos. |
| `price_unit` | `ENUM('hour', 'day')` | Simples | NULL | Unidade de preço cobrada: `hour` (hora) ou `day` (diária). |
| `granularity` | `ENUM('hour', 'day', 'week')` | Simples | NOT NULL | Granularidade de contratação aceita: `hour`, `day` ou `week`. |
| `min_units` | `SMALLINT` | Simples | NULL | Quantidade mínima de unidades exigida para contratação. |
| `is_active` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '1' | Indica se esta modalidade está ativa no perfil do cuidador (`1` = sim, `0` = não). |

#### caregiver_sizes

Portes de pets aceitos por cada cuidador (`small`, `medium`, `large`). Chave primária composta por cuidador e porte.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `caregiver_id` | `CHAR(36)` | PK / FK | NOT NULL | Cuidador associado (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `size` | `ENUM('small', 'medium', 'large')` | PK | NOT NULL | Porte de pet aceito pelo cuidador: `small`, `medium` ou `large`. |

#### caregiver_species

Espécies atendidas por cada cuidador, com descrição opcional de experiência por espécie.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `caregiver_id` | `CHAR(36)` | PK / FK | NOT NULL | Cuidador associado (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `species_id` | `SMALLINT` | PK / FK | NOT NULL | Espécie aceita pelo cuidador (`species.id`). |
| `experience_description` | `TEXT` | Simples | NULL | Descrição opcional da experiência do cuidador com a espécie. |

#### caregiver_weekly_availability

Grade recorrente de disponibilidade semanal do cuidador, opcionalmente segmentada por tipo de serviço, dia da semana e faixa horária.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da janela de disponibilidade semanal (UUID). |
| `caregiver_id` | `CHAR(36)` | FK | NOT NULL | Cuidador proprietário da agenda (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `service_type_id` | `SMALLINT` | FK | NULL | Tipo de serviço associado (`service_types.id`; `NULL` aplica-se a todos). |
| `weekday` | `SMALLINT` | Simples | NOT NULL | Dia da semana numérico da recorrência. |
| `start_time` | `TIME` | Simples | NULL | Horário inicial disponível no dia da semana. |
| `end_time` | `TIME` | Simples | NULL | Horário final disponível no dia da semana. |

#### caregiver_unavailability

Bloqueios pontuais de indisponibilidade na agenda do cuidador, podendo aplicar-se a todos os serviços ou a um tipo específico.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do bloqueio de agenda (UUID). |
| `caregiver_id` | `CHAR(36)` | FK | NOT NULL | Cuidador que registrou a indisponibilidade (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `service_type_id` | `SMALLINT` | FK | NULL | Tipo de serviço afetado (`service_types.id`; `NULL` indica todos os serviços). |
| `starts_at` | `DATETIME` | Simples | NOT NULL | Data e hora de início da indisponibilidade. |
| `ends_at` | `DATETIME` | Simples | NOT NULL | Data e hora de término da indisponibilidade. |
| `reason` | `TEXT` | Simples | NULL | Motivo opcional do bloqueio de agenda. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora em que o bloqueio foi criado. |

#### badge_requests

Solicitações de selo profissional/verificação enviadas por cuidadores, com metadados do documento comprobatório e histórico da análise pela equipe.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da solicitação de selo (UUID). |
| `caregiver_id` | `CHAR(36)` | FK | NOT NULL | Cuidador solicitante do selo (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `document_key` | `VARCHAR(255)` | Simples | NOT NULL | Chave/caminho do documento comprobatório no armazenamento de arquivos. |
| `document_filename` | `VARCHAR(255)` | Simples | NOT NULL | Nome original do arquivo enviado pelo cuidador. |
| `mime_type` | `VARCHAR(100)` | Simples | NOT NULL | Tipo MIME do documento enviado (ex.: `application/pdf`, `image/jpeg`). |
| `size_bytes` | `INT` | Simples | NOT NULL | Tamanho do arquivo enviado, em bytes. |
| `status` | `ENUM('under_review', 'approved', 'rejected')` | Simples | NOT NULL, DEFAULT 'under_review' | Situação da análise: `under_review`, `approved` ou `rejected`. |
| `submitted_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora do envio da solicitação. |
| `review_started_at` | `DATETIME` | Simples | NULL | Data e hora do início da análise pela equipe. |
| `decided_at` | `DATETIME` | Simples | NULL | Data e hora da decisão final sobre a solicitação. |
| `decided_by` | `CHAR(36)` | FK | NULL | Membro da equipe que tomou a decisão (`staff_users.id`). |
| `decision_summary` | `TEXT` | Simples | NULL | Resumo público/curto da decisão da análise. |
| `decision_detail` | `TEXT` | Simples | NULL | Detalhamento completo da decisão ou motivo de recusa. |

#### compat_block_attempts

Registro de tentativas bloqueadas por incompatibilidade entre um pet e os filtros de aceite de um cuidador, armazenando os motivos em JSON.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da tentativa bloqueada por compatibilidade (UUID). |
| `tutor_id` | `CHAR(36)` | FK | NOT NULL | Tutor que tentou solicitar o serviço (`users.id`, `ON DELETE CASCADE`). |
| `caregiver_id` | `CHAR(36)` | FK | NOT NULL | Cuidador alvo da tentativa (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `pet_id` | `CHAR(36)` | FK | NOT NULL | Pet incompatível com os filtros do cuidador (`pets.id`, `ON DELETE CASCADE`). |
| `restrictions` | `JSON` | Simples | NOT NULL | Objeto/lista JSON detalhando as restrições violadas (ex.: porte, espécie, medicação). |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora da tentativa bloqueada. |

### Busca, Favoritos e Chat

#### search_alerts

Alertas de busca geolocalizada criados por tutores quando desejam ser notificados sobre cuidadores compatíveis disponíveis em um raio.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do alerta de busca (UUID). |
| `tutor_id` | `CHAR(36)` | FK | NOT NULL | Tutor que criou o alerta (`users.id`, `ON DELETE CASCADE`). |
| `pet_id` | `CHAR(36)` | FK | NULL | Pet específico considerado na compatibilidade do alerta (`pets.id`, `ON DELETE CASCADE`). |
| `species_id` | `SMALLINT` | FK | NOT NULL | Espécie buscada (`species.id`). |
| `service_type_id` | `SMALLINT` | FK | NULL | Tipo de serviço desejado (`service_types.id`; opcional). |
| `latitude` | `DECIMAL(9,6)` | Simples | NOT NULL | Latitude do ponto central da busca geolocalizada. |
| `longitude` | `DECIMAL(9,6)` | Simples | NOT NULL | Longitude do ponto central da busca geolocalizada. |
| `radius_km` | `DECIMAL(4,1)` | Simples | NOT NULL | Raio máximo da busca, em quilômetros. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de criação do alerta. |
| `notified_at` | `DATETIME` | Simples | NULL | Data e hora em que o tutor foi notificado sobre correspondência encontrada. |
| `cancelled_at` | `DATETIME` | Simples | NULL | Data e hora em que o alerta foi cancelado pelo tutor. |

#### favorite_caregivers

Lista de cuidadores favoritados por tutores (relacionamento N:N).

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `tutor_id` | `CHAR(36)` | PK / FK | NOT NULL | Tutor que favoritou o cuidador (`users.id`, `ON DELETE CASCADE`). |
| `caregiver_id` | `CHAR(36)` | PK / FK | NOT NULL | Cuidador favoritado (`caregiver_profiles.user_id`, `ON DELETE CASCADE`). |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora em que o cuidador foi adicionado aos favoritos. |

#### conversations

Conversas de chat em tempo real entre um tutor e um cuidador. Há no máximo uma conversa por par `(tutor_id, caregiver_id)`.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da conversa (UUID). |
| `tutor_id` | `CHAR(36)` | FK / UK | NOT NULL | Tutor participante da conversa (`users.id`, `ON DELETE RESTRICT`; único com `caregiver_id`). |
| `caregiver_id` | `CHAR(36)` | FK / UK | NOT NULL | Cuidador participante da conversa (`caregiver_profiles.user_id`, `ON DELETE RESTRICT`; único com `tutor_id`). |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de abertura da conversa. |
| `last_message_at` | `DATETIME` | Simples | NULL | Data e hora da última mensagem enviada (atualizado pela trigger `trg_messages_touch_conversation`). |

#### messages

Mensagens trocadas em conversas (texto criptografado, foto ou cartão de solicitação formal de serviço), com idempotência por cliente e recibos de entrega/leitura.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da mensagem (UUID). |
| `conversation_id` | `CHAR(36)` | FK / UK | NOT NULL | Conversa à qual a mensagem pertence (`conversations.id`, `ON DELETE RESTRICT`). |
| `sender_id` | `CHAR(36)` | FK / UK | NOT NULL | Usuário remetente da mensagem (`users.id`, `ON DELETE RESTRICT`). |
| `kind` | `ENUM('text', 'photo', 'service_request')` | Simples | NOT NULL, DEFAULT 'text' | Tipo de mensagem: `text` (texto), `photo` (foto) ou `service_request` (solicitação formal de serviço). |
| `body_encrypted` | `BLOB` | Simples | NULL | Conteúdo textual da mensagem armazenado de forma criptografada (`BLOB`). |
| `photo_url` | `VARCHAR(500)` | Simples | NULL | URL da imagem enviada quando `kind = 'photo'`. |
| `service_id` | `CHAR(36)` | FK | NULL | Serviço vinculado quando `kind = 'service_request'` (`services.id`, `ON DELETE RESTRICT`). |
| `client_message_id` | `CHAR(36)` | UK | NULL | UUID gerado pelo cliente para garantir idempotência de envio (`UNIQUE` composto com `conversation_id` e `sender_id`). |
| `sent_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de envio da mensagem (atualiza `conversations.last_message_at` via trigger). |
| `delivered_at` | `DATETIME` | Simples | NULL | Data e hora de entrega da mensagem ao destinatário. |
| `read_at` | `DATETIME` | Simples | NULL | Data e hora de leitura da mensagem pelo destinatário. |

### Contratação de Serviços e Termos

#### services

Solicitações e contratações formais de serviços entre tutor e cuidador, cobrindo todo o ciclo de vida (pendente, aceito, recusado, cancelado, expirado, confirmado, em andamento e concluído), valores, horários e marcos de execução.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do serviço (UUID). |
| `tutor_id` | `CHAR(36)` | FK | NOT NULL | Tutor contratante (`users.id`, `ON DELETE RESTRICT`). |
| `caregiver_id` | `CHAR(36)` | FK | NOT NULL | Cuidador prestador (`caregiver_profiles.user_id`, `ON DELETE RESTRICT`). |
| `conversation_id` | `CHAR(36)` | FK | NOT NULL | Conversa de chat na qual o serviço foi formalizado (`conversations.id`, `ON DELETE RESTRICT`). |
| `service_type_id` | `SMALLINT` | FK | NOT NULL | Tipo de serviço solicitado (`service_types.id`). |
| `status` | `ENUM('pending', 'accepted', 'refused', 'cancelled', 'expired', 'confirmed', 'in_progress', 'completed')` | Simples | NOT NULL, DEFAULT 'pending' | Situação atual no ciclo de vida: `pending`, `accepted`, `refused`, `cancelled`, `expired`, `confirmed`, `in_progress` ou `completed`. Alterações são auditadas por triggers em `service_status_history`. |
| `request_origin` | `ENUM('tutor', 'caregiver')` | Simples | NOT NULL, DEFAULT 'tutor' | Quem originou a proposta formal: `tutor` ou `caregiver`. |
| `start_at` | `DATETIME` | Simples | NOT NULL | Data e hora de início previsto do serviço. |
| `end_at` | `DATETIME` | Simples | NOT NULL | Data e hora de término previsto do serviço. |
| `duration_minutes` | `SMALLINT` | Simples | NULL | Duração prevista por sessão/atendimento, em minutos (quando aplicável). |
| `daily_start_time` | `TIME` | Simples | NULL | Horário diário de início para serviços recorrentes por dia. |
| `price_unit` | `ENUM('hour', 'day')` | Simples | NULL | Unidade de precificação congelada na solicitação: `hour` ou `day`. |
| `unit_price_cents` | `INT` | Simples | NULL | Preço unitário acordado na solicitação, em centavos. |
| `units` | `SMALLINT` | Simples | NULL | Quantidade total de unidades contratadas (horas ou diárias). |
| `pickup_mode` | `ENUM('caregiver_pickup', 'tutor_dropoff')` | Simples | NOT NULL, DEFAULT 'tutor_dropoff' | Modalidade de entrega/busca do pet: `caregiver_pickup` (cuidador busca) ou `tutor_dropoff` (tutor leva). |
| `total_amount_cents` | `INT` | Simples | NULL | Valor total acordado para o serviço, em centavos. |
| `expires_at` | `DATETIME` | Simples | NULL | Data e hora limite para aceite antes da solicitação expirar automaticamente. |
| `accepted_at` | `DATETIME` | Simples | NULL | Data e hora em que a solicitação foi aceita. |
| `refused_at` | `DATETIME` | Simples | NULL | Data e hora em que a solicitação foi recusada. |
| `refusal_reason_code` | `ENUM('schedule_full', 'pet_incompatible', 'other')` | Simples | NULL | Código do motivo de recusa: `schedule_full`, `pet_incompatible` ou `other`. |
| `refusal_note` | `TEXT` | Simples | NULL | Observação complementar sobre a recusa. |
| `cancelled_at` | `DATETIME` | Simples | NULL | Data e hora do cancelamento do serviço. |
| `cancelled_by` | `CHAR(36)` | FK | NULL | Usuário que executou o cancelamento (`users.id`). |
| `cancellation_origin` | `ENUM('tutor', 'caregiver', 'platform')` | Simples | NULL | Origem do cancelamento: `tutor`, `caregiver` ou `platform`. |
| `cancellation_reason_code` | `ENUM('trip_postponed', 'found_other_caregiver', 'other')` | Simples | NULL | Código do motivo do cancelamento: `trip_postponed`, `found_other_caregiver` ou `other`. |
| `cancellation_reason` | `TEXT` | Simples | NULL | Descrição detalhada do motivo do cancelamento. |
| `confirmed_at` | `DATETIME` | Simples | NULL | Data e hora da confirmação definitiva (após aceite dos termos pelas duas partes). |
| `pet_received_at` | `DATETIME` | Simples | NULL | Data e hora em que o cuidador confirmou o recebimento do pet. |
| `pet_returned_at` | `DATETIME` | Simples | NULL | Data e hora em que o pet foi devolvido ao tutor. |
| `caregiver_completed_at` | `DATETIME` | Simples | NULL | Data e hora em que o cuidador marcou o serviço como concluído. |
| `tutor_completed_at` | `DATETIME` | Simples | NULL | Data e hora em que o tutor confirmou a conclusão do serviço. |
| `completed_at` | `DATETIME` | Simples | NULL | Data e hora de conclusão definitiva do serviço. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de criação da solicitação. |
| `updated_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP, ON UPDATE CURRENT_TIMESTAMP | Data e hora da última atualização do registro. |

#### service_pets

Pets vinculados a um serviço contratado, armazenando um snapshot JSON imutável dos dados de saúde/perfil do pet no momento da solicitação.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `service_id` | `CHAR(36)` | PK / FK | NOT NULL | Serviço contratado (`services.id`, `ON DELETE CASCADE`). |
| `pet_id` | `CHAR(36)` | PK / FK | NOT NULL | Pet incluído no serviço (`pets.id`, `ON DELETE RESTRICT`). |
| `pet_snapshot` | `JSON` | Simples | NOT NULL | Instantâneo JSON imutável dos dados do pet (saúde, alergias, medicações, temperamento) no momento da contratação. |

#### service_status_history

Histórico de auditoria de todas as transições de status dos serviços, populado automaticamente por triggers em `services`.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `BIGINT` | PK | NOT NULL, AUTO_INCREMENT | Identificador numérico sequencial do registro de histórico (`AUTO_INCREMENT`). |
| `service_id` | `CHAR(36)` | FK | NOT NULL | Serviço cujo status mudou (`services.id`, `ON DELETE CASCADE`). |
| `from_status` | `ENUM('pending', 'accepted', 'refused', 'cancelled', 'expired', 'confirmed', 'in_progress', 'completed')` | Simples | NULL | Status anterior do serviço (`NULL` na criação inicial). |
| `to_status` | `ENUM('pending', 'accepted', 'refused', 'cancelled', 'expired', 'confirmed', 'in_progress', 'completed')` | Simples | NOT NULL | Novo status assumido pelo serviço. |
| `actor_id` | `CHAR(36)` | FK | NULL | Usuário responsável pela transição, preenchido via variável de sessão `@app_user_id` (`users.id`). |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora da mudança de status. |

#### service_pet_reports

Relatório de acompanhamento/retorno sobre o pet enviado pelo cuidador para um serviço (alimentação, comportamento, medicação e foto). Máximo um por serviço.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do relatório do pet no serviço (UUID). |
| `service_id` | `CHAR(36)` | FK / UK | NOT NULL | Serviço referente ao retorno (`services.id`, `UNIQUE`, `ON DELETE RESTRICT`). |
| `caregiver_id` | `CHAR(36)` | FK | NOT NULL | Cuidador que preencheu o retorno (`caregiver_profiles.user_id`, `ON DELETE RESTRICT`). |
| `feeding_notes` | `TEXT` | Simples | NULL | Observações sobre a alimentação do pet durante o serviço. |
| `behavior_notes` | `TEXT` | Simples | NULL | Observações sobre o comportamento e bem-estar do pet. |
| `medication_notes` | `TEXT` | Simples | NULL | Observações sobre administração de medicações, quando aplicável. |
| `photo_url` | `VARCHAR(500)` | Simples | NULL | URL de foto opcional enviada no relatório de retorno. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de envio do relatório. |

#### terms_versions

Versões publicadas dos documentos legais da plataforma: termos de uso do cadastro (`terms_of_use`) e termos de serviço (`service`).

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da versão do termo (UUID). |
| `kind` | `ENUM('terms_of_use', 'service')` | UK | NOT NULL, DEFAULT 'service' | Tipo de documento: `terms_of_use` (cadastro) ou `service` (contratação de serviço; `UNIQUE` com `version_label`). |
| `version_label` | `VARCHAR(100)` | UK | NOT NULL | Rótulo da versão (ex.: `1.0`, `2026.1`; `UNIQUE` com `kind`). |
| `published_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de publicação da versão. |
| `is_current` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '0' | Indica se esta é a versão vigente para o tipo (`1` = sim, `0` = não). |

#### terms_sections

Seções ordenadas que compõem o texto de uma versão de termos (`terms_versions`).

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da seção do termo (UUID). |
| `terms_version_id` | `CHAR(36)` | FK / UK | NOT NULL | Versão do termo à qual a seção pertence (`terms_versions.id`, `ON DELETE RESTRICT`; único com `position`). |
| `position` | `SMALLINT` | UK | NOT NULL | Ordem sequencial da seção dentro da versão (`UNIQUE` com `terms_version_id`). |
| `title` | `VARCHAR(255)` | Simples | NOT NULL | Título da cláusula ou seção do termo. |
| `body` | `TEXT` | Simples | NOT NULL | Texto completo da seção. |

#### service_term_acceptances

Registros imutáveis de aceite do termo de serviço por cada parte (`tutor` e `caregiver`), validando que a versão é do tipo `service` e bloqueando `UPDATE`/`DELETE` por triggers.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do aceite de termo de serviço (UUID). |
| `service_id` | `CHAR(36)` | FK / UK | NOT NULL | Serviço ao qual o aceite se refere (`services.id`, `ON DELETE RESTRICT`; único com `party`). |
| `user_id` | `CHAR(36)` | FK | NOT NULL | Usuário que realizou o aceite (`users.id`, `ON DELETE RESTRICT`). |
| `party` | `ENUM('tutor', 'caregiver')` | UK | NOT NULL | Parte que aceitou o termo: `tutor` ou `caregiver` (`UNIQUE` com `service_id`). |
| `terms_version_id` | `CHAR(36)` | FK | NOT NULL | Versão do termo de serviço aceita (`terms_versions.id`, validada como `kind = 'service'` por trigger). |
| `read_completed_at` | `DATETIME` | Simples | NOT NULL | Data e hora em que a leitura integral do termo foi concluída antes do aceite. |
| `accepted_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora do aceite registrado (tabela imutável). |
| `ip_address` | `VARCHAR(45)` | Simples | NULL | Endereço IP de origem do aceite (IPv4 ou IPv6). |

#### user_term_acceptances

Registros imutáveis de aceite dos termos de uso do cadastro (`terms_of_use`) pelos usuários. Validada e protegida contra `UPDATE`/`DELETE` por triggers.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do aceite de termos de uso (UUID). |
| `user_id` | `CHAR(36)` | FK / UK | NOT NULL | Usuário que aceitou os termos (`users.id`, `ON DELETE RESTRICT`; único com `terms_version_id`). |
| `terms_version_id` | `CHAR(36)` | FK / UK | NOT NULL | Versão dos termos aceita (`terms_versions.id`, `ON DELETE RESTRICT`; validada como `kind = 'terms_of_use'` por trigger). |
| `accepted_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora do aceite registrado (tabela imutável). |
| `ip_address` | `VARCHAR(45)` | Simples | NULL | Endereço IP de origem do aceite (IPv4 ou IPv6). |

### Avaliações Mútuas e Marcadores

#### review_tags

Catálogo de marcadores (tags) utilizados nas avaliações de cuidadores (`caregiver_highlight`), problemas com tutores (`tutor_issue`) e comportamento de pets (`pet_behavior`).

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `SMALLINT` | PK | NOT NULL, AUTO_INCREMENT | Identificador numérico sequencial do marcador (`AUTO_INCREMENT`). |
| `scope` | `ENUM('caregiver_highlight', 'tutor_issue', 'pet_behavior')` | UK | NOT NULL | Contexto de uso do marcador: `caregiver_highlight`, `tutor_issue` ou `pet_behavior` (`UNIQUE` com `code`). |
| `code` | `VARCHAR(100)` | UK | NOT NULL | Código interno do marcador (`UNIQUE` com `scope`). |
| `label_pt` | `VARCHAR(255)` | Simples | NOT NULL | Texto em português exibido ao usuário. |
| `requires_text` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '0' | Indica se o marcador exige descrição livre complementar (`1` = sim, ex.: opção "outro"; validado por trigger em `tutor_review_tags`). |
| `sort_order` | `SMALLINT` | Simples | NOT NULL, DEFAULT '0' | Ordem de exibição do marcador na interface. |
| `active` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '1' | Indica se o marcador está disponível para novas avaliações (`1` = sim, `0` = não). |

#### caregiver_reviews

Avaliações feitas por tutores sobre cuidadores após um serviço. Cada serviço admite no máximo uma avaliação ao cuidador (`UNIQUE` em `service_id`), com nota de 1 a 5 validada por trigger.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da avaliação ao cuidador (UUID). |
| `service_id` | `CHAR(36)` | FK / UK | NOT NULL | Serviço avaliado (`services.id`, `UNIQUE`, `ON DELETE RESTRICT`). |
| `tutor_id` | `CHAR(36)` | FK | NOT NULL | Tutor autor da avaliação (`users.id`, `ON DELETE RESTRICT`). |
| `caregiver_id` | `CHAR(36)` | FK | NOT NULL | Cuidador avaliado (`caregiver_profiles.user_id`, `ON DELETE RESTRICT`). |
| `rating` | `SMALLINT` | Simples | NOT NULL | Nota atribuída ao cuidador, de 1 a 5 (validada pela trigger `trg_check_caregiver_review`). |
| `comment` | `TEXT` | Simples | NULL | Comentário textual opcional escrito pelo tutor. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora em que a avaliação foi registrada. |

#### caregiver_review_tags

Associação N:N entre avaliações recebidas por cuidadores e marcadores positivos (`review_tags` com escopo `caregiver_highlight`, validado por trigger).

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `review_id` | `CHAR(36)` | PK / FK | NOT NULL | Avaliação do cuidador associada (`caregiver_reviews.id`, `ON DELETE CASCADE`). |
| `tag_id` | `SMALLINT` | PK / FK | NOT NULL | Marcador aplicado (`review_tags.id`; deve ter escopo `caregiver_highlight`, validado por trigger). |

#### tutor_reviews

Avaliações feitas pelo cuidador sobre o tutor após um serviço (no máximo uma por serviço), com nota de 1 a 5 validada por trigger.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da avaliação ao tutor (UUID). |
| `service_id` | `CHAR(36)` | FK / UK | NOT NULL | Serviço avaliado (`services.id`, `UNIQUE`, `ON DELETE RESTRICT`). |
| `caregiver_id` | `CHAR(36)` | FK | NOT NULL | Cuidador autor da avaliação (`caregiver_profiles.user_id`, `ON DELETE RESTRICT`). |
| `tutor_id` | `CHAR(36)` | FK | NOT NULL | Tutor avaliado (`users.id`, `ON DELETE RESTRICT`). |
| `rating` | `SMALLINT` | Simples | NOT NULL | Nota atribuída ao tutor, de 1 a 5 (validada pela trigger `trg_check_tutor_review`). |
| `comment` | `TEXT` | Simples | NULL | Comentário opcional escrito pelo cuidador. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de registro da avaliação. |

#### tutor_review_tags

Associação N:N entre avaliações de tutores e marcadores de ocorrência (`review_tags` com escopo `tutor_issue`), com campo de texto livre obrigatório quando `requires_text = 1`.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `review_id` | `CHAR(36)` | PK / FK | NOT NULL | Avaliação do tutor associada (`tutor_reviews.id`, `ON DELETE CASCADE`). |
| `tag_id` | `SMALLINT` | PK / FK | NOT NULL | Marcador aplicado (`review_tags.id`; deve ter escopo `tutor_issue`, validado por trigger). |
| `free_text` | `TEXT` | Simples | NULL | Descrição livre complementar (obrigatória via trigger quando o marcador tiver `requires_text = 1`). |

#### pet_reviews

Avaliações individuais feitas pelo cuidador sobre cada pet atendido em um serviço (no máximo uma por par `(service_id, pet_id)`), com nota de 1 a 5 validada por trigger.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da avaliação do pet (UUID). |
| `service_id` | `CHAR(36)` | FK / UK | NOT NULL | Serviço no qual o pet foi atendido (parte da FK composta para `service_pets` e `UNIQUE` com `pet_id`). |
| `pet_id` | `CHAR(36)` | FK / UK | NOT NULL | Pet avaliado (parte da FK composta para `service_pets` e `UNIQUE` com `service_id`). |
| `caregiver_id` | `CHAR(36)` | FK | NOT NULL | Cuidador autor da avaliação (`caregiver_profiles.user_id`, `ON DELETE RESTRICT`). |
| `rating` | `SMALLINT` | Simples | NOT NULL | Nota atribuída ao pet, de 1 a 5 (validada pela trigger `trg_check_pet_review`). |
| `comment` | `TEXT` | Simples | NULL | Comentário opcional sobre o comportamento/adaptação do pet. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de registro da avaliação. |

#### pet_review_tags

Associação N:N entre avaliações de pets e marcadores de comportamento (`review_tags` com escopo `pet_behavior`, validado por trigger).

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `review_id` | `CHAR(36)` | PK / FK | NOT NULL | Avaliação do pet associada (`pet_reviews.id`, `ON DELETE CASCADE`). |
| `tag_id` | `SMALLINT` | PK / FK | NOT NULL | Marcador aplicado (`review_tags.id`; deve ter escopo `pet_behavior`, validado por trigger). |

### Segurança, Denúncias, Bloqueios e Disputas

#### user_blocks

Bloqueios diretos entre usuários (um usuário bloqueia outro para impedir interações).

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `blocker_id` | `CHAR(36)` | PK / FK | NOT NULL | Usuário que realizou o bloqueio (`users.id`, `ON DELETE CASCADE`). |
| `blocked_id` | `CHAR(36)` | PK / FK | NOT NULL | Usuário bloqueado (`users.id`, `ON DELETE CASCADE`). |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora do bloqueio entre usuários. |

#### reports

Denúncias registradas entre usuários com protocolo único, motivo tipificado, vínculo opcional com conversa ou denúncia anterior e acompanhamento pela equipe interna.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da denúncia (UUID). |
| `protocol` | `VARCHAR(50)` | UK | NOT NULL | Número de protocolo único da denúncia para acompanhamento (`UNIQUE`). |
| `reporter_id` | `CHAR(36)` | FK | NOT NULL | Usuário denunciante (`users.id`, `ON DELETE RESTRICT`). |
| `reported_id` | `CHAR(36)` | FK | NOT NULL | Usuário denunciado (`users.id`, `ON DELETE RESTRICT`). |
| `conversation_id` | `CHAR(36)` | FK | NULL | Conversa vinculada à denúncia, quando aplicável (`conversations.id`, `ON DELETE SET NULL`). |
| `parent_report_id` | `CHAR(36)` | FK | NULL | Denúncia anterior relacionada/agrupada (`reports.id`, `ON DELETE SET NULL`). |
| `reason` | `ENUM('threat_or_abuse', 'pet_at_risk', 'scam_or_fraud', 'inappropriate_content', 'spam', 'other')` | Simples | NOT NULL | Categoria do motivo: `threat_or_abuse`, `pet_at_risk`, `scam_or_fraud`, `inappropriate_content`, `spam` ou `other`. |
| `description` | `TEXT` | Simples | NOT NULL | Relato detalhado da ocorrência informado pelo denunciante. |
| `status` | `ENUM('under_review', 'upheld', 'dismissed')` | Simples | NOT NULL, DEFAULT 'under_review' | Situação da análise: `under_review`, `upheld` (procedente) ou `dismissed` (improcedente). |
| `handled_by` | `CHAR(36)` | FK | NULL | Membro da equipe que tratou a denúncia (`staff_users.id`). |
| `handled_at` | `DATETIME` | Simples | NULL | Data e hora da conclusão do tratamento. |
| `resolution_notes` | `TEXT` | Simples | NULL | Parecer e medidas tomadas pela moderação. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de registro da denúncia. |

#### report_evidence

Evidências anexadas a denúncias, podendo referenciar uma mensagem do chat e/ou arquivo armazenado.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da evidência (UUID). |
| `report_id` | `CHAR(36)` | FK | NOT NULL | Denúncia à qual a evidência pertence (`reports.id`, `ON DELETE CASCADE`). |
| `message_id` | `CHAR(36)` | FK | NULL | Mensagem do chat citada como prova, quando aplicável (`messages.id`, `ON DELETE RESTRICT`). |
| `file_key` | `VARCHAR(255)` | Simples | NULL | Chave/caminho do arquivo anexado como evidência no armazenamento. |
| `mime_type` | `VARCHAR(100)` | Simples | NULL | Tipo MIME do arquivo de evidência. |
| `size_bytes` | `INT` | Simples | NULL | Tamanho do arquivo de evidência, em bytes. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de inclusão da evidência. |

#### account_blocks

Registros de bloqueios administrativos aplicados a contas de usuários por membros da equipe interna, incluindo eventual vínculo com denúncia e histórico de revogação.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do bloqueio de conta (UUID). |
| `user_id` | `CHAR(36)` | FK | NOT NULL | Usuário bloqueado (`users.id`, `ON DELETE RESTRICT`). |
| `reason` | `TEXT` | Simples | NOT NULL | Justificativa do bloqueio aplicado à conta. |
| `report_id` | `CHAR(36)` | FK | NULL | Denúncia associada ao bloqueio, quando aplicável (`reports.id`, `ON DELETE SET NULL`). |
| `applied_by` | `CHAR(36)` | FK | NOT NULL | Membro da equipe que aplicou o bloqueio (`staff_users.id`). |
| `applied_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora em que o bloqueio foi aplicado. |
| `lifted_at` | `DATETIME` | Simples | NULL | Data e hora em que o bloqueio foi revogado (`NULL` enquanto ativo). |
| `lifted_by` | `CHAR(36)` | FK | NULL | Membro da equipe que revogou o bloqueio (`staff_users.id`). |
| `lift_reason` | `TEXT` | Simples | NULL | Justificativa da revogação do bloqueio. |

#### disputes

Disputas abertas em torno de um serviço (ex.: divergência na conclusão), acompanhando status, prazos e decisão da equipe interna.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da disputa (UUID). |
| `service_id` | `CHAR(36)` | FK | NOT NULL | Serviço objeto da disputa (`services.id`, `ON DELETE RESTRICT`). |
| `opened_by` | `CHAR(36)` | FK | NOT NULL | Usuário que abriu a disputa (`users.id`). |
| `origin` | `ENUM('service_completion', 'other')` | Simples | NOT NULL | Origem da disputa: `service_completion` (divergência na conclusão) ou `other`. |
| `statement` | `TEXT` | Simples | NOT NULL | Relato inicial apresentado na abertura da disputa. |
| `status` | `ENUM('open', 'under_review', 'resolved_for_tutor', 'resolved_for_caregiver', 'settled', 'cancelled')` | Simples | NOT NULL, DEFAULT 'open' | Situação da disputa: `open`, `under_review`, `resolved_for_tutor`, `resolved_for_caregiver`, `settled` ou `cancelled`. |
| `opened_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de abertura da disputa. |
| `decision_due_at` | `DATETIME` | Simples | NULL | Prazo previsto para decisão da equipe. |
| `resolved_at` | `DATETIME` | Simples | NULL | Data e hora da resolução final. |
| `resolved_by` | `CHAR(36)` | FK | NULL | Membro da equipe que resolveu a disputa (`staff_users.id`). |
| `resolution_notes` | `TEXT` | Simples | NULL | Notas finais e justificativa da resolução. |

#### dispute_entries

Entradas cronológicas de uma disputa (relatos, respostas e evidências) enviadas pelas partes envolvidas.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da entrada na disputa (UUID). |
| `dispute_id` | `CHAR(36)` | FK | NOT NULL | Disputa à qual a entrada pertence (`disputes.id`, `ON DELETE CASCADE`). |
| `author_id` | `CHAR(36)` | FK | NOT NULL | Usuário autor da manifestação ou evidência (`users.id`). |
| `kind` | `ENUM('statement', 'reply', 'evidence')` | Simples | NOT NULL | Tipo da entrada: `statement` (declaração), `reply` (resposta) ou `evidence` (evidência). |
| `body` | `TEXT` | Simples | NULL | Conteúdo textual da declaração ou resposta. |
| `file_key` | `VARCHAR(255)` | Simples | NULL | Chave/caminho do arquivo comprobatório anexado, quando houver. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora do envio da entrada. |

### Notificações e Configurações da Plataforma

#### notification_types

Catálogo de tipos de notificação da plataforma, indicando rótulo em português e se a notificação é essencial (obrigatória).

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `code` | `VARCHAR(100)` | PK | NOT NULL | Código identificador único do tipo de notificação (PK). |
| `label_pt` | `VARCHAR(255)` | Simples | NOT NULL | Descrição legível em português exibida ao usuário nas configurações. |
| `is_essential` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '1' | Indica se a notificação é essencial e não pode ser desativada pelo usuário (`1` = sim, `0` = não). |

#### notification_preferences

Preferências de notificação por usuário, tipo e canal (`push` ou `email`). Triggers impedem desativar tipos essenciais (`is_essential = 1`).

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `user_id` | `CHAR(36)` | PK / FK | NOT NULL | Usuário titular da preferência (`users.id`, `ON DELETE CASCADE`). |
| `type_code` | `VARCHAR(100)` | PK / FK | NOT NULL | Código do tipo de notificação (`notification_types.code`). |
| `channel` | `ENUM('push', 'email')` | PK | NOT NULL, DEFAULT 'push' | Canal de entrega configurado: `push` ou `email`. |
| `enabled` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '1' | Indica se o recebimento está habilitado (`1` = sim, `0` = não; triggers bloqueiam `0` se o tipo for essencial). |
| `updated_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP, ON UPDATE CURRENT_TIMESTAMP | Data e hora da última alteração da preferência. |

#### notifications

Notificações geradas para usuários, vinculáveis a serviços ou conversas, com payload JSON, controle de leitura e envio de push.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único da notificação (UUID). |
| `user_id` | `CHAR(36)` | FK | NOT NULL | Usuário destinatário da notificação (`users.id`, `ON DELETE CASCADE`). |
| `type_code` | `VARCHAR(100)` | FK | NOT NULL | Tipo da notificação (`notification_types.code`). |
| `title` | `VARCHAR(255)` | Simples | NOT NULL | Título exibido na notificação. |
| `body` | `TEXT` | Simples | NULL | Corpo/mensagem detalhada da notificação. |
| `service_id` | `CHAR(36)` | FK | NULL | Serviço relacionado à notificação, quando aplicável (`services.id`, `ON DELETE CASCADE`). |
| `conversation_id` | `CHAR(36)` | FK | NULL | Conversa relacionada à notificação, quando aplicável (`conversations.id`, `ON DELETE CASCADE`). |
| `payload` | `JSON` | Simples | NULL | Dados estruturados adicionais em JSON para roteamento/exibição no app. |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de criação da notificação. |
| `read_at` | `DATETIME` | Simples | NULL | Data e hora em que o usuário leu a notificação. |
| `push_sent_at` | `DATETIME` | Simples | NULL | Data e hora em que o envio push foi disparado. |

#### push_devices

Dispositivos registrados para recebimento de notificações push (`ios`, `android`, `web`) por usuário.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `id` | `CHAR(36)` | PK | NOT NULL, DEFAULT (uuid()) | Identificador único do dispositivo registrado (UUID). |
| `user_id` | `CHAR(36)` | FK | NOT NULL | Usuário dono do dispositivo (`users.id`, `ON DELETE CASCADE`). |
| `platform` | `ENUM('ios', 'android', 'web')` | Simples | NOT NULL | Plataforma do dispositivo: `ios`, `android` ou `web`. |
| `token` | `VARCHAR(500)` | UK | NOT NULL | Token único de envio push fornecido pelo serviço de mensageria (`UNIQUE`, `ascii_bin`). |
| `enabled` | `TINYINT(1)` | Simples | NOT NULL, DEFAULT '1' | Indica se o dispositivo está ativo para receber push (`1` = sim, `0` = não). |
| `created_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Data e hora de registro do dispositivo. |
| `last_seen_at` | `DATETIME` | Simples | NULL | Data e hora da última atividade confirmada do dispositivo. |

#### platform_settings

Parâmetros globais configuráveis da plataforma no formato chave-valor numérico com unidade e descrição.

| CAMPO | TIPO SQL | TIPO | OPÇÕES | DESCRIÇÃO |
|:---|:---|:---|:---|:---|
| `key` | `VARCHAR(100)` | PK | NOT NULL | Chave única identificadora da configuração (PK). |
| `value` | `DECIMAL(15,2)` | Simples | NULL | Valor numérico da configuração. |
| `unit` | `VARCHAR(50)` | Simples | NULL | Unidade de medida do valor (ex.: `hours`, `km`, `days`, `%`). |
| `description` | `TEXT` | Simples | NOT NULL | Descrição explicando o significado e o efeito do parâmetro. |
| `updated_at` | `DATETIME` | Simples | NOT NULL, DEFAULT CURRENT_TIMESTAMP, ON UPDATE CURRENT_TIMESTAMP | Data e hora da última atualização do parâmetro. |

### Triggers do Banco de Dados

| TRIGGER | TABELA | EVENTO | REGRA APLICADA |
|:---|:---|:---|:---|
| `trg_address_access_no_delete` | `address_access_logs` | `BEFORE DELETE` | Garante imutabilidade de auditoria bloqueando `DELETE` em `address_access_logs`. |
| `trg_address_access_no_update` | `address_access_logs` | `BEFORE UPDATE` | Garante imutabilidade de auditoria bloqueando `UPDATE` em `address_access_logs`. |
| `trg_check_caregiver_profile_insert` | `caregiver_profiles` | `BEFORE INSERT` | Exige que `role = 'caregiver'` ao inserir um registro em `caregiver_profiles` (RF-02). |
| `trg_check_caregiver_profile_update` | `caregiver_profiles` | `BEFORE UPDATE` | Impede alterar `role` para valor diferente de `'caregiver'` em `caregiver_profiles` (RF-02). |
| `trg_check_caregiver_review_tag` | `caregiver_review_tags` | `BEFORE INSERT` | Valida que o marcador associado em `caregiver_review_tags` pertence ao escopo `caregiver_highlight`. |
| `trg_check_caregiver_review` | `caregiver_reviews` | `BEFORE INSERT` | Valida que `rating` está entre 1 e 5 ao inserir em `caregiver_reviews` (RF-43). |
| `trg_messages_touch_conversation` | `messages` | `AFTER INSERT` | Atualiza automaticamente `conversations.last_message_at` com `NEW.sent_at` ao inserir nova mensagem. |
| `trg_guard_essential_notifications_insert` | `notification_preferences` | `BEFORE INSERT` | Impede inserir preferência desabilitada (`enabled = 0`) para tipos de notificação essenciais (`is_essential = 1`, US-097). |
| `trg_guard_essential_notifications_update` | `notification_preferences` | `BEFORE UPDATE` | Impede desativar (`enabled = 0`) um tipo de notificação essencial já existente (US-097). |
| `trg_check_pet_review_tag` | `pet_review_tags` | `BEFORE INSERT` | Valida que o marcador associado em `pet_review_tags` pertence ao escopo `pet_behavior`. |
| `trg_check_pet_review` | `pet_reviews` | `BEFORE INSERT` | Valida que `rating` está entre 1 e 5 ao inserir em `pet_reviews` (RF-44). |
| `trg_term_acceptances_no_delete` | `service_term_acceptances` | `BEFORE DELETE` | Garante imutabilidade jurídica bloqueando `DELETE` em `service_term_acceptances`. |
| `trg_term_acceptances_no_update` | `service_term_acceptances` | `BEFORE UPDATE` | Garante imutabilidade jurídica bloqueando `UPDATE` em `service_term_acceptances`. |
| `trg_check_service_term_acceptance` | `service_term_acceptances` | `BEFORE INSERT` | Garante que o aceite em `service_term_acceptances` referencia uma versão de `terms_versions` com `kind = 'service'` (RF-40). |
| `trg_services_status_history_insert` | `services` | `AFTER INSERT` | Registra automaticamente o status inicial do serviço em `service_status_history` (usando `@app_user_id` como `actor_id`). |
| `trg_services_status_history_update` | `services` | `AFTER UPDATE` | Registra automaticamente cada mudança de `status` em `service_status_history` quando `NEW.status != OLD.status`. |
| `trg_check_tutor_review_tag` | `tutor_review_tags` | `BEFORE INSERT` | Valida que o marcador em `tutor_review_tags` pertence ao escopo `tutor_issue` e exige `free_text` preenchido quando `requires_text = 1` (RF-45). |
| `trg_check_tutor_review` | `tutor_reviews` | `BEFORE INSERT` | Valida que `rating` está entre 1 e 5 ao inserir em `tutor_reviews` (RF-44). |
| `trg_check_user_term_acceptance` | `user_term_acceptances` | `BEFORE INSERT` | Garante que o aceite de cadastro em `user_term_acceptances` referencia uma versão de `terms_versions` com `kind = 'terms_of_use'` (RF-02). |
| `trg_user_term_acceptances_no_update` | `user_term_acceptances` | `BEFORE UPDATE` | Garante imutabilidade jurídica bloqueando `UPDATE` em `user_term_acceptances`. |
| `trg_user_term_acceptances_no_delete` | `user_term_acceptances` | `BEFORE DELETE` | Garante imutabilidade jurídica bloqueando `DELETE` em `user_term_acceptances`. |

[ [INÍCIO](#projeto-de-software) ]


# Diagrama de Estados e Atividades

Documentação detalhada em [05-modelagem/atividades/README.md](05-modelagem/atividades/README.md).

## Máquina de Estados do Serviço (`services.status`)

![Diagrama de Estados do Serviço — UML](img/diagrama_estados_servico.png)

## Modelos de Fluxo de Interação (IFML)

### Busca de Cuidadores → Solicitação de Serviço

![Modelo IFML — Busca para Solicitação](img/ifml_busca_solicitacao.png)

### Cadastro do Pet → Meus Pets

![Modelo IFML — Cadastro de Pet para Meus Pets](img/ifml_cadastro_pet.png)

[ [INÍCIO](#projeto-de-software) ]


# Diagrama de Sequência

Documentação completa em [05-modelagem/sequencia/README.md](05-modelagem/sequencia/README.md).

### Solicitar Serviço via Chat, Aceitar Termos e Concluir

```mermaid
sequenceDiagram
    actor Tutor
    actor Cuidador
    participant App as App Wagtail
    participant DB as Banco petssiter

    Tutor->>App: Envia solicitação formal pelo chat (pet, período, serviço)
    App->>DB: Valida compatibilidade (espécie, porte, medicação)
    alt Pet incompatível
        App->>DB: INSERT compat_block_attempts
        App-->>Tutor: Bloqueia pedido e informa restrições (RF-38)
    else Pet compatível
        App->>DB: INSERT services (pending) + service_pets (pet_snapshot)
        App->>DB: INSERT messages (service_request)
        App-->>Cuidador: Notifica solicitação (RF-37)
    end
    Cuidador->>App: Aceita solicitação
    App->>DB: UPDATE services SET status='accepted'
    par Aceite bilateral de termos (RF-40)
        Tutor->>App: Lê e aceita termo de serviço
        App->>DB: INSERT service_term_acceptances (tutor)
    and
        Cuidador->>App: Lê e aceita termo de serviço
        App->>DB: INSERT service_term_acceptances (caregiver)
    end
    App->>DB: UPDATE services SET status='confirmed'
    App-->>Tutor: Serviço confirmado · combinar pagamento direto no chat
    Cuidador->>App: Consulta endereço (grava address_access_logs) e inicia serviço (in_progress)
    Cuidador->>App: Envia retorno do pet (service_pet_reports) e marca conclusão
    Tutor->>App: Confirma conclusão (completed)
    Tutor->>App: Avalia cuidador (caregiver_reviews)
    Cuidador->>App: Avalia tutor (tutor_reviews) e pet (pet_reviews)
```

### Cadastro de Pet e Busca Geolocalizada Compatível

```mermaid
sequenceDiagram
    actor Tutor
    participant App as App Wagtail
    participant DB as Banco petssiter

    Tutor->>App: Cadastra pet em 7 passos (RF-14)
    App->>DB: INSERT pets + pet_temperaments + pet_allergies + pet_medications
    Tutor->>App: Busca cuidadores por serviço, período e raio (GPS ou referência)
    App->>DB: Filtra caregiver_profiles por distância, oferta, agenda e compatibilidade
    alt Nenhum cuidador compatível
        App-->>Tutor: Sugere ampliar raio ou criar alerta (search_alerts)
    else Resultados encontrados
        App-->>Tutor: Exibe cuidadores ordenados por distância, nota, preço e selo
    end
```

[ [INÍCIO](#projeto-de-software) ]


# Diagrama de Classes

Modelo UML completo gerado diretamente do esquema vigente [petssiter.sql](06-banco-de-dados/schema.sql) (**54 classes/tabelas**, **398 atributos**, **99 relacionamentos FK** e **21 triggers** organizados em **6 domínios**), sem fluxo de pagamento no app e mantendo os campos de preço de referência definidos pelo prestador em `caregiver_services` e `services`.

* Documentação completa e diagramas detalhados dos 6 domínios: [05-modelagem/classes/README.md](05-modelagem/classes/README.md)
* Versão interativa (SVG vetorial): [05-modelagem/classes/diagrama-uml-classes.html](05-modelagem/classes/diagrama-uml-classes.html)
* Versão para impressão (PDF A4 paisagem, 8 páginas): [05-modelagem/classes/diagrama-uml-classes.pdf](05-modelagem/classes/diagrama-uml-classes.pdf)

![Visão Geral do Modelo de Classes UML — Wagtail](img/diagrama_classes.png)

| Domínio UML | Classes | FKs | Diagrama Detalhado |
| :--- | :---: | :---: | :--- |
| **1. Identidade, acesso e termos** | 12 | 13 | [PNG](img/uml/uml_01_identidade_acesso_termos.png) · [SVG](img/uml/uml_01_identidade_acesso_termos.svg) |
| **2. Pets, busca e favoritos** | 8 | 14 | [PNG](img/uml/uml_02_pets_busca_favoritos.png) · [SVG](img/uml/uml_02_pets_busca_favoritos.svg) |
| **3. Cuidador: oferta, disponibilidade e selo** | 9 | 12 | [PNG](img/uml/uml_03_cuidador_oferta_selo.png) · [SVG](img/uml/uml_03_cuidador_oferta_selo.svg) |
| **4. Serviço, conversas e mensagens** | 8 | 23 | [PNG](img/uml/uml_04_servico_conversas_mensagens.png) · [SVG](img/uml/uml_04_servico_conversas_mensagens.svg) |
| **5. Avaliações, disputas e moderação** | 12 | 30 | [PNG](img/uml/uml_05_avaliacoes_disputas_moderacao.png) · [SVG](img/uml/uml_05_avaliacoes_disputas_moderacao.svg) |
| **6. Notificações e configurações da plataforma** | 5 | 7 | [PNG](img/uml/uml_06_notificacoes_plataforma.png) · [SVG](img/uml/uml_06_notificacoes_plataforma.svg) |

[ [INÍCIO](#projeto-de-software) ]


# Diagrama de Casos de Uso

Documentação completa em [05-modelagem/casos-de-uso/README.md](05-modelagem/casos-de-uso/README.md).

![Diagrama de Casos de Uso — Wagtail](img/diagrama_casos_de_uso.png)

## Especificação dos Casos de Uso

### UC01 — Cadastrar pet
* **Ator:** Tutor.
* **Resumo:** Cadastro guiado em 7 passos contendo foto, nome, nascimento (exato ou estimado), espécie, raça, porte, temperamentos, alergias e medicações (`pets`, `pet_temperaments`, `pet_allergies`, `pet_medications`). Inclui edição com aviso no chat (`RF-17`), remoção condicionada a ausência de serviços ativos (`RF-18`) e declaração de óbito/memorial (`RF-19`).

### UC02 — Buscar cuidadores (`«include»` Filtrar por compatibilidade)
* **Ator:** Tutor.
* **Resumo:** Busca geolocalizada por proximidade (GPS ou endereço de referência — `RNF-03`), cruzando modalidade, período, espécie, porte, medicação e capacidade máxima. Permite consultar perfil público (`RF-24`), avaliações, selo profissional (`RF-29`) e criar alertas de busca (`search_alerts`).

### UC03 — Solicitar serviço via chat (`«extend»` Cancelar solicitação)
* **Ator:** Tutor.
* **Resumo:** Negociação pelo chat interno criptografado (`conversations`, `messages`) e envio formal de pedido com validação de compatibilidade (`compat_block_attempts`), snapshot do pet (`service_pets`) e criação do registro `pending` em `services`. Estendido pelo cancelamento com motivo (`RF-39`).

### UC04 — Avaliar prestação de serviço
* **Ator:** Tutor.
* **Resumo:** Registro de nota de 1 a 5 (`caregiver_reviews`), marcadores de destaque (`caregiver_review_tags` com escopo `caregiver_highlight`) e comentário opcional após serviço `completed`, atualizando a reputação do cuidador (`RF-43`, `RF-46`).

### UC05 — Configurar perfil e agenda
* **Ator:** Cuidador.
* **Resumo:** Gestão de preços de referência (`caregiver_services`), espécies (`caregiver_species`), portes (`caregiver_sizes`), aceite de pets medicados, capacidade simultânea, busca/entrega, disponibilidade semanal (`caregiver_weekly_availability`), indisponibilidades (`caregiver_unavailability`), pausa de perfil (`RF-30`) e solicitação de selo profissional (`badge_requests`).

### UC06 — Gerenciar solicitações
* **Ator:** Cuidador.
* **Resumo:** Recebimento de pedidos na agenda/notificações, aceite (`pending → accepted`) ou recusa com motivo (`pending → refused`), combinação do pagamento diretamente pelo chat após confirmação, início do atendimento (`in_progress`), envio do retorno estruturado sobre o pet (`service_pet_reports`, `RF-47`) e marcação de conclusão.

### UC07 — Avaliar tutor e pet
* **Ator:** Cuidador.
* **Resumo:** Avaliação em dois passos após serviço `completed`: avaliação do tutor (`tutor_reviews` + tags `tutor_issue`, com texto obrigatório quando `requires_text = 1`) e avaliação individual de cada pet atendido (`pet_reviews` + tags `pet_behavior`).

### UC08 — Assinar termos de responsabilidade
* **Atores:** Tutor e Cuidador.
* **Resumo:** Leitura obrigatória até o final (`read_completed_at`) e registro imutável do aceite da versão vigente do termo de serviço (`service_term_acceptances`) por ambas as partes. Quando ambos aceitam, o serviço passa para `confirmed`, liberando consulta auditada ao endereço (`address_access_logs`) e a combinação do pagamento no chat.

[ [INÍCIO](#projeto-de-software) ]


# REFERÊNCIAS

* **IEEE.** *IEEE Recommended Practice for Software Requirements Specifications (IEEE Std 830-1998)*. New York: IEEE, 1998.
* **FINOCCHIO JÚNIOR, José.** *Project Model Canvas: Gerenciamento de Projetos Sem Burocracia*. Rio de Janeiro: Elsevier, 2013.
* **OMG (Object Management Group).** *Unified Modeling Language (OMG UML), Version 2.5.1*. 2017.
* **OMG (Object Management Group).** *Interaction Flow Modeling Language (IFML), Version 1.0*. 2015.
* **WAZLAWICK, Raul Sidnei.** *Análise e Design Orientados a Objetos para Sistemas de Informação*. Rio de Janeiro: Elsevier.
* **TEIXEIRA, Fabrício.** *Introdução e Boas Práticas em UX Design*. São Paulo: Casa do Código.
* **BRASIL.** *Lei nº 13.709, de 14 de agosto de 2018 (Lei Geral de Proteção de Dados Pessoais — LGPD)*.
* **ORACLE.** *MySQL 8.0 / 9.0 Reference Manual*. Disponível em: https://dev.mysql.com/doc/.
