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

| IDENTIFICADOR | NOME | DESCRIÇÃO | HISTÓRIAS | ORIGEM |
|:---|:---|:---|:---|:---|
| **RF-01** | Criação de conta | Criar conta com nome, e-mail/telefone, senha e confirmação. | US-001, US-002 | PM Canvas |
| **RF-02** | Tipo de conta no cadastro | Exigir a seleção do tipo de conta no cadastro: Tutor ou Cuidador. | US-003, US-004 | PM Canvas |
| **RF-03** | Login | Entrar com e-mail/telefone e senha. | US-005, US-006 | PM Canvas |
| **RF-04** | Recuperação de senha | Recuperar a senha esquecida. | US-007, US-008 | PM Canvas |
| **RF-05** | Logout | Sair da conta. | US-009, US-010 | PM Canvas |
| **RF-06** | Tela de boas-vindas | Mostrar a tela de boas-vindas (onboarding) antes do cadastro. | US-011, US-012 | PM Canvas |
| **RF-07** | CPF no cadastro | Exigir CPF no cadastro (RN08), para impedir a volta de usuário banido (RN05). | US-013, US-014 | PM Canvas |
| **RF-08** | Visualização dos dados da conta | Mostrar os dados da conta: nome, foto, tipo de conta e contato. | US-104, US-105 | PM Canvas |
| **RF-09** | Edição dos dados da conta | Editar nome, e-mail e telefone. | US-106, US-107 | PM Canvas |
| **RF-10** | Foto de perfil | Trocar a foto de perfil pela câmera ou pela galeria. | US-108, US-109 | PM Canvas |
| **RF-11** | Troca de senha | Trocar a senha. | US-110, US-111 | PM Canvas |
| **RF-12** | Exclusão de conta | Excluir a conta de forma permanente, com confirmação explícita. | US-112, US-113 | PM Canvas |
| **RF-13** | Endereço de referência | Editar o endereço ou a região aproximada usada como referência de localização. | US-114, US-115 | PM Canvas |
| **RF-14** | Cadastro de pet | Cadastrar pet com nome, espécie, porte, idade, alergias, necessidades médicas e temperamento. Toda conta de Tutor precisa ter ao menos 1 pet. | US-070, US-071 | PM Canvas |
| **RF-15** | Listagem de pets | Listar os pets do tutor em cards, em grade de 2 por linha. | US-072, US-073 | PM Canvas |
| **RF-16** | Detalhes do pet | Mostrar os detalhes do pet em uma gaveta (drawer) aberta ao tocar no card. | US-074, US-075 | PM Canvas |
| **RF-17** | Edição de pet | Editar os dados de um pet cadastrado. | US-076, US-077 | PM Canvas |
| **RF-18** | Remoção de pet | Remover o cadastro de um pet de forma definitiva. | US-078, US-079 | PM Canvas |
| **RF-19** | Óbito do pet | Declarar o óbito do pet como alternativa à remoção: o perfil é arquivado (sem excluir e sem aparecer em buscas) e o sistema mostra uma tela de acolhimento. | US-080, US-081 | PM Canvas |
| **RF-20** | Busca por período | Buscar cuidadores definindo um período (data de/até). | US-116, US-117 | PM Canvas |
| **RF-21** | Ordenação por proximidade | Ordenar os resultados por proximidade, pela geolocalização do navegador. | US-118, US-119 | PM Canvas |
| **RF-22** | Filtro de compatibilidade | Filtrar cuidadores compatíveis com o perfil do pet (espécie, porte, medicação e quantidade de animais). | US-120, US-121 | PM Canvas |
| **RF-23** | Dados do resultado da busca | Mostrar no resultado: foto, nome, distância, preço e selo (quando houver). | US-122, US-123 | PM Canvas |
| **RF-24** | Perfil público do cuidador | Mostrar o perfil completo do cuidador: avaliações, preço e restrições de aceite. | US-124, US-125 | PM Canvas |
| **RF-25** | Valor do serviço | Configurar o valor por hora ou por diária (opcional). | US-015, US-016 | PM Canvas |
| **RF-26** | Dias de atendimento | Configurar os dias disponíveis na semana. | US-017, US-018 | PM Canvas |
| **RF-27** | Filtros de aceite | Configurar filtros de aceite: espécie, porte, medicação e número máximo de animais por vez. | US-019, US-020 | PM Canvas |
| **RF-28** | Solicitação do selo | Anexar comprovação de formação técnica para pedir o selo de profissional capacitado. | US-035, US-036 | PM Canvas |
| **RF-29** | Exibição do selo | Mostrar o selo no perfil e nos resultados de busca. | US-037, US-038 | PM Canvas |
| **RF-30** | Edição do perfil do cuidador | Editar ou remover qualquer configuração do perfil a qualquer momento. | US-021, US-022 | PM Canvas |
| **RF-31** | Espécies atendidas | Indicar as espécies atendidas, além de cão e gato (coelho, periquito, hamster etc.). | US-023, US-024 | PM Canvas |
| **RF-32** | Granularidade da disponibilidade | Configurar a disponibilidade em horas, dias ou semanas. | US-025, US-026 | PM Canvas |
| **RF-33** | Tipos de serviço | Separar a solicitação por tipo de serviço: hospedagem, passeio e busca/entrega do pet. | US-027, US-028 | PM Canvas |
| **RF-34** | Taxa de busca e entrega | Informar a taxa de busca e entrega do pet quando o cuidador oferece esse serviço. | US-029, US-030 | GitLab (Milestone 2) |
| **RF-35** | Chat interno | Abrir chat interno, em tempo real, entre tutor e cuidador. | US-039, US-040, US-041 | PM Canvas |
| **RF-36** | Envio da solicitação | Enviar, pelo chat, uma solicitação formal de serviço com o período desejado. | US-042, US-043 | PM Canvas |
| **RF-37** | Aceite ou recusa da solicitação | O cuidador aceita ou recusa a solicitação recebida. | US-044, US-045 | PM Canvas |
| **RF-38** | Indicação de compatibilidade | Indicar, na solicitação, se o pet é compatível com os filtros do cuidador. | US-046, US-047 | PM Canvas |
| **RF-39** | Cancelamento da solicitação | O tutor cancela a solicitação antes da confirmação. | US-048, US-049 | PM Canvas |
| **RF-40** | Aceite dos termos | Exigir o aceite do termo de responsabilidade pelo tutor e pelo cuidador antes de confirmar. | US-050, US-051 | PM Canvas |
| **RF-41** | Confirmação do serviço | Marcar o serviço como "Confirmado" só depois que as duas partes aceitarem o termo. | US-052, US-053 | PM Canvas |
| **RF-42** | Tela de confirmação | Mostrar a tela de confirmação com os dados combinados (data e valor). | US-054, US-055 | PM Canvas |
| **RF-43** | Avaliação do cuidador | O tutor avalia o cuidador (nota e comentário) depois do serviço concluído. | US-082, US-083 | PM Canvas |
| **RF-44** | Avaliação do tutor e do pet | O cuidador avalia o tutor e o comportamento do pet (nota e comentário) depois do serviço concluído. | US-084, US-085 | PM Canvas |
| **RF-45** | Categorias de avaliação | Avaliar o tutor com categorias ("atrasou", "não avisou sobre o comportamento do pet", "Outro: detalhe aqui"). | US-086, US-087 | PM Canvas |
| **RF-46** | Reputação do cuidador | Mostrar a nota média e o número de avaliações no perfil do cuidador. | US-088, US-089 | PM Canvas |
| **RF-47** | Retorno sobre o pet | Ao encerrar o serviço, o cuidador pode enviar ao tutor um retorno sobre o pet (alimentação, comportamento, medicação). | US-090, US-091 | PM Canvas |
| **RF-48** | Tela inicial do tutor | A tela inicial do tutor mostra os pets e as solicitações com status (pendente, confirmado, concluído). | US-092, US-093 | PM Canvas |
| **RF-49** | Agenda do cuidador | A tela inicial do cuidador funciona como agenda: quais pets buscar ou receber em cada dia. | US-094, US-095 | PM Canvas |
| **RF-50** | Notificações | Avisar sobre novas mensagens, aceite ou recusa de solicitação e avaliações recebidas. | US-096, US-097 | PM Canvas |
| **RF-51** | Denúncia de usuário | Denunciar um usuário pelo chat ou pelo perfil. | US-126, US-127 | PM Canvas |
| **RF-52** | Bloqueio de usuário | Bloquear usuários com denúncias graves ou avaliações recorrentes de inadimplência ou maus-tratos (RN05). | US-128, US-129 | PM Canvas |
| **RF-53** | Proteção de dados sensíveis | Criptografar CPF, endereço exato e histórico de conversas, expostos só com autorização no fechamento do serviço (RNF05). | US-130, US-131 | PM Canvas |
| **RF-54** | Forma de pagamento do tutor | O tutor cadastra a forma de pagamento. | US-031, US-032 | GitLab (Milestone 2) |
| **RF-55** | Pagamento do serviço | O tutor paga o serviço pela plataforma. | US-056, US-057 | GitLab (Milestone 2) |
| **RF-56** | Repasse ao cuidador | O cuidador recebe o repasse ao concluir o serviço. | US-058, US-059 | GitLab (Milestone 2) |
| **RF-57** | Comprovante de transação | Mostrar o comprovante de cada transação. | US-060, US-061 | GitLab (Milestone 2) |
| **RF-58** | Estorno | Estornar o valor de um serviço cancelado. | US-062, US-063 | GitLab (Milestone 2) |
| **RF-59** | Cobrança extra | O cuidador cobra um valor extra por dano durante o serviço, e o tutor pode contestar. | US-064, US-065 | GitLab (Milestone 2) |
| **RF-60** | Histórico financeiro | Consultar e exportar o histórico financeiro. | US-066, US-067 | GitLab (Milestone 2) |
| **RF-61** | Dados de recebimento | O cuidador cadastra os dados de recebimento. | US-033, US-034 | GitLab (Milestone 2) |

## Requisitos Não Funcionais

| IDENTIFICADOR | NOME | DESCRIÇÃO | HISTÓRIAS |
|:---|:---|:---|:---|
| **RNF-01** | Usabilidade mobile-first | Funcionar no navegador do celular, sem exigir app nativo. A decisão entre app nativo e site responsivo segue em aberto (sugestão da mentoria). | US-098, US-099 |
| **RNF-02** | Identidade visual | Interface limpa. O protótipo usa roxo para o papel de tutor e verde para o de cuidador. | US-100, US-101 |
| **RNF-03** | Geolocalização | Buscar pela geolocalização do navegador, calculando a distância dentro de um raio e ordenando por proximidade. | US-132, US-133 |
| **RNF-04** | Chat em tempo real | Mensagens em tempo real (WebSockets ou polling otimizado). | US-134, US-135 |
| **RNF-05** | Privacidade e LGPD | CPF, endereço exato e histórico de conversas criptografados no banco, expostos só com autorização no fechamento do serviço. | US-102, US-103 |
| **RNF-06** | Segurança de pagamento | Tratar os dados de cartão com segurança e permitir pagar sem digitar o cartão de novo (US-068, US-069). | US-068, US-069 |

## Regras de Negócio

| IDENTIFICADOR | REGRA | ONDE O BANCO GARANTE |
|:---|:---|:---|
| **RN02** | Aceite do termo de responsabilidade: para formalizar o serviço, tutor e cuidador precisam aceitar o termo (incidentes, danos ou fuga) antes da confirmação. | service_term_acceptances (imutável por trigger) |
| **RN04** | Restrição de capacidade e saúde: só é possível solicitar o serviço se o pet for 100% compatível com os filtros do cuidador (espécie, porte, medicação, quantidade de animais). | caregiver_species, caregiver_sizes, caregiver_profiles, compat_block_attempts |
| **RN05** | Política de banimento: usuários (CPF) com denúncias graves ou avaliações recorrentes de inadimplência ou maus-tratos são bloqueados. | reports, account_blocks, banned_cpfs |
| **RN06** | Selo de profissional capacitado: cuidadores com formação técnica comprovada (ex.: Medicina Veterinária) recebem um selo, visível na busca. | badge_requests |
| **RN07** | Cuidador e Tutor são fluxos de conta separados. Quem se cadastra como cuidador não solicita serviço pelo mesmo cadastro; para deixar o próprio pet com alguém, precisa de uma conta de Tutor à parte. | user_roles, users.active_role (ver pendência P2) |
| **RN08** | O cadastro exige CPF, para dificultar que um usuário banido volte com outra conta. | users.cpf_hash (único), banned_cpf_attempts |
| **RN11** | Avaliação baixa recorrente do tutor pode levar cuidadores a recusarem os pedidos dele, sem bloqueio automático. O bloqueio automático é só o da RN05. | tutor_reviews, tutor_review_tags |

## User Stories

São 135 histórias de usuário, duas por requisito, registradas como issues no GitLab no formato "RF-xx/US-yyy · título". Cada história segue o formato "Como [perfil], quero [ação], para [benefício]" e tem critérios de aceitação no formato Dado / Quando / Então.

| ID | HISTÓRIA | REQUISITO |
|:---|:---|:---|
| US-001 | Criar minha conta na plataforma | RF-01 |
| US-002 | Corrigir o cadastro sem recomeçar do zero | RF-01 |
| US-003 | Escolher meu perfil já no cadastro | RF-02 |
| US-004 | Atuar nos dois papéis com contas separadas | RF-02 |
| US-005 | Entrar na conta com telefone e senha | RF-03 |
| US-006 | Entrar pelo e-mail quando não lembro qual telefone usei | RF-03 |
| US-007 | Redefinir a senha esquecida | RF-04 |
| US-008 | Saber que o pedido de recuperação foi enviado | RF-04 |
| US-009 | Encerrar minha sessão | RF-05 |
| US-010 | Sair de todos os aparelhos de uma vez | RF-05 |
| US-011 | Entender a plataforma antes de me cadastrar | RF-06 |
| US-012 | Pular a apresentação quando já sei o que quero | RF-06 |
| US-013 | Informar meu CPF no cadastro | RF-07 |
| US-014 | Barrar novo cadastro de quem já foi banido | RF-07 |
| US-015 | Definir meu valor por hora ou diária | RF-25 |
| US-016 | Diferenciar preço por tipo de serviço | RF-25 |
| US-017 | Publicar minha disponibilidade da semana | RF-26 |
| US-018 | Repetir a mesma agenda toda semana | RF-26 |
| US-019 | Limitar quantos animais recebo por vez | RF-27 |
| US-020 | Revisar meus filtros quando recuso muitos pedidos | RF-27 |
| US-021 | Editar as configurações do meu perfil | RF-30 |
| US-022 | Desativar meu perfil temporariamente | RF-30 |
| US-023 | Aceitar apenas os animais que sei cuidar | RF-31 |
| US-024 | Descrever minha experiência com espécies incomuns | RF-31 |
| US-025 | Oferecer passeio por hora e hospedagem por semana | RF-32 |
| US-026 | Bloquear horários pontuais no meu dia | RF-32 |
| US-027 | Pedir exatamente o serviço que preciso | RF-33 |
| US-028 | Entender o que cada tipo de serviço inclui | RF-33 |
| US-029 | Saber o custo total antes de confirmar | RF-34 |
| US-030 | Recusar a busca/entrega e levar eu mesmo | RF-34 |
| US-031 | Cadastrar minha forma de pagamento | RF-54 |
| US-032 | Trocar a forma de pagamento padrão | RF-54 |
| US-033 | Cadastrar meus dados de recebimento | RF-61 |
| US-034 | Corrigir meus dados de recebimento | RF-61 |
| US-035 | Solicitar o selo anexando minha comprovação | RF-28 |
| US-036 | Acompanhar a análise do meu comprovante | RF-28 |
| US-037 | Identificar quem tem preparo comprovado | RF-29 |
| US-038 | Entender o que o selo significa | RF-29 |
| US-039 | Conversar com o cuidador pelo chat interno | RF-35 |
| US-040 | Conversar sem expor meu telefone pessoal | RF-35 |
| US-041 | Encontrar uma conversa antiga | RF-35 |
| US-042 | Solicitar hospedagem para o período da viagem | RF-36 |
| US-043 | Rever o que estou pedindo antes de enviar | RF-36 |
| US-044 | Decidir sobre cada pedido que recebo | RF-37 |
| US-045 | Responder rápido sem perder o pedido de vista | RF-37 |
| US-046 | Saber antes se meu pet será aceito | RF-38 |
| US-047 | Entender exatamente o que impede meu pedido | RF-38 |
| US-048 | Cancelar quando meus planos mudam | RF-39 |
| US-049 | Explicar por que estou cancelando | RF-39 |
| US-050 | Saber o que cada parte assume antes do serviço | RF-40 |
| US-051 | Consultar os termos depois de aceitos | RF-40 |
| US-052 | Não me deslocar por um combinado que não fechou | RF-41 |
| US-053 | Saber o que falta para confirmar | RF-41 |
| US-054 | Ver a tela de confirmação do serviço | RF-42 |
| US-055 | Guardar os dados do combinado | RF-42 |
| US-056 | Pagar o serviço pela plataforma | RF-55 |
| US-057 | Saber que o valor está garantido antes de receber o pet | RF-55 |
| US-058 | Receber o repasse ao concluir o serviço | RF-56 |
| US-059 | Entender quanto foi descontado do meu valor | RF-56 |
| US-060 | Acessar o comprovante da transação | RF-57 |
| US-061 | Compartilhar o comprovante | RF-57 |
| US-062 | Receber o estorno do serviço cancelado | RF-58 |
| US-063 | Acompanhar até o dinheiro voltar | RF-58 |
| US-064 | Cobrar por um dano causado durante a hospedagem | RF-59 |
| US-065 | Contestar uma cobrança que considero indevida | RF-59 |
| US-066 | Consultar meu histórico financeiro | RF-60 |
| US-067 | Exportar meu histórico financeiro | RF-60 |
| US-068 | Ter meu cartão tratado com segurança | RNF-06 |
| US-069 | Pagar sem digitar o cartão de novo | RNF-06 |
| US-070 | Cadastrar meu pet | RF-14 |
| US-071 | Cadastrar meu primeiro pet para poder buscar | RF-14 |
| US-072 | Ver a lista dos meus pets | RF-15 |
| US-073 | Distinguir meus pets rapidamente no card | RF-15 |
| US-074 | Conferir os dados do pet sem perder o contexto | RF-16 |
| US-075 | Ver alergias e medicação em destaque no detalhe | RF-16 |
| US-076 | Editar os dados do meu pet | RF-17 |
| US-077 | Saber quando alterei os dados pela última vez | RF-17 |
| US-078 | Tirar da lista um pet que não é mais meu | RF-18 |
| US-079 | Confirmar a remoção antes de perder o cadastro | RF-18 |
| US-080 | Declarar o óbito do meu pet | RF-19 |
| US-081 | Consultar o perfil arquivado quando quiser | RF-19 |
| US-082 | Avaliar o cuidador após o serviço | RF-43 |
| US-083 | Avaliar sem escrever comentário | RF-43 |
| US-084 | Avaliar como foi lidar com o tutor e o pet | RF-44 |
| US-085 | Avaliar o pet separado do tutor | RF-44 |
| US-086 | Sinalizar problemas objetivos com o tutor | RF-45 |
| US-087 | Marcar mais de um problema no mesmo atendimento | RF-45 |
| US-088 | Julgar se a reputação é consistente | RF-46 |
| US-089 | Ver como a nota evoluiu | RF-46 |
| US-090 | Contar ao tutor como o pet passou | RF-47 |
| US-091 | Enviar foto junto com o retorno | RF-47 |
| US-092 | Ver meus pets e solicitações na tela inicial | RF-48 |
| US-093 | Ver primeiro o que exige ação minha | RF-48 |
| US-094 | Ver minha agenda do dia | RF-49 |
| US-095 | Navegar entre os dias da agenda | RF-49 |
| US-096 | Não perder uma resposta importante | RF-50 |
| US-097 | Escolher sobre o que quero ser avisado | RF-50 |
| US-098 | Usar a plataforma pelo celular | RNF-01 |
| US-099 | Usar o app com uma mão só | RNF-01 |
| US-100 | Ler as telas com contraste adequado | RNF-02 |
| US-101 | Reconhecer a plataforma pela aparência | RNF-02 |
| US-102 | Ter meus dados sensíveis protegidos | RNF-05 |
| US-103 | Pedir a exclusão dos meus dados | RNF-05 |
| US-104 | Conferir meus dados de cadastro | RF-08 |
| US-105 | Confirmar qual tipo de conta eu tenho | RF-08 |
| US-106 | Manter meu contato atualizado | RF-09 |
| US-107 | Ser avisada quando meu novo e-mail já está em uso | RF-09 |
| US-108 | Colocar uma foto que me identifique | RF-10 |
| US-109 | Remover minha foto sem colocar outra | RF-10 |
| US-110 | Trocar minha senha por segurança | RF-11 |
| US-111 | Ser avisado se a nova senha é fraca demais | RF-11 |
| US-112 | Encerrar minha conta e sair da plataforma | RF-12 |
| US-113 | Entender o que perco ao excluir a conta | RF-12 |
| US-114 | Informar meu endereço de referência | RF-13 |
| US-115 | Ajustar meu endereço quando eu mudo de bairro | RF-13 |
| US-116 | Encontrar quem atende nas datas da minha viagem | RF-20 |
| US-117 | Buscar sem saber a data exata do retorno | RF-20 |
| US-118 | Ver os cuidadores ordenados por proximidade | RF-21 |
| US-119 | Definir até onde estou disposto a ir | RF-21 |
| US-120 | Ver só quem pode receber o meu pet | RF-22 |
| US-121 | Trocar de pet sem refazer a busca | RF-22 |
| US-122 | Comparar opções sem abrir cada perfil | RF-23 |
| US-123 | Saber se o cuidador costuma responder | RF-23 |
| US-124 | Abrir o perfil completo do cuidador | RF-24 |
| US-125 | Ler os comentários, não só a nota | RF-24 |
| US-126 | Denunciar uma conduta que coloca animais em risco | RF-51 |
| US-127 | Anexar evidência à denúncia | RF-51 |
| US-128 | Manter fora quem coloca animais em risco | RF-52 |
| US-129 | Saber o que acontece com meus serviços em andamento | RF-52 |
| US-130 | Revelar meu endereço só a quem vai buscar meu pet | RF-53 |
| US-131 | Consultar quem acessou meus dados | RF-53 |
| US-132 | Buscar mesmo sem liberar minha localização | RNF-03 |
| US-133 | Ajustar minha referência quando estou fora de casa | RNF-03 |
| US-134 | Receber as mensagens em tempo real | RNF-04 |
| US-135 | Saber se a outra pessoa recebeu | RNF-04 |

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

### UC01 - Criar conta e entrar

|UC01 - Criar conta e entrar|
|:---|
|*Atores:* Tutor, Cuidador|
|*Pré-condições:* Visitante sem conta.|
|*Pós-condições:* Conta criada com o papel escolhido e aceite dos termos de uso registrado.|
|*FLUXO PRINCIPAL:*|
|1. Visitante passa pelas telas de boas-vindas (RF06) ou pula a apresentação.|
|2. Informa nome, telefone, e-mail (opcional), senha, CPF e o papel (tutor ou cuidador).|
|3. O sistema gera o hash do CPF e confere a lista de CPFs banidos.|
|4. O sistema cria o usuário, o papel e o aceite dos termos de uso.|
|5. O sistema abre a tela inicial do papel escolhido.|
|*FLUXOS ALTERNATIVOS / EXCEÇÕES:*|
|*A1: CPF banido:*|
|1. No passo 3, o CPF está em `banned_cpfs`.|
|2. O sistema registra a tentativa em `banned_cpf_attempts` e recusa o cadastro (RN05, RN08).|
|*A2: Contato já usado:*|
|1. E-mail ou telefone já existe.|
|2. O sistema avisa e mantém os dados preenchidos para correção (US-002).|

### UC03 - Gerenciar pets

|UC03 - Gerenciar pets|
|:---|
|*Atores:* Tutor|
|*Pré-condições:* Tutor autenticado.|
|*Pós-condições:* Pet cadastrado, alterado, removido ou arquivado por óbito.|
|*FLUXO PRINCIPAL:*|
|1. Tutor abre "Meus pets" (grade de 2 por linha).|
|2. Toca em "Adicionar pet" e informa nome, espécie, porte, data de nascimento (pode ser estimada), alergias, medicações e temperamento.|
|3. O sistema valida e salva o pet.|
|4. Tutor toca no card para ver os detalhes na gaveta, com alergias e medicação em destaque.|
|*FLUXOS ALTERNATIVOS / EXCEÇÕES:*|
|*A1: Declarar óbito:*|
|1. Tutor escolhe "Declarar óbito" no detalhe.|
|2. O sistema grava `deceased_at`, tira o pet das buscas e mostra a tela de acolhimento (RF19).|
|*A2: Remover pet:*|
|1. Tutor confirma a remoção.|
|2. O sistema grava `deleted_at`. O pet continua nos serviços antigos pela cópia em `service_pets.pet_snapshot`.|

### UC04 - Buscar cuidadores

|UC04 - Buscar cuidadores|
|:---|
|*Atores:* Tutor|
|*Pré-condições:* Tutor autenticado com ao menos 1 pet.|
|*Pós-condições:* Lista de cuidadores compatíveis, ordenada por distância.|
|*FLUXO PRINCIPAL:*|
|1. Tutor escolhe o pet, o tipo de serviço e o período.|
|2. O sistema usa o endereço de referência ou a localização do navegador e o raio padrão.|
|3. O sistema filtra por espécie, porte, medicação, disponibilidade e pausa do perfil.|
|4. O sistema mostra foto, nome, distância, preço, nota e selo.|
|5. Tutor abre o perfil completo de um cuidador.|
|*FLUXOS ALTERNATIVOS / EXCEÇÕES:*|
|*A1: Nenhum resultado:*|
|1. O sistema oferece aumentar o raio ou criar um alerta de busca (`search_alerts`).|

### UC06 - Solicitar serviço

|UC06 - Solicitar serviço|
|:---|
|*Atores:* Tutor|
|*Pré-condições:* Conversa aberta com o cuidador (UC05).|
|*Pós-condições:* Serviço criado com status `pending` e cartão da solicitação no chat.|
|*FLUXO PRINCIPAL:*|
|1. Tutor preenche tipo de serviço, período, pets e quem leva o pet.|
|2. O sistema verifica a compatibilidade dos pets com os filtros do cuidador (UC07).|
|3. O sistema cria o serviço com prazo de resposta e guarda a cópia dos pets.|
|4. O sistema envia o cartão da solicitação no chat e notifica o cuidador.|
|*FLUXOS ALTERNATIVOS / EXCEÇÕES:*|
|*A1: Pet incompatível:*|
|1. No passo 2, algum filtro barra o pedido.|
|2. O sistema registra a tentativa em `compat_block_attempts` e mostra o motivo (RN04, US-047).|

### UC13 - Aceitar ou recusar solicitação

|UC13 - Aceitar ou recusar solicitação|
|:---|
|*Atores:* Cuidador|
|*Pré-condições:* Serviço com status `pending`.|
|*Pós-condições:* Serviço `accepted` ou `refused`.|
|*FLUXO PRINCIPAL:*|
|1. Cuidador abre a solicitação pelo chat ou pela agenda.|
|2. Confere pets, período e valor.|
|3. Aceita a solicitação.|
|4. O sistema muda o status para `accepted`, grava o histórico por trigger e notifica o tutor.|
|*FLUXOS ALTERNATIVOS / EXCEÇÕES:*|
|*A1: Recusar:*|
|1. Cuidador recusa e escolhe o motivo (agenda cheia, pet incompatível, outro).|
|2. O sistema muda para `refused` e notifica o tutor.|
|*A2: Prazo vencido:*|
|1. Sem resposta até `expires_at`, o serviço passa para `expired`.|

### UC09 - Aceitar termo de serviço

|UC09 - Aceitar termo de serviço|
|:---|
|*Atores:* Tutor, Cuidador|
|*Pré-condições:* Serviço com status `accepted`.|
|*Pós-condições:* Serviço `confirmed` depois dos dois aceites.|
|*FLUXO PRINCIPAL:*|
|1. Cada parte abre o termo vigente e rola o texto até o fim.|
|2. A parte marca o aceite.|
|3. O sistema registra o aceite com a versão do termo, a hora da leitura e o IP. O registro não pode ser alterado nem apagado.|
|4. Quando as duas partes aceitam, o sistema confirma o serviço e mostra a tela de confirmação com data e valor (RF42).|
|*FLUXOS ALTERNATIVOS / EXCEÇÕES:*|
|*A1: Só uma parte aceitou:*|
|1. O serviço continua `accepted` e a tela mostra o que falta para confirmar (US-053).|

### UC15 - Avaliar tutor e pet

|UC15 - Avaliar tutor e pet|
|:---|
|*Atores:* Cuidador|
|*Pré-condições:* Serviço `completed`.|
|*Pós-condições:* Avaliação do tutor e de cada pet registrada.|
|*FLUXO PRINCIPAL:*|
|1. Cuidador dá a nota de 1 a 5 ao tutor e marca as categorias de problema, se houver.|
|2. Avalia cada pet do serviço.|
|3. O sistema valida o escopo das categorias e a nota por trigger.|
|*FLUXOS ALTERNATIVOS / EXCEÇÕES:*|
|*A1: Categoria "Outro":*|
|1. Sem texto livre, o banco recusa a categoria (RF45).|

### UC20 - Analisar denúncia e bloquear conta

|UC20 - Analisar denúncia e bloquear conta|
|:---|
|*Atores:* Equipe da plataforma|
|*Pré-condições:* Denúncia com status `under_review`.|
|*Pós-condições:* Denúncia decidida e, se for o caso, conta bloqueada e CPF banido.|
|*FLUXO PRINCIPAL:*|
|1. A equipe abre a denúncia pelo protocolo e confere as provas.|
|2. Decide se procede (`upheld`) ou arquiva (`dismissed`).|
|3. Em caso grave ou reincidente, aplica o bloqueio da conta e inclui o CPF na lista de banidos (RN05).|
|4. O sistema avisa as partes pela notificação.|

[ [INÍCIO](#projeto-de-software) ]


# REFERÊNCIAS

* [UML 2.5](https://www.omg.org/spec/UML/2.5/About-UML/)
* [Práticas para Especificação de Requisitos IEEE-830](https://ieeexplore.ieee.org/document/720574)
* [Lei Geral de Proteção de Dados (Lei nº 13.709/2018)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)
* [Project Model Canvas](https://pmcanvas.com.br/)
* [MySQL 8.0 Reference Manual](https://dev.mysql.com/doc/refman/8.0/en/)
