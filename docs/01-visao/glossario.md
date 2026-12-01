# Glossário

Fábrica de Software I · Milestone 3 (Final) · Visão

Termos do domínio do Wagtail. Quando o termo tem correspondente no banco v5, a coluna "No banco" traz o nome atual da tabela ou coluna.

| Termo | Definição | Contexto no Wagtail | No banco |
|:---|:---|:---|:---|
| **Alerta de busca** | Pedido do tutor para ser avisado quando aparecer cuidador compatível na região. | Oferecido quando a busca não encontra ninguém. | `search_alerts` |
| **Arquivamento** | Retirada do pet da lista e das buscas por óbito, sem apagar o cadastro. | Mostra uma tela de acolhimento (RF-19). | `pets.deceased_at` |
| **Avaliação** | Nota de 1 a 5, com marcadores e comentário, dada depois do serviço concluído. | Nos dois sentidos: tutor avalia cuidador; cuidador avalia tutor e cada pet. | `caregiver_reviews`, `tutor_reviews`, `pet_reviews` |
| **Banimento de CPF** | Inclusão do CPF na lista de banidos, para impedir novo cadastro. | O CPF é guardado só como hash (RN05, RN08). | `banned_cpfs`, `banned_cpf_attempts` |
| **Bloqueio de conta** | Suspensão de uma conta aplicada pela equipe. | Pode vir de denúncia grave ou reincidente (RF-52, RN05). | `account_blocks` |
| **Bloqueio entre usuários** | Decisão de um usuário de não ver nem falar mais com outro. | Não depende da equipe. | `user_blocks` |
| **Cancelamento** | Encerramento do serviço antes da conclusão por uma das partes ou pela plataforma. | Guarda quem cancelou, quando e o motivo (RF-39). | `services.cancelled_at`, `cancellation_origin` |
| **Chat** | Conversa interna entre um tutor e um cuidador. | Uma conversa por par; o texto fica criptografado (RF-35). | `conversations`, `messages` |
| **Ciclo do serviço** | Sequência de status do serviço: pendente, aceito, confirmado, em andamento e concluído. | Também pode terminar recusado, expirado ou cancelado. Ver o diagrama de estados. | `services.status`, `service_status_history` |
| **Cobrança extra** | Valor cobrado pelo cuidador por dano durante o serviço, que o tutor pode contestar. | Desenhada no protótipo (COB01, SV18t, COB02); a tabela `extra_charges` saiu na v5 (P1). | — |
| **Compatibilidade** | Situação em que o pet atende a todos os filtros de aceite do cuidador. | Indicada na solicitação; sem ela o pedido não sai (RF-38). | `compat_block_attempts` |
| **Confirmação** | Momento em que o serviço passa a valer. | Acontece só depois que tutor e cuidador aceitam o termo de serviço (RF-41). | `services.status = confirmed`, `confirmed_at` |
| **Cuidador** | Pessoa do bairro que cuida do pet de outra pessoa. | Hospeda, passeia ou busca e entrega pets; configura preço, agenda e filtros (ACT-02). | `user_roles.role = caregiver`, `caregiver_profiles` |
| **Cópia do pet (snapshot)** | Dados do pet copiados no momento da solicitação. | Mantém o histórico do serviço mesmo se o pet for editado ou removido. | `service_pets.pet_snapshot` |
| **Denúncia** | Relato de conduta indevida de um usuário, com motivo e provas. | Recebe protocolo e é analisada pela equipe (RF-51). | `reports`, `report_evidence` |
| **Disponibilidade semanal** | Dias e horários em que o cuidador atende, repetidos toda semana. | Usada na busca por período (RF-26). | `caregiver_weekly_availability` |
| **Disputa** | Conflito sobre um serviço, mediado pela equipe. | As partes enviam manifestações e provas; a equipe decide no prazo. Telas DISP01 a DISP03; nenhum RF a cobre. | `disputes`, `dispute_entries` |
| **Endereço de referência** | Endereço usado como ponto de partida da busca por proximidade. | Bairro e cidade abertos; rua, número e CEP criptografados (RF-13). | `user_addresses.is_reference` |
| **Equipe da plataforma** | Equipe interna que modera a plataforma. | Analisa selos, denúncias e disputas e aplica bloqueios (ACT-03). | `staff_users` |
| **Espécie** | Tipo de animal (cão, gato, coelho, ave etc.). | Filtra a busca e os filtros de aceite do cuidador. | `species`, `caregiver_species` |
| **Estorno** | Devolução ao tutor do valor de um serviço cancelado. | Desenhado no protótipo (SV21t, SV22t); sem tabela no banco v5 (P1). | — |
| **Exclusão lógica** | Marcação de um registro como excluído por data, sem apagar a linha. | Usada em pets, endereços e contas. | `deleted_at` |
| **Expiração** | Fim automático de um pedido que o cuidador não respondeu no prazo. | O serviço passa para expirado. | `services.expires_at`, `status = expired` |
| **Filtros de aceite** | Condições do cuidador para aceitar um pet: espécie, porte, medicação e número máximo de animais. | Barram a solicitação de pet incompatível (RF-27, RN04). | `caregiver_profiles`, `caregiver_species`, `caregiver_sizes` |
| **Granularidade** | Unidade em que o cuidador organiza a agenda de um serviço: hora, dia ou semana. | Passeio por hora, hospedagem por dia ou semana (RF-32). | `caregiver_services.granularity` |
| **Indisponibilidade** | Período pontual em que o cuidador não atende (férias, compromissos). | Tira o cuidador da busca naquele período. | `caregiver_unavailability` |
| **Marcador** | Etiqueta pronta usada na avaliação (destaque do cuidador, problema com o tutor, comportamento do pet). | O marcador "Outro" exige texto (RF-45). | `review_tags` |
| **Notificação essencial** | Aviso que o usuário não pode desligar. | Garantida por trigger (US-097). | `notification_types.is_essential` |
| **Pagamento em retenção** | Valor pago pelo tutor que a plataforma segura até a conclusão do serviço. | Desenhado no protótipo (SV12t, SV12c); sem tabela no banco v5 (P1). | — |
| **Papel ativo** | Papel com que o usuário está usando a conta no momento. | Uma conta pode ter os dois papéis; a troca é feita sem novo cadastro (P2). | `users.active_role` |
| **Pausa do perfil** | Desativação temporária do perfil do cuidador. | Some da busca até a data informada (US-022). | `caregiver_profiles.is_active`, `pause_ends_at` |
| **Pedido** | Nome da solicitação do ponto de vista do cuidador. | Aparece na agenda e no chat para aceitar ou recusar (RF-37). | `services` |
| **Pet** | Animal de estimação cadastrado pelo tutor. | Tem espécie, porte, nascimento, alergias, medicações e temperamento. | `pets` |
| **Porte** | Tamanho do animal: pequeno, médio ou grande. | Filtro de aceite do cuidador e dado do pet. | `pets.size`, `caregiver_sizes` |
| **Raio de busca** | Distância máxima, em km, entre o tutor e o cuidador nos resultados. | Tem valor padrão por usuário (RF-21). | `users.default_search_radius_km`, `search_alerts.radius_km` |
| **Registro de acesso ao endereço** | Log de quem viu o endereço exato de quem, em qual serviço. | Não aceita alteração nem exclusão (RF-53, LGPD). | `address_access_logs` |
| **Repasse** | Transferência ao cuidador do valor do serviço concluído. | Desenhado no protótipo (SV15c, SV16c, SV24c); sem tabela no banco v5 (P1). | — |
| **Reputação** | Nota média e número de avaliações de um usuário. | Mostrada no perfil do cuidador (RF-46) e consultada para o tutor (RN11). | `caregiver_reviews`, `tutor_reviews` |
| **Retenção de dados** | Dados que precisam ser guardados por obrigação legal mesmo depois do pedido de exclusão. | Registrada no pedido de exclusão da conta (LGPD). | `data_deletion_requests.retained_note` |
| **Retorno sobre o pet** | Relato do cuidador ao fim do serviço sobre alimentação, comportamento e medicação. | Opcional, pode ter foto (RF-47). | `service_pet_reports` |
| **Selo de profissional** | Marca dada ao cuidador com formação técnica comprovada. | Aparece no perfil e na busca depois da análise da equipe (RF-28, RF-29, RN06). | `badge_requests` |
| **Serviço** | Cuidado contratado entre um tutor e um cuidador, do pedido à conclusão. | Tem tipo, período, pets, valor e status. | `services` |
| **Solicitação** | Pedido formal de serviço enviado pelo tutor ao cuidador. | Sai pelo chat como um cartão e cria o serviço com status pendente (RF-36). | `services.status = pending`, `messages.kind = service_request` |
| **Taxa de busca e entrega** | Valor cobrado quando o cuidador busca e devolve o pet. | Sem coluna própria no banco v5 (P3). | `services.pickup_mode`, `total_amount_cents` |
| **Temperamento** | Comportamento típico do pet (medroso, agressivo, dócil, brincalhão, agitado). | Ajuda o cuidador a decidir se aceita o pedido. | `pet_temperaments` |
| **Tentativa barrada** | Solicitação que não saiu porque o pet não era compatível. | Fica registrada com as restrições que barraram o pedido. | `compat_block_attempts` |
| **Termo de serviço** | Termo de responsabilidade sobre incidentes, danos ou fuga, aceito em cada contratação. | Exigido dos dois lados antes da confirmação (RF-40, RN02). | `terms_versions.kind = service`, `service_term_acceptances` |
| **Termos de uso** | Regras de uso da plataforma aceitas no cadastro. | Cada aceite fica registrado com a versão vigente. | `terms_versions.kind = terms_of_use`, `user_term_acceptances` |
| **Tipo de serviço** | Modalidade do cuidado: hospedagem, passeio, visita ou busca e entrega. | O tutor escolhe na solicitação (RF-33). | `service_types` |
| **Tutor** | Pessoa dona do pet. | Cadastra os pets, busca cuidadores, solicita serviços e avalia o cuidador (ACT-01). | `user_roles.role = tutor` |
| **Visitante** | Pessoa sem conta na plataforma. | Vê as boas-vindas e pode criar a conta (ACT-04). | — |
