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

**Telas:** [T-TUT-23](../04-prototipo/wireframes/tutor/23-p01-meus-pets-lista.png), [T-TUT-24](../04-prototipo/wireframes/tutor/24-p02-detalhes-do-pet.png), [T-TUT-25](../04-prototipo/wireframes/tutor/25-p03-cadastrar-pet-passo-1-foto-e-nome.png), [T-TUT-26](../04-prototipo/wireframes/tutor/26-p04-cadastrar-pet-passo-2-idade-e-especie.png), [T-TUT-27](../04-prototipo/wireframes/tutor/27-p05-cadastrar-pet-passo-3-raca-e-porte.png), [T-TUT-28](../04-prototipo/wireframes/tutor/28-p06-cadastrar-pet-passo-4-temperamento.png), [T-TUT-29](../04-prototipo/wireframes/tutor/29-p07-cadastrar-pet-passo-5-alergias.png), [T-TUT-30](../04-prototipo/wireframes/tutor/30-p08-cadastrar-pet-passo-6-medicacoes.png), [T-TUT-31](../04-prototipo/wireframes/tutor/31-p09-cadastrar-pet-passo-7-revisao.png), [T-TUT-32](../04-prototipo/wireframes/tutor/32-p10-pet-cadastrado-com-sucesso.png), [T-TUT-33](../04-prototipo/wireframes/tutor/33-p11-editar-pet-passo-1.png), [T-TUT-34](../04-prototipo/wireframes/tutor/34-p11-rev-editar-pet-revisao.png), [T-TUT-35](../04-prototipo/wireframes/tutor/35-p12-pet-atualizado-com-sucesso.png), [T-TUT-36](../04-prototipo/wireframes/tutor/36-p12-chat-aviso-automatico-no-chat.png), [T-TUT-37](../04-prototipo/wireframes/tutor/37-p13-escolher-remover-ou-declarar-obito.png), [T-TUT-38](../04-prototipo/wireframes/tutor/38-p14-confirmar-remocao-de-cadastro.png), [T-TUT-39](../04-prototipo/wireframes/tutor/39-p15-pet-removido-da-lista.png), [T-TUT-40](../04-prototipo/wireframes/tutor/40-p16-declarar-obito-confirmacao.png), [T-TUT-41](../04-prototipo/wireframes/tutor/41-p17-memorial-do-pet-obito-declarado.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-conta-e-pets.svg](casos-de-uso-conta-e-pets.svg) · **Tabelas:** `pets`, `pet_temperaments`, `pet_allergies`, `pet_medications`, `species`, `service_pets`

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

**Telas:** [T-TUT-44](../04-prototipo/wireframes/tutor/44-b01-periodo-da-busca.png), [T-TUT-45](../04-prototipo/wireframes/tutor/45-b02-localizacao-atual.png), [T-TUT-48](../04-prototipo/wireframes/tutor/48-b03-cuidadores-disponiveis.png), [T-TUT-49](../04-prototipo/wireframes/tutor/49-b03-selo-resultados-com-selo-certificado.png), [T-TUT-50](../04-prototipo/wireframes/tutor/50-b04-buscar-por-raio.png), [T-TUT-51](../04-prototipo/wireframes/tutor/51-b05-filtros-de-compatibilidade.png), [T-TUT-52](../04-prototipo/wireframes/tutor/52-b06-resultados-compativeis.png), [T-TUT-53](../04-prototipo/wireframes/tutor/53-b07-perfil-completo-priya-r.png), [T-TUT-54](../04-prototipo/wireframes/tutor/54-b07b-perfil-com-selo-marina-rocha.png), [T-TUT-56](../04-prototipo/wireframes/tutor/56-b09-todas-as-avaliacoes.png), [T-TUT-57](../04-prototipo/wireframes/tutor/57-b-empty-nenhum-cuidador-compativel.png), [T-TUT-58](../04-prototipo/wireframes/tutor/58-b-pick-pet-selecionar-pet-na-busca.png), [T-TUT-59](../04-prototipo/wireframes/tutor/59-map01-visualizar-localizacao-no-mapa.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg), [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg) · **Tabelas:** `caregiver_weekly_availability`, `caregiver_unavailability`, `search_alerts`, `user_addresses`, `caregiver_species`, `caregiver_sizes`, `caregiver_profiles`, `caregiver_services`, `caregiver_reviews`, `badge_requests`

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

**Telas:** [T-CUI-06](../04-prototipo/wireframes/cuidador/06-c03-mensagens-conversas-cuidador.png), [T-CUI-07](../04-prototipo/wireframes/cuidador/07-ch-c01-chat-com-joao-pedro-cuidador.png), [T-CUI-08](../04-prototipo/wireframes/cuidador/08-ch-c02-chat-tutor-banido-excecao.png), [T-CUI-52](../04-prototipo/wireframes/cuidador/52-sv21c-cuidador-cancelado-antes-da-execucao.png), [T-TUT-03](../04-prototipo/wireframes/tutor/03-t03-mensagens-conversas-tutor.png), [T-TUT-36](../04-prototipo/wireframes/tutor/36-p12-chat-aviso-automatico-no-chat.png), [T-TUT-42](../04-prototipo/wireframes/tutor/42-b00-escolher-tipo-de-servico.png), [T-TUT-43](../04-prototipo/wireframes/tutor/43-b00b-o-que-cada-servico-inclui.png), [T-TUT-60](../04-prototipo/wireframes/tutor/60-ch01-chat-com-marina-rocha.png), [T-TUT-61](../04-prototipo/wireframes/tutor/61-ch02-chat-durante-o-passeio.png), [T-TUT-62](../04-prototipo/wireframes/tutor/62-ch03-chat-conta-encerrada-somente-leitura.png), [T-TUT-63](../04-prototipo/wireframes/tutor/63-req01-solicitar-servico.png), [T-TUT-64](../04-prototipo/wireframes/tutor/64-req02-pet-incompativel.png), [T-TUT-65](../04-prototipo/wireframes/tutor/65-req02b-detalhe-da-restricao.png), [T-TUT-66](../04-prototipo/wireframes/tutor/66-req03-revisar-solicitacao.png), [T-TUT-67](../04-prototipo/wireframes/tutor/67-req04-solicitacao-enviada-no-chat.png), [T-TUT-68](../04-prototipo/wireframes/tutor/68-req-cancel-cancelar-solicitacao.png), [T-TUT-70](../04-prototipo/wireframes/tutor/70-req-edit-corrigir-solicitacao.png), [T-TUT-71](../04-prototipo/wireframes/tutor/71-sv01t-tutor-pedido-pendente.png), [T-TUT-73](../04-prototipo/wireframes/tutor/73-sv03t-tutor-pedido-cancelado.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg), [seq-solicitar-servico.svg](seq-solicitar-servico.svg), [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg), [estado-servico.svg](estado-servico.svg) · **Tabelas:** `service_types`, `services`, `conversations`, `messages`, `service_pets`, `compat_block_attempts`, `service_status_history`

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

**Telas:** [T-TUT-53](../04-prototipo/wireframes/tutor/53-b07-perfil-completo-priya-r.png), [T-TUT-56](../04-prototipo/wireframes/tutor/56-b09-todas-as-avaliacoes.png), [T-TUT-86](../04-prototipo/wireframes/tutor/86-sv15t-tutor-concluido-avaliar.png), [T-TUT-87](../04-prototipo/wireframes/tutor/87-av01-avaliar-o-cuidador.png), [T-TUT-88](../04-prototipo/wireframes/tutor/88-av02-avaliacao-enviada.png), [T-TUT-89](../04-prototipo/wireframes/tutor/89-sv16t-tutor-concluido-e-avaliado.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pos-servico-e-moderacao.svg](casos-de-uso-pos-servico-e-moderacao.svg), [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg) · **Tabelas:** `caregiver_reviews`, `caregiver_review_tags`, `review_tags`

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

**Telas:** [T-CUI-10](../04-prototipo/wireframes/cuidador/10-c04-meu-perfil-e-oferta-cuidador.png), [T-CUI-11](../04-prototipo/wireframes/cuidador/11-co01-meus-precos.png), [T-CUI-12](../04-prototipo/wireframes/cuidador/12-co02-agenda-semanal.png), [T-CUI-13](../04-prototipo/wireframes/cuidador/13-co03-granularidade-por-servico.png), [T-CUI-14](../04-prototipo/wireframes/cuidador/14-co03b-bloqueios-dentro-do-dia.png), [T-CUI-15](../04-prototipo/wireframes/cuidador/15-co04-especies-que-atendo.png), [T-CUI-16](../04-prototipo/wireframes/cuidador/16-co05-filtros-de-aceite.png), [T-CUI-18](../04-prototipo/wireframes/cuidador/18-co07-pausar-meu-perfil.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg) · **Tabelas:** `caregiver_services`, `caregiver_weekly_availability`, `caregiver_profiles`, `caregiver_sizes`, `caregiver_species`, `caregiver_unavailability`, `species`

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

**Telas:** [T-CUI-01](../04-prototipo/wireframes/cuidador/01-c01-home-cuidador-agenda-de-hoje.png), [T-CUI-02](../04-prototipo/wireframes/cuidador/02-c02-minha-agenda-mes-completo.png), [T-CUI-03](../04-prototipo/wireframes/cuidador/03-c02b-escolher-mes-e-ano.png), [T-CUI-04](../04-prototipo/wireframes/cuidador/04-c02c-outro-mes-outubro.png), [T-CUI-05](../04-prototipo/wireframes/cuidador/05-c02d-dia-livre-sem-compromissos.png), [T-CUI-29](../04-prototipo/wireframes/cuidador/29-c02-pedidos-meus-servicos-e-ocorrencias-cuidador.png), [T-CUI-31](../04-prototipo/wireframes/cuidador/31-sv01c-cuidador-pedido-pendente.png), [T-CUI-32](../04-prototipo/wireframes/cuidador/32-req-recusar-recusar-com-motivo.png), [T-CUI-33](../04-prototipo/wireframes/cuidador/33-sv02c-cuidador-pedido-recusado.png), [T-CUI-39](../04-prototipo/wireframes/cuidador/39-sv13c-cuidador-em-andamento.png), [T-CUI-40](../04-prototipo/wireframes/cuidador/40-sv14c-cuidador-aguardando-tutor-concluir.png), [T-TUT-72](../04-prototipo/wireframes/tutor/72-sv02t-tutor-pedido-recusado.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg), [seq-confirmar-servico.svg](seq-confirmar-servico.svg), [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg), [estado-servico.svg](estado-servico.svg) · **Tabelas:** `services`, `service_status_history`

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

**Telas:** [T-CUI-41](../04-prototipo/wireframes/cuidador/41-ret01-enviar-retorno-sobre-o-rex.png), [T-CUI-43](../04-prototipo/wireframes/cuidador/43-av03-avaliar-o-tutor-passo-1-de-2-rf-44.png), [T-CUI-44](../04-prototipo/wireframes/cuidador/44-av04-avaliar-o-pet-passo-2-de-2-rf-44-45.png), [T-CUI-45](../04-prototipo/wireframes/cuidador/45-av05-avaliacoes-enviadas-cuidador.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pos-servico-e-moderacao.svg](casos-de-uso-pos-servico-e-moderacao.svg), [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg) · **Tabelas:** `tutor_reviews`, `pet_reviews`, `tutor_review_tags`, `review_tags`, `service_pet_reports`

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

**Telas:** [T-CUI-34](../04-prototipo/wireframes/cuidador/34-sv05c-cuidador-aceita-falta-seu-aceite.png), [T-CUI-35](../04-prototipo/wireframes/cuidador/35-sv06c-cuidador-termos-leitura-incompleta.png), [T-CUI-36](../04-prototipo/wireframes/cuidador/36-sv07c-cuidador-termos-aceitos-consulta.png), [T-CUI-37](../04-prototipo/wireframes/cuidador/37-sv08c-cuidador-confirmado-pag-pendente.png), [T-TUT-100](../04-prototipo/wireframes/tutor/100-share-res-resumo-compartilhavel.png), [T-TUT-102](../04-prototipo/wireframes/tutor/102-term-full-texto-completo-dos-termos-aceitos.png), [T-TUT-109](../04-prototipo/wireframes/tutor/109-sec-addr01-perfil-tutor-endereco-oculto.png), [T-TUT-110](../04-prototipo/wireframes/tutor/110-sec-addr-exc-excecao-endereco-oculto.png), [T-TUT-111](../04-prototipo/wireframes/tutor/111-sec-addr02-endereco-liberado-log.png), [T-TUT-14](../04-prototipo/wireframes/tutor/14-t-acessos-quem-acessou-meu-endereco.png), [T-TUT-74](../04-prototipo/wireframes/tutor/74-sv04t-tutor-aceita-falta-seu-aceite.png), [T-TUT-75](../04-prototipo/wireframes/tutor/75-sv06t-tutor-termos-leitura-incompleta.png), [T-TUT-76](../04-prototipo/wireframes/tutor/76-term-ok-termos-lidos-ate-o-fim.png), [T-TUT-77](../04-prototipo/wireframes/tutor/77-sv07t-tutor-termos-aceitos-consulta.png), [T-TUT-78](../04-prototipo/wireframes/tutor/78-sv08t-tutor-confirmado-aguarda-pagamento.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg), [seq-confirmar-servico.svg](seq-confirmar-servico.svg), [ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg), [estado-servico.svg](estado-servico.svg) · **Tabelas:** `service_term_acceptances`, `terms_versions`, `terms_sections`, `services`, `user_addresses`, `address_access_logs`, `messages`, `users`

## UC-09 · Cadastrar forma de pagamento

| UC-09 · Cadastrar forma de pagamento |
|:---|
| *Atores:* Tutor |
| *Requisitos:* RF-54 |
| *Situação:* O protótipo da M3 desenha este caso de uso, mas o banco v5 não tem tabelas de pagamento, repasse, estorno nem cobrança extra (pendência P1). A decisão entre criar as tabelas ou retirar o pagamento está na [ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md), em revisão. |
| *Pré-condições:* Tutor autenticado. |
| *Pós-condições:* Forma de pagamento salva, com só a bandeira e os últimos dígitos visíveis. |
| *FLUXO PRINCIPAL:* |
| 1. Tutor abre "Meus dados de pagamento" em Minha conta (tela T_PAG_SAVED). |
| 2. Cadastra um cartão (tela T_PAG_ADD) (RF-54). |
| 3. O sistema mostra só a bandeira e os últimos dígitos; o número completo não fica salvo (RNF-06). |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Trocar a forma padrão:* |
| 1. Tutor escolhe outra forma de pagamento como padrão (US-032). |

**Telas:** [T-TUT-12](../04-prototipo/wireframes/tutor/12-t-pag-saved-meus-dados-de-pagamento.png), [T-TUT-13](../04-prototipo/wireframes/tutor/13-t-pag-add-cadastrar-forma-de-pagamento.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pagamento.svg](casos-de-uso-pagamento.svg) · **Tabelas:** —

## UC-10 · Pagar serviço confirmado

| UC-10 · Pagar serviço confirmado |
|:---|
| *Atores:* Tutor |
| *Requisitos:* RF-34, RF-55, RF-57, RF-58, RF-59, RF-60 |
| *Situação:* O protótipo da M3 desenha este caso de uso, mas o banco v5 não tem tabelas de pagamento, repasse, estorno nem cobrança extra (pendência P1). A decisão entre criar as tabelas ou retirar o pagamento está na [ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md), em revisão. |
| *Pré-condições:* Serviço confirmado, aguardando pagamento (tela SV08t). |
| *Pós-condições:* Serviço pago, com o valor retido até a conclusão. |
| *FLUXO PRINCIPAL:* |
| 1. Tutor abre o pagamento do serviço e confere o total, com a taxa de busca e entrega quando houver (telas PAY01, SV09t) (RF-34, RF-55). |
| 2. Paga com o cartão salvo ou com Pix (telas PAY01, PAY_PIX). |
| 3. O sistema confirma o pagamento e retém o valor até a conclusão (tela SV12t). |
| 4. O comprovante fica disponível no detalhe do serviço, em PDF (telas SV24t, COMP_PDF) (RF-57). |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Pagamento recusado:* |
| 1. O sistema avisa e mantém o serviço aguardando pagamento (tela SV11t). |
| *A2: Serviço cancelado:* |
| 1. O valor é estornado e o tutor acompanha até o dinheiro voltar (telas SV21t, SV22t) (RF-58). |
| *A3: Cobrança extra:* |
| 1. O cuidador registra um valor extra por dano; o tutor aceita ou recusa com motivo, e a recusa vira disputa (telas SV18t, COB02, SV20t) (RF-59). |
| *A4: Histórico:* |
| 1. Tutor consulta e exporta o histórico financeiro (RF-60). |

**Telas:** [T-CUI-26](../04-prototipo/wireframes/cuidador/26-fin01-historico-financeiro.png), [T-CUI-27](../04-prototipo/wireframes/cuidador/27-fin02-exportar-periodo.png), [T-CUI-28](../04-prototipo/wireframes/cuidador/28-fin03-arquivo-exportado.png), [T-CUI-38](../04-prototipo/wireframes/cuidador/38-sv12c-cuidador-pago-valor-garantido.png), [T-CUI-48](../04-prototipo/wireframes/cuidador/48-cob01-registrar-cobranca-extra.png), [T-CUI-49](../04-prototipo/wireframes/cuidador/49-sv18c-cuidador-cobranca-extra-enviada.png), [T-CUI-50](../04-prototipo/wireframes/cuidador/50-sv19c-cuidador-cobranca-aceita.png), [T-CUI-51](../04-prototipo/wireframes/cuidador/51-sv20c-cuidador-cobranca-recusada-disputa.png), [T-CUI-53](../04-prototipo/wireframes/cuidador/53-sv22c-cuidador-cancelado-e-estornado.png), [T-CUI-54](../04-prototipo/wireframes/cuidador/54-sv24c-cuidador-detalhe-do-repasse.png), [T-TUT-101](../04-prototipo/wireframes/tutor/101-pay-pix-pagamento-via-pix.png), [T-TUT-113](../04-prototipo/wireframes/tutor/113-blk02-encaminhamento-e-reembolso.png), [T-TUT-79](../04-prototipo/wireframes/tutor/79-sv09t-tutor-nova-taxa-busca-entrega.png), [T-TUT-80](../04-prototipo/wireframes/tutor/80-sv10t-tutor-sem-busca-e-entrega.png), [T-TUT-81](../04-prototipo/wireframes/tutor/81-pay01-pagamento-do-servico.png), [T-TUT-82](../04-prototipo/wireframes/tutor/82-sv11t-tutor-pagamento-recusado.png), [T-TUT-83](../04-prototipo/wireframes/tutor/83-sv12t-tutor-pago-em-retencao.png), [T-TUT-91](../04-prototipo/wireframes/tutor/91-sv18t-tutor-cobranca-extra-decidir.png), [T-TUT-92](../04-prototipo/wireframes/tutor/92-sv19t-tutor-cobranca-extra-aceita.png), [T-TUT-93](../04-prototipo/wireframes/tutor/93-cob02-recusar-cobranca-com-motivo.png), [T-TUT-94](../04-prototipo/wireframes/tutor/94-sv20t-tutor-cobranca-recusada-disputa.png), [T-TUT-95](../04-prototipo/wireframes/tutor/95-sv21t-tutor-cancelado-estorno-em-andamento.png), [T-TUT-96](../04-prototipo/wireframes/tutor/96-sv22t-tutor-estornado.png), [T-TUT-97](../04-prototipo/wireframes/tutor/97-sv24t-tutor-comprovante-pago.png), [T-TUT-98](../04-prototipo/wireframes/tutor/98-sv26t-tutor-comprovante-estornado.png), [T-TUT-99](../04-prototipo/wireframes/tutor/99-comp-pdf-comprovante-gerado-pdf.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pagamento.svg](casos-de-uso-pagamento.svg) · **Tabelas:** `caregiver_profiles`, `services`

## UC-11 · Liquidar e repassar ao cuidador

| UC-11 · Liquidar e repassar ao cuidador |
|:---|
| *Atores:* Cuidador |
| *Requisitos:* RF-56, RF-61 |
| *Situação:* O protótipo da M3 desenha este caso de uso, mas o banco v5 não tem tabelas de pagamento, repasse, estorno nem cobrança extra (pendência P1). A decisão entre criar as tabelas ou retirar o pagamento está na [ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md), em revisão. |
| *Pré-condições:* Serviço concluído pelos dois lados. |
| *Pós-condições:* Valor repassado ao cuidador. |
| *FLUXO PRINCIPAL:* |
| 1. Cuidador cadastra os dados de recebimento (tela CO06) (RF-61). |
| 2. Ao concluir o serviço, o sistema solicita o repasse (tela SV15c) (RF-56). |
| 3. O repasse é concluído e o cuidador vê o detalhe do valor e dos descontos (telas SV16c, SV24c) (US-059). |
| 4. Cuidador consulta e exporta o histórico financeiro (telas FIN01 a FIN03) (RF-60). |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: Disputa aberta:* |
| 1. O repasse fica suspenso até a decisão da equipe (tela SV17c). |
| *A2: Cancelamento antes da execução:* |
| 1. O serviço é cancelado e o valor estornado ao tutor (telas SV21c, SV22c). |

**Telas:** [T-CUI-17](../04-prototipo/wireframes/cuidador/17-co06-dados-de-recebimento.png), [T-CUI-42](../04-prototipo/wireframes/cuidador/42-sv15c-cuidador-concluido-repasse-solicitado.png), [T-CUI-46](../04-prototipo/wireframes/cuidador/46-sv16c-cuidador-repasse-concluido.png), [T-CUI-47](../04-prototipo/wireframes/cuidador/47-sv17c-cuidador-repasse-suspenso-disputa.png), [T-CUI-54](../04-prototipo/wireframes/cuidador/54-sv24c-cuidador-detalhe-do-repasse.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pagamento.svg](casos-de-uso-pagamento.svg) · **Tabelas:** —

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

**Telas:** [T-CUI-19](../04-prototipo/wireframes/cuidador/19-c-sair-confirmar-saida-cuidador.png), [T-PUB-01](../04-prototipo/wireframes/pub/01-a01-boas-vindas-1-de-3.png), [T-PUB-02](../04-prototipo/wireframes/pub/02-a02-o-que-faz-o-tutor-2-de-3.png), [T-PUB-03](../04-prototipo/wireframes/pub/03-a03-o-que-faz-o-cuidador-3-de-3.png), [T-PUB-04](../04-prototipo/wireframes/pub/04-a04-escolha-do-perfil.png), [T-PUB-05](../04-prototipo/wireframes/pub/05-a05-cadastro-passo-1-dados.png), [T-PUB-06](../04-prototipo/wireframes/pub/06-a06-cadastro-passo-2-cpf.png), [T-PUB-07](../04-prototipo/wireframes/pub/07-a07-cadastro-passo-3-senha.png), [T-PUB-08](../04-prototipo/wireframes/pub/08-a08-conta-criada-com-sucesso.png), [T-PUB-09](../04-prototipo/wireframes/pub/09-a09-login-entrar.png), [T-PUB-10](../04-prototipo/wireframes/pub/10-a10-esqueci-a-senha.png), [T-PUB-11](../04-prototipo/wireframes/pub/11-a11-link-de-redefinicao-enviado.png), [T-PUB-12](../04-prototipo/wireframes/pub/12-a12-definir-nova-senha.png), [T-PUB-13](../04-prototipo/wireframes/pub/13-a13-senha-redefinida.png), [T-PUB-14](../04-prototipo/wireframes/pub/14-a06-err-cpf-invalido-excecao.png), [T-PUB-15](../04-prototipo/wireframes/pub/15-blk05-cpf-impedido-no-cadastro.png), [T-PUB-16](../04-prototipo/wireframes/pub/16-a07-err-senha-nao-confere-excecao.png), [T-PUB-17](../04-prototipo/wireframes/pub/17-a08c-conta-de-cuidador-criada.png), [T-TUT-17](../04-prototipo/wireframes/tutor/17-t-dev1-aparelhos-conectados.png), [T-TUT-18](../04-prototipo/wireframes/tutor/18-t-dev2-confirmar-encerrar-sessoes.png), [T-TUT-19](../04-prototipo/wireframes/tutor/19-t-sair-confirmar-saida-da-conta.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-conta-e-pets.svg](casos-de-uso-conta-e-pets.svg), [seq-criar-conta.svg](seq-criar-conta.svg) · **Tabelas:** `users`, `user_term_acceptances`, `user_roles`, `user_sessions`, `verification_codes`, `banned_cpfs`, `banned_cpf_attempts`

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

**Telas:** [T-TUT-04](../04-prototipo/wireframes/tutor/04-t-conta-minha-conta-e-privacidade-tutor.png), [T-TUT-08](../04-prototipo/wireframes/tutor/08-t-foto-foto-de-perfil-avatar.png), [T-TUT-09](../04-prototipo/wireframes/tutor/09-t-dados1-meus-dados-pessoais.png), [T-TUT-10](../04-prototipo/wireframes/tutor/10-t-dados2-dados-atualizados.png), [T-TUT-11](../04-prototipo/wireframes/tutor/11-t-end-editar-endereco-de-referencia.png), [T-TUT-15](../04-prototipo/wireframes/tutor/15-t-senha1-trocar-senha-verificar-e-mail.png), [T-TUT-16](../04-prototipo/wireframes/tutor/16-t-senha2-senha-alterada-com-sucesso.png), [T-TUT-20](../04-prototipo/wireframes/tutor/20-t-excl1-confirmar-exclusao-de-conta.png), [T-TUT-21](../04-prototipo/wireframes/tutor/21-t-excl2-conta-excluida-com-sucesso.png), [T-TUT-22](../04-prototipo/wireframes/tutor/22-t-dados-edit-editar-meus-dados.png), [T-TUT-46](../04-prototipo/wireframes/tutor/46-b02b-escolher-endereco-de-referencia.png), [T-TUT-62](../04-prototipo/wireframes/tutor/62-ch03-chat-conta-encerrada-somente-leitura.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-conta-e-pets.svg](casos-de-uso-conta-e-pets.svg) · **Tabelas:** `users`, `user_roles`, `verification_codes`, `data_deletion_requests`, `user_addresses`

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

**Telas:** [T-CUI-20](../04-prototipo/wireframes/cuidador/20-selo01-solicitar-selo-sem-anexo.png), [T-CUI-21](../04-prototipo/wireframes/cuidador/21-selo02-solicitar-selo-com-anexo.png), [T-CUI-22](../04-prototipo/wireframes/cuidador/22-selo03-solicitacao-enviada.png), [T-CUI-23](../04-prototipo/wireframes/cuidador/23-selo04-acompanhar-analise-do-selo.png), [T-CUI-24](../04-prototipo/wireframes/cuidador/24-selo05-selo-aprovado.png), [T-CUI-25](../04-prototipo/wireframes/cuidador/25-selo06-selo-nao-aprovado.png), [T-CUI-30](../04-prototipo/wireframes/cuidador/30-selo-motivo-motivo-detalhado-da-recusa.png), [T-TUT-49](../04-prototipo/wireframes/tutor/49-b03-selo-resultados-com-selo-certificado.png), [T-TUT-54](../04-prototipo/wireframes/tutor/54-b07b-perfil-com-selo-marina-rocha.png), [T-TUT-55](../04-prototipo/wireframes/tutor/55-b08-explicacao-do-selo-profissional.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg) · **Tabelas:** `badge_requests`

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

**Telas:** [T-CUI-09](../04-prototipo/wireframes/cuidador/09-c-notif-notificacoes-do-cuidador.png), [T-TUT-01](../04-prototipo/wireframes/tutor/01-t01-inicio-tutor.png), [T-TUT-02](../04-prototipo/wireframes/tutor/02-t02-agenda-meus-pedidos-tutor.png), [T-TUT-05](../04-prototipo/wireframes/tutor/05-t-notif-central-de-notificacoes-tutor.png), [T-TUT-06](../04-prototipo/wireframes/tutor/06-t-notif-pref-preferencias-de-notificacao.png), [T-TUT-07](../04-prototipo/wireframes/tutor/07-t-notif-ess-aviso-essencial.png), [T-TUT-71](../04-prototipo/wireframes/tutor/71-sv01t-tutor-pedido-pendente.png), [T-TUT-84](../04-prototipo/wireframes/tutor/84-sv13t-tutor-em-andamento.png), [T-TUT-85](../04-prototipo/wireframes/tutor/85-sv14t-tutor-confirmar-conclusao.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pos-servico-e-moderacao.svg](casos-de-uso-pos-servico-e-moderacao.svg) · **Tabelas:** `pets`, `services`, `notifications`, `notification_types`, `notification_preferences`, `push_devices`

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

**Telas:** [T-TUT-105](../04-prototipo/wireframes/tutor/105-sec01-acoes-da-conversa.png), [T-TUT-106](../04-prototipo/wireframes/tutor/106-sec02-motivo-da-denuncia.png), [T-TUT-107](../04-prototipo/wireframes/tutor/107-sec03-anexar-evidencias.png), [T-TUT-108](../04-prototipo/wireframes/tutor/108-sec04-denuncia-enviada-protocolo.png), [T-TUT-117](../04-prototipo/wireframes/tutor/117-sec-blk-confirmar-bloqueio-de-usuario.png), [T-TUT-118](../04-prototipo/wireframes/tutor/118-sec-list-minhas-denuncias.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pos-servico-e-moderacao.svg](casos-de-uso-pos-servico-e-moderacao.svg), [ativ-denuncia.svg](ativ-denuncia.svg) · **Tabelas:** `reports`, `report_evidence`, `user_blocks`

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

**Telas:** [T-CUI-08](../04-prototipo/wireframes/cuidador/08-ch-c02-chat-tutor-banido-excecao.png), [T-PUB-15](../04-prototipo/wireframes/pub/15-blk05-cpf-impedido-no-cadastro.png), [T-TUT-112](../04-prototipo/wireframes/tutor/112-blk01-aviso-cuidador-bloqueado.png), [T-TUT-113](../04-prototipo/wireframes/tutor/113-blk02-encaminhamento-e-reembolso.png), [T-TUT-114](../04-prototipo/wireframes/tutor/114-blk03-conta-bloqueada.png), [T-TUT-115](../04-prototipo/wireframes/tutor/115-blk04-mensagem-bloqueada.png) · **Diagramas:** [casos-de-uso.svg](casos-de-uso.svg), [casos-de-uso-pos-servico-e-moderacao.svg](casos-de-uso-pos-servico-e-moderacao.svg), [ativ-denuncia.svg](ativ-denuncia.svg) · **Tabelas:** `account_blocks`, `banned_cpfs`, `reports`
