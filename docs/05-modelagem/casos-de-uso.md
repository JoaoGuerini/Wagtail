# Casos de uso

Fábrica de Software I · Milestone 3 (Final) · Modelagem

Catálogo do grupo: UC-01 a UC-08 do PM Canvas, UC-09 a UC-11 de pagamento (fora do banco v5) e UC-12 a UC-17 acrescentados na Milestone 3. Diagramas em [casos-de-uso.svg](casos-de-uso.svg) e nos diagramas por área.

| ID | Caso de uso | Atores | Requisitos | Origem |
|:---|:---|:---|:---|:---|
| [UC-01](#uc-01--cadastrar-pet) | Cadastrar pet | Tutor | RF-14 a RF-19 | Grupo (PM Canvas) |
| [UC-02](#uc-02--buscar-cuidadores) | Buscar cuidadores | Tutor | RF-20 a RF-24 | Grupo (PM Canvas) |
| [UC-03](#uc-03--solicitar-serviço-via-chat) | Solicitar serviço via chat | Tutor | RF-33, RF-35, RF-36, RF-38, RF-39 | Grupo (PM Canvas) |
| [UC-04](#uc-04--avaliar-prestação-de-serviço) | Avaliar prestação de serviço | Tutor | RF-43, RF-46 | Grupo (PM Canvas) |
| [UC-05](#uc-05--configurar-perfil-e-agenda) | Configurar perfil e agenda | Cuidador | RF-25, RF-26, RF-27, RF-30, RF-31, RF-32 | Grupo (PM Canvas) |
| [UC-06](#uc-06--gerenciar-solicitações) | Gerenciar solicitações | Cuidador | RF-37, RF-49 | Grupo (PM Canvas) |
| [UC-07](#uc-07--avaliar-tutor-e-pet) | Avaliar tutor e pet | Cuidador | RF-44, RF-45, RF-47 | Grupo (PM Canvas) |
| [UC-08](#uc-08--assinar-termos-de-responsabilidade) | Assinar termos de responsabilidade | Tutor, Cuidador | RF-40, RF-41, RF-42, RF-53 | Grupo (PM Canvas) |
| [UC-09](#uc-09--cadastrar-forma-de-pagamento) | Cadastrar forma de pagamento | Tutor | RF-54 | Grupo (issues RF de pagamento) |
| [UC-10](#uc-10--pagar-serviço-confirmado) | Pagar serviço confirmado | Tutor | RF-34, RF-55, RF-57, RF-58, RF-59, RF-60 | Grupo (issues RF de pagamento) |
| [UC-11](#uc-11--liquidar-e-repassar-ao-cuidador) | Liquidar e repassar ao cuidador | Cuidador | RF-56, RF-61 | Grupo (issues RF de pagamento) |
| [UC-12](#uc-12--criar-conta-e-acessar) | Criar conta e acessar | Visitante, Tutor, Cuidador | RF-01 a RF-07 | Acrescentado na M3 |
| [UC-13](#uc-13--gerenciar-a-própria-conta) | Gerenciar a própria conta | Tutor, Cuidador | RF-08 a RF-13 | Acrescentado na M3 |
| [UC-14](#uc-14--pedir-selo-de-profissional) | Pedir selo de profissional | Cuidador | RF-28, RF-29 | Acrescentado na M3 |
| [UC-15](#uc-15--acompanhar-serviços-e-notificações) | Acompanhar serviços e notificações | Tutor, Cuidador | RF-48, RF-50 | Acrescentado na M3 |
| [UC-16](#uc-16--denunciar-ou-bloquear-usuário) | Denunciar ou bloquear usuário | Tutor, Cuidador | RF-51 | Acrescentado na M3 |
| [UC-17](#uc-17--moderar-denúncias-selos-e-disputas) | Moderar denúncias, selos e disputas | Equipe da plataforma | RF-52 | Acrescentado na M3 |

## UC-01 · Cadastrar pet

| UC-01 · Cadastrar pet |
|:---|
| *Atores:* Tutor |
| *Requisitos:* RF-14, RF-15, RF-16, RF-17, RF-18, RF-19 |
| *Pré-condições:* Tutor autenticado. |
| *Pós-condições:* Pet cadastrado, alterado, removido ou arquivado por óbito. |
| *FLUXO PRINCIPAL:* |
| 1. Tutor abre "Meus pets" (grade de 2 por linha, RF-15). |
| 2. Toca em "Adicionar pet" e informa nome, espécie, porte, data de nascimento (pode ser estimada), alergias, medicações e temperamento (RF-14). |
| 3. O sistema valida e salva o pet em `pets`, `pet_allergies`, `pet_medications` e `pet_temperaments`. |
| 4. Tutor toca no card para ver os detalhes na gaveta, com alergias e medicação em destaque (RF-16). |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Editar pet:* |
| 1. Tutor escolhe "Editar" no detalhe e altera os dados (RF-17). |
| 2. O sistema grava e atualiza `pets.updated_at` (US-077). |
| *A2: Declarar óbito:* |
| 1. Tutor escolhe "Declarar óbito" no detalhe. |
| 2. O sistema grava `deceased_at`, tira o pet das buscas e mostra a tela de acolhimento (RF-19). |
| *A3: Remover pet:* |
| 1. Tutor confirma a remoção (US-079). |
| 2. O sistema grava `deleted_at`. O pet continua nos serviços antigos pela cópia em `service_pets.pet_snapshot` (RF-18). |
| *A4: Campo obrigatório em branco:* |
| 1. O sistema indica o campo pendente e mantém o que já foi preenchido (US-070). |

**Telas:** [T-TUT-05](../04-prototipo/wireframes/tutor/05-meus-pets.png), [T-TUT-06](../04-prototipo/wireframes/tutor/06-cadastrar-pet.png), [T-TUT-07](../04-prototipo/wireframes/tutor/07-ficha-do-pet.png), [T-TUT-08](../04-prototipo/wireframes/tutor/08-declarar-obito.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-conta-e-pets.svg](casos-de-uso-conta-e-pets.svg) · **Tabelas:** `pets`, `pet_temperaments`, `pet_allergies`, `pet_medications`, `species`, `service_pets`

## UC-02 · Buscar cuidadores

| UC-02 · Buscar cuidadores |
|:---|
| *Atores:* Tutor |
| *Requisitos:* RF-20, RF-21, RF-22, RF-23, RF-24 |
| *Pré-condições:* Tutor autenticado com ao menos 1 pet (RF-14). |
| *Pós-condições:* Lista de cuidadores compatíveis, ordenada por distância. |
| *FLUXO PRINCIPAL:* |
| 1. Tutor escolhe o pet, o tipo de serviço e o período (RF-20). |
| 2. O sistema usa o endereço de referência ou a localização do navegador e o raio padrão (`users.default_search_radius_km`) (RF-21, RNF-03). |
| 3. O sistema filtra por espécie, porte, medicação, quantidade de animais, disponibilidade semanal, indisponibilidades e pausa do perfil (RF-22). |
| 4. O sistema mostra foto, nome, distância, preço, nota e selo (RF-23). |
| 5. Tutor abre o perfil completo de um cuidador, com avaliações, preço e restrições de aceite (RF-24). |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Nenhum resultado:* |
| 1. O sistema explica o motivo e oferece aumentar o raio ou criar um alerta de busca (`search_alerts`). |
| *A2: Localização negada:* |
| 1. O sistema usa o endereço de referência cadastrado (US-132). |
| *A3: Favoritar:* |
| 1. Tutor marca o cuidador como favorito (`favorite_caregivers`). |

**Telas:** [T-TUT-02](../04-prototipo/wireframes/tutor/02-definir-periodo.png), [T-TUT-03](../04-prototipo/wireframes/tutor/03-cuidadores-por-perto.png), [T-TUT-04](../04-prototipo/wireframes/tutor/04-perfil-do-cuidador.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg), [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg) · **Tabelas:** `caregiver_weekly_availability`, `caregiver_unavailability`, `search_alerts`, `user_addresses`, `caregiver_species`, `caregiver_sizes`, `caregiver_profiles`, `caregiver_services`, `caregiver_reviews`, `badge_requests`

## UC-03 · Solicitar serviço via chat

| UC-03 · Solicitar serviço via chat |
|:---|
| *Atores:* Tutor |
| *Requisitos:* RF-33, RF-35, RF-36, RF-38, RF-39 |
| *Pré-condições:* Tutor autenticado; cuidador encontrado na busca (UC-02). |
| *Pós-condições:* Serviço criado com status `pending` e cartão da solicitação no chat. |
| *FLUXO PRINCIPAL:* |
| 1. Tutor abre a conversa com o cuidador (uma por par em `conversations`) e combina os detalhes pelo chat (RF-35). |
| 2. Tutor monta a solicitação: tipo de serviço, período, pets e quem leva o pet (RF-33, RF-36). |
| 3. O sistema verifica a compatibilidade dos pets com os filtros do cuidador (RF-38, RN04). |
| 4. Tutor revisa o resumo e envia (US-043). |
| 5. O sistema cria o serviço com prazo de resposta (`expires_at`) e guarda a cópia dos pets em `service_pets.pet_snapshot`. |
| 6. O sistema envia o cartão da solicitação no chat (`messages.kind = service_request`) e notifica o cuidador. |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Pet incompatível:* |
| 1. No passo 3, algum filtro barra o pedido. |
| 2. O sistema registra a tentativa em `compat_block_attempts` e mostra o motivo (RN04, US-047). O pedido não sai. |
| *A2: Cancelar antes da confirmação:* |
| 1. Tutor cancela a solicitação pendente ou aceita e informa o motivo (RF-39, US-049). |
| 2. O sistema grava `cancelled_at`, `cancellation_origin` e o motivo, e o status passa para `cancelled`. |
| *A3: Mensagem reenviada:* |
| 1. O aparelho reenvia a mesma mensagem. |
| 2. O índice único com `client_message_id` impede a duplicidade (RNF-04). |

**Telas:** [T-TUT-09](../04-prototipo/wireframes/tutor/09-chat.png), [T-TUT-10](../04-prototipo/wireframes/tutor/10-montar-solicitacao.png), [T-TUT-11](../04-prototipo/wireframes/tutor/11-revisar-solicitacao.png), [T-TUT-12](../04-prototipo/wireframes/tutor/12-cancelar-pedido.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg), [seq-solicitar-servico.svg](seq-solicitar-servico.svg), [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg), [estado-servico.svg](estado-servico.svg) · **Tabelas:** `service_types`, `services`, `conversations`, `messages`, `service_pets`, `compat_block_attempts`, `service_status_history`

## UC-04 · Avaliar prestação de serviço

| UC-04 · Avaliar prestação de serviço |
|:---|
| *Atores:* Tutor |
| *Requisitos:* RF-43, RF-46 |
| *Pré-condições:* Serviço com status `completed`. |
| *Pós-condições:* Avaliação do cuidador registrada e reputação atualizada. |
| *FLUXO PRINCIPAL:* |
| 1. Tutor abre a avaliação pela tela inicial ou pela notificação de serviço concluído. |
| 2. Dá a nota de 1 a 5, escolhe marcadores de destaque e, se quiser, escreve um comentário (RF-43). |
| 3. O sistema valida a nota e o escopo dos marcadores por trigger e grava em `caregiver_reviews` e `caregiver_review_tags`. |
| 4. O perfil do cuidador passa a mostrar a nova nota média e o número de avaliações (RF-46). |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Sem comentário:* |
| 1. Tutor envia só a nota (US-083). O comentário é opcional. |
| *A2: Serviço já avaliado:* |
| 1. O índice único em `caregiver_reviews (service_id)` impede uma segunda avaliação do mesmo serviço. |

**Telas:** [T-TUT-04](../04-prototipo/wireframes/tutor/04-perfil-do-cuidador.png), [T-TUT-15](../04-prototipo/wireframes/tutor/15-avaliar-cuidador.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pos-servico-e-moderacao.svg](casos-de-uso-pos-servico-e-moderacao.svg), [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg) · **Tabelas:** `caregiver_reviews`, `caregiver_review_tags`, `review_tags`

## UC-05 · Configurar perfil e agenda

| UC-05 · Configurar perfil e agenda |
|:---|
| *Atores:* Cuidador |
| *Requisitos:* RF-25, RF-26, RF-27, RF-30, RF-31, RF-32 |
| *Pré-condições:* Usuário autenticado com o papel `caregiver`. |
| *Pós-condições:* Perfil de oferta salvo e visível na busca (ou pausado). |
| *FLUXO PRINCIPAL:* |
| 1. Cuidador abre o perfil de oferta. |
| 2. Informa os serviços que oferece, com preço por hora ou diária e a granularidade da agenda (`caregiver_services`, RF-25, RF-32). |
| 3. Marca as espécies que atende, com a experiência em cada uma (`caregiver_species`, RF-31), e os portes (`caregiver_sizes`). |
| 4. Define os filtros de aceite: pets medicados e máximo de animais por vez (`caregiver_profiles`, RF-27). |
| 5. Publica a disponibilidade semanal e os períodos em que não atende (`caregiver_weekly_availability`, `caregiver_unavailability`, RF-26). |
| 6. Informa se oferece busca e entrega do pet (`offers_pickup_delivery`, RF-34). |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Pausar o perfil:* |
| 1. Cuidador pausa o perfil até uma data (`is_active`, `pause_ends_at`) e some da busca (US-022). |
| *A2: Sem papel de cuidador:* |
| 1. O trigger `trg_check_caregiver_profile_insert` recusa o perfil de quem não tem o papel `caregiver`. |
| *A3: Editar ou remover configuração:* |
| 1. Cuidador altera ou remove qualquer item a qualquer momento (RF-30). |

**Telas:** [T-CUI-02](../04-prototipo/wireframes/cuidador/02-agenda-da-semana.png), [T-CUI-03](../04-prototipo/wireframes/cuidador/03-meus-precos.png), [T-CUI-04](../04-prototipo/wireframes/cuidador/04-especies-que-atendo.png), [T-CUI-05](../04-prototipo/wireframes/cuidador/05-filtros-de-aceite.png), [T-CUI-06](../04-prototipo/wireframes/cuidador/06-pausar-perfil.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg) · **Tabelas:** `caregiver_services`, `caregiver_weekly_availability`, `caregiver_profiles`, `caregiver_sizes`, `caregiver_species`, `caregiver_unavailability`, `species`

## UC-06 · Gerenciar solicitações

| UC-06 · Gerenciar solicitações |
|:---|
| *Atores:* Cuidador |
| *Requisitos:* RF-37, RF-49 |
| *Pré-condições:* Serviço com status `pending`. |
| *Pós-condições:* Serviço `accepted` ou `refused`. |
| *FLUXO PRINCIPAL:* |
| 1. Cuidador abre a solicitação pelo chat ou pela agenda do dia (RF-49). |
| 2. Confere pets, período e valor. |
| 3. Aceita a solicitação (RF-37). |
| 4. O sistema muda o status para `accepted`, grava o histórico por trigger e notifica o tutor. |
| 5. O serviço segue para o aceite do termo (UC-08, «include»). |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Recusar:* |
| 1. Cuidador recusa e escolhe o motivo (agenda cheia, pet incompatível, outro). |
| 2. O sistema muda para `refused` e notifica o tutor. |
| *A2: Prazo vencido:* |
| 1. Sem resposta até `expires_at`, o serviço passa para `expired`. |

**Telas:** [T-CUI-01](../04-prototipo/wireframes/cuidador/01-inicio-agenda-de-hoje.png), [T-CUI-07](../04-prototipo/wireframes/cuidador/07-pedido-recebido.png), [T-CUI-08](../04-prototipo/wireframes/cuidador/08-recusar-com-motivo.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg), [seq-confirmar-servico.svg](seq-confirmar-servico.svg), [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg), [estado-servico.svg](estado-servico.svg) · **Tabelas:** `services`, `service_status_history`

## UC-07 · Avaliar tutor e pet

| UC-07 · Avaliar tutor e pet |
|:---|
| *Atores:* Cuidador |
| *Requisitos:* RF-44, RF-45, RF-47 |
| *Pré-condições:* Serviço `completed`. |
| *Pós-condições:* Avaliação do tutor e de cada pet registrada; retorno sobre o pet enviado (opcional). |
| *FLUXO PRINCIPAL:* |
| 1. Ao encerrar o serviço, o cuidador pode enviar o retorno sobre alimentação, comportamento e medicação, com foto (`service_pet_reports`, RF-47). |
| 2. Cuidador dá a nota de 1 a 5 ao tutor e marca as categorias de problema, se houver (RF-44, RF-45). |
| 3. Avalia cada pet do serviço (`pet_reviews`). |
| 4. O sistema valida o escopo das categorias e a nota por trigger. |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Categoria "Outro":* |
| 1. Sem texto livre, o banco recusa a categoria (RF-45). |
| *A2: Tutor com avaliações baixas:* |
| 1. A reputação do tutor fica visível para outros cuidadores, sem bloqueio automático (RN11). |

**Telas:** [T-CUI-09](../04-prototipo/wireframes/cuidador/09-avaliar-tutor-e-pet.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pos-servico-e-moderacao.svg](casos-de-uso-pos-servico-e-moderacao.svg), [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg) · **Tabelas:** `tutor_reviews`, `pet_reviews`, `tutor_review_tags`, `review_tags`, `service_pet_reports`

## UC-08 · Assinar termos de responsabilidade

| UC-08 · Assinar termos de responsabilidade |
|:---|
| *Atores:* Tutor, Cuidador |
| *Requisitos:* RF-40, RF-41, RF-42, RF-53 |
| *Pré-condições:* Serviço com status `accepted`. |
| *Pós-condições:* Serviço `confirmed` depois dos dois aceites. |
| *FLUXO PRINCIPAL:* |
| 1. Cada parte abre o termo de serviço vigente (`terms_versions.kind = service`) e rola o texto até o fim. |
| 2. A parte marca o aceite (RF-40, RN02). |
| 3. O sistema registra o aceite com a versão do termo, a hora da leitura e o IP. O registro não pode ser alterado nem apagado (trigger). |
| 4. Quando as duas partes aceitam, o sistema confirma o serviço (RF-41) e mostra a tela de confirmação com data e valor (RF-42). |
| 5. O endereço exato passa a ser visível só para a outra parte do serviço, e cada acesso fica em `address_access_logs` (RF-53). |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Só uma parte aceitou:* |
| 1. O serviço continua `accepted` e a tela mostra o que falta para confirmar (US-053). |
| *A2: Aceite duplicado:* |
| 1. O índice único `service_term_acceptances (service_id, party)` impede um segundo aceite da mesma parte. |

**Telas:** [T-TUT-13](../04-prototipo/wireframes/tutor/13-ler-termos.png), [T-TUT-14](../04-prototipo/wireframes/tutor/14-servico-confirmado.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg), [seq-confirmar-servico.svg](seq-confirmar-servico.svg), [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg), [estado-servico.svg](estado-servico.svg) · **Tabelas:** `service_term_acceptances`, `terms_versions`, `terms_sections`, `services`, `user_addresses`, `address_access_logs`, `messages`, `users`

## UC-09 · Cadastrar forma de pagamento

| UC-09 · Cadastrar forma de pagamento |
|:---|
| *Atores:* Tutor |
| *Requisitos:* RF-54 |
| *Situação:* Sem especificação detalhada: o banco v5 não tem tabelas de pagamento, repasse, estorno nem cobrança extra (pendência P1). Nos slides da Milestone 2 o pagamento passou a ser combinado direto no chat, fora da plataforma ([ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md)). As telas planejadas estão nos fluxos PT-04 e PT-08 do Figma. |

## UC-10 · Pagar serviço confirmado

| UC-10 · Pagar serviço confirmado |
|:---|
| *Atores:* Tutor |
| *Requisitos:* RF-34, RF-55, RF-57, RF-58, RF-59, RF-60 |
| *Situação:* Sem especificação detalhada: o banco v5 não tem tabelas de pagamento, repasse, estorno nem cobrança extra (pendência P1). Nos slides da Milestone 2 o pagamento passou a ser combinado direto no chat, fora da plataforma ([ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md)). As telas planejadas estão nos fluxos PT-04 e PT-08 do Figma. |

## UC-11 · Liquidar e repassar ao cuidador

| UC-11 · Liquidar e repassar ao cuidador |
|:---|
| *Atores:* Cuidador |
| *Requisitos:* RF-56, RF-61 |
| *Situação:* Sem especificação detalhada: o banco v5 não tem tabelas de pagamento, repasse, estorno nem cobrança extra (pendência P1). Nos slides da Milestone 2 o pagamento passou a ser combinado direto no chat, fora da plataforma ([ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md)). As telas planejadas estão nos fluxos PT-04 e PT-08 do Figma. |

## UC-12 · Criar conta e acessar

| UC-12 · Criar conta e acessar |
|:---|
| *Atores:* Visitante, Tutor, Cuidador |
| *Requisitos:* RF-01, RF-02, RF-03, RF-04, RF-05, RF-06, RF-07 |
| *Pré-condições:* Visitante sem conta. |
| *Pós-condições:* Conta criada com o papel escolhido e aceite dos termos de uso registrado; ou usuário autenticado. |
| *FLUXO PRINCIPAL:* |
| 1. Visitante passa pelas telas de boas-vindas (RF-06) ou pula a apresentação (US-012). |
| 2. Informa nome, telefone, e-mail (opcional), senha, CPF e o papel: tutor ou cuidador (RF-01, RF-02, RF-07). |
| 3. O sistema gera o hash do CPF e confere a lista de CPFs banidos. |
| 4. O sistema cria o usuário, o papel em `user_roles` e o aceite dos termos de uso em `user_term_acceptances`. |
| 5. O sistema abre a tela inicial do papel escolhido. |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: CPF banido:* |
| 1. No passo 3, o CPF está em `banned_cpfs`. |
| 2. O sistema registra a tentativa em `banned_cpf_attempts` e recusa o cadastro (RN05, RN08). |
| *A2: Contato já usado:* |
| 1. E-mail ou telefone já existe. |
| 2. O sistema avisa e mantém os dados preenchidos para correção (US-002). |
| *A3: Entrar:* |
| 1. Usuário com conta informa telefone ou e-mail e senha (RF-03). |
| 2. O sistema abre uma sessão em `user_sessions`. |
| *A4: Esqueci a senha:* |
| 1. Usuário pede a recuperação (RF-04). |
| 2. O sistema envia um código (`verification_codes.purpose = password_reset`) e o usuário define a nova senha. |
| *A5: Sair:* |
| 1. Usuário sai da conta ou de todos os aparelhos (RF-05, US-010). |
| 2. O sistema revoga a sessão ou todas as sessões (`revoked_at`). |

**Telas:** [T-PUB-01](../04-prototipo/wireframes/pub/01-boas-vindas.png), [T-PUB-02](../04-prototipo/wireframes/pub/02-escolha-do-perfil.png), [T-PUB-03](../04-prototipo/wireframes/pub/03-criar-conta-dados.png), [T-PUB-04](../04-prototipo/wireframes/pub/04-criar-conta-cpf.png), [T-PUB-05](../04-prototipo/wireframes/pub/05-tipo-de-conta.png), [T-PUB-06](../04-prototipo/wireframes/pub/06-conta-criada.png), [T-PUB-07](../04-prototipo/wireframes/pub/07-entrar.png), [T-PUB-08](../04-prototipo/wireframes/pub/08-esqueci-a-senha.png), [T-PUB-09](../04-prototipo/wireframes/pub/09-nova-senha.png), [T-PUB-10](../04-prototipo/wireframes/pub/10-cpf-impedido.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-conta-e-pets.svg](casos-de-uso-conta-e-pets.svg), [seq-criar-conta.svg](seq-criar-conta.svg) · **Tabelas:** `users`, `user_term_acceptances`, `user_roles`, `user_sessions`, `verification_codes`, `banned_cpfs`, `banned_cpf_attempts`

## UC-13 · Gerenciar a própria conta

| UC-13 · Gerenciar a própria conta |
|:---|
| *Atores:* Tutor, Cuidador |
| *Requisitos:* RF-08, RF-09, RF-10, RF-11, RF-12, RF-13 |
| *Pré-condições:* Usuário autenticado. |
| *Pós-condições:* Dados da conta atualizados, ou pedido de exclusão registrado. |
| *FLUXO PRINCIPAL:* |
| 1. Usuário abre "Minha conta" e vê nome, foto, tipo de conta e contato (RF-08). |
| 2. Edita nome, e-mail ou telefone; o novo contato é confirmado por código (`verification_codes.purpose = contact_change`) (RF-09). |
| 3. Troca a foto pela câmera ou galeria, ou escolhe um avatar (`photo_url`, `avatar_key`) (RF-10). |
| 4. Troca a senha com confirmação por código (`password_change`) (RF-11). |
| 5. Informa ou ajusta o endereço de referência (`user_addresses.is_reference`) (RF-13). |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: E-mail já em uso:* |
| 1. O sistema avisa que o novo e-mail pertence a outra conta e não altera (US-107). |
| *A2: Senha fraca:* |
| 1. O sistema recusa e explica o critério (US-111). |
| *A3: Excluir a conta:* |
| 1. Usuário confirma a exclusão e vê o que perde (RF-12, US-113). |
| 2. O sistema registra o pedido em `data_deletion_requests` com prazo (`due_at`) e anota o que precisa ser retido por obrigação legal (`retained_note`). |

**Telas:** — · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-conta-e-pets.svg](casos-de-uso-conta-e-pets.svg) · **Tabelas:** `users`, `user_roles`, `verification_codes`, `data_deletion_requests`, `user_addresses`

## UC-14 · Pedir selo de profissional

| UC-14 · Pedir selo de profissional |
|:---|
| *Atores:* Cuidador |
| *Requisitos:* RF-28, RF-29 |
| *Pré-condições:* Cuidador autenticado. |
| *Pós-condições:* Pedido de selo em análise; selo exibido quando aprovado. |
| *FLUXO PRINCIPAL:* |
| 1. Cuidador anexa o comprovante de formação técnica (PDF, JPEG ou PNG) (RF-28). |
| 2. O sistema grava o pedido em `badge_requests` com status `under_review`. |
| 3. Cuidador acompanha a análise (US-036). |
| 4. Com o pedido aprovado pela equipe (UC-17), o selo aparece no perfil e nos resultados da busca (RF-29, RN06). |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Pedido recusado:* |
| 1. O sistema mostra o resumo da decisão (`decision_summary`) e o cuidador pode enviar novo comprovante. |

**Telas:** — · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg) · **Tabelas:** `badge_requests`

## UC-15 · Acompanhar serviços e notificações

| UC-15 · Acompanhar serviços e notificações |
|:---|
| *Atores:* Tutor, Cuidador |
| *Requisitos:* RF-48, RF-50 |
| *Pré-condições:* Usuário autenticado. |
| *Pós-condições:* Usuário informado sobre pets, serviços e eventos da plataforma. |
| *FLUXO PRINCIPAL:* |
| 1. Tutor abre a tela inicial e vê os pets e as solicitações com status (pendente, confirmado, concluído), com o que exige ação primeiro (RF-48, US-093). |
| 2. O sistema envia notificações de novas mensagens, aceite ou recusa de solicitação e avaliações recebidas (`notifications`, RF-50). |
| 3. Usuário ajusta as preferências por tipo e canal (`notification_preferences`, US-097). |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Desligar notificação essencial:* |
| 1. O trigger `trg_guard_essential_notifications_*` recusa a preferência (US-097). |

**Telas:** [T-TUT-01](../04-prototipo/wireframes/tutor/01-inicio-do-tutor.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pos-servico-e-moderacao.svg](casos-de-uso-pos-servico-e-moderacao.svg) · **Tabelas:** `pets`, `services`, `notifications`, `notification_types`, `notification_preferences`, `push_devices`

## UC-16 · Denunciar ou bloquear usuário

| UC-16 · Denunciar ou bloquear usuário |
|:---|
| *Atores:* Tutor, Cuidador |
| *Requisitos:* RF-51 |
| *Pré-condições:* Usuário autenticado; conversa ou perfil do outro usuário aberto. |
| *Pós-condições:* Denúncia registrada com protocolo, ou usuário bloqueado. |
| *FLUXO PRINCIPAL:* |
| 1. Usuário escolhe "Denunciar" no chat ou no perfil (RF-51). |
| 2. Escolhe o motivo (ameaça, pet em risco, golpe, conteúdo impróprio, spam, outro) e descreve o ocorrido. |
| 3. Anexa provas: mensagem do chat ou arquivo (`report_evidence`, US-127). |
| 4. O sistema gera o protocolo e grava a denúncia com status `under_review`. |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Bloquear usuário:* |
| 1. Usuário bloqueia o outro (`user_blocks`). |
| 2. Os dois deixam de se ver na busca e no chat. |

**Telas:** [T-TUT-16](../04-prototipo/wireframes/tutor/16-denunciar-usuario.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pos-servico-e-moderacao.svg](casos-de-uso-pos-servico-e-moderacao.svg), [ativ-denuncia.svg](ativ-denuncia.svg) · **Tabelas:** `reports`, `report_evidence`, `user_blocks`

## UC-17 · Moderar denúncias, selos e disputas

| UC-17 · Moderar denúncias, selos e disputas |
|:---|
| *Atores:* Equipe da plataforma |
| *Requisitos:* RF-52 |
| *Pré-condições:* Membro da equipe autenticado (`staff_users`); denúncia, pedido de selo ou disputa em análise. |
| *Pós-condições:* Item decidido e as partes avisadas; se for o caso, conta bloqueada e CPF banido. |
| *FLUXO PRINCIPAL:* |
| 1. A equipe abre a denúncia pelo protocolo e confere as provas. |
| 2. Decide se procede (`upheld`) ou arquiva (`dismissed`). |
| 3. Em caso grave ou reincidente, aplica o bloqueio da conta (`account_blocks`) e inclui o CPF na lista de banidos (RF-52, RN05). |
| 4. O sistema avisa as partes pela notificação. |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Analisar pedido de selo:* |
| 1. A equipe confere o comprovante e aprova ou recusa (`badge_requests.status`, RN06). |
| *A2: Mediar disputa:* |
| 1. A equipe recebe as manifestações das partes (`dispute_entries`) e decide até `decision_due_at` (a favor do tutor, do cuidador ou acordo). |
| *A3: Liberar bloqueio:* |
| 1. A equipe registra a liberação com o motivo (`lifted_at`, `lift_reason`). |

**Telas:** [T-PUB-10](../04-prototipo/wireframes/pub/10-cpf-impedido.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pos-servico-e-moderacao.svg](casos-de-uso-pos-servico-e-moderacao.svg), [ativ-denuncia.svg](ativ-denuncia.svg) · **Tabelas:** `account_blocks`, `banned_cpfs`, `reports`
