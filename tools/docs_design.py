"""Design Thinking (personas, mapas de empatia, mapa de experiência e jornadas) e características dos requisitos.

Base: versão da branch _v01_guerini, corrigida para o protótipo final (página ML3 - FLUXO - SD).
As personas usam os usuários de exemplo do protótipo: João Pedro, tutor do Rex (telas C03 e CH_C01),
e Marina Rocha, cuidadora com selo (telas B03_SELO e B07b). Cada item aponta a tela que o atende.
"""

PERSONAS = [
    {
        "titulo": "Persona 1 · Tutor",
        "nome": "João Pedro, tutor do Rex",
        "perfil": "Morador do bairro, trabalha em horário comercial e viaja em feriados. O Rex é um cão dócil de 3 anos que toma um comprimido às 8h e outro às 20h, sempre com comida.",
        "telas_perfil": ["C03", "CH_C01", "SV08t"],
        "itens": [
            ("Objetivos", "Encontrar perto de casa um cuidador de confiança que aceite um pet medicado, para hospedagem, passeio ou visita.", ["B01", "B06"]),
            ("Necessidades", "Cadastrar uma vez a ficha do Rex (saúde, alergias, medicação e temperamento), filtrar cuidadores compatíveis, ver selo e avaliações e conversar sem expor o telefone.", ["P03", "P09", "B05", "B07b", "CH01"]),
            ("Dores", "Depender de indicação em grupos de bairro, sem saber quem está livre, sem avaliações e sem nada por escrito sobre o combinado.", []),
            ("Expectativas", "Formalizar o combinado com um termo aceito pelos dois lados, acompanhar o serviço, receber o retorno sobre o Rex, combinar o pagamento no chat e avaliar o cuidador.", ["TERM_OK", "SV08t", "SV13t", "AV01"]),
        ],
    },
    {
        "titulo": "Persona 2 · Cuidadora",
        "nome": "Marina Rocha, cuidadora com selo",
        "perfil": "Tem curso técnico em veterinária e experiência com pets que tomam medicação contínua. Oferece passeio, visita e hospedagem para ter renda extra no bairro.",
        "telas_perfil": ["B07b", "B03_SELO"],
        "itens": [
            ("Objetivos", "Ganhar visibilidade no bairro, organizar a agenda sem conflito e destacar a formação com o selo de profissional.", ["C01", "C02", "SELO05"]),
            ("Necessidades", "Definir preços de referência, agenda semanal e bloqueios, espécies e filtros de aceite (porte, medicação e número de animais) e receber pedidos claros.", ["CO01", "CO02", "CO03b", "CO04", "CO05"]),
            ("Dores", "Receber pedidos de pets que não pode atender, perder tempo respondendo as mesmas perguntas e não ter histórico do tutor e do pet.", []),
            ("Expectativas", "Aceitar ou recusar com motivo, conversar pelo chat interno, enviar o retorno sobre o pet e avaliar o tutor e o pet ao fim.", ["SV01c", "REQ_RECUSAR", "RET01", "AV03", "AV04"]),
        ],
    },
]

EMPATIA = [
    ("Tutor (João Pedro)", [
        ("Pensa e sente", "Preocupa-se com o bem-estar do Rex durante a viagem; teme que o cuidador esqueça a medicação; quer proteger o endereço e os dados pessoais."),
        ("Ouve", "Indicações de vizinhos e relatos de experiências ruins nos grupos do bairro."),
        ("Vê", "Anúncios soltos em grupos de WhatsApp e Facebook, sem avaliação nem agenda; hotéis para pets caros ou longe."),
        ("Fala e faz", "Pede indicação de última hora, troca muitas mensagens para saber quem está livre e repete a rotina do Rex a cada conversa."),
        ("Dores", "Sem filtro de compatibilidade, sem avaliações confiáveis, sem termo de responsabilidade e com medo de passar telefone e endereço antes de fechar."),
        ("Ganhos", "Busca por proximidade, ficha do pet reaproveitada nas solicitações, selo, termo aceito pelos dois lados, retorno sobre o pet e avaliação mútua."),
    ]),
    ("Cuidador (Marina Rocha)", [
        ("Pensa e sente", "Quer ganhar a confiança da vizinhança, evitar imprevistos com pets que não pode atender e respeitar o próprio limite de animais."),
        ("Ouve", "Tutores perguntando preço e disponibilidade por mensagem; dúvidas sobre o preparo para cuidar de animais."),
        ("Vê", "Concorrência informal sem respaldo e dificuldade de mostrar a formação de forma profissional."),
        ("Fala e faz", "Responde mensagens repetidas sobre portes aceitos e horários livres; anota os compromissos à mão."),
        ("Dores", "Pedidos incompatíveis, agenda desorganizada, nenhum histórico do temperamento do pet e combinado sem registro."),
        ("Ganhos", "Selo verificado, bloqueio automático de pedido incompatível, agenda semanal com bloqueios, termo de responsabilidade e avaliação de tutor e pet."),
    ]),
]

# fase, tutor, cuidador, ponto de atenção, como o Wagtail responde, telas
EXPERIENCIA = [
    ("1. Cadastro e preparação", "Cria a conta com CPF e cadastra o pet em 7 passos.", "Cria a conta com CPF e configura preços, agenda, espécies e filtros de aceite.",
     "Cadastro longo e receio de informar CPF e endereço.", "Passos curtos, CPF guardado como hash e endereço oculto até a confirmação (RNF-05).",
     ["A05", "A06", "P03", "P09", "CO01", "CO05"]),
    ("2. Descoberta e busca", "Escolhe o serviço, o período e a localização e compara cuidadores compatíveis.", "Aparece nas buscas compatíveis com nota, distância e selo.",
     "Localização negada ou ninguém no raio.", "Busca pelo endereço de referência (RNF-03), ajuste do raio e explicação quando não há resultado.",
     ["B00", "B01", "B02c", "B04", "B06", "B_EMPTY"]),
    ("3. Chat e solicitação", "Conversa pelo chat e envia a solicitação com os pets e o período.", "Recebe o pedido e aceita ou recusa com motivo.",
     "Pet incompatível com os filtros do cuidador.", "Envio barrado com a restrição explicada (RF-38, RN04) e tentativa registrada.",
     ["CH01", "REQ01", "REQ02", "REQ02b", "SV01c", "REQ_RECUSAR"]),
    ("4. Termos e execução", "Lê o termo até o fim, aceita e combina o pagamento no chat.", "Lê e aceita o termo, recebe o pet e envia o retorno sobre ele.",
     "Leitura apressada do termo e exposição do endereço.", "Aceite só depois da leitura completa, registro imutável do aceite e log de quem viu o endereço (RF-53).",
     ["SV06t", "TERM_OK", "SV08t", "SEC_ADDR02", "SV13c", "RET01"]),
    ("5. Conclusão e avaliação", "Confirma a conclusão e avalia o cuidador.", "Avalia o tutor e cada pet.",
     "Conflito ou conduta grave.", "Avaliação nos dois sentidos, denúncia com protocolo e bloqueio com banimento do CPF (RF-51, RF-52).",
     ["SV14t", "AV01", "AV03", "AV04", "SEC02", "BLK03"]),
]

JORNADAS = [
    ("Jornada do tutor", "Encontrar um cuidador perto e compatível com o pet, formalizar o combinado e acompanhar o cuidado até a avaliação.", [
        ("Entrada e conta", "Boas-vindas em 3 telas, escolha do perfil de tutor e cadastro com CPF.", ["A01", "A04", "A05", "A06", "A08"]),
        ("Ficha do pet", "Cadastro em 7 passos (foto e nome, idade e espécie, raça e porte, temperamento, alergias, medicações e revisão).", ["P03", "P04", "P06", "P09", "P10"]),
        ("Busca", "Escolha do serviço, do período e da localização; cuidadores ordenados por distância, com nota, preço de referência e selo.", ["B00", "B01", "B02", "B06", "B07"]),
        ("Chat e solicitação", "Conversa sem expor o telefone e envio da solicitação com a compatibilidade verificada.", ["CH01", "REQ01", "REQ03", "REQ04"]),
        ("Termos e confirmação", "Leitura e aceite do termo pelos dois lados; serviço confirmado e pagamento combinado no chat.", ["SV04t", "TERM_OK", "SV08t"]),
        ("Execução e avaliação", "Acompanhamento do serviço, confirmação da conclusão e avaliação do cuidador.", ["SV13t", "SV14t", "AV01", "AV02"]),
    ]),
    ("Jornada do cuidador", "Configurar a oferta, receber pedidos compatíveis e construir reputação no bairro.", [
        ("Entrada e oferta", "Cadastro com CPF, conta de cuidador e configuração de preços, agenda, granularidade, espécies e filtros.", ["A08c", "C04", "CO01", "CO02", "CO03", "CO04", "CO05"]),
        ("Selo", "Envio do comprovante e acompanhamento da análise.", ["SELO02", "SELO04", "SELO05"]),
        ("Pedidos", "Pedido na agenda e no chat; aceite ou recusa com motivo.", ["C01", "SV01c", "REQ_RECUSAR"]),
        ("Termos e atendimento", "Aceite do termo, pagamento combinado no chat, serviço em andamento e retorno sobre o pet.", ["SV05c", "SV08c", "SV13c", "RET01"]),
        ("Avaliação", "Avaliação do tutor e de cada pet.", ["SV15c", "AV03", "AV04", "AV05"]),
    ]),
]

CARACTERISTICAS = [
    ("Correto", "Reflete as necessidades levantadas com o cliente (Matheus) e o escopo atual, com o pagamento combinado no chat (ADR-002).", "Origem registrada em cada requisito"),
    ("Não ambíguo", "Tem uma só leitura entre equipe, cliente, protótipo (página ML3 - FLUXO - SD) e banco (`schema.sql`).", "Descrição e \"como se prova\" de cada RF"),
    ("Completo", "Cobre os fluxos principais, alternativos e de exceção do tutor e do cuidador, além das regras de privacidade (LGPD).", "Especificação dos casos de uso UC-01 a UC-17"),
    ("Consistente", "Não contradiz telas, diagramas e triggers; quando contradiz, a diferença vira pendência (P1 a P5).", "[lacunas.md](../07-rastreabilidade/lacunas.md)"),
    ("Classificado por prioridade", "Essencial, Importante ou Desejável, com a label `prio::P1`, `P2` ou `P3` no board.", "[backlog.md](backlog.md)"),
    ("Verificável", "Pode ser conferido por critérios de aceite em Gherkin (Dado / Quando / Então).", "[historias-de-usuario.md](historias-de-usuario.md)"),
    ("Modificável e rastreável", "Tem ID fixo (RF-NN, RNF-NN, RNNN) ligado a histórias, casos de uso, telas, tabelas e diagramas.", "[matriz.md](../07-rastreabilidade/matriz.md)"),
]
