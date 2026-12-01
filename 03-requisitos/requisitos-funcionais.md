# Requisitos Funcionais e Regras de Negócio — Wagtail

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2.

A especificação segue a norma **IEEE Std-830-1998** (ver [caracteristicas-requisitos.md](caracteristicas-requisitos.md)) e está alinhada ao protótipo final **`ML3 - FLUXO - SD`** (159 telas) e ao banco [schema.sql](../06-banco-de-dados/schema.sql) (54 tabelas e 21 triggers).

> **Mudança de escopo (remoção do fluxo de pagamentos no app):** O backlog inicial do Milestone 1 previa 67 requisitos (incluindo o épico de Pagamentos: `RF-54` Forma de pagamento do tutor, `RF-55` Pagamento do serviço, `RF-56` Repasse ao cuidador, `RF-57` Comprovante, `RF-58` Estorno, `RF-59` Cobrança extra, `RF-60` Histórico financeiro e `RF-61` Dados de recebimento). Por decisão de produto (ver [ADR 0001](../adr/0001-remocao-pagamentos-no-aplicativo.md)), o processamento financeiro dentro do aplicativo foi **removido**: o valor de referência é exibido no resumo e o pagamento passa a ser combinado diretamente no chat entre tutor e cuidador.

---

## 1. Requisitos Funcionais Ativos (`RF-01` a `RF-53`)

| ID | Área / Épico | Nome e descrição | Caso de uso | Prioridade |
|---|---|---|---|---|
| **RF-01** | Conta e Acesso | **Criar conta:** permitir cadastro com nome, e-mail/telefone, senha e aceite dos termos de uso vigentes (`user_term_acceptances`). | — *(Telas `A01`–`A08`)* | Essencial |
| **RF-02** | Conta e Acesso | **Papéis de Tutor e Cuidador:** permitir escolher o papel inicial no cadastro e habilitar/alternar entre os papéis `tutor` e `caregiver` na mesma conta (`user_roles`, `users.active_role`), mantendo fluxos separados. | `UC05` (perfil cuidador) | Essencial |
| **RF-03** | Conta e Acesso | **Login:** autenticar usuário com e-mail ou telefone e senha, mantendo sessões rastreáveis (`user_sessions`). | — *(Tela `A09`)* | Essencial |
| **RF-04** | Conta e Acesso | **Recuperação e alteração de senha:** permitir redefinição de senha via código/link temporário de uso único enviado por e-mail ou SMS (`verification_codes`). | — *(Telas `A10`–`A13`, `T_SENHA1/2`)* | Essencial |
| **RF-05** | Conta e Acesso | **Logout e gestão de sessões:** permitir sair da conta, consultar aparelhos conectados e revogar sessões ativas. | — *(Telas `T_DEV1/2`, `T_SAIR`)* | Essencial |
| **RF-06** | Conta e Acesso | **Boas-vindas e onboarding:** apresentar telas introdutórias explicando os papéis de Tutor e Cuidador antes do cadastro. | — *(Telas `A01`–`A04`)* | Importante |
| **RF-07** | Conta e Acesso | **Validação e unicidade de CPF:** exigir CPF válido e único no cadastro (armazenado criptografado e por `cpf_hash`), impedindo reingresso de CPFs banidos (`banned_cpfs`). | — *(Telas `A06`, `BLK05`)* | Essencial |
| **RF-08 / RF-09** | Conta e Acesso | **Gestão de conta e exclusão LGPD:** permitir visualizar/editar dados pessoais, foto/avatar e solicitar exclusão da conta e dos dados pessoais (`data_deletion_requests`). | — *(Telas `T_CONTA`, `T_EXCL1/2`)* | Importante |
| **RF-10 / RF-11 / RF-13** | Localização | **Localização e endereço de referência:** cadastrar endereço de referência com coordenadas (`user_addresses`), buscar por posição atual (GPS) ou referência escolhida e manter o endereço exato oculto até confirmação do serviço. | `UC02` | Essencial |
| **RF-14** | Meus Pets | **Cadastrar pet:** registrar pet em fluxo guiado de 7 passos (foto, nome, nascimento exato/estimado, espécie, raça, porte, temperamento, alergias e medicações). | `UC01` | Essencial |
| **RF-15** | Meus Pets | **Listar pets:** exibir os pets cadastrados pelo tutor em grade com resumo de espécie, idade e alertas médicos. | `UC01` | Essencial |
| **RF-16** | Meus Pets | **Detalhes do pet:** apresentar ficha completa com temperamento, alergias e necessidades médicas. | `UC01` | Essencial |
| **RF-17** | Meus Pets | **Editar pet:** atualizar dados do pet e emitir aviso automático no chat caso haja serviço ativo. | `UC01` | Importante |
| **RF-18** | Meus Pets | **Remover pet:** permitir exclusão lógica (`deleted_at`), bloqueando remoção enquanto houver serviço pendente, aceito, confirmado ou em andamento. | `UC01` | Importante |
| **RF-19** | Meus Pets | **Declarar óbito (memorial):** registrar falecimento do pet (`deceased_at`), preservando seu histórico em modo memorial. | `UC01` | Desejável |
| **RF-20 a RF-23** | Descoberta | **Busca geolocalizada e compatibilidade:** buscar cuidadores ativos por proximidade (`latitude`/`longitude` e raio em km), filtrando por serviço, período, espécie, porte, medicação e capacidade, com opção de alerta de busca (`search_alerts`). | `UC02` | Essencial |
| **RF-24** | Descoberta | **Perfil público do cuidador:** exibir apresentação, serviços, preços de referência, disponibilidade, restrições de aceite, localização aproximada, selo e avaliações. | `UC02` | Essencial |
| **RF-25** | Oferta de Serviço | **Valor de referência do serviço:** permitir ao cuidador definir preço em centavos e unidade (`hour`/`day`) por modalidade (`caregiver_services`). | `UC05` | Essencial |
| **RF-26** | Oferta de Serviço | **Agenda semanal:** configurar dias da semana e faixas horárias recorrentes de atendimento (`caregiver_weekly_availability`). | `UC05` | Essencial |
| **RF-27** | Oferta de Serviço | **Filtros de aceite do cuidador:** configurar portes aceitos (`caregiver_sizes`), aceite de pets medicados e quantidade máxima de pets simultâneos. | `UC05` | Essencial |
| **RF-28** | Confiança | **Solicitar selo profissional:** enviar comprovante de capacitação (`badge_requests`) e acompanhar análise (`under_review`, `approved`, `rejected` com motivo detalhado). | `UC05` | Importante |
| **RF-29** | Confiança | **Exibir selo profissional:** destacar cuidadores com selo aprovado nos resultados da busca e no perfil, com explicação do significado do selo. | `UC02`, `UC05` | Importante |
| **RF-30** | Oferta de Serviço | **Editar e pausar perfil:** atualizar biografia/configurações e pausar temporariamente o recebimento de novos pedidos (`is_active`, `pause_ends_at`). | `UC05` | Importante |
| **RF-31** | Oferta de Serviço | **Espécies atendidas:** definir quais espécies o cuidador aceita e descrever experiência específica (`caregiver_species`). | `UC02`, `UC05` | Essencial |
| **RF-32** | Oferta de Serviço | **Granularidade e bloqueios de agenda:** definir granularidade (`hour`, `day`, `week`), mínimo de unidades e bloqueios pontuais de indisponibilidade (`caregiver_unavailability`). | `UC05` | Importante |
| **RF-33 / RF-34** | Oferta de Serviço | **Tipos de serviço e busca/entrega:** oferecer hospedagem, passeio e visita (`service_types`) e indicar disponibilidade de busca e entrega do pet (`offers_pickup_delivery`, `pickup_mode`). | `UC02`, `UC05` | Essencial |
| **RF-35** | Negociação | **Chat interno em tempo real:** trocar mensagens de texto criptografadas e fotos (`conversations`, `messages`) com histórico, tratamento de falha offline e sem expor telefone pessoal. | `UC03` | Essencial |
| **RF-36** | Negociação | **Solicitação formal de serviço:** montar, revisar e enviar proposta de serviço vinculada ao chat com pet(s), período, serviço, busca/entrega e valor estimado (`services`, `service_pets`). | `UC03` | Essencial |
| **RF-37** | Negociação | **Aceite ou recusa da solicitação:** permitir ao cuidador aceitar o pedido ou recusar informando motivo (`schedule_full`, `pet_incompatible`, `other`). | `UC06` | Essencial |
| **RF-38** | Negociação | **Bloqueio de incompatibilidade:** impedir envio de solicitação quando o pet violar restrições do cuidador, explicando o motivo e registrando em `compat_block_attempts`. | `UC03` | Essencial |
| **RF-39** | Negociação | **Cancelamento de solicitação:** permitir cancelar pedido informando origem e motivo (`cancellation_origin`, `cancellation_reason_code`). | `UC03` | Essencial |
| **RF-40 a RF-42** | Conformidade | **Termos de responsabilidade e confirmação:** exigir leitura completa (`read_completed_at`) e aceite imutável do termo de serviço vigente por tutor e cuidador (`service_term_acceptances`) antes de confirmar o serviço (`confirmed`) e exibir a tela de confirmação (com orientação de combinar o pagamento direto no chat). | `UC08` | Essencial |
| **RF-43** | Avaliação | **Avaliar cuidador:** permitir ao tutor avaliar o serviço concluído com nota de 1 a 5, marcadores positivos (`caregiver_highlight`) e comentário (`caregiver_reviews`). | `UC04` | Essencial |
| **RF-44 / RF-45** | Avaliação | **Avaliar tutor e pet com categorias:** permitir ao cuidador avaliar o tutor (`tutor_reviews` + tags `tutor_issue`, exigindo texto quando `requires_text = 1`) e cada pet atendido (`pet_reviews` + tags `pet_behavior`). | `UC07` | Essencial |
| **RF-46** | Avaliação | **Reputação do cuidador:** consolidar e exibir média de avaliações, total de serviços e histórico de comentários no perfil público. | `UC04` | Importante |
| **RF-47** | Acompanhamento | **Retorno sobre o pet:** permitir ao cuidador enviar relatório de alimentação, comportamento, medicação e foto (`service_pet_reports`). | `UC06` | Importante |
| **RF-48 / RF-49** | Experiência | **Tela inicial do Tutor e Agenda do Cuidador:** apresentar painel do tutor com busca rápida/favoritos/serviço em andamento e agenda do cuidador por dia, mês e ano. | `UC05`, `UC06` | Essencial |
| **RF-50** | Acompanhamento | **Notificações e preferências:** entregar notificações de eventos de serviço/chat (`notifications`, `push_devices`) e permitir configurar preferências sem desabilitar alertas essenciais (`notification_preferences`). | — *(Telas `T_NOTIF*`, `C_NOTIF`)* | Importante |
| **RF-51** | Confiança | **Denúncia de usuário:** registrar denúncia com motivo, descrição, evidências (mensagens/arquivos) e protocolo único (`reports`, `report_evidence`), além de abertura de disputas (`disputes`). | — *(Telas `SEC01`–`SEC04`)* | Essencial |
| **RF-52** | Confiança | **Bloqueio e banimento:** permitir bloqueio direto entre usuários (`user_blocks`), bloqueio administrativo de conta (`account_blocks`) e banimento de CPF com registro de tentativas (`banned_cpfs`, `banned_cpf_attempts`). | — *(Telas `BLK01`–`BLK05`)* | Essencial |
| **RF-53** | Conformidade | **Proteção de dados sensíveis (LGPD):** manter CPF, endereço exato e corpo de mensagens criptografados; ocultar endereço até confirmação e gravar log imutável de cada consulta (`address_access_logs`). | — *(Telas `T_ACESSOS`, `SEC_ADDR*`)* | Essencial |

---

## 2. Regras de Negócio (`RN-01` a `RN-10`)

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

* [Requisitos Não Funcionais](requisitos-nao-funcionais.md)
* [Histórias de Usuário](historias-de-usuario.md)
* [Backlog Priorizado](backlog.md)
* [Restrições OCL](../05-modelagem/ocl/README.md)
* [Matriz de Rastreabilidade](../07-rastreabilidade/matriz.md)
