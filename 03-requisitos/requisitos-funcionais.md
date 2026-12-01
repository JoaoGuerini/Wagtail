# Requisitos Funcionais (RF-01 a RF-61) e Regras de Negócio

O catálogo completo do **Wagtail** reúne **61 Requisitos Funcionais** (`RF-01` a `RF-61`) elicita­dos na **Milestone 1** (ver [Catálogo de Tickets](../02-processo/tickets.md)). Após a [ADR 0001](../adr/0001-remocao-pagamentos-no-aplicativo.md) (remoção dos pagamentos dentro do aplicativo) e a [ADR 0002](../adr/0002-conta-unica-com-multiplos-papeis.md) (conta única multi-perfil), a distribuição vigente na **Milestone 3** é:

* **52 RF ativos sem alteração estrutural** (`RF-01` a `RF-33`, `RF-35` a `RF-53`) — sendo `RF-02` evoluído conceitualmente para conta única multi-perfil (`user_roles`).
* **1 RF adaptado (`RF-34`):** taxa de busca/entrega mantida apenas como referência combinada fora do app.
* **8 RF removidos do escopo na Milestone 3 (`RF-54` a `RF-61`):** funcionalidades de pagamento, repasse, comprovante, estorno, cobrança extra, histórico financeiro e dados de recebimento.

> A cobertura completa entre requisitos, histórias (`US-001` a `US-135`), protótipos (`PT-01` a `PT-16` / `TP-001` a `TP-080`), casos de uso (`UC01` a `UC08`) e tabelas de `schema.sql` está consolidada na [Matriz de Rastreabilidade](../07-rastreabilidade/matriz.md).

---

## Requisitos Funcionais Ativos (`RF-01` a `RF-53`)

### Épico 1 · Conta e Acesso (`RF-01` a `RF-13`)

| ID | Nome (Ticket) | Descrição no Escopo Wagtail | Prio. | Tam. | Resp. | US | Protótipo (`TP`) | Casos de Uso / Banco |
|:---|:---|:---|:---|:---:|:---|:---|:---|:---|
| **RF-01** | Criação de conta | Permitir cadastro de conta com nome, telefone, e-mail, senha e aceite dos termos da plataforma, permitindo corrigir dados sem recomeçar do zero. | P1 (Essencial) | M | Amara | `US-001`, `US-002` | `TP-003`, `TP-004` (`PT-01`) | `users`, `user_sessions` |
| **RF-02** | Tipo de conta no cadastro | Permitir escolher o perfil inicial já no cadastro; pela `ADR 0002`, evoluiu para conta única com habilitação dos papéis `tutor` e `caregiver` (`user_roles`). | P1 (Essencial) | M | Amara | `US-003`, `US-004` | `TP-002` (`PT-01`) | `user_roles` (`ADR 0002`) |
| **RF-03** | Login | Autenticar usuário por telefone ou e-mail e senha com criação de sessão e tratamento de credenciais inválidas ou conta bloqueada. | P1 (Essencial) | P | Amara | `US-005`, `US-006` | `TP-005` (`PT-01`) | `user_sessions`, `login_attempts` |
| **RF-04** | Recuperação de senha | Solicitar redefinição de senha via código/link de verificação e informar que o pedido de recuperação foi enviado. | P2 (Importante) | M | Amara | `US-007`, `US-008` | `TP-006`, `TP-007`, `TP-008` (`PT-02`) | `password_resets` |
| **RF-05** | Logout | Encerrar a sessão atual ou revogar todas as sessões ativas em múltiplos aparelhos conectados. | P3 (Desejável) | P | Amara | `US-009`, `US-010` | `TP-009`, `TP-010` (`PT-02`) | `user_sessions` |
| **RF-06** | Tela de boas-vindas | Apresentar carrossel explicativo da plataforma antes do cadastro com opção de pular diretamente para entrada/cadastro. | P3 (Desejável) | P | Amara | `US-011`, `US-012` | `TP-001` (`PT-01`) | Onboarding (`01`) |
| **RF-07** | CPF no cadastro | Validar CPF único (`users.cpf_hash`) e barrar automaticamente novo cadastro vinculado a CPF banido (`banned_cpfs`). | P1 (Essencial) | M | Amara | `US-013`, `US-014` | `TP-003`, `TP-004` (`PT-01`) | `banned_cpfs`, `banned_cpf_attempts` |
| **RF-08** | Visualização dos dados da conta | Exibir os dados cadastrais do usuário e confirmar quais papéis (`tutor`/`caregiver`) estão habilitados na conta. | P2 (Importante) | P | Mariana | `US-104`, `US-105` | `TP-061` (`PT-13`) | `users`, `user_roles` |
| **RF-09** | Edição dos dados da conta | Permitir atualizar nome, telefone e e-mail com validação de unicidade antes de concluir a alteração. | P2 (Importante) | P | Mariana | `US-106`, `US-107` | `TP-062` (`PT-13`) | `users` |
| **RF-10** | Foto de perfil | Permitir enviar, substituir ou remover a foto/avatar de identificação do usuário. | P3 (Desejável) | P | Mariana | `US-108`, `US-109` | `TP-063` (`PT-13`) | `users.avatar_url` |
| **RF-11** | Troca de senha | Permitir alterar a senha dentro da área logada mediante senha atual e validação de força da nova senha. | P2 (Importante) | P | Mariana | `US-110`, `US-111` | `TP-064` (`PT-13`) | `users.password_hash` |
| **RF-12** | Exclusão de conta | Permitir encerrar a conta informando previamente impactos em solicitações/histórico e registrando pedido formal LGPD. | P2 (Importante) | M | Mariana | `US-112`, `US-113` | `TP-065` (`PT-13`) | `data_deletion_requests` |
| **RF-13** | Endereço de referência | Cadastrar e atualizar endereço de referência com coordenadas para busca por proximidade mantendo o endereço exato protegido. | P2 (Importante) | M | Mariana | `US-114`, `US-115` | `TP-066`, `TP-070` (`PT-14`) | `UC02` · `user_addresses` |

### Épico 2 · Meus Pets (`RF-14` a `RF-19`)

| ID | Nome (Ticket) | Descrição no Escopo Wagtail | Prio. | Tam. | Resp. | US | Protótipo (`TP`) | Casos de Uso / Banco |
|:---|:---|:---|:---|:---:|:---|:---|:---|:---|
| **RF-14** | Cadastro de pet | Fluxo em 7 passos: foto/nome, idade, espécie, raça, porte, temperamento, alergias, medicações, vacinação e revisão final. | P1 (Essencial) | M | João G. | `US-070`, `US-071` | `TP-041` a `TP-045` (`PT-09`) | `UC01` · `pets`, `pet_allergies`, `pet_medications` |
| **RF-15** | Listagem de pets | Exibir grade/lista com resumo visual dos pets do tutor para identificação rápida no card. | P2 (Importante) | P | João G. | `US-072`, `US-073` | `TP-046` (`PT-10`) | `pets` |
| **RF-16** | Detalhes do pet | Exibir ficha completa do pet destacando alergias, cuidados médicos e temperamento sem perder o contexto. | P2 (Importante) | P | João G. | `US-074`, `US-075` | `TP-047` (`PT-10`) | `pets`, `pet_vaccinations` |
| **RF-17** | Edição de pet | Atualizar dados clínicos, comportamentais e foto do pet registrando timestamp da última alteração. | P2 (Importante) | P | João G. | `US-076`, `US-077` | `TP-048` (`PT-10`) | `pets.updated_at` |
| **RF-18** | Remoção de pet | Excluir cadastro de pet com confirmação explícita quando não houver serviço ativo vinculado. | P2 (Importante) | P | João G. | `US-078`, `US-079` | `TP-049` (`PT-10`) | `pets.status` / remoção lógica |
| **RF-19** | Óbito do pet | Declarar óbito do pet arquivando o perfil (`deceased`) para consulta histórica preservada sem removê-lo abruptamente. | P3 (Desejável) | M | João G. | `US-080`, `US-081` | `TP-050` (`PT-10`) | `pets.deceased_at` |

### Épico 3 · Descoberta (`RF-20` a `RF-24`)

| ID | Nome (Ticket) | Descrição no Escopo Wagtail | Prio. | Tam. | Resp. | US | Protótipo (`TP`) | Casos de Uso / Banco |
|:---|:---|:---|:---|:---:|:---|:---|:---|:---|
| **RF-20** | Busca por período | Buscar cuidadores disponíveis nas datas/horários desejados ou sem data de retorno fechada. | P1 (Essencial) | M | Mariana | `US-116`, `US-117` | `TP-067` (`PT-14`) | `UC02` · `caregiver_availability_days` |
| **RF-21** | Ordenação por proximidade | Ordenar resultados pela distância em km a partir da posição escolhida e permitir definir raio máximo. | P1 (Essencial) | M | Mariana | `US-118`, `US-119` | `TP-068` (`PT-14`) | `UC02` · `user_addresses` |
| **RF-22** | Filtro de compatibilidade | Filtrar automaticamente cuidadores compatíveis com o pet selecionado (espécie, porte, medicação) e explicar quando não houver resultados. | P1 (Essencial) | M | Mariana | `US-120`, `US-121` | `TP-071`, `TP-072` (`PT-15`) | `UC02` · `caregiver_species`, `caregiver_profiles` |
| **RF-23** | Dados do resultado da busca | Exibir card comparativo com foto, nome, bairro/distância, serviços, valor, nota, tempo de resposta e selo. | P2 (Importante) | P | Mariana | `US-122`, `US-123` | `TP-073` (`PT-15`) | `UC02` · `caregiver_profiles` |
| **RF-24** | Perfil público do cuidador | Exibir perfil completo com bio, estrutura física, espécies, restrições, serviços, disponibilidade e avaliações comentadas. | P2 (Importante) | M | Mariana | `US-124`, `US-125` | `TP-074`, `TP-075` (`PT-15`) | `UC02` · `caregiver_profiles`, `reviews` |

### Épicos 4, 5 e 6 · Oferta de Serviço, Confiança e Negociação (`RF-25` a `RF-47`)

| ID | Nome (Ticket) | Épico | Descrição no Escopo Wagtail | Prio. | Tam. | Resp. | US | Protótipo (`TP`) | Casos de Uso / Banco |
|:---|:---|:---|:---|:---|:---:|:---|:---|:---|:---|
| **RF-25** | Valor do serviço | Oferta de Serviço | Definir preço por hora ou diária diferenciado por tipo de serviço ofertado pelo cuidador. | P2 | P | Amara | `US-015`, `US-016` | `TP-011` (`PT-03`) | `UC05` · `caregiver_service_types` |
| **RF-26** | Dias de atendimento | Oferta de Serviço | Publicar dias da semana atendidos com opção de recorrência semanal na agenda do cuidador. | P1 | M | Amara | `US-017`, `US-018` | `TP-012` (`PT-03`) | `UC05` · `caregiver_availability_days` |
| **RF-27** | Filtros de aceite | Oferta de Serviço | Limitar capacidade simultânea de animais e ajustar critérios de aceite (porte, medicação, castração, convivência). | P1 | M | Amara | `US-019`, `US-020` | `TP-015` (`PT-03`) | `UC05` · `caregiver_profiles`, `caregiver_species` |
| **RF-28** | Solicitação do selo | Confiança | Enviar documentação comprobatória para solicitação do selo profissional e acompanhar análise. | P2 | M | Erick | `US-035`, `US-036` | `TP-021`, `TP-022` (`PT-05`) | `UC05` · `badge_requests`, `staff_users` |
| **RF-29** | Exibição do selo | Confiança | Exibir o selo de preparo comprovado nos cards de busca e no perfil público com explicação do significado. | P2 | P | Erick | `US-037`, `US-038` | `TP-023` (`PT-05`) | `UC02` · `caregiver_profiles.has_verified_badge` |
| **RF-30** | Edição do perfil do cuidador | Oferta de Serviço | Editar configurações operacionais do cuidador e desativar/pausar temporariamente o recebimento de pedidos. | P2 | M | Amara | `US-021`, `US-022` | `TP-016` (`PT-04`) | `UC05` · `caregiver_profiles` |
| **RF-31** | Espécies atendidas | Oferta de Serviço | Selecionar espécies atendidas (cão, gato, ave, roedor, réptil, outro) e detalhar experiência com espécies incomuns. | P1 | M | Amara | `US-023`, `US-024` | `TP-014` (`PT-03`) | `UC02`, `UC05` · `caregiver_species` |
| **RF-32** | Granularidade da disponibilidade | Oferta de Serviço | Configurar janelas por hora (passeio/visita), período/semana (hospedagem) e bloqueios pontuais de agenda. | P1 | M | Amara | `US-025`, `US-026` | `TP-013` (`PT-03`) | `UC05` · `caregiver_availability_slots`, `caregiver_blocks` |
| **RF-33** | Tipos de serviço | Negociação | Suportar hospedagem, creche, passeio e visita domiciliar com descrição clara do que cada serviço inclui. | P1 | M | Amara | `US-027`, `US-028` | `TP-017` (`PT-04`) | `UC02`, `UC05` · `service_types` |
| **RF-34** | Taxa de busca e entrega | Pagamentos *(Adaptado — ADR 0001)* | **Adaptado (`ADR 0001`):** manter indicação de disponibilidade e valor de referência para busca/entrega no combinado com opção de o tutor levar o pet, **sem cobrança nem repasse financeiro dentro do app**. | P2 | M | Amara | `US-029`, `US-030` | `TP-018` (`PT-04`) | `UC05` · `caregiver_profiles` / combinado em chat |
| **RF-35** | Chat interno | Negociação | Lista de conversas e chat interno para negociação entre tutor e cuidador sem expor telefone pessoal, com busca em conversas. | P1 | M | Erick | `US-039`, `US-040`, `US-041` | `TP-024`, `TP-025` (`PT-05`) | `UC03` · `chat_conversations`, `messages` |
| **RF-36** | Envio da solicitação | Negociação | Montar, revisar no resumo e enviar solicitação formais de serviço ao cuidador (período, pets, serviço, observações). | P1 | M | Erick | `US-042`, `US-043` | `TP-026`, `TP-027` (`PT-06`) | `UC03` · `services`, `service_pets` |
| **RF-37** | Aceite ou recusa da solicitação | Negociação | Permitir ao cuidador aceitar ou recusar cada solicitação recebida com motivo opcional. | P1 | M | Erick | `US-044`, `US-045` | `TP-029` (`PT-06`) | `UC06` · `services`, `service_status_history` |
| **RF-38** | Indicação de compatibilidade | Negociação | Validar e exibir previamente incompatibilidades do pet com o cuidador, bloqueando envio inválido e explicando o impedimento. | P1 | M | Erick | `US-046`, `US-047` | `TP-028` (`PT-06`) | `UC03` · `compat_block_attempts` |
| **RF-39** | Cancelamento da solicitação | Negociação | Permitir cancelar solicitação enviada ou combinada informando motivo de cancelamento. | P2 | P | Erick | `US-048`, `US-049` | `TP-030` (`PT-06`) | `UC03` · `services.cancellation_reason` |
| **RF-40** | Aceite dos termos | Negociação | Apresentar termos de responsabilidade vinculados ao serviço e manter consulta posterior aos termos aceitos. | P1 | M | Erick | `US-050`, `US-051` | `TP-031`, `TP-032` (`PT-07`) | `UC08` · `terms`, `term_acceptances` |
| **RF-41** | Confirmação do serviço | Negociação | Exigir confirmação bilateral após aceite dos termos (indicando quem falta assinar) antes da transição para `confirmed`. | P1 | M | Erick | `US-052`, `US-053` | `TP-033` (`PT-07`) | `UC08` · `trg_check_service_term_acceptance` |
| **RF-42** | Tela de confirmação | Negociação | Exibir tela de confirmação com dados fechados do combinado (datas, pet, valor acordado, endereço quando liberado) e opção de compartilhar resumo. | P2 | P | Erick | `US-054`, `US-055` | `TP-034`, `TP-035` (`PT-07`) | `UC08` · `services` |
| **RF-43** | Avaliação do cuidador | Confiança | Permitir ao tutor avaliar o cuidador (nota de 1 a 5 e comentário opcional) após conclusão do serviço. | P1 | M | João G. | `US-082`, `US-083` | `TP-051` (`PT-11`) | `UC04` · `caregiver_reviews` / `reviews` |
| **RF-44** | Avaliação do tutor e do pet | Confiança | Permitir ao cuidador avaliar separadamente o tutor e cada pet atendido ao final do serviço. | P1 | M | João G. | `US-084`, `US-085` | `TP-052` (`PT-11`) | `UC07` · `tutor_reviews`, `pet_reviews` |
| **RF-45** | Categorias de avaliação | Confiança | Disponibilizar marcadores/categorias objetivas (múltipla seleção) para sinalizar ocorrências positivas ou problemas. | P2 | P | João G. | `US-086`, `US-087` | `TP-053` (`PT-11`) | `UC07` · `review_tags`, `review_tag_assignments` |
| **RF-46** | Reputação do cuidador | Confiança | Consolidar média, quantidade de avaliações e histórico evolutivo no perfil público do cuidador. | P2 | P | João G. | `US-088`, `US-089` | `TP-054` (`PT-11`) | `UC04` · `caregiver_profiles.rating_avg` |
| **RF-47** | Retorno sobre o pet | Confiança | Permitir ao cuidador registrar atualizações de rotina/bem-estar e enviar fotos do pet durante o atendimento. | P3 | P | João G. | `US-090`, `US-091` | `TP-055` (`PT-11`) | `UC06` · `pet_updates`, `pet_update_photos` |

### Épicos 7 e 8 · Acompanhamento e Conformidade (`RF-48` a `RF-53`)

| ID | Nome (Ticket) | Épico | Descrição no Escopo Wagtail | Prio. | Tam. | Resp. | US | Protótipo (`TP`) | Casos de Uso / Banco |
|:---|:---|:---|:---|:---|:---:|:---|:---|:---|:---|
| **RF-48** | Tela inicial do tutor | Acompanhamento | Exibir atalhos, pets cadastrados e solicitações em andamento priorizando pendências que exigem ação do tutor. | P1 | M | João G. | `US-092`, `US-093` | `TP-056` (`PT-12`) | `services`, `pets` (`T01`) |
| **RF-49** | Agenda do cuidador | Acompanhamento | Exibir agenda diária e navegação entre dias para compromissos confirmados e solicitações do cuidador. | P1 | M | João G. | `US-094`, `US-095` | `TP-057` (`PT-12`) | `UC05` · `services` (`C02`) |
| **RF-50** | Notificações | Acompanhamento | Central de notificações de mudanças de estado e mensagens com preferências configuráveis (resguardadas as essenciais `RN-08`). | P2 | M | João G. | `US-096`, `US-097` | `TP-058` (`PT-12`) | `notifications`, `notification_preferences` |
| **RF-51** | Denúncia de usuário | Conformidade | Permitir denunciar condutas de risco contra animais ou usuários com descrição e anexo de evidências. | P1 | M | Mariana | `US-126`, `US-127` | `TP-076`, `TP-077` (`PT-16`) | `reports`, `report_evidences` |
| **RF-52** | Bloqueio de usuário | Conformidade | Permitir bloquear usuário mantendo-o impedido de novas interações e tratando solicitações em andamento com transparência. | P1 | M | Mariana | `US-128`, `US-129` | `TP-078` (`PT-16`) | `user_blocks`, `banned_cpfs` |
| **RF-53** | Proteção de dados sensíveis | Conformidade | Ocultar endereço exato durante busca/negociação, revelar apenas após confirmação e registrar consultas em log de acesso. | P1 | M | Mariana | `US-130`, `US-131` | `TP-079` (`PT-16`) | `address_access_logs`, `sensitive_data_access_logs` |

---

## Requisitos Funcionais Removidos na Milestone 3 (`RF-54` a `RF-61` — `ADR 0001`)

Mantidos apenas para rastreabilidade dos tickets originais da **Milestone 1** e **Milestone 2**; **não fazem parte** do protótipo final (`ML3 - FLUXO - SD`), dos casos de uso vigentes nem do banco `schema.sql` v5 (`ADR 0001`):

| ID | Nome (Ticket) | Épico | Prio. | Tam. | Resp. | US | Protótipo M2 (`TP`) | Motivo / Decisão |
|:---|:---|:---|:---|:---:|:---|:---|:---|:---|
| ~~**RF-54**~~ | Forma de pagamento do tutor | Pagamentos | P1 | M | Amara | `US-031`, `US-032` | `TP-019` (`PT-04`) | **Removido (`ADR 0001`):** pagamento combinado diretamente no chat. |
| ~~**RF-55**~~ | Pagamento do serviço | Pagamentos | P1 | L | Erick | `US-056`, `US-057` | `TP-036` (`PT-08`) | **Removido (`ADR 0001`):** sem checkout/gateway no app (`UC10` arquivado). |
| ~~**RF-56**~~ | Repasse ao cuidador | Pagamentos | P1 | L | Erick | `US-058`, `US-059` | `TP-038` (`PT-08`) | **Removido (`ADR 0001`):** sem retenção nem repasse bancário (`UC11` arquivado). |
| ~~**RF-57**~~ | Comprovante de transação | Pagamentos | P2 | M | Erick | `US-060`, `US-061` | `TP-037` (`PT-08`) | **Removido (`ADR 0001`):** sem geração de recibo financeiro interno. |
| ~~**RF-58**~~ | Estorno | Pagamentos | P1 | L | Erick | `US-062`, `US-063` | `TP-039` (`PT-08`) | **Removido (`ADR 0001`):** sem política automatizada de estorno no app. |
| ~~**RF-59**~~ | Cobrança extra | Pagamentos | P2 | L | Erick | `US-064`, `US-065` | `TP-040` (`PT-08`) | **Removido (`ADR 0001`):** sem cobrança adicional ou contestação financeira in-app. |
| ~~**RF-60**~~ | Histórico financeiro | Pagamentos | P2 | M | Erick | `US-066`, `US-067` | `TP-037` (`PT-08`) | **Removido (`ADR 0001`):** sem extrato financeiro dentro da plataforma. |
| ~~**RF-61**~~ | Dados de recebimento | Pagamentos | P1 | M | Amara | `US-033`, `US-034` | `TP-020` (`PT-04`) | **Removido (`ADR 0001`):** sem armazenamento de dados bancários/chave Pix no banco. |

---

## Regras de Negócio (`RN-01` a `RN-10`)

| ID | Regra de negócio | Garantia no protótipo / banco |
|---|---|---|
| **RN-01** | **CPF obrigatório e único:** todo usuário precisa informar um CPF válido no cadastro; CPFs presentes em `banned_cpfs` têm novo cadastro bloqueado e a tentativa é registrada em `banned_cpf_attempts`. | `A06`, `BLK05` · `users.cpf_hash` (`UNIQUE`), `banned_cpfs` |
| **RN-02** | **Papéis separados na mesma conta (evolução da antiga RN07):** uma mesma conta pode habilitar os papéis `tutor` e `caregiver` (`user_roles`), mas o perfil de cuidador exige explicitamente o papel `caregiver`. | `A04`, `T_CONTA`, `C04` · `trg_check_caregiver_profile_*` |
| **RN-03** | **Pagamento fora do aplicativo:** o Wagtail exibe valores de referência no resumo do serviço, mas não cobra, não retém nem repassa valores; o pagamento é combinado diretamente no chat entre tutor e cuidador. | `REQ03`, `SV08t`, `SV08c` · sem tabelas financeiras em `schema.sql` |
| **RN-04** | **Compatibilidade obrigatória:** um tutor não pode enviar solicitação para um cuidador cujo perfil não aceite a espécie, o porte ou a necessidade de medicação do pet; tentativas bloqueadas são auditadas em `compat_block_attempts`. | `REQ02`, `REQ02b` · `compat_block_attempts` |
| **RN-05** | **Aceite bilateral e imutável de termos:** o serviço só passa para `confirmed` após leitura completa (`read_completed_at`) e aceite da versão vigente do termo de serviço (`kind = 'service'`) tanto pelo tutor quanto pelo cuidador. | `SV04t`–`SV07t`, `SV05c`–`SV07c` · `trg_check_service_term_acceptance`, `trg_term_acceptances_no_*` |
| **RN-06** | **Selo profissional auditável:** o selo exige envio de documento comprobatório e aprovação pela equipe interna (`staff_users`); em caso de recusa, o motivo detalhado é registrado (`decision_detail`). | `SELO01`–`SELO06`, `SELO_MOTIVO` · `badge_requests` |
| **RN-07** | **Avaliação única e validada:** cada serviço concluído permite no máximo uma avaliação do tutor ao cuidador, uma do cuidador ao tutor e uma do cuidador por pet atendido, sempre com nota de 1 a 5 e marcadores compatíveis com o escopo. | `AV01`–`AV05` · `trg_check_*_review*`, `UNIQUE (service_id)` |
| **RN-08** | **Notificações essenciais obrigatórias:** notificações marcadas com `is_essential = 1` não podem ser desativadas pelo usuário. | `T_NOTIF_ESS` · `trg_guard_essential_notifications_*` |
| **RN-09** | **Exposição controlada de endereço:** o endereço completo permanece oculto durante busca e chat, sendo liberado apenas após confirmação do serviço, com gravação imutável em `address_access_logs`. | `SEC_ADDR01`–`SEC_ADDR02`, `T_ACESSOS` · `trg_address_access_no_*` |
| **RN-10** | **Histórico imutável de serviço e pet:** toda solicitação armazena um snapshot JSON do pet (`service_pets.pet_snapshot`), e toda transição de `services.status` gera registro automático em `service_status_history`. | `trg_services_status_history_insert`, `trg_services_status_history_update` |

## Veja também

* [Catálogo consolidado de tickets (319 itens)](../02-processo/tickets.md)
* [Requisitos Não Funcionais](requisitos-nao-funcionais.md)
* [Histórias de Usuário (US-001 a US-135)](historias-de-usuario.md)
* [Backlog Priorizado](backlog.md)
* [Restrições OCL](../05-modelagem/ocl/README.md)
* [Matriz de Rastreabilidade](../07-rastreabilidade/matriz.md)
