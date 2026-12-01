"""Especificação dos casos de uso UC-01 a UC-17 (catálogo do grupo).

Os fluxos de UC-01, UC-02, UC-03, UC-06, UC-07, UC-08, UC-12 e UC-17 vêm das especificações da M3
(numeração antiga UC03, UC04, UC06, UC13, UC15, UC09, UC01 e UC20), renumeradas e completadas.
Cada campo cita as tabelas do banco v5 que sustentam o passo.
"""

# numeração dos rascunhos da M3 (UC01 a UC21) -> catálogo do grupo
UC_OLD_TO_NEW = [
    ("UC01", "Criar conta e entrar", "UC-12"), ("UC02", "Gerenciar a própria conta", "UC-13"),
    ("UC03", "Gerenciar pets", "UC-01"), ("UC04", "Buscar cuidadores", "UC-02"),
    ("UC05", "Conversar pelo chat", "UC-03"), ("UC06", "Solicitar serviço", "UC-03"),
    ("UC07", "Verificar compatibilidade do pet", "UC-03 (passo de validação)"), ("UC08", "Cancelar solicitação", "UC-03 (fluxo alternativo)"),
    ("UC09", "Aceitar termo de serviço", "UC-08"), ("UC10", "Avaliar cuidador", "UC-04"),
    ("UC11", "Configurar perfil e agenda", "UC-05"), ("UC12", "Pedir selo de profissional", "UC-14"),
    ("UC13", "Aceitar ou recusar solicitação", "UC-06"), ("UC14", "Acompanhar agenda e serviços", "UC-06 (agenda) e UC-15 (tela inicial do tutor)"),
    ("UC15", "Avaliar tutor e pet", "UC-07"), ("UC16", "Enviar retorno sobre o pet", "UC-07 (passo final)"),
    ("UC17", "Denunciar ou bloquear usuário", "UC-16"), ("UC18", "Receber notificações", "UC-15"),
    ("UC19", "Analisar pedido de selo", "UC-17"), ("UC20", "Analisar denúncia e bloquear conta", "UC-17"),
    ("UC21", "Mediar disputa do serviço", "UC-17"),
]

PAY_NOTE = ("O protótipo da M3 desenha este caso de uso, mas o banco v5 não tem tabelas de pagamento, repasse, estorno nem cobrança extra "
            "(pendência P1). A decisão entre criar as tabelas ou retirar o pagamento está na "
            "[ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md), em revisão.")

UC_SPECS = {
    "UC-01": {
        "pre": "Tutor autenticado.",
        "pos": "Pet cadastrado, alterado, removido ou arquivado por óbito.",
        "main": [
            "Tutor abre \"Meus pets\" (grade de 2 por linha, RF-15).",
            "Toca em \"Adicionar pet\" e informa nome, espécie, porte, data de nascimento (pode ser estimada), alergias, medicações e temperamento (RF-14).",
            "O sistema valida e salva o pet em `pets`, `pet_allergies`, `pet_medications` e `pet_temperaments`.",
            "Tutor toca no card para ver os detalhes na gaveta, com alergias e medicação em destaque (RF-16).",
        ],
        "alt": [
            ("A1: Editar pet", ["Tutor escolhe \"Editar\" no detalhe e altera os dados (RF-17).", "O sistema grava e atualiza `pets.updated_at` (US-077)."]),
            ("A2: Declarar óbito", ["Tutor escolhe \"Declarar óbito\" no detalhe.", "O sistema grava `deceased_at`, tira o pet das buscas e mostra a tela de acolhimento (RF-19)."]),
            ("A3: Remover pet", ["Tutor confirma a remoção (US-079).", "O sistema grava `deleted_at`. O pet continua nos serviços antigos pela cópia em `service_pets.pet_snapshot` (RF-18)."]),
            ("A4: Campo obrigatório em branco", ["O sistema indica o campo pendente e mantém o que já foi preenchido (US-070)."]),
        ],
    },
    "UC-02": {
        "pre": "Tutor autenticado com ao menos 1 pet (RF-14).",
        "pos": "Lista de cuidadores compatíveis, ordenada por distância.",
        "main": [
            "Tutor escolhe o pet, o tipo de serviço e o período (RF-20).",
            "O sistema usa o endereço de referência ou a localização do navegador e o raio padrão (`users.default_search_radius_km`) (RF-21, RNF-03).",
            "O sistema filtra por espécie, porte, medicação, quantidade de animais, disponibilidade semanal, indisponibilidades e pausa do perfil (RF-22).",
            "O sistema mostra foto, nome, distância, preço, nota e selo (RF-23).",
            "Tutor abre o perfil completo de um cuidador, com avaliações, preço e restrições de aceite (RF-24).",
        ],
        "alt": [
            ("A1: Nenhum resultado", ["O sistema explica o motivo e oferece aumentar o raio ou criar um alerta de busca (`search_alerts`)."]),
            ("A2: Localização negada", ["O sistema usa o endereço de referência cadastrado (US-132)."]),
            ("A3: Favoritar", ["Tutor marca o cuidador como favorito (`favorite_caregivers`)."]),
        ],
    },
    "UC-03": {
        "pre": "Tutor autenticado; cuidador encontrado na busca (UC-02).",
        "pos": "Serviço criado com status `pending` e cartão da solicitação no chat.",
        "main": [
            "Tutor abre a conversa com o cuidador (uma por par em `conversations`) e combina os detalhes pelo chat (RF-35).",
            "Tutor monta a solicitação: tipo de serviço, período, pets e quem leva o pet (RF-33, RF-36).",
            "O sistema verifica a compatibilidade dos pets com os filtros do cuidador (RF-38, RN04).",
            "Tutor revisa o resumo e envia (US-043).",
            "O sistema cria o serviço com prazo de resposta (`expires_at`) e guarda a cópia dos pets em `service_pets.pet_snapshot`.",
            "O sistema envia o cartão da solicitação no chat (`messages.kind = service_request`) e notifica o cuidador.",
        ],
        "alt": [
            ("A1: Pet incompatível", ["No passo 3, algum filtro barra o pedido.", "O sistema registra a tentativa em `compat_block_attempts` e mostra o motivo (RN04, US-047). O pedido não sai."]),
            ("A2: Cancelar antes da confirmação", ["Tutor cancela a solicitação pendente ou aceita e informa o motivo (RF-39, US-049).",
                                                   "O sistema grava `cancelled_at`, `cancellation_origin` e o motivo, e o status passa para `cancelled`."]),
            ("A3: Mensagem reenviada", ["O aparelho reenvia a mesma mensagem.", "O índice único com `client_message_id` impede a duplicidade (RNF-04)."]),
        ],
    },
    "UC-04": {
        "pre": "Serviço com status `completed`.",
        "pos": "Avaliação do cuidador registrada e reputação atualizada.",
        "main": [
            "Tutor abre a avaliação pela tela inicial ou pela notificação de serviço concluído.",
            "Dá a nota de 1 a 5, escolhe marcadores de destaque e, se quiser, escreve um comentário (RF-43).",
            "O sistema valida a nota e o escopo dos marcadores por trigger e grava em `caregiver_reviews` e `caregiver_review_tags`.",
            "O perfil do cuidador passa a mostrar a nova nota média e o número de avaliações (RF-46).",
        ],
        "alt": [
            ("A1: Sem comentário", ["Tutor envia só a nota (US-083). O comentário é opcional."]),
            ("A2: Serviço já avaliado", ["O índice único em `caregiver_reviews (service_id)` impede uma segunda avaliação do mesmo serviço."]),
        ],
    },
    "UC-05": {
        "pre": "Usuário autenticado com o papel `caregiver`.",
        "pos": "Perfil de oferta salvo e visível na busca (ou pausado).",
        "main": [
            "Cuidador abre o perfil de oferta.",
            "Informa os serviços que oferece, com preço por hora ou diária e a granularidade da agenda (`caregiver_services`, RF-25, RF-32).",
            "Marca as espécies que atende, com a experiência em cada uma (`caregiver_species`, RF-31), e os portes (`caregiver_sizes`).",
            "Define os filtros de aceite: pets medicados e máximo de animais por vez (`caregiver_profiles`, RF-27).",
            "Publica a disponibilidade semanal e os períodos em que não atende (`caregiver_weekly_availability`, `caregiver_unavailability`, RF-26).",
            "Informa se oferece busca e entrega do pet (`offers_pickup_delivery`, RF-34).",
        ],
        "alt": [
            ("A1: Pausar o perfil", ["Cuidador pausa o perfil até uma data (`is_active`, `pause_ends_at`) e some da busca (US-022)."]),
            ("A2: Sem papel de cuidador", ["O trigger `trg_check_caregiver_profile_insert` recusa o perfil de quem não tem o papel `caregiver`."]),
            ("A3: Editar ou remover configuração", ["Cuidador altera ou remove qualquer item a qualquer momento (RF-30)."]),
        ],
    },
    "UC-06": {
        "pre": "Serviço com status `pending`.",
        "pos": "Serviço `accepted` ou `refused`.",
        "main": [
            "Cuidador abre a solicitação pelo chat ou pela agenda do dia (RF-49).",
            "Confere pets, período e valor.",
            "Aceita a solicitação (RF-37).",
            "O sistema muda o status para `accepted`, grava o histórico por trigger e notifica o tutor.",
            "O serviço segue para o aceite do termo (UC-08, «include»).",
        ],
        "alt": [
            ("A1: Recusar", ["Cuidador recusa e escolhe o motivo (agenda cheia, pet incompatível, outro).", "O sistema muda para `refused` e notifica o tutor."]),
            ("A2: Prazo vencido", ["Sem resposta até `expires_at`, o serviço passa para `expired`."]),
        ],
    },
    "UC-07": {
        "pre": "Serviço `completed`.",
        "pos": "Avaliação do tutor e de cada pet registrada; retorno sobre o pet enviado (opcional).",
        "main": [
            "Ao encerrar o serviço, o cuidador pode enviar o retorno sobre alimentação, comportamento e medicação, com foto (`service_pet_reports`, RF-47).",
            "Cuidador dá a nota de 1 a 5 ao tutor e marca as categorias de problema, se houver (RF-44, RF-45).",
            "Avalia cada pet do serviço (`pet_reviews`).",
            "O sistema valida o escopo das categorias e a nota por trigger.",
        ],
        "alt": [
            ("A1: Categoria \"Outro\"", ["Sem texto livre, o banco recusa a categoria (RF-45)."]),
            ("A2: Tutor com avaliações baixas", ["A reputação do tutor fica visível para outros cuidadores, sem bloqueio automático (RN11)."]),
        ],
    },
    "UC-08": {
        "pre": "Serviço com status `accepted`.",
        "pos": "Serviço `confirmed` depois dos dois aceites.",
        "main": [
            "Cada parte abre o termo de serviço vigente (`terms_versions.kind = service`) e rola o texto até o fim.",
            "A parte marca o aceite (RF-40, RN02).",
            "O sistema registra o aceite com a versão do termo, a hora da leitura e o IP. O registro não pode ser alterado nem apagado (trigger).",
            "Quando as duas partes aceitam, o sistema confirma o serviço (RF-41) e mostra a tela de confirmação com data e valor (RF-42).",
            "O endereço exato passa a ser visível só para a outra parte do serviço, e cada acesso fica em `address_access_logs` (RF-53).",
        ],
        "alt": [
            ("A1: Só uma parte aceitou", ["O serviço continua `accepted` e a tela mostra o que falta para confirmar (US-053)."]),
            ("A2: Aceite duplicado", ["O índice único `service_term_acceptances (service_id, party)` impede um segundo aceite da mesma parte."]),
        ],
    },
    "UC-09": {
        "pay": True, "pre": "Tutor autenticado.", "pos": "Forma de pagamento salva, com só a bandeira e os últimos dígitos visíveis.",
        "main": ["Tutor abre \"Meus dados de pagamento\" em Minha conta (tela T_PAG_SAVED).",
                 "Cadastra um cartão (tela T_PAG_ADD) (RF-54).",
                 "O sistema mostra só a bandeira e os últimos dígitos; o número completo não fica salvo (RNF-06)."],
        "alt": [("A1: Trocar a forma padrão", ["Tutor escolhe outra forma de pagamento como padrão (US-032)."])],
    },
    "UC-10": {
        "pay": True, "pre": "Serviço confirmado, aguardando pagamento (tela SV08t).", "pos": "Serviço pago, com o valor retido até a conclusão.",
        "main": ["Tutor abre o pagamento do serviço e confere o total, com a taxa de busca e entrega quando houver (telas PAY01, SV09t) (RF-34, RF-55).",
                 "Paga com o cartão salvo ou com Pix (telas PAY01, PAY_PIX).",
                 "O sistema confirma o pagamento e retém o valor até a conclusão (tela SV12t).",
                 "O comprovante fica disponível no detalhe do serviço, em PDF (telas SV24t, COMP_PDF) (RF-57)."],
        "alt": [("A1: Pagamento recusado", ["O sistema avisa e mantém o serviço aguardando pagamento (tela SV11t)."]),
                ("A2: Serviço cancelado", ["O valor é estornado e o tutor acompanha até o dinheiro voltar (telas SV21t, SV22t) (RF-58)."]),
                ("A3: Cobrança extra", ["O cuidador registra um valor extra por dano; o tutor aceita ou recusa com motivo, e a recusa vira disputa (telas SV18t, COB02, SV20t) (RF-59)."]),
                ("A4: Histórico", ["Tutor consulta e exporta o histórico financeiro (RF-60)."])],
    },
    "UC-11": {
        "pay": True, "pre": "Serviço concluído pelos dois lados.", "pos": "Valor repassado ao cuidador.",
        "main": ["Cuidador cadastra os dados de recebimento (tela CO06) (RF-61).",
                 "Ao concluir o serviço, o sistema solicita o repasse (tela SV15c) (RF-56).",
                 "O repasse é concluído e o cuidador vê o detalhe do valor e dos descontos (telas SV16c, SV24c) (US-059).",
                 "Cuidador consulta e exporta o histórico financeiro (telas FIN01 a FIN03) (RF-60)."],
        "alt": [("A1: Disputa aberta", ["O repasse fica suspenso até a decisão da equipe (tela SV17c)."]),
                ("A2: Cancelamento antes da execução", ["O serviço é cancelado e o valor estornado ao tutor (telas SV21c, SV22c)."])],
    },
    "UC-12": {
        "pre": "Visitante sem conta.",
        "pos": "Conta criada com o papel escolhido e aceite dos termos de uso registrado; ou usuário autenticado.",
        "main": [
            "Visitante passa pelas telas de boas-vindas (RF-06) ou pula a apresentação (US-012).",
            "Informa nome, telefone, e-mail (opcional), senha, CPF e o papel: tutor ou cuidador (RF-01, RF-02, RF-07).",
            "O sistema gera o hash do CPF e confere a lista de CPFs banidos.",
            "O sistema cria o usuário, o papel em `user_roles` e o aceite dos termos de uso em `user_term_acceptances`.",
            "O sistema abre a tela inicial do papel escolhido.",
        ],
        "alt": [
            ("A1: CPF banido", ["No passo 3, o CPF está em `banned_cpfs`.", "O sistema registra a tentativa em `banned_cpf_attempts` e recusa o cadastro (RN05, RN08)."]),
            ("A2: Contato já usado", ["E-mail ou telefone já existe.", "O sistema avisa e mantém os dados preenchidos para correção (US-002)."]),
            ("A3: Entrar", ["Usuário com conta informa telefone ou e-mail e senha (RF-03).", "O sistema abre uma sessão em `user_sessions`."]),
            ("A4: Esqueci a senha", ["Usuário pede a recuperação (RF-04).", "O sistema envia um código (`verification_codes.purpose = password_reset`) e o usuário define a nova senha."]),
            ("A5: Sair", ["Usuário sai da conta ou de todos os aparelhos (RF-05, US-010).", "O sistema revoga a sessão ou todas as sessões (`revoked_at`)."]),
        ],
    },
    "UC-13": {
        "pre": "Usuário autenticado.",
        "pos": "Dados da conta atualizados, ou pedido de exclusão registrado.",
        "main": [
            "Usuário abre \"Minha conta\" e vê nome, foto, tipo de conta e contato (RF-08).",
            "Edita nome, e-mail ou telefone; o novo contato é confirmado por código (`verification_codes.purpose = contact_change`) (RF-09).",
            "Troca a foto pela câmera ou galeria, ou escolhe um avatar (`photo_url`, `avatar_key`) (RF-10).",
            "Troca a senha com confirmação por código (`password_change`) (RF-11).",
            "Informa ou ajusta o endereço de referência (`user_addresses.is_reference`) (RF-13).",
        ],
        "alt": [
            ("A1: E-mail já em uso", ["O sistema avisa que o novo e-mail pertence a outra conta e não altera (US-107)."]),
            ("A2: Senha fraca", ["O sistema recusa e explica o critério (US-111)."]),
            ("A3: Excluir a conta", ["Usuário confirma a exclusão e vê o que perde (RF-12, US-113).",
                                    "O sistema registra o pedido em `data_deletion_requests` com prazo (`due_at`) e anota o que precisa ser retido por obrigação legal (`retained_note`)."]),
        ],
    },
    "UC-14": {
        "pre": "Cuidador autenticado.",
        "pos": "Pedido de selo em análise; selo exibido quando aprovado.",
        "main": [
            "Cuidador anexa o comprovante de formação técnica (PDF, JPEG ou PNG) (RF-28).",
            "O sistema grava o pedido em `badge_requests` com status `under_review`.",
            "Cuidador acompanha a análise (US-036).",
            "Com o pedido aprovado pela equipe (UC-17), o selo aparece no perfil e nos resultados da busca (RF-29, RN06).",
        ],
        "alt": [("A1: Pedido recusado", ["O sistema mostra o resumo da decisão (`decision_summary`) e o cuidador pode enviar novo comprovante."])],
    },
    "UC-15": {
        "pre": "Usuário autenticado.",
        "pos": "Usuário informado sobre pets, serviços e eventos da plataforma.",
        "main": [
            "Tutor abre a tela inicial e vê os pets e as solicitações com status (pendente, confirmado, concluído), com o que exige ação primeiro (RF-48, US-093).",
            "O sistema envia notificações de novas mensagens, aceite ou recusa de solicitação e avaliações recebidas (`notifications`, RF-50).",
            "Usuário ajusta as preferências por tipo e canal (`notification_preferences`, US-097).",
        ],
        "alt": [("A1: Desligar notificação essencial", ["O trigger `trg_guard_essential_notifications_*` recusa a preferência (US-097)."])],
    },
    "UC-16": {
        "pre": "Usuário autenticado; conversa ou perfil do outro usuário aberto.",
        "pos": "Denúncia registrada com protocolo, ou usuário bloqueado.",
        "main": [
            "Usuário escolhe \"Denunciar\" no chat ou no perfil (RF-51).",
            "Escolhe o motivo (ameaça, pet em risco, golpe, conteúdo impróprio, spam, outro) e descreve o ocorrido.",
            "Anexa provas: mensagem do chat ou arquivo (`report_evidence`, US-127).",
            "O sistema gera o protocolo e grava a denúncia com status `under_review`.",
        ],
        "alt": [("A1: Bloquear usuário", ["Usuário bloqueia o outro (`user_blocks`).", "Os dois deixam de se ver na busca e no chat."])],
    },
    "UC-17": {
        "pre": "Membro da equipe autenticado (`staff_users`); denúncia, pedido de selo ou disputa em análise.",
        "pos": "Item decidido e as partes avisadas; se for o caso, conta bloqueada e CPF banido.",
        "main": [
            "A equipe abre a denúncia pelo protocolo e confere as provas.",
            "Decide se procede (`upheld`) ou arquiva (`dismissed`).",
            "Em caso grave ou reincidente, aplica o bloqueio da conta (`account_blocks`) e inclui o CPF na lista de banidos (RF-52, RN05).",
            "O sistema avisa as partes pela notificação.",
        ],
        "alt": [
            ("A1: Analisar pedido de selo", ["A equipe confere o comprovante e aprova ou recusa (`badge_requests.status`, RN06)."]),
            ("A2: Mediar disputa", ["A equipe recebe as manifestações das partes (`dispute_entries`) e decide até `decision_due_at` (a favor do tutor, do cuidador ou acordo)."]),
            ("A3: Liberar bloqueio", ["A equipe registra a liberação com o motivo (`lifted_at`, `lift_reason`)."]),
        ],
    },
}
