# Requisitos funcionais

Fábrica de Software I · Milestone 1 · Requisitos

RF-01 a RF-53 estão no PM Canvas (Milestone 1). RF-34 e RF-54 a RF-61 foram incluídos no board durante a Milestone 2. Os dados de cada requisito (descrição, prioridade, origem, épico e como se prova) vêm da issue correspondente no board.

## Resumo

| ID | Nome | Épico | Prioridade | UC | Histórias | Telas (ML3) | Telas planejadas (M2) |
|:---|:---|:---|:---|:---|:---|:---|:---|
| [RF-01](#rf-01--criação-de-conta) | Criação de conta | Conta e Acesso | Essencial | UC-12 | US-001, US-002 | T-PUB-05, T-PUB-07, T-PUB-08, T-PUB-16, T-PUB-17 | — |
| [RF-02](#rf-02--tipo-de-conta-no-cadastro) | Tipo de conta no cadastro | Conta e Acesso | Essencial | UC-12 | US-003, US-004 | T-PUB-04, T-PUB-17 | TP-002 |
| [RF-03](#rf-03--login) | Login | Conta e Acesso | Essencial | UC-12 | US-005, US-006 | T-PUB-09 | TP-005 |
| [RF-04](#rf-04--recuperação-de-senha) | Recuperação de senha | Conta e Acesso | Importante | UC-12 | US-007, US-008 | T-PUB-10, T-PUB-11, T-PUB-12, T-PUB-13 | TP-006, TP-007, TP-008 |
| [RF-05](#rf-05--logout) | Logout | Conta e Acesso | Desejável | UC-12 | US-009, US-010 | T-TUT-17, T-TUT-18, T-TUT-19, T-CUI-19 | TP-009, TP-010 |
| [RF-06](#rf-06--tela-de-boas-vindas) | Tela de boas-vindas | Conta e Acesso | Desejável | UC-12 | US-011, US-012 | T-PUB-01, T-PUB-02, T-PUB-03, T-PUB-04 | TP-001 |
| [RF-07](#rf-07--cpf-no-cadastro) | CPF no cadastro | Conta e Acesso | Essencial | UC-12 | US-013, US-014 | T-PUB-06, T-PUB-14, T-PUB-15 | — |
| [RF-08](#rf-08--visualização-dos-dados-da-conta) | Visualização dos dados da conta | Conta e Acesso | Importante | UC-13 | US-104, US-105 | T-TUT-04, T-TUT-09 | TP-061 |
| [RF-09](#rf-09--edição-dos-dados-da-conta) | Edição dos dados da conta | Conta e Acesso | Importante | UC-13 | US-106, US-107 | T-TUT-10, T-TUT-22 | TP-062 |
| [RF-10](#rf-10--foto-de-perfil) | Foto de perfil | Conta e Acesso | Desejável | UC-13 | US-108, US-109 | T-TUT-08 | TP-063 |
| [RF-11](#rf-11--troca-de-senha) | Troca de senha | Conta e Acesso | Importante | UC-13 | US-110, US-111 | T-TUT-15, T-TUT-16 | TP-064 |
| [RF-12](#rf-12--exclusão-de-conta) | Exclusão de conta | Conta e Acesso | Importante | UC-13 | US-112, US-113 | T-TUT-20, T-TUT-21, T-TUT-62 | TP-065 |
| [RF-13](#rf-13--endereço-de-referência) | Endereço de referência | Conta e Acesso | Importante | UC-13 | US-114, US-115 | T-TUT-11, T-TUT-46 | TP-066 |
| [RF-14](#rf-14--cadastro-de-pet) | Cadastro de pet | Meus Pets | Essencial | UC-01 | US-070, US-071 | T-TUT-25, T-TUT-26, T-TUT-27, T-TUT-28, T-TUT-29, T-TUT-30, T-TUT-31, T-TUT-32 | TP-041, TP-042, TP-043, TP-044, TP-045 |
| [RF-15](#rf-15--listagem-de-pets) | Listagem de pets | Meus Pets | Importante | UC-01 | US-072, US-073 | T-TUT-23 | TP-046 |
| [RF-16](#rf-16--detalhes-do-pet) | Detalhes do pet | Meus Pets | Importante | UC-01 | US-074, US-075 | T-TUT-24 | TP-047 |
| [RF-17](#rf-17--edição-de-pet) | Edição de pet | Meus Pets | Importante | UC-01 | US-076, US-077 | T-TUT-33, T-TUT-34, T-TUT-35, T-TUT-36 | TP-048 |
| [RF-18](#rf-18--remoção-de-pet) | Remoção de pet | Meus Pets | Importante | UC-01 | US-078, US-079 | T-TUT-37, T-TUT-38, T-TUT-39 | TP-049 |
| [RF-19](#rf-19--óbito-do-pet) | Óbito do pet | Meus Pets | Desejável | UC-01 | US-080, US-081 | T-TUT-37, T-TUT-40, T-TUT-41 | TP-050 |
| [RF-20](#rf-20--busca-por-período) | Busca por período | Descoberta | Essencial | UC-02 | US-116, US-117 | T-TUT-44 | TP-067 |
| [RF-21](#rf-21--ordenação-por-proximidade) | Ordenação por proximidade | Descoberta | Essencial | UC-02 | US-118, US-119 | T-TUT-45, T-TUT-48, T-TUT-50, T-TUT-59 | TP-068 |
| [RF-22](#rf-22--filtro-de-compatibilidade) | Filtro de compatibilidade | Descoberta | Essencial | UC-02 | US-120, US-121 | T-TUT-51, T-TUT-52, T-TUT-57, T-TUT-58 | TP-071, TP-072 |
| [RF-23](#rf-23--dados-do-resultado-da-busca) | Dados do resultado da busca | Descoberta | Importante | UC-02 | US-122, US-123 | T-TUT-48, T-TUT-49, T-TUT-52 | TP-073 |
| [RF-24](#rf-24--perfil-público-do-cuidador) | Perfil público do cuidador | Descoberta | Importante | UC-02 | US-124, US-125 | T-TUT-53, T-TUT-54, T-TUT-56 | TP-074, TP-075 |
| [RF-25](#rf-25--valor-do-serviço) | Valor do serviço | Oferta de Serviço | Importante | UC-05 | US-015, US-016 | T-CUI-11 | TP-011 |
| [RF-26](#rf-26--dias-de-atendimento) | Dias de atendimento | Oferta de Serviço | Essencial | UC-05 | US-017, US-018 | T-CUI-12 | TP-012 |
| [RF-27](#rf-27--filtros-de-aceite) | Filtros de aceite | Oferta de Serviço | Essencial | UC-05 | US-019, US-020 | T-CUI-16 | TP-015 |
| [RF-28](#rf-28--solicitação-do-selo) | Solicitação do selo | Confiança | Importante | UC-14 | US-035, US-036 | T-CUI-20, T-CUI-21, T-CUI-22, T-CUI-23, T-CUI-25, T-CUI-30 | TP-021, TP-022 |
| [RF-29](#rf-29--exibição-do-selo) | Exibição do selo | Confiança | Importante | UC-14 | US-037, US-038 | T-TUT-49, T-TUT-54, T-TUT-55, T-CUI-24 | TP-023 |
| [RF-30](#rf-30--edição-do-perfil-do-cuidador) | Edição do perfil do cuidador | Oferta de Serviço | Importante | UC-05 | US-021, US-022 | T-CUI-10, T-CUI-18 | TP-016 |
| [RF-31](#rf-31--espécies-atendidas) | Espécies atendidas | Oferta de Serviço | Essencial | UC-05 | US-023, US-024 | T-CUI-15 | TP-014 |
| [RF-32](#rf-32--granularidade-da-disponibilidade) | Granularidade da disponibilidade | Oferta de Serviço | Essencial | UC-05 | US-025, US-026 | T-CUI-13, T-CUI-14 | TP-013 |
| [RF-33](#rf-33--tipos-de-serviço) | Tipos de serviço | Negociação | Essencial | UC-03 | US-027, US-028 | T-TUT-42, T-TUT-43, T-TUT-63 | TP-017 |
| [RF-34](#rf-34--taxa-de-busca-e-entrega) | Taxa de busca e entrega | Pagamentos | Importante | UC-10 | US-029, US-030 | T-TUT-79, T-TUT-80 | TP-018 |
| [RF-35](#rf-35--chat-interno) | Chat interno | Negociação | Essencial | UC-03 | US-039, US-040, US-041 | T-TUT-03, T-TUT-36, T-TUT-60, T-TUT-61, T-TUT-62, T-CUI-06, T-CUI-07, T-CUI-08 | TP-024, TP-025 |
| [RF-36](#rf-36--envio-da-solicitação) | Envio da solicitação | Negociação | Essencial | UC-03 | US-042, US-043 | T-TUT-63, T-TUT-66, T-TUT-67, T-TUT-70, T-TUT-71 | TP-026, TP-027 |
| [RF-37](#rf-37--aceite-ou-recusa-da-solicitação) | Aceite ou recusa da solicitação | Negociação | Essencial | UC-06 | US-044, US-045 | T-TUT-72, T-CUI-29, T-CUI-31, T-CUI-32, T-CUI-33 | TP-029 |
| [RF-38](#rf-38--indicação-de-compatibilidade) | Indicação de compatibilidade | Negociação | Essencial | UC-03 | US-046, US-047 | T-TUT-64, T-TUT-65 | TP-028 |
| [RF-39](#rf-39--cancelamento-da-solicitação) | Cancelamento da solicitação | Negociação | Importante | UC-03 | US-048, US-049 | T-TUT-68, T-TUT-73, T-CUI-52 | TP-030 |
| [RF-40](#rf-40--aceite-dos-termos) | Aceite dos termos | Negociação | Essencial | UC-08 | US-050, US-051 | T-TUT-74, T-TUT-75, T-TUT-76, T-TUT-77, T-TUT-102, T-CUI-34, T-CUI-35, T-CUI-36 | TP-031, TP-032 |
| [RF-41](#rf-41--confirmação-do-serviço) | Confirmação do serviço | Negociação | Essencial | UC-08 | US-052, US-053 | T-TUT-74, T-TUT-78, T-CUI-34, T-CUI-37 | TP-033 |
| [RF-42](#rf-42--tela-de-confirmação) | Tela de confirmação | Negociação | Importante | UC-08 | US-054, US-055 | T-TUT-78, T-TUT-100 | TP-034, TP-035 |
| [RF-43](#rf-43--avaliação-do-cuidador) | Avaliação do cuidador | Confiança | Essencial | UC-04 | US-082, US-083 | T-TUT-86, T-TUT-87, T-TUT-88, T-TUT-89 | TP-051 |
| [RF-44](#rf-44--avaliação-do-tutor-e-do-pet) | Avaliação do tutor e do pet | Confiança | Essencial | UC-07 | US-084, US-085 | T-CUI-43, T-CUI-44, T-CUI-45 | TP-052 |
| [RF-45](#rf-45--categorias-de-avaliação) | Categorias de avaliação | Confiança | Importante | UC-07 | US-086, US-087 | T-CUI-43, T-CUI-44 | TP-053 |
| [RF-46](#rf-46--reputação-do-cuidador) | Reputação do cuidador | Confiança | Importante | UC-04 | US-088, US-089 | T-TUT-53, T-TUT-56 | TP-054 |
| [RF-47](#rf-47--retorno-sobre-o-pet) | Retorno sobre o pet | Confiança | Desejável | UC-07 | US-090, US-091 | T-CUI-41 | TP-055 |
| [RF-48](#rf-48--tela-inicial-do-tutor) | Tela inicial do tutor | Acompanhamento | Essencial | UC-15 | US-092, US-093 | T-TUT-01, T-TUT-02, T-TUT-71, T-TUT-84, T-TUT-85 | TP-056 |
| [RF-49](#rf-49--agenda-do-cuidador) | Agenda do cuidador | Acompanhamento | Essencial | UC-06 | US-094, US-095 | T-CUI-01, T-CUI-02, T-CUI-03, T-CUI-04, T-CUI-05, T-CUI-29, T-CUI-39, T-CUI-40 | TP-057 |
| [RF-50](#rf-50--notificações) | Notificações | Acompanhamento | Importante | UC-15 | US-096, US-097 | T-TUT-05, T-TUT-06, T-TUT-07, T-CUI-09 | TP-058 |
| [RF-51](#rf-51--denúncia-de-usuário) | Denúncia de usuário | Conformidade | Essencial | UC-16 | US-126, US-127 | T-TUT-105, T-TUT-106, T-TUT-107, T-TUT-108, T-TUT-117, T-TUT-118 | TP-076, TP-077 |
| [RF-52](#rf-52--bloqueio-de-usuário) | Bloqueio de usuário | Conformidade | Essencial | UC-17 | US-128, US-129 | T-PUB-15, T-TUT-112, T-TUT-113, T-TUT-114, T-TUT-115, T-CUI-08 | TP-078 |
| [RF-53](#rf-53--proteção-de-dados-sensíveis) | Proteção de dados sensíveis | Conformidade | Essencial | UC-08 | US-130, US-131 | T-TUT-14, T-TUT-109, T-TUT-110, T-TUT-111 | TP-079 |
| [RF-54](#rf-54--forma-de-pagamento-do-tutor) | Forma de pagamento do tutor | Pagamentos | Essencial | UC-09 | US-031, US-032 | T-TUT-12, T-TUT-13 | TP-019 |
| [RF-55](#rf-55--pagamento-do-serviço) | Pagamento do serviço | Pagamentos | Essencial | UC-10 | US-056, US-057 | T-TUT-81, T-TUT-82, T-TUT-83, T-TUT-101, T-CUI-38 | — |
| [RF-56](#rf-56--repasse-ao-cuidador) | Repasse ao cuidador | Pagamentos | Essencial | UC-11 | US-058, US-059 | T-CUI-42, T-CUI-46, T-CUI-47, T-CUI-54 | TP-038 |
| [RF-57](#rf-57--comprovante-de-transação) | Comprovante de transação | Pagamentos | Importante | UC-10 | US-060, US-061 | T-TUT-83, T-TUT-97, T-TUT-98, T-TUT-99, T-CUI-54 | — |
| [RF-58](#rf-58--estorno) | Estorno | Pagamentos | Essencial | UC-10 | US-062, US-063 | T-TUT-95, T-TUT-96, T-TUT-98, T-TUT-113, T-CUI-53 | TP-039 |
| [RF-59](#rf-59--cobrança-extra) | Cobrança extra | Pagamentos | Importante | UC-10 | US-064, US-065 | T-TUT-91, T-TUT-92, T-TUT-93, T-TUT-94, T-CUI-48, T-CUI-49, T-CUI-50, T-CUI-51 | TP-040 |
| [RF-60](#rf-60--histórico-financeiro) | Histórico financeiro | Pagamentos | Importante | UC-10 | US-066, US-067 | T-CUI-26, T-CUI-27, T-CUI-28 | — |
| [RF-61](#rf-61--dados-de-recebimento) | Dados de recebimento | Pagamentos | Essencial | UC-11 | US-033, US-034 | T-CUI-17 | TP-020 |

## Detalhamento

### RF-01 · Criação de conta

O visitante deve poder criar uma conta informando nome, e-mail ou telefone, senha e confirmação de senha. O cadastro não é concluído enquanto houver campo obrigatório em branco ou senha diferente da confirmação.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-12](../05-modelagem/casos-de-uso.md#uc-12--criar-conta-e-acessar) |
| Histórias | [US-001](../03-requisitos/historias-de-usuario.md#us-001--criar-minha-conta-na-plataforma), [US-002](../03-requisitos/historias-de-usuario.md#us-002--corrigir-o-cadastro-sem-recomeçar-do-zero) |
| Telas | [T-PUB-05](../04-prototipo/wireframes/pub/05-a05-cadastro-passo-1-dados.png), [T-PUB-07](../04-prototipo/wireframes/pub/07-a07-cadastro-passo-3-senha.png), [T-PUB-08](../04-prototipo/wireframes/pub/08-a08-conta-criada-com-sucesso.png), [T-PUB-16](../04-prototipo/wireframes/pub/16-a07-err-senha-nao-confere-excecao.png), [T-PUB-17](../04-prototipo/wireframes/pub/17-a08c-conta-de-cuidador-criada.png) |
| Tabelas do banco | `users`, `user_term_acceptances` |
| Como se prova | Preencher o cadastro deixando um campo obrigatório vazio e conferir que a conta não é criada; concluir com todos os campos e verificar que a conta passa a existir. |

### RF-02 · Tipo de conta no cadastro

O visitante deve escolher o tipo de conta — Tutor ou Cuidador — no momento do cadastro. O tipo não pode ser alterado depois: para atuar nos dois papéis, o usuário cria duas contas.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-12](../05-modelagem/casos-de-uso.md#uc-12--criar-conta-e-acessar) |
| Histórias | [US-003](../03-requisitos/historias-de-usuario.md#us-003--escolher-meu-perfil-já-no-cadastro), [US-004](../03-requisitos/historias-de-usuario.md#us-004--atuar-nos-dois-papéis-com-contas-separadas) |
| Telas | [T-PUB-04](../04-prototipo/wireframes/pub/04-a04-escolha-do-perfil.png), [T-PUB-17](../04-prototipo/wireframes/pub/17-a08c-conta-de-cuidador-criada.png) |
| Tabelas do banco | `user_roles`, `users` |
| Como se prova | Criar uma conta de Tutor e procurar no perfil uma opção de virar Cuidador — ela não deve existir. |

### RF-03 · Login

O usuário cadastrado deve poder entrar informando e-mail ou telefone e senha. Credencial inválida não revela se o erro foi no usuário ou na senha.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-12](../05-modelagem/casos-de-uso.md#uc-12--criar-conta-e-acessar) |
| Histórias | [US-005](../03-requisitos/historias-de-usuario.md#us-005--entrar-na-conta-com-telefone-e-senha), [US-006](../03-requisitos/historias-de-usuario.md#us-006--entrar-pelo-e-mail-quando-não-lembro-qual-telefone-usei) |
| Telas | [T-PUB-09](../04-prototipo/wireframes/pub/09-a09-login-entrar.png) |
| Tabelas do banco | `users`, `user_sessions` |
| Como se prova | Entrar com credencial válida e depois com senha errada, conferindo que a mensagem de erro é genérica. |

### RF-04 · Recuperação de senha

O usuário deve poder solicitar a redefinição de senha pelo contato cadastrado. O link enviado é de uso único e expira no prazo definido pelo cliente; enquanto não for usado, a senha atual continua válida.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-12](../05-modelagem/casos-de-uso.md#uc-12--criar-conta-e-acessar) |
| Histórias | [US-007](../03-requisitos/historias-de-usuario.md#us-007--redefinir-a-senha-esquecida), [US-008](../03-requisitos/historias-de-usuario.md#us-008--saber-que-o-pedido-de-recuperação-foi-enviado) |
| Telas | [T-PUB-10](../04-prototipo/wireframes/pub/10-a10-esqueci-a-senha.png), [T-PUB-11](../04-prototipo/wireframes/pub/11-a11-link-de-redefinicao-enviado.png), [T-PUB-12](../04-prototipo/wireframes/pub/12-a12-definir-nova-senha.png), [T-PUB-13](../04-prototipo/wireframes/pub/13-a13-senha-redefinida.png) |
| Tabelas do banco | `verification_codes` |
| Como se prova | Solicitar a redefinição, usar o link uma vez e tentar reutilizá-lo — a segunda tentativa deve ser recusada. |

### RF-05 · Logout

O usuário deve poder encerrar a sessão a qualquer momento. Após o logout, nenhuma tela protegida pode ser acessada sem novo login.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Desejável (`P3`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-12](../05-modelagem/casos-de-uso.md#uc-12--criar-conta-e-acessar) |
| Histórias | [US-009](../03-requisitos/historias-de-usuario.md#us-009--encerrar-minha-sessão), [US-010](../03-requisitos/historias-de-usuario.md#us-010--sair-de-todos-os-aparelhos-de-uma-vez) |
| Telas | [T-TUT-17](../04-prototipo/wireframes/tutor/17-t-dev1-aparelhos-conectados.png), [T-TUT-18](../04-prototipo/wireframes/tutor/18-t-dev2-confirmar-encerrar-sessoes.png), [T-TUT-19](../04-prototipo/wireframes/tutor/19-t-sair-confirmar-saida-da-conta.png), [T-CUI-19](../04-prototipo/wireframes/cuidador/19-c-sair-confirmar-saida-cuidador.png) |
| Tabelas do banco | `user_sessions` |
| Como se prova | Sair da conta e tentar voltar a uma tela protegida pelo botão voltar do navegador — deve cair no login. |

### RF-06 · Tela de boas-vindas

O sistema deve exibir uma tela de boas-vindas antes do cadastro, apresentando o propósito da plataforma e a diferença entre os dois tipos de conta. A tela não se repete para quem já tem conta.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Desejável (`P3`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-12](../05-modelagem/casos-de-uso.md#uc-12--criar-conta-e-acessar) |
| Histórias | [US-011](../03-requisitos/historias-de-usuario.md#us-011--entender-a-plataforma-antes-de-me-cadastrar), [US-012](../03-requisitos/historias-de-usuario.md#us-012--pular-a-apresentação-quando-já-sei-o-que-quero) |
| Telas | [T-PUB-01](../04-prototipo/wireframes/pub/01-a01-boas-vindas-1-de-3.png), [T-PUB-02](../04-prototipo/wireframes/pub/02-a02-o-que-faz-o-tutor-2-de-3.png), [T-PUB-03](../04-prototipo/wireframes/pub/03-a03-o-que-faz-o-cuidador-3-de-3.png), [T-PUB-04](../04-prototipo/wireframes/pub/04-a04-escolha-do-perfil.png) |
| Tabelas do banco | `users` |
| Como se prova | Abrir o app pela primeira vez e ver o onboarding; sair da conta e abrir de novo, indo direto ao login. |

### RF-07 · CPF no cadastro

O cadastro deve exigir CPF, único no sistema. CPF vinculado a conta banida impede a criação de nova conta.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-12](../05-modelagem/casos-de-uso.md#uc-12--criar-conta-e-acessar) |
| Histórias | [US-013](../03-requisitos/historias-de-usuario.md#us-013--informar-meu-cpf-no-cadastro), [US-014](../03-requisitos/historias-de-usuario.md#us-014--barrar-novo-cadastro-de-quem-já-foi-banido) |
| Telas | [T-PUB-06](../04-prototipo/wireframes/pub/06-a06-cadastro-passo-2-cpf.png), [T-PUB-14](../04-prototipo/wireframes/pub/14-a06-err-cpf-invalido-excecao.png), [T-PUB-15](../04-prototipo/wireframes/pub/15-blk05-cpf-impedido-no-cadastro.png) |
| Tabelas do banco | `users`, `banned_cpfs`, `banned_cpf_attempts` |
| Como se prova | Cadastrar com um CPF, tentar cadastrar outra conta com o mesmo CPF e conferir a recusa; repetir com CPF de conta banida. |

### RF-08 · Visualização dos dados da conta

O usuário deve poder visualizar os dados da própria conta — nome, foto, tipo de conta e contato. O CPF aparece apenas com os últimos dígitos, para conferência.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-13](../05-modelagem/casos-de-uso.md#uc-13--gerenciar-a-própria-conta) |
| Histórias | [US-104](../03-requisitos/historias-de-usuario.md#us-104--conferir-meus-dados-de-cadastro), [US-105](../03-requisitos/historias-de-usuario.md#us-105--confirmar-qual-tipo-de-conta-eu-tenho) |
| Telas | [T-TUT-04](../04-prototipo/wireframes/tutor/04-t-conta-minha-conta-e-privacidade-tutor.png), [T-TUT-09](../04-prototipo/wireframes/tutor/09-t-dados1-meus-dados-pessoais.png) |
| Tabelas do banco | `users`, `user_roles` |
| Como se prova | Abrir o próprio perfil e conferir que o CPF aparece mascarado e que os demais dados conferem com o cadastro. |

### RF-09 · Edição dos dados da conta

O usuário deve poder editar nome, e-mail e telefone. A alteração de contato exige a senha atual.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-13](../05-modelagem/casos-de-uso.md#uc-13--gerenciar-a-própria-conta) |
| Histórias | [US-106](../03-requisitos/historias-de-usuario.md#us-106--manter-meu-contato-atualizado), [US-107](../03-requisitos/historias-de-usuario.md#us-107--ser-avisada-quando-meu-novo-e-mail-já-está-em-uso) |
| Telas | [T-TUT-10](../04-prototipo/wireframes/tutor/10-t-dados2-dados-atualizados.png), [T-TUT-22](../04-prototipo/wireframes/tutor/22-t-dados-edit-editar-meus-dados.png) |
| Tabelas do banco | `users`, `verification_codes` |
| Como se prova | Alterar o telefone informando a senha correta e depois uma senha errada, conferindo que só a primeira é aceita. |

### RF-10 · Foto de perfil

O usuário deve poder trocar a foto de perfil pela câmera ou pela galeria.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Desejável (`P3`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-13](../05-modelagem/casos-de-uso.md#uc-13--gerenciar-a-própria-conta) |
| Histórias | [US-108](../03-requisitos/historias-de-usuario.md#us-108--colocar-uma-foto-que-me-identifique), [US-109](../03-requisitos/historias-de-usuario.md#us-109--remover-minha-foto-sem-colocar-outra) |
| Telas | [T-TUT-08](../04-prototipo/wireframes/tutor/08-t-foto-foto-de-perfil-avatar.png) |
| Tabelas do banco | `users` |
| Como se prova | Trocar a foto pela galeria e conferir que a nova imagem aparece nas conversas em andamento. |

### RF-11 · Troca de senha

O usuário deve poder trocar a senha informando a senha atual e a nova senha com confirmação.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-13](../05-modelagem/casos-de-uso.md#uc-13--gerenciar-a-própria-conta) |
| Histórias | [US-110](../03-requisitos/historias-de-usuario.md#us-110--trocar-minha-senha-por-segurança), [US-111](../03-requisitos/historias-de-usuario.md#us-111--ser-avisado-se-a-nova-senha-é-fraca-demais) |
| Telas | [T-TUT-15](../04-prototipo/wireframes/tutor/15-t-senha1-trocar-senha-verificar-e-mail.png), [T-TUT-16](../04-prototipo/wireframes/tutor/16-t-senha2-senha-alterada-com-sucesso.png) |
| Tabelas do banco | `users`, `verification_codes` |
| Como se prova | Trocar a senha e conferir que a antiga deixa de funcionar no login. |

### RF-12 · Exclusão de conta

O usuário deve poder excluir a conta permanentemente, com confirmação explícita. A exclusão não remove o impedimento de recadastro de CPF banido.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-13](../05-modelagem/casos-de-uso.md#uc-13--gerenciar-a-própria-conta) |
| Histórias | [US-112](../03-requisitos/historias-de-usuario.md#us-112--encerrar-minha-conta-e-sair-da-plataforma), [US-113](../03-requisitos/historias-de-usuario.md#us-113--entender-o-que-perco-ao-excluir-a-conta) |
| Telas | [T-TUT-20](../04-prototipo/wireframes/tutor/20-t-excl1-confirmar-exclusao-de-conta.png), [T-TUT-21](../04-prototipo/wireframes/tutor/21-t-excl2-conta-excluida-com-sucesso.png), [T-TUT-62](../04-prototipo/wireframes/tutor/62-ch03-chat-conta-encerrada-somente-leitura.png) |
| Tabelas do banco | `users`, `data_deletion_requests` |
| Como se prova | Excluir uma conta com serviço em andamento (recusado) e outra sem pendências (aceito); conferir que CPF banido segue impedido. |

### RF-13 · Endereço de referência

O usuário deve poder informar e editar o endereço de referência usado na busca por proximidade. O endereço exato não é exibido a outros usuários antes da confirmação de um serviço.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conta e Acesso |
| Casos de uso | [UC-13](../05-modelagem/casos-de-uso.md#uc-13--gerenciar-a-própria-conta) |
| Histórias | [US-114](../03-requisitos/historias-de-usuario.md#us-114--informar-meu-endereço-de-referência), [US-115](../03-requisitos/historias-de-usuario.md#us-115--ajustar-meu-endereço-quando-eu-mudo-de-bairro) |
| Telas | [T-TUT-11](../04-prototipo/wireframes/tutor/11-t-end-editar-endereco-de-referencia.png), [T-TUT-46](../04-prototipo/wireframes/tutor/46-b02b-escolher-endereco-de-referencia.png) |
| Tabelas do banco | `user_addresses` |
| Como se prova | Cadastrar o endereço e conferir, com outra conta sem serviço confirmado, que apenas o bairro é exibido. |

### RF-14 · Cadastro de pet

O tutor deve poder cadastrar um pet informando nome, espécie, porte, idade, alergias, necessidades médicas e temperamento. A conta Tutor precisa ter ao menos um pet cadastrado antes de buscar cuidadores.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Meus Pets |
| Casos de uso | [UC-01](../05-modelagem/casos-de-uso.md#uc-01--cadastrar-pet) |
| Histórias | [US-070](../03-requisitos/historias-de-usuario.md#us-070--cadastrar-meu-pet), [US-071](../03-requisitos/historias-de-usuario.md#us-071--cadastrar-meu-primeiro-pet-para-poder-buscar) |
| Telas | [T-TUT-25](../04-prototipo/wireframes/tutor/25-p03-cadastrar-pet-passo-1-foto-e-nome.png), [T-TUT-26](../04-prototipo/wireframes/tutor/26-p04-cadastrar-pet-passo-2-idade-e-especie.png), [T-TUT-27](../04-prototipo/wireframes/tutor/27-p05-cadastrar-pet-passo-3-raca-e-porte.png), [T-TUT-28](../04-prototipo/wireframes/tutor/28-p06-cadastrar-pet-passo-4-temperamento.png), [T-TUT-29](../04-prototipo/wireframes/tutor/29-p07-cadastrar-pet-passo-5-alergias.png), [T-TUT-30](../04-prototipo/wireframes/tutor/30-p08-cadastrar-pet-passo-6-medicacoes.png), [T-TUT-31](../04-prototipo/wireframes/tutor/31-p09-cadastrar-pet-passo-7-revisao.png), [T-TUT-32](../04-prototipo/wireframes/tutor/32-p10-pet-cadastrado-com-sucesso.png) |
| Tabelas do banco | `pets`, `pet_temperaments`, `pet_allergies`, `pet_medications`, `species` |
| Como se prova | Criar conta de Tutor e tentar buscar cuidadores sem pet — deve ser exigido o cadastro; cadastrar um pet com alergia e conferir que a informação acompanha a solicitação. |

### RF-15 · Listagem de pets

O tutor deve poder visualizar seus pets em cards, organizados em grade de dois por linha. Tutor sem pets vê a orientação para cadastrar o primeiro, e não uma lista vazia.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Meus Pets |
| Casos de uso | [UC-01](../05-modelagem/casos-de-uso.md#uc-01--cadastrar-pet) |
| Histórias | [US-072](../03-requisitos/historias-de-usuario.md#us-072--ver-a-lista-dos-meus-pets), [US-073](../03-requisitos/historias-de-usuario.md#us-073--distinguir-meus-pets-rapidamente-no-card) |
| Telas | [T-TUT-23](../04-prototipo/wireframes/tutor/23-p01-meus-pets-lista.png) |
| Tabelas do banco | `pets` |
| Como se prova | Cadastrar três pets e conferir a grade de dois por linha; abrir a mesma tela com uma conta sem pets e ver a orientação. |

### RF-16 · Detalhes do pet

O tutor deve poder abrir os detalhes de um pet em um painel deslizante, ao tocar no card, sem sair da tela de perfil.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Meus Pets |
| Casos de uso | [UC-01](../05-modelagem/casos-de-uso.md#uc-01--cadastrar-pet) |
| Histórias | [US-074](../03-requisitos/historias-de-usuario.md#us-074--conferir-os-dados-do-pet-sem-perder-o-contexto), [US-075](../03-requisitos/historias-de-usuario.md#us-075--ver-alergias-e-medicação-em-destaque-no-detalhe) |
| Telas | [T-TUT-24](../04-prototipo/wireframes/tutor/24-p02-detalhes-do-pet.png) |
| Tabelas do banco | `pets`, `pet_allergies`, `pet_medications`, `pet_temperaments` |
| Como se prova | Tocar em um card e conferir que o painel abre sobre a tela; fechá-lo e verificar que a lista não é recarregada. |

### RF-17 · Edição de pet

O tutor deve poder editar os dados de um pet cadastrado. Alterações que tornem o pet incompatível com um serviço já confirmado são sinalizadas ao cuidador.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Meus Pets |
| Casos de uso | [UC-01](../05-modelagem/casos-de-uso.md#uc-01--cadastrar-pet) |
| Histórias | [US-076](../03-requisitos/historias-de-usuario.md#us-076--editar-os-dados-do-meu-pet), [US-077](../03-requisitos/historias-de-usuario.md#us-077--saber-quando-alterei-os-dados-pela-última-vez) |
| Telas | [T-TUT-33](../04-prototipo/wireframes/tutor/33-p11-editar-pet-passo-1.png), [T-TUT-34](../04-prototipo/wireframes/tutor/34-p11-rev-editar-pet-revisao.png), [T-TUT-35](../04-prototipo/wireframes/tutor/35-p12-pet-atualizado-com-sucesso.png), [T-TUT-36](../04-prototipo/wireframes/tutor/36-p12-chat-aviso-automatico-no-chat.png) |
| Tabelas do banco | `pets` |
| Como se prova | Alterar a medicação de um pet com serviço confirmado e conferir que o cuidador é avisado sem que o serviço seja cancelado. |

### RF-18 · Remoção de pet

O tutor deve poder remover definitivamente o cadastro de um pet. Pet com serviço em andamento não pode ser removido.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Meus Pets |
| Casos de uso | [UC-01](../05-modelagem/casos-de-uso.md#uc-01--cadastrar-pet) |
| Histórias | [US-078](../03-requisitos/historias-de-usuario.md#us-078--tirar-da-lista-um-pet-que-não-é-mais-meu), [US-079](../03-requisitos/historias-de-usuario.md#us-079--confirmar-a-remoção-antes-de-perder-o-cadastro) |
| Telas | [T-TUT-37](../04-prototipo/wireframes/tutor/37-p13-escolher-remover-ou-declarar-obito.png), [T-TUT-38](../04-prototipo/wireframes/tutor/38-p14-confirmar-remocao-de-cadastro.png), [T-TUT-39](../04-prototipo/wireframes/tutor/39-p15-pet-removido-da-lista.png) |
| Tabelas do banco | `pets`, `service_pets` |
| Como se prova | Remover um pet sem pendências (aceito) e tentar remover outro com serviço confirmado (recusado). |

### RF-19 · Óbito do pet

O tutor deve poder declarar o óbito do pet como alternativa à remoção. Nesse caso o perfil é arquivado — permanece no histórico e deixa de aparecer nas novas solicitações — e o sistema exibe uma mensagem de acolhimento.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Desejável (`P3`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Meus Pets |
| Casos de uso | [UC-01](../05-modelagem/casos-de-uso.md#uc-01--cadastrar-pet) |
| Histórias | [US-080](../03-requisitos/historias-de-usuario.md#us-080--declarar-o-óbito-do-meu-pet), [US-081](../03-requisitos/historias-de-usuario.md#us-081--consultar-o-perfil-arquivado-quando-quiser) |
| Telas | [T-TUT-37](../04-prototipo/wireframes/tutor/37-p13-escolher-remover-ou-declarar-obito.png), [T-TUT-40](../04-prototipo/wireframes/tutor/40-p16-declarar-obito-confirmacao.png), [T-TUT-41](../04-prototipo/wireframes/tutor/41-p17-memorial-do-pet-obito-declarado.png) |
| Tabelas do banco | `pets` |
| Como se prova | Declarar o óbito e conferir que o pet some da seleção de novas solicitações, mas continua consultável no histórico. |

### RF-20 · Busca por período

O tutor deve poder buscar cuidadores informando o período desejado, com data de início e de fim. Período já iniciado ou com fim anterior ao início não é aceito.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Descoberta |
| Casos de uso | [UC-02](../05-modelagem/casos-de-uso.md#uc-02--buscar-cuidadores) |
| Histórias | [US-116](../03-requisitos/historias-de-usuario.md#us-116--encontrar-quem-atende-nas-datas-da-minha-viagem), [US-117](../03-requisitos/historias-de-usuario.md#us-117--buscar-sem-saber-a-data-exata-do-retorno) |
| Telas | [T-TUT-44](../04-prototipo/wireframes/tutor/44-b01-periodo-da-busca.png) |
| Tabelas do banco | `caregiver_weekly_availability`, `caregiver_unavailability`, `search_alerts` |
| Como se prova | Buscar com período válido e depois com data de início já passada, conferindo que a segunda busca é recusada. |

### RF-21 · Ordenação por proximidade

O sistema deve ordenar os resultados por proximidade, usando a geolocalização do navegador. Sem permissão de localização, usa o endereço de referência do cadastro.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Descoberta |
| Casos de uso | [UC-02](../05-modelagem/casos-de-uso.md#uc-02--buscar-cuidadores) |
| Histórias | [US-118](../03-requisitos/historias-de-usuario.md#us-118--ver-os-cuidadores-ordenados-por-proximidade), [US-119](../03-requisitos/historias-de-usuario.md#us-119--definir-até-onde-estou-disposto-a-ir) |
| Telas | [T-TUT-45](../04-prototipo/wireframes/tutor/45-b02-localizacao-atual.png), [T-TUT-48](../04-prototipo/wireframes/tutor/48-b03-cuidadores-disponiveis.png), [T-TUT-50](../04-prototipo/wireframes/tutor/50-b04-buscar-por-raio.png), [T-TUT-59](../04-prototipo/wireframes/tutor/59-map01-visualizar-localizacao-no-mapa.png) |
| Tabelas do banco | `user_addresses` |
| Como se prova | Fazer a busca com e sem permissão de localização e conferir que a ordenação por proximidade funciona nos dois casos. |

### RF-22 · Filtro de compatibilidade

O sistema deve exibir apenas cuidadores compatíveis com o perfil do pet selecionado, considerando espécie, porte, uso de medicação e limite de animais.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Descoberta |
| Casos de uso | [UC-02](../05-modelagem/casos-de-uso.md#uc-02--buscar-cuidadores) |
| Histórias | [US-120](../03-requisitos/historias-de-usuario.md#us-120--ver-só-quem-pode-receber-o-meu-pet), [US-121](../03-requisitos/historias-de-usuario.md#us-121--trocar-de-pet-sem-refazer-a-busca) |
| Telas | [T-TUT-51](../04-prototipo/wireframes/tutor/51-b05-filtros-de-compatibilidade.png), [T-TUT-52](../04-prototipo/wireframes/tutor/52-b06-resultados-compativeis.png), [T-TUT-57](../04-prototipo/wireframes/tutor/57-b-empty-nenhum-cuidador-compativel.png), [T-TUT-58](../04-prototipo/wireframes/tutor/58-b-pick-pet-selecionar-pet-na-busca.png) |
| Tabelas do banco | `caregiver_species`, `caregiver_sizes`, `caregiver_profiles` |
| Como se prova | Buscar com um pet de espécie não atendida na região e conferir que o sistema explica a restrição em vez de mostrar lista vazia. |

### RF-23 · Dados do resultado da busca

Cada resultado da busca deve exibir foto, nome, distância aproximada, preço e selo, quando houver. Cuidador sem preço definido aparece como “a combinar”.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Descoberta |
| Casos de uso | [UC-02](../05-modelagem/casos-de-uso.md#uc-02--buscar-cuidadores) |
| Histórias | [US-122](../03-requisitos/historias-de-usuario.md#us-122--comparar-opções-sem-abrir-cada-perfil), [US-123](../03-requisitos/historias-de-usuario.md#us-123--saber-se-o-cuidador-costuma-responder) |
| Telas | [T-TUT-48](../04-prototipo/wireframes/tutor/48-b03-cuidadores-disponiveis.png), [T-TUT-49](../04-prototipo/wireframes/tutor/49-b03-selo-resultados-com-selo-certificado.png), [T-TUT-52](../04-prototipo/wireframes/tutor/52-b06-resultados-compativeis.png) |
| Tabelas do banco | `caregiver_services`, `caregiver_reviews`, `badge_requests` |
| Como se prova | Conferir que todos os cinco dados aparecem em cada item e que quem não definiu preço mostra “a combinar”. |

### RF-24 · Perfil público do cuidador

O tutor deve poder abrir o perfil completo do cuidador, com avaliações recebidas, preço, disponibilidade e restrições de aceite. O endereço exato do cuidador não é exibido antes da confirmação de um serviço.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Descoberta |
| Casos de uso | [UC-02](../05-modelagem/casos-de-uso.md#uc-02--buscar-cuidadores) |
| Histórias | [US-124](../03-requisitos/historias-de-usuario.md#us-124--abrir-o-perfil-completo-do-cuidador), [US-125](../03-requisitos/historias-de-usuario.md#us-125--ler-os-comentários-não-só-a-nota) |
| Telas | [T-TUT-53](../04-prototipo/wireframes/tutor/53-b07-perfil-completo-priya-r.png), [T-TUT-54](../04-prototipo/wireframes/tutor/54-b07b-perfil-com-selo-marina-rocha.png), [T-TUT-56](../04-prototipo/wireframes/tutor/56-b09-todas-as-avaliacoes.png) |
| Tabelas do banco | `caregiver_profiles`, `caregiver_reviews`, `caregiver_services` |
| Como se prova | Abrir o perfil completo sem serviço confirmado e conferir que aparece a região, e não o endereço exato. |

### RF-25 · Valor do serviço

O cuidador deve poder definir valor por hora ou por diária. O campo é opcional: sem valor definido, o perfil aparece como “a combinar” nos resultados de busca.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Oferta de Serviço |
| Casos de uso | [UC-05](../05-modelagem/casos-de-uso.md#uc-05--configurar-perfil-e-agenda) |
| Histórias | [US-015](../03-requisitos/historias-de-usuario.md#us-015--definir-meu-valor-por-hora-ou-diária), [US-016](../03-requisitos/historias-de-usuario.md#us-016--diferenciar-preço-por-tipo-de-serviço) |
| Telas | [T-CUI-11](../04-prototipo/wireframes/cuidador/11-co01-meus-precos.png) |
| Tabelas do banco | `caregiver_services` |
| Como se prova | Salvar o perfil sem preço e conferir que a busca exibe “a combinar”; definir um valor e ver que ele passa a aparecer. |

### RF-26 · Dias de atendimento

O cuidador deve poder marcar os dias da semana em que atende. Dias não marcados não aparecem como disponíveis na busca do tutor.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Oferta de Serviço |
| Casos de uso | [UC-05](../05-modelagem/casos-de-uso.md#uc-05--configurar-perfil-e-agenda) |
| Histórias | [US-017](../03-requisitos/historias-de-usuario.md#us-017--publicar-minha-disponibilidade-da-semana), [US-018](../03-requisitos/historias-de-usuario.md#us-018--repetir-a-mesma-agenda-toda-semana) |
| Telas | [T-CUI-12](../04-prototipo/wireframes/cuidador/12-co02-agenda-semanal.png) |
| Tabelas do banco | `caregiver_weekly_availability` |
| Como se prova | Marcar apenas dias úteis e buscar como tutor por um fim de semana — o cuidador não deve aparecer. |

### RF-27 · Filtros de aceite

O cuidador deve poder definir filtros restritivos de aceite — espécie, porte, uso de medicação e número máximo de animais simultâneos. Solicitação de pet fora dos filtros não pode ser enviada.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Oferta de Serviço |
| Casos de uso | [UC-05](../05-modelagem/casos-de-uso.md#uc-05--configurar-perfil-e-agenda) |
| Histórias | [US-019](../03-requisitos/historias-de-usuario.md#us-019--limitar-quantos-animais-recebo-por-vez), [US-020](../03-requisitos/historias-de-usuario.md#us-020--revisar-meus-filtros-quando-recuso-muitos-pedidos) |
| Telas | [T-CUI-16](../04-prototipo/wireframes/cuidador/16-co05-filtros-de-aceite.png) |
| Tabelas do banco | `caregiver_profiles`, `caregiver_sizes`, `caregiver_species` |
| Como se prova | Configurar limite de dois animais, confirmar dois serviços no mesmo período e conferir que o perfil sai das buscas para aquele período. |

### RF-28 · Solicitação do selo

O cuidador deve poder anexar comprovação de formação técnica para solicitar o selo de profissional capacitado. O selo só é concedido após análise; enquanto isso, o pedido fica pendente.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Confiança |
| Casos de uso | [UC-14](../05-modelagem/casos-de-uso.md#uc-14--pedir-selo-de-profissional) |
| Histórias | [US-035](../03-requisitos/historias-de-usuario.md#us-035--solicitar-o-selo-anexando-minha-comprovação), [US-036](../03-requisitos/historias-de-usuario.md#us-036--acompanhar-a-análise-do-meu-comprovante) |
| Telas | [T-CUI-20](../04-prototipo/wireframes/cuidador/20-selo01-solicitar-selo-sem-anexo.png), [T-CUI-21](../04-prototipo/wireframes/cuidador/21-selo02-solicitar-selo-com-anexo.png), [T-CUI-22](../04-prototipo/wireframes/cuidador/22-selo03-solicitacao-enviada.png), [T-CUI-23](../04-prototipo/wireframes/cuidador/23-selo04-acompanhar-analise-do-selo.png), [T-CUI-25](../04-prototipo/wireframes/cuidador/25-selo06-selo-nao-aprovado.png), [T-CUI-30](../04-prototipo/wireframes/cuidador/30-selo-motivo-motivo-detalhado-da-recusa.png) |
| Tabelas do banco | `badge_requests` |
| Como se prova | Enviar um comprovante e conferir que o selo não aparece enquanto o pedido está em análise. |

### RF-29 · Exibição do selo

O sistema deve exibir o selo no perfil e nos resultados de busca dos cuidadores que o possuem. Perfis sem selo não exibem indicador equivalente.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Confiança |
| Casos de uso | [UC-14](../05-modelagem/casos-de-uso.md#uc-14--pedir-selo-de-profissional) |
| Histórias | [US-037](../03-requisitos/historias-de-usuario.md#us-037--identificar-quem-tem-preparo-comprovado), [US-038](../03-requisitos/historias-de-usuario.md#us-038--entender-o-que-o-selo-significa) |
| Telas | [T-TUT-49](../04-prototipo/wireframes/tutor/49-b03-selo-resultados-com-selo-certificado.png), [T-TUT-54](../04-prototipo/wireframes/tutor/54-b07b-perfil-com-selo-marina-rocha.png), [T-TUT-55](../04-prototipo/wireframes/tutor/55-b08-explicacao-do-selo-profissional.png), [T-CUI-24](../04-prototipo/wireframes/cuidador/24-selo05-selo-aprovado.png) |
| Tabelas do banco | `badge_requests` |
| Como se prova | Buscar cuidadores com e sem selo e conferir que o indicador aparece só para quem teve o pedido aprovado. |

### RF-30 · Edição do perfil do cuidador

O cuidador deve poder editar ou remover qualquer configuração do perfil a qualquer momento. Alterações que conflitem com serviços já confirmados são recusadas.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Oferta de Serviço |
| Casos de uso | [UC-05](../05-modelagem/casos-de-uso.md#uc-05--configurar-perfil-e-agenda) |
| Histórias | [US-021](../03-requisitos/historias-de-usuario.md#us-021--editar-as-configurações-do-meu-perfil), [US-022](../03-requisitos/historias-de-usuario.md#us-022--desativar-meu-perfil-temporariamente) |
| Telas | [T-CUI-10](../04-prototipo/wireframes/cuidador/10-c04-meu-perfil-e-oferta-cuidador.png), [T-CUI-18](../04-prototipo/wireframes/cuidador/18-co07-pausar-meu-perfil.png) |
| Tabelas do banco | `caregiver_profiles`, `caregiver_unavailability` |
| Como se prova | Confirmar um serviço para a próxima semana e tentar remover a disponibilidade daquele período — deve ser recusado com o compromisso indicado. |

### RF-31 · Espécies atendidas

O cuidador deve poder indicar quais espécies atende, incluindo espécies além de cão e gato. Espécie não indicada não aparece como opção para o tutor.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Oferta de Serviço |
| Casos de uso | [UC-05](../05-modelagem/casos-de-uso.md#uc-05--configurar-perfil-e-agenda) |
| Histórias | [US-023](../03-requisitos/historias-de-usuario.md#us-023--aceitar-apenas-os-animais-que-sei-cuidar), [US-024](../03-requisitos/historias-de-usuario.md#us-024--descrever-minha-experiência-com-espécies-incomuns) |
| Telas | [T-CUI-15](../04-prototipo/wireframes/cuidador/15-co04-especies-que-atendo.png) |
| Tabelas do banco | `caregiver_species`, `species` |
| Como se prova | Configurar aceite apenas de gatos e buscar como tutor de cachorro — o perfil não deve aparecer. |

### RF-32 · Granularidade da disponibilidade

O cuidador deve poder configurar a disponibilidade em horas, dias ou semanas, conforme o tipo de serviço que oferece.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Oferta de Serviço |
| Casos de uso | [UC-05](../05-modelagem/casos-de-uso.md#uc-05--configurar-perfil-e-agenda) |
| Histórias | [US-025](../03-requisitos/historias-de-usuario.md#us-025--oferecer-passeio-por-hora-e-hospedagem-por-semana), [US-026](../03-requisitos/historias-de-usuario.md#us-026--bloquear-horários-pontuais-no-meu-dia) |
| Telas | [T-CUI-13](../04-prototipo/wireframes/cuidador/13-co03-granularidade-por-servico.png), [T-CUI-14](../04-prototipo/wireframes/cuidador/14-co03b-bloqueios-dentro-do-dia.png) |
| Tabelas do banco | `caregiver_services`, `caregiver_unavailability` |
| Como se prova | Configurar disponibilidade por hora para passeio e por semana para hospedagem, e conferir que a busca respeita cada granularidade. |

### RF-33 · Tipos de serviço

O sistema deve tratar separadamente os tipos de serviço — hospedagem, passeio e busca/entrega —, e a solicitação deve indicar qual deles foi combinado.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Negociação |
| Casos de uso | [UC-03](../05-modelagem/casos-de-uso.md#uc-03--solicitar-serviço-via-chat) |
| Histórias | [US-027](../03-requisitos/historias-de-usuario.md#us-027--pedir-exatamente-o-serviço-que-preciso), [US-028](../03-requisitos/historias-de-usuario.md#us-028--entender-o-que-cada-tipo-de-serviço-inclui) |
| Telas | [T-TUT-42](../04-prototipo/wireframes/tutor/42-b00-escolher-tipo-de-servico.png), [T-TUT-43](../04-prototipo/wireframes/tutor/43-b00b-o-que-cada-servico-inclui.png), [T-TUT-63](../04-prototipo/wireframes/tutor/63-req01-solicitar-servico.png) |
| Tabelas do banco | `service_types`, `services` |
| Como se prova | Criar uma solicitação de cada tipo e conferir que o tipo aparece na solicitação e na agenda do cuidador. |

### RF-34 · Taxa de busca e entrega

A solicitação de busca/entrega do pet deve poder incluir uma taxa adicional, informada antes da confirmação e cobrada no mesmo pagamento do serviço.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `M`) |
| Origem | GitLab (Milestone 2) · decisão do grupo — a validar com Matheus |
| Épico | Pagamentos |
| Casos de uso | [UC-10](../05-modelagem/casos-de-uso.md#uc-10--pagar-serviço-confirmado) |
| Histórias | [US-029](../03-requisitos/historias-de-usuario.md#us-029--saber-o-custo-total-antes-de-confirmar), [US-030](../03-requisitos/historias-de-usuario.md#us-030--recusar-a-buscaentrega-e-levar-eu-mesmo) |
| Telas | [T-TUT-79](../04-prototipo/wireframes/tutor/79-sv09t-tutor-nova-taxa-busca-entrega.png), [T-TUT-80](../04-prototipo/wireframes/tutor/80-sv10t-tutor-sem-busca-e-entrega.png) |
| Tabelas do banco | `caregiver_profiles`, `services` |
| Como se prova | Solicitar um serviço com busca/entrega e conferir que a taxa aparece na confirmação e compõe o valor total cobrado. |

### RF-35 · Chat interno

O tutor e o cuidador devem poder trocar mensagens em um chat interno, em tempo real, a partir do perfil do cuidador. O histórico da conversa fica disponível às duas partes enquanto a conta existir.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Negociação |
| Casos de uso | [UC-03](../05-modelagem/casos-de-uso.md#uc-03--solicitar-serviço-via-chat) |
| Histórias | [US-039](../03-requisitos/historias-de-usuario.md#us-039--conversar-com-o-cuidador-pelo-chat-interno), [US-040](../03-requisitos/historias-de-usuario.md#us-040--conversar-sem-expor-meu-telefone-pessoal), [US-041](../03-requisitos/historias-de-usuario.md#us-041--encontrar-uma-conversa-antiga) |
| Telas | [T-TUT-03](../04-prototipo/wireframes/tutor/03-t03-mensagens-conversas-tutor.png), [T-TUT-36](../04-prototipo/wireframes/tutor/36-p12-chat-aviso-automatico-no-chat.png), [T-TUT-60](../04-prototipo/wireframes/tutor/60-ch01-chat-com-marina-rocha.png), [T-TUT-61](../04-prototipo/wireframes/tutor/61-ch02-chat-durante-o-passeio.png), [T-TUT-62](../04-prototipo/wireframes/tutor/62-ch03-chat-conta-encerrada-somente-leitura.png), [T-CUI-06](../04-prototipo/wireframes/cuidador/06-c03-mensagens-conversas-cuidador.png), [T-CUI-07](../04-prototipo/wireframes/cuidador/07-ch-c01-chat-com-joao-pedro-cuidador.png), [T-CUI-08](../04-prototipo/wireframes/cuidador/08-ch-c02-chat-tutor-banido-excecao.png) |
| Tabelas do banco | `conversations`, `messages` |
| Como se prova | Enviar mensagem de uma conta e conferir que aparece na outra sem recarregar a tela; reabrir a conversa e ver o histórico. |

### RF-36 · Envio da solicitação

O tutor deve poder enviar, a partir do chat, uma solicitação formal informando tipo de serviço, pet e período. Período já iniciado ou inválido impede o envio.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Negociação |
| Casos de uso | [UC-03](../05-modelagem/casos-de-uso.md#uc-03--solicitar-serviço-via-chat) |
| Histórias | [US-042](../03-requisitos/historias-de-usuario.md#us-042--solicitar-hospedagem-para-o-período-da-viagem), [US-043](../03-requisitos/historias-de-usuario.md#us-043--rever-o-que-estou-pedindo-antes-de-enviar) |
| Telas | [T-TUT-63](../04-prototipo/wireframes/tutor/63-req01-solicitar-servico.png), [T-TUT-66](../04-prototipo/wireframes/tutor/66-req03-revisar-solicitacao.png), [T-TUT-67](../04-prototipo/wireframes/tutor/67-req04-solicitacao-enviada-no-chat.png), [T-TUT-70](../04-prototipo/wireframes/tutor/70-req-edit-corrigir-solicitacao.png), [T-TUT-71](../04-prototipo/wireframes/tutor/71-sv01t-tutor-pedido-pendente.png) |
| Tabelas do banco | `services`, `service_pets`, `messages` |
| Como se prova | Enviar solicitação com período válido e depois com data de início já passada, conferindo a recusa. |

### RF-37 · Aceite ou recusa da solicitação

O cuidador deve poder aceitar ou recusar cada solicitação recebida. A recusa exige motivo e libera o período na agenda.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Negociação |
| Casos de uso | [UC-06](../05-modelagem/casos-de-uso.md#uc-06--gerenciar-solicitações) |
| Histórias | [US-044](../03-requisitos/historias-de-usuario.md#us-044--decidir-sobre-cada-pedido-que-recebo), [US-045](../03-requisitos/historias-de-usuario.md#us-045--responder-rápido-sem-perder-o-pedido-de-vista) |
| Telas | [T-TUT-72](../04-prototipo/wireframes/tutor/72-sv02t-tutor-pedido-recusado.png), [T-CUI-29](../04-prototipo/wireframes/cuidador/29-c02-pedidos-meus-servicos-e-ocorrencias-cuidador.png), [T-CUI-31](../04-prototipo/wireframes/cuidador/31-sv01c-cuidador-pedido-pendente.png), [T-CUI-32](../04-prototipo/wireframes/cuidador/32-req-recusar-recusar-com-motivo.png), [T-CUI-33](../04-prototipo/wireframes/cuidador/33-sv02c-cuidador-pedido-recusado.png) |
| Tabelas do banco | `services`, `service_status_history` |
| Como se prova | Aceitar uma solicitação e conferir a mudança de status com data/hora e autor; recusar outra e verificar que o período fica livre. |

### RF-38 · Indicação de compatibilidade

A solicitação deve indicar se o perfil do pet é compatível com os filtros de aceite do cuidador. Pet incompatível impede o envio.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Negociação |
| Casos de uso | [UC-03](../05-modelagem/casos-de-uso.md#uc-03--solicitar-serviço-via-chat) |
| Histórias | [US-046](../03-requisitos/historias-de-usuario.md#us-046--saber-antes-se-meu-pet-será-aceito), [US-047](../03-requisitos/historias-de-usuario.md#us-047--entender-exatamente-o-que-impede-meu-pedido) |
| Telas | [T-TUT-64](../04-prototipo/wireframes/tutor/64-req02-pet-incompativel.png), [T-TUT-65](../04-prototipo/wireframes/tutor/65-req02b-detalhe-da-restricao.png) |
| Tabelas do banco | `compat_block_attempts` |
| Como se prova | Tentar solicitar para um cuidador que não atende a espécie do pet e conferir que o envio é bloqueado com a restrição indicada. |

### RF-39 · Cancelamento da solicitação

O tutor deve poder cancelar a solicitação enquanto ela não estiver confirmada. Após a confirmação, o cancelamento direto não é permitido.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Negociação |
| Casos de uso | [UC-03](../05-modelagem/casos-de-uso.md#uc-03--solicitar-serviço-via-chat) |
| Histórias | [US-048](../03-requisitos/historias-de-usuario.md#us-048--cancelar-quando-meus-planos-mudam), [US-049](../03-requisitos/historias-de-usuario.md#us-049--explicar-por-que-estou-cancelando) |
| Telas | [T-TUT-68](../04-prototipo/wireframes/tutor/68-req-cancel-cancelar-solicitacao.png), [T-TUT-73](../04-prototipo/wireframes/tutor/73-sv03t-tutor-pedido-cancelado.png), [T-CUI-52](../04-prototipo/wireframes/cuidador/52-sv21c-cuidador-cancelado-antes-da-execucao.png) |
| Tabelas do banco | `services`, `service_status_history` |
| Como se prova | Cancelar uma solicitação pendente (aceito) e tentar cancelar uma confirmada (recusado). |

### RF-40 · Aceite dos termos

O sistema deve exigir o aceite dos termos de responsabilidade pelo tutor e pelo cuidador antes da confirmação do serviço, registrando data/hora de cada aceite.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Negociação |
| Casos de uso | [UC-08](../05-modelagem/casos-de-uso.md#uc-08--assinar-termos-de-responsabilidade) |
| Histórias | [US-050](../03-requisitos/historias-de-usuario.md#us-050--saber-o-que-cada-parte-assume-antes-do-serviço), [US-051](../03-requisitos/historias-de-usuario.md#us-051--consultar-os-termos-depois-de-aceitos) |
| Telas | [T-TUT-74](../04-prototipo/wireframes/tutor/74-sv04t-tutor-aceita-falta-seu-aceite.png), [T-TUT-75](../04-prototipo/wireframes/tutor/75-sv06t-tutor-termos-leitura-incompleta.png), [T-TUT-76](../04-prototipo/wireframes/tutor/76-term-ok-termos-lidos-ate-o-fim.png), [T-TUT-77](../04-prototipo/wireframes/tutor/77-sv07t-tutor-termos-aceitos-consulta.png), [T-TUT-102](../04-prototipo/wireframes/tutor/102-term-full-texto-completo-dos-termos-aceitos.png), [T-CUI-34](../04-prototipo/wireframes/cuidador/34-sv05c-cuidador-aceita-falta-seu-aceite.png), [T-CUI-35](../04-prototipo/wireframes/cuidador/35-sv06c-cuidador-termos-leitura-incompleta.png), [T-CUI-36](../04-prototipo/wireframes/cuidador/36-sv07c-cuidador-termos-aceitos-consulta.png) |
| Tabelas do banco | `service_term_acceptances`, `terms_versions`, `terms_sections` |
| Como se prova | Registrar o aceite de uma parte e conferir que a data/hora ficou gravada e que a outra parte aparece como pendente. |

### RF-41 · Confirmação do serviço

A solicitação só assume o status “Confirmado” quando as duas partes registrarem o aceite. Com apenas um aceite, ela permanece como “Aceita”.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Negociação |
| Casos de uso | [UC-08](../05-modelagem/casos-de-uso.md#uc-08--assinar-termos-de-responsabilidade) |
| Histórias | [US-052](../03-requisitos/historias-de-usuario.md#us-052--não-me-deslocar-por-um-combinado-que-não-fechou), [US-053](../03-requisitos/historias-de-usuario.md#us-053--saber-o-que-falta-para-confirmar) |
| Telas | [T-TUT-74](../04-prototipo/wireframes/tutor/74-sv04t-tutor-aceita-falta-seu-aceite.png), [T-TUT-78](../04-prototipo/wireframes/tutor/78-sv08t-tutor-confirmado-aguarda-pagamento.png), [T-CUI-34](../04-prototipo/wireframes/cuidador/34-sv05c-cuidador-aceita-falta-seu-aceite.png), [T-CUI-37](../04-prototipo/wireframes/cuidador/37-sv08c-cuidador-confirmado-pag-pendente.png) |
| Tabelas do banco | `services`, `service_term_acceptances` |
| Como se prova | Com apenas um aceite, conferir que o status não muda; registrar o segundo e verificar a passagem para Confirmado. |

### RF-42 · Tela de confirmação

O sistema deve exibir uma tela de confirmação com os dados combinados — tipo de serviço, período, valor do serviço e taxa de busca/entrega, quando houver — após o aceite das duas partes, seguida do fluxo de pagamento na plataforma.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Negociação |
| Casos de uso | [UC-08](../05-modelagem/casos-de-uso.md#uc-08--assinar-termos-de-responsabilidade) |
| Histórias | [US-054](../03-requisitos/historias-de-usuario.md#us-054--ver-a-tela-de-confirmação-do-serviço), [US-055](../03-requisitos/historias-de-usuario.md#us-055--guardar-os-dados-do-combinado) |
| Telas | [T-TUT-78](../04-prototipo/wireframes/tutor/78-sv08t-tutor-confirmado-aguarda-pagamento.png), [T-TUT-100](../04-prototipo/wireframes/tutor/100-share-res-resumo-compartilhavel.png) |
| Tabelas do banco | `services` |
| Como se prova | Concluir os dois aceites e conferir que a tela traz tipo, período, valor e taxa, levando ao pagamento na plataforma. |

### RF-43 · Avaliação do cuidador

O tutor deve poder avaliar o cuidador com nota e comentário após a conclusão do serviço. A avaliação é única por serviço e não pode ser alterada depois de confirmada.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Confiança |
| Casos de uso | [UC-04](../05-modelagem/casos-de-uso.md#uc-04--avaliar-prestação-de-serviço) |
| Histórias | [US-082](../03-requisitos/historias-de-usuario.md#us-082--avaliar-o-cuidador-após-o-serviço), [US-083](../03-requisitos/historias-de-usuario.md#us-083--avaliar-sem-escrever-comentário) |
| Telas | [T-TUT-86](../04-prototipo/wireframes/tutor/86-sv15t-tutor-concluido-avaliar.png), [T-TUT-87](../04-prototipo/wireframes/tutor/87-av01-avaliar-o-cuidador.png), [T-TUT-88](../04-prototipo/wireframes/tutor/88-av02-avaliacao-enviada.png), [T-TUT-89](../04-prototipo/wireframes/tutor/89-sv16t-tutor-concluido-e-avaliado.png) |
| Tabelas do banco | `caregiver_reviews`, `caregiver_review_tags`, `review_tags` |
| Como se prova | Avaliar um serviço concluído e tentar avaliá-lo de novo — a segunda tentativa deve exibir a avaliação já registrada. |

### RF-44 · Avaliação do tutor e do pet

O cuidador deve poder avaliar o tutor e o comportamento do pet após a conclusão do serviço. Avaliações baixas recorrentes não geram bloqueio automático do tutor.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Confiança |
| Casos de uso | [UC-07](../05-modelagem/casos-de-uso.md#uc-07--avaliar-tutor-e-pet) |
| Histórias | [US-084](../03-requisitos/historias-de-usuario.md#us-084--avaliar-como-foi-lidar-com-o-tutor-e-o-pet), [US-085](../03-requisitos/historias-de-usuario.md#us-085--avaliar-o-pet-separado-do-tutor) |
| Telas | [T-CUI-43](../04-prototipo/wireframes/cuidador/43-av03-avaliar-o-tutor-passo-1-de-2-rf-44.png), [T-CUI-44](../04-prototipo/wireframes/cuidador/44-av04-avaliar-o-pet-passo-2-de-2-rf-44-45.png), [T-CUI-45](../04-prototipo/wireframes/cuidador/45-av05-avaliacoes-enviadas-cuidador.png) |
| Tabelas do banco | `tutor_reviews`, `pet_reviews` |
| Como se prova | Avaliar um tutor com nota baixa repetidas vezes e conferir que ele continua podendo solicitar, com o histórico visível aos cuidadores. |

### RF-45 · Categorias de avaliação

A avaliação do tutor deve usar categorias objetivas — atrasou, não avisou, outro —, com campo livre quando a categoria for “outro”.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Confiança |
| Casos de uso | [UC-07](../05-modelagem/casos-de-uso.md#uc-07--avaliar-tutor-e-pet) |
| Histórias | [US-086](../03-requisitos/historias-de-usuario.md#us-086--sinalizar-problemas-objetivos-com-o-tutor), [US-087](../03-requisitos/historias-de-usuario.md#us-087--marcar-mais-de-um-problema-no-mesmo-atendimento) |
| Telas | [T-CUI-43](../04-prototipo/wireframes/cuidador/43-av03-avaliar-o-tutor-passo-1-de-2-rf-44.png), [T-CUI-44](../04-prototipo/wireframes/cuidador/44-av04-avaliar-o-pet-passo-2-de-2-rf-44-45.png) |
| Tabelas do banco | `tutor_review_tags`, `review_tags` |
| Como se prova | Avaliar marcando “outro” sem preencher o campo livre e conferir que o envio é recusado. |

### RF-46 · Reputação do cuidador

O sistema deve exibir no perfil do cuidador a nota média e o número de avaliações recebidas. Cuidador sem avaliações é apresentado como novo na plataforma, e não com nota zero.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Confiança |
| Casos de uso | [UC-04](../05-modelagem/casos-de-uso.md#uc-04--avaliar-prestação-de-serviço) |
| Histórias | [US-088](../03-requisitos/historias-de-usuario.md#us-088--julgar-se-a-reputação-é-consistente), [US-089](../03-requisitos/historias-de-usuario.md#us-089--ver-como-a-nota-evoluiu) |
| Telas | [T-TUT-53](../04-prototipo/wireframes/tutor/53-b07-perfil-completo-priya-r.png), [T-TUT-56](../04-prototipo/wireframes/tutor/56-b09-todas-as-avaliacoes.png) |
| Tabelas do banco | `caregiver_reviews` |
| Como se prova | Abrir o perfil de um cuidador com avaliações e de outro sem nenhuma, conferindo que o segundo não aparece com nota zero. |

### RF-47 · Retorno sobre o pet

O cuidador deve poder enviar um retorno opcional sobre o pet ao encerrar o serviço, cobrindo alimentação, comportamento e medicação.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Desejável (`P3`, tamanho `S`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Confiança |
| Casos de uso | [UC-07](../05-modelagem/casos-de-uso.md#uc-07--avaliar-tutor-e-pet) |
| Histórias | [US-090](../03-requisitos/historias-de-usuario.md#us-090--contar-ao-tutor-como-o-pet-passou), [US-091](../03-requisitos/historias-de-usuario.md#us-091--enviar-foto-junto-com-o-retorno) |
| Telas | [T-CUI-41](../04-prototipo/wireframes/cuidador/41-ret01-enviar-retorno-sobre-o-rex.png) |
| Tabelas do banco | `service_pet_reports` |
| Como se prova | Encerrar um serviço com retorno e outro sem retorno, conferindo que o encerramento funciona nos dois casos. |

### RF-48 · Tela inicial do tutor

A tela inicial do tutor deve exibir os pets cadastrados e as solicitações em andamento com o respectivo status — pendente, confirmado ou concluído. Tutor sem solicitações vê a orientação para buscar um cuidador.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Acompanhamento |
| Casos de uso | [UC-15](../05-modelagem/casos-de-uso.md#uc-15--acompanhar-serviços-e-notificações) |
| Histórias | [US-092](../03-requisitos/historias-de-usuario.md#us-092--ver-meus-pets-e-solicitações-na-tela-inicial), [US-093](../03-requisitos/historias-de-usuario.md#us-093--ver-primeiro-o-que-exige-ação-minha) |
| Telas | [T-TUT-01](../04-prototipo/wireframes/tutor/01-t01-inicio-tutor.png), [T-TUT-02](../04-prototipo/wireframes/tutor/02-t02-agenda-meus-pedidos-tutor.png), [T-TUT-71](../04-prototipo/wireframes/tutor/71-sv01t-tutor-pedido-pendente.png), [T-TUT-84](../04-prototipo/wireframes/tutor/84-sv13t-tutor-em-andamento.png), [T-TUT-85](../04-prototipo/wireframes/tutor/85-sv14t-tutor-confirmar-conclusao.png) |
| Tabelas do banco | `pets`, `services` |
| Como se prova | Com uma solicitação pendente e outra confirmada, conferir que os dois status aparecem corretamente na tela inicial. |

### RF-49 · Agenda do cuidador

A tela inicial do cuidador deve funcionar como agenda, listando por dia os pets a buscar, receber ou entregar. Dia sem compromisso é exibido como livre, e não como erro.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Acompanhamento |
| Casos de uso | [UC-06](../05-modelagem/casos-de-uso.md#uc-06--gerenciar-solicitações) |
| Histórias | [US-094](../03-requisitos/historias-de-usuario.md#us-094--ver-minha-agenda-do-dia), [US-095](../03-requisitos/historias-de-usuario.md#us-095--navegar-entre-os-dias-da-agenda) |
| Telas | [T-CUI-01](../04-prototipo/wireframes/cuidador/01-c01-home-cuidador-agenda-de-hoje.png), [T-CUI-02](../04-prototipo/wireframes/cuidador/02-c02-minha-agenda-mes-completo.png), [T-CUI-03](../04-prototipo/wireframes/cuidador/03-c02b-escolher-mes-e-ano.png), [T-CUI-04](../04-prototipo/wireframes/cuidador/04-c02c-outro-mes-outubro.png), [T-CUI-05](../04-prototipo/wireframes/cuidador/05-c02d-dia-livre-sem-compromissos.png), [T-CUI-29](../04-prototipo/wireframes/cuidador/29-c02-pedidos-meus-servicos-e-ocorrencias-cuidador.png), [T-CUI-39](../04-prototipo/wireframes/cuidador/39-sv13c-cuidador-em-andamento.png), [T-CUI-40](../04-prototipo/wireframes/cuidador/40-sv14c-cuidador-aguardando-tutor-concluir.png) |
| Tabelas do banco | `services` |
| Como se prova | Com dois serviços confirmados para hoje, conferir que ambos aparecem na agenda do dia; abrir um dia vazio e ver a indicação de dia livre. |

### RF-50 · Notificações

O sistema deve notificar o usuário sobre novas mensagens, aceite ou recusa de solicitação e avaliações recebidas.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Acompanhamento |
| Casos de uso | [UC-15](../05-modelagem/casos-de-uso.md#uc-15--acompanhar-serviços-e-notificações) |
| Histórias | [US-096](../03-requisitos/historias-de-usuario.md#us-096--não-perder-uma-resposta-importante), [US-097](../03-requisitos/historias-de-usuario.md#us-097--escolher-sobre-o-que-quero-ser-avisado) |
| Telas | [T-TUT-05](../04-prototipo/wireframes/tutor/05-t-notif-central-de-notificacoes-tutor.png), [T-TUT-06](../04-prototipo/wireframes/tutor/06-t-notif-pref-preferencias-de-notificacao.png), [T-TUT-07](../04-prototipo/wireframes/tutor/07-t-notif-ess-aviso-essencial.png), [T-CUI-09](../04-prototipo/wireframes/cuidador/09-c-notif-notificacoes-do-cuidador.png) |
| Tabelas do banco | `notifications`, `notification_types`, `notification_preferences`, `push_devices` |
| Como se prova | Provocar cada um dos três eventos com outra conta e conferir que a notificação chega e leva à tela correspondente. |

### RF-51 · Denúncia de usuário

O usuário deve poder denunciar outro usuário a partir do chat ou do perfil, informando o motivo. A denúncia fica registrada para análise, sem notificar o denunciado.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conformidade |
| Casos de uso | [UC-16](../05-modelagem/casos-de-uso.md#uc-16--denunciar-ou-bloquear-usuário) |
| Histórias | [US-126](../03-requisitos/historias-de-usuario.md#us-126--denunciar-uma-conduta-que-coloca-animais-em-risco), [US-127](../03-requisitos/historias-de-usuario.md#us-127--anexar-evidência-à-denúncia) |
| Telas | [T-TUT-105](../04-prototipo/wireframes/tutor/105-sec01-acoes-da-conversa.png), [T-TUT-106](../04-prototipo/wireframes/tutor/106-sec02-motivo-da-denuncia.png), [T-TUT-107](../04-prototipo/wireframes/tutor/107-sec03-anexar-evidencias.png), [T-TUT-108](../04-prototipo/wireframes/tutor/108-sec04-denuncia-enviada-protocolo.png), [T-TUT-117](../04-prototipo/wireframes/tutor/117-sec-blk-confirmar-bloqueio-de-usuario.png), [T-TUT-118](../04-prototipo/wireframes/tutor/118-sec-list-minhas-denuncias.png) |
| Tabelas do banco | `reports`, `report_evidence`, `user_blocks` |
| Como se prova | Registrar uma denúncia e conferir, na conta denunciada, que não houve nenhum aviso. |

### RF-52 · Bloqueio de usuário

O sistema deve permitir o bloqueio de usuários com denúncias graves ou reincidentes. Conta bloqueada não envia mensagens nem recebe solicitações, e o CPF fica impedido de novo cadastro.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · reunião 01 com Matheus (a validar) |
| Épico | Conformidade |
| Casos de uso | [UC-17](../05-modelagem/casos-de-uso.md#uc-17--moderar-denúncias-selos-e-disputas) |
| Histórias | [US-128](../03-requisitos/historias-de-usuario.md#us-128--manter-fora-quem-coloca-animais-em-risco), [US-129](../03-requisitos/historias-de-usuario.md#us-129--saber-o-que-acontece-com-meus-serviços-em-andamento) |
| Telas | [T-PUB-15](../04-prototipo/wireframes/pub/15-blk05-cpf-impedido-no-cadastro.png), [T-TUT-112](../04-prototipo/wireframes/tutor/112-blk01-aviso-cuidador-bloqueado.png), [T-TUT-113](../04-prototipo/wireframes/tutor/113-blk02-encaminhamento-e-reembolso.png), [T-TUT-114](../04-prototipo/wireframes/tutor/114-blk03-conta-bloqueada.png), [T-TUT-115](../04-prototipo/wireframes/tutor/115-blk04-mensagem-bloqueada.png), [T-CUI-08](../04-prototipo/wireframes/cuidador/08-ch-c02-chat-tutor-banido-excecao.png) |
| Tabelas do banco | `account_blocks`, `banned_cpfs`, `reports` |
| Como se prova | Bloquear uma conta e conferir que ela não envia mensagens, não recebe solicitações e que o CPF não permite novo cadastro. |

### RF-53 · Proteção de dados sensíveis

Dados sensíveis — CPF, endereço exato e histórico de conversas — devem ser armazenados de forma criptografada. O endereço exato do tutor só é exibido ao cuidador após a confirmação do serviço.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | PM Canvas (Milestone 1) · LGPD (Lei nº 13.709/2018) · reforçado na reunião 01 |
| Épico | Conformidade |
| Casos de uso | [UC-08](../05-modelagem/casos-de-uso.md#uc-08--assinar-termos-de-responsabilidade) |
| Histórias | [US-130](../03-requisitos/historias-de-usuario.md#us-130--revelar-meu-endereço-só-a-quem-vai-buscar-meu-pet), [US-131](../03-requisitos/historias-de-usuario.md#us-131--consultar-quem-acessou-meus-dados) |
| Telas | [T-TUT-14](../04-prototipo/wireframes/tutor/14-t-acessos-quem-acessou-meu-endereco.png), [T-TUT-109](../04-prototipo/wireframes/tutor/109-sec-addr01-perfil-tutor-endereco-oculto.png), [T-TUT-110](../04-prototipo/wireframes/tutor/110-sec-addr-exc-excecao-endereco-oculto.png), [T-TUT-111](../04-prototipo/wireframes/tutor/111-sec-addr02-endereco-liberado-log.png) |
| Tabelas do banco | `user_addresses`, `address_access_logs`, `messages`, `users` |
| Como se prova | Abrir o perfil de um tutor com conta sem serviço confirmado e conferir que só aparece a região aproximada. |

### RF-54 · Forma de pagamento do tutor

O tutor deve poder cadastrar e gerenciar formas de pagamento (cartão ou Pix) por meio da API de pagamento integrada. Os dados completos do cartão não são armazenados pela plataforma, apenas o token retornado pelo provedor.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | GitLab (Milestone 2) · decisão do grupo — a validar com Matheus |
| Épico | Pagamentos |
| Casos de uso | [UC-09](../05-modelagem/casos-de-uso.md#uc-09--cadastrar-forma-de-pagamento) |
| Histórias | [US-031](../03-requisitos/historias-de-usuario.md#us-031--cadastrar-minha-forma-de-pagamento), [US-032](../03-requisitos/historias-de-usuario.md#us-032--trocar-a-forma-de-pagamento-padrão) |
| Telas | [T-TUT-12](../04-prototipo/wireframes/tutor/12-t-pag-saved-meus-dados-de-pagamento.png), [T-TUT-13](../04-prototipo/wireframes/tutor/13-t-pag-add-cadastrar-forma-de-pagamento.png) |
| Tabelas do banco | Nenhuma no banco v5 (pendência P1) |
| Como se prova | Cadastrar um cartão e conferir que a plataforma exibe apenas os últimos dígitos e a bandeira, sem o número completo em nenhuma tela ou registro. |

### RF-55 · Pagamento do serviço

O pagamento do serviço deve ser realizado pelo tutor na plataforma após a confirmação, por meio da API de pagamento. O valor fica retido até a conclusão do serviço e o status do pagamento é exibido às duas partes.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `L`) |
| Origem | GitLab (Milestone 2) · decisão do grupo — a validar com Matheus |
| Épico | Pagamentos |
| Casos de uso | [UC-10](../05-modelagem/casos-de-uso.md#uc-10--pagar-serviço-confirmado) |
| Histórias | [US-056](../03-requisitos/historias-de-usuario.md#us-056--pagar-o-serviço-pela-plataforma), [US-057](../03-requisitos/historias-de-usuario.md#us-057--saber-que-o-valor-está-garantido-antes-de-receber-o-pet) |
| Telas | [T-TUT-81](../04-prototipo/wireframes/tutor/81-pay01-pagamento-do-servico.png), [T-TUT-82](../04-prototipo/wireframes/tutor/82-sv11t-tutor-pagamento-recusado.png), [T-TUT-83](../04-prototipo/wireframes/tutor/83-sv12t-tutor-pago-em-retencao.png), [T-TUT-101](../04-prototipo/wireframes/tutor/101-pay-pix-pagamento-via-pix.png), [T-CUI-38](../04-prototipo/wireframes/cuidador/38-sv12c-cuidador-pago-valor-garantido.png) |
| Tabelas do banco | Nenhuma no banco v5 (pendência P1) |
| Como se prova | Confirmar um serviço, efetuar o pagamento e verificar que o status muda para “Pago — em retenção” para as duas partes, sem repasse antes da conclusão. |

### RF-56 · Repasse ao cuidador

Após a conclusão do serviço, a plataforma deve solicitar à API de pagamento o repasse do valor retido ao cuidador, descontando eventuais taxas. O repasse não ocorre enquanto houver disputa aberta sobre o serviço.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `L`) |
| Origem | GitLab (Milestone 2) · decisão do grupo — a validar com Matheus |
| Épico | Pagamentos |
| Casos de uso | [UC-11](../05-modelagem/casos-de-uso.md#uc-11--liquidar-e-repassar-ao-cuidador) |
| Histórias | [US-058](../03-requisitos/historias-de-usuario.md#us-058--receber-o-repasse-ao-concluir-o-serviço), [US-059](../03-requisitos/historias-de-usuario.md#us-059--entender-quanto-foi-descontado-do-meu-valor) |
| Telas | [T-CUI-42](../04-prototipo/wireframes/cuidador/42-sv15c-cuidador-concluido-repasse-solicitado.png), [T-CUI-46](../04-prototipo/wireframes/cuidador/46-sv16c-cuidador-repasse-concluido.png), [T-CUI-47](../04-prototipo/wireframes/cuidador/47-sv17c-cuidador-repasse-suspenso-disputa.png), [T-CUI-54](../04-prototipo/wireframes/cuidador/54-sv24c-cuidador-detalhe-do-repasse.png) |
| Tabelas do banco | Nenhuma no banco v5 (pendência P1) |
| Como se prova | Concluir um serviço e conferir que o repasse é solicitado; abrir uma disputa em outro serviço e verificar que o repasse fica suspenso. |

### RF-57 · Comprovante de transação

A plataforma deve emitir um comprovante para cada transação concluída, contendo serviço, período, valor, taxas, partes envolvidas e identificador da transação na API de pagamento. O comprovante fica disponível às duas partes.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `M`) |
| Origem | GitLab (Milestone 2) · decisão do grupo — a validar com Matheus |
| Épico | Pagamentos |
| Casos de uso | [UC-10](../05-modelagem/casos-de-uso.md#uc-10--pagar-serviço-confirmado) |
| Histórias | [US-060](../03-requisitos/historias-de-usuario.md#us-060--acessar-o-comprovante-da-transação), [US-061](../03-requisitos/historias-de-usuario.md#us-061--compartilhar-o-comprovante) |
| Telas | [T-TUT-83](../04-prototipo/wireframes/tutor/83-sv12t-tutor-pago-em-retencao.png), [T-TUT-97](../04-prototipo/wireframes/tutor/97-sv24t-tutor-comprovante-pago.png), [T-TUT-98](../04-prototipo/wireframes/tutor/98-sv26t-tutor-comprovante-estornado.png), [T-TUT-99](../04-prototipo/wireframes/tutor/99-comp-pdf-comprovante-gerado-pdf.png), [T-CUI-54](../04-prototipo/wireframes/cuidador/54-sv24c-cuidador-detalhe-do-repasse.png) |
| Tabelas do banco | Nenhuma no banco v5 (pendência P1) |
| Como se prova | Concluir um pagamento e conferir que o comprovante traz todos os campos e o mesmo identificador retornado pelo provedor. |

### RF-58 · Estorno

O sistema deve permitir o estorno do valor retido quando o serviço for cancelado antes da execução, conforme a política de cancelamento definida com o cliente. O estorno é solicitado à API de pagamento e seu status é exibido ao tutor.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `L`) |
| Origem | GitLab (Milestone 2) · decisão do grupo — política de prazos a definir com Matheus |
| Épico | Pagamentos |
| Casos de uso | [UC-10](../05-modelagem/casos-de-uso.md#uc-10--pagar-serviço-confirmado) |
| Histórias | [US-062](../03-requisitos/historias-de-usuario.md#us-062--receber-o-estorno-do-serviço-cancelado), [US-063](../03-requisitos/historias-de-usuario.md#us-063--acompanhar-até-o-dinheiro-voltar) |
| Telas | [T-TUT-95](../04-prototipo/wireframes/tutor/95-sv21t-tutor-cancelado-estorno-em-andamento.png), [T-TUT-96](../04-prototipo/wireframes/tutor/96-sv22t-tutor-estornado.png), [T-TUT-98](../04-prototipo/wireframes/tutor/98-sv26t-tutor-comprovante-estornado.png), [T-TUT-113](../04-prototipo/wireframes/tutor/113-blk02-encaminhamento-e-reembolso.png), [T-CUI-53](../04-prototipo/wireframes/cuidador/53-sv22c-cuidador-cancelado-e-estornado.png) |
| Tabelas do banco | Nenhuma no banco v5 (pendência P1) |
| Como se prova | Cancelar um serviço pago antes da execução e acompanhar o estorno até o status final retornado pelo provedor. |

### RF-59 · Cobrança extra

A plataforma deve permitir o registro de cobranças extras após o serviço — dano, sujeira ou atraso —, com descrição e valor, sujeitas ao aceite do tutor. Sem aceite, a cobrança não é processada e vira uma disputa.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `L`) |
| Origem | GitLab (Milestone 2) · decisão do grupo — a validar com Matheus |
| Épico | Pagamentos |
| Casos de uso | [UC-10](../05-modelagem/casos-de-uso.md#uc-10--pagar-serviço-confirmado) |
| Histórias | [US-064](../03-requisitos/historias-de-usuario.md#us-064--cobrar-por-um-dano-causado-durante-a-hospedagem), [US-065](../03-requisitos/historias-de-usuario.md#us-065--contestar-uma-cobrança-que-considero-indevida) |
| Telas | [T-TUT-91](../04-prototipo/wireframes/tutor/91-sv18t-tutor-cobranca-extra-decidir.png), [T-TUT-92](../04-prototipo/wireframes/tutor/92-sv19t-tutor-cobranca-extra-aceita.png), [T-TUT-93](../04-prototipo/wireframes/tutor/93-cob02-recusar-cobranca-com-motivo.png), [T-TUT-94](../04-prototipo/wireframes/tutor/94-sv20t-tutor-cobranca-recusada-disputa.png), [T-CUI-48](../04-prototipo/wireframes/cuidador/48-cob01-registrar-cobranca-extra.png), [T-CUI-49](../04-prototipo/wireframes/cuidador/49-sv18c-cuidador-cobranca-extra-enviada.png), [T-CUI-50](../04-prototipo/wireframes/cuidador/50-sv19c-cuidador-cobranca-aceita.png), [T-CUI-51](../04-prototipo/wireframes/cuidador/51-sv20c-cuidador-cobranca-recusada-disputa.png) |
| Tabelas do banco | Nenhuma no banco v5 (pendência P1) |
| Como se prova | Registrar uma cobrança extra, recusá-la como tutor e conferir que ela não é processada e que a disputa é aberta. |

### RF-60 · Histórico financeiro

O usuário deve poder consultar o histórico financeiro dos seus serviços — valores pagos ou recebidos, taxas, status e datas. O histórico é filtrável por período e não pode ser editado.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Importante (`P2`, tamanho `M`) |
| Origem | GitLab (Milestone 2) · decisão do grupo — a validar com Matheus |
| Épico | Pagamentos |
| Casos de uso | [UC-10](../05-modelagem/casos-de-uso.md#uc-10--pagar-serviço-confirmado) |
| Histórias | [US-066](../03-requisitos/historias-de-usuario.md#us-066--consultar-meu-histórico-financeiro), [US-067](../03-requisitos/historias-de-usuario.md#us-067--exportar-meu-histórico-financeiro) |
| Telas | [T-CUI-26](../04-prototipo/wireframes/cuidador/26-fin01-historico-financeiro.png), [T-CUI-27](../04-prototipo/wireframes/cuidador/27-fin02-exportar-periodo.png), [T-CUI-28](../04-prototipo/wireframes/cuidador/28-fin03-arquivo-exportado.png) |
| Tabelas do banco | Nenhuma no banco v5 (pendência P1) |
| Como se prova | Realizar dois pagamentos e conferir que ambos aparecem no histórico com valores e status corretos, sem possibilidade de edição. |

### RF-61 · Dados de recebimento

O cuidador deve poder cadastrar os dados de recebimento (chave Pix ou conta bancária) exigidos pela API de pagamento. Sem dados de recebimento válidos, o cuidador não pode ter solicitações confirmadas.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Funcional · Essencial (`P1`, tamanho `M`) |
| Origem | GitLab (Milestone 2) · decisão do grupo — a validar com Matheus |
| Épico | Pagamentos |
| Casos de uso | [UC-11](../05-modelagem/casos-de-uso.md#uc-11--liquidar-e-repassar-ao-cuidador) |
| Histórias | [US-033](../03-requisitos/historias-de-usuario.md#us-033--cadastrar-meus-dados-de-recebimento), [US-034](../03-requisitos/historias-de-usuario.md#us-034--corrigir-meus-dados-de-recebimento) |
| Telas | [T-CUI-17](../04-prototipo/wireframes/cuidador/17-co06-dados-de-recebimento.png) |
| Tabelas do banco | Nenhuma no banco v5 (pendência P1) |
| Como se prova | Tentar confirmar um serviço com um cuidador sem dados de recebimento e conferir que o sistema bloqueia, indicando o que falta. |

## Regras de negócio

Numeração original do PM Canvas, que tem saltos (RN02, RN04 a RN08 e RN11).

| ID | Regra | Requisitos | Onde o banco garante |
|:---|:---|:---|:---|
| **RN02** | **Aceite do termo de responsabilidade.** Para formalizar o serviço, tutor e cuidador precisam aceitar o termo (incidentes, danos ou fuga) antes da confirmação. | RF-40, RF-41 | service_term_acceptances (imutável por trigger) |
| **RN04** | **Restrição de capacidade e saúde.** Só é possível solicitar o serviço se o pet for 100% compatível com os filtros do cuidador (espécie, porte, medicação, quantidade de animais). | RF-22, RF-27, RF-38 | caregiver_species, caregiver_sizes, caregiver_profiles, compat_block_attempts |
| **RN05** | **Política de banimento.** Usuários (CPF) com denúncias graves ou avaliações recorrentes de inadimplência ou maus-tratos são bloqueados. | RF-07, RF-52 | reports, account_blocks, banned_cpfs |
| **RN06** | **Selo de profissional capacitado.** Cuidadores com formação técnica comprovada (ex.: Medicina Veterinária) recebem um selo, visível na busca. | RF-28, RF-29 | badge_requests |
| **RN07** | **Fluxos de conta separados.** Quem se cadastra como cuidador não solicita serviço pelo mesmo cadastro; para deixar o próprio pet com alguém, precisa de uma conta de Tutor à parte. | RF-02 | user_roles, users.active_role (ver pendência P2) |
| **RN08** | **CPF obrigatório.** O cadastro exige CPF, para dificultar que um usuário banido volte com outra conta. | RF-07 | users.cpf_hash (único), banned_cpf_attempts |
| **RN11** | **Reputação do tutor.** Avaliação baixa recorrente do tutor pode levar cuidadores a recusarem os pedidos dele, sem bloqueio automático. O bloqueio automático é só o da RN05. | RF-44, RF-45 | tutor_reviews, tutor_review_tags |
