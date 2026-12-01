import sys, os
S = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1]

RF = [
 ("RF-01", "Criação de conta", "Criar conta com nome, e-mail/telefone, senha e confirmação.", "PM Canvas"),
 ("RF-02", "Tipo de conta no cadastro", "Exigir a seleção do tipo de conta no cadastro: Tutor ou Cuidador.", "PM Canvas"),
 ("RF-03", "Login", "Entrar com e-mail/telefone e senha.", "PM Canvas"),
 ("RF-04", "Recuperação de senha", "Recuperar a senha esquecida.", "PM Canvas"),
 ("RF-05", "Logout", "Sair da conta.", "PM Canvas"),
 ("RF-06", "Tela de boas-vindas", "Mostrar a tela de boas-vindas (onboarding) antes do cadastro.", "PM Canvas"),
 ("RF-07", "CPF no cadastro", "Exigir CPF no cadastro (RN08), para impedir a volta de usuário banido (RN05).", "PM Canvas"),
 ("RF-08", "Visualização dos dados da conta", "Mostrar os dados da conta: nome, foto, tipo de conta e contato.", "PM Canvas"),
 ("RF-09", "Edição dos dados da conta", "Editar nome, e-mail e telefone.", "PM Canvas"),
 ("RF-10", "Foto de perfil", "Trocar a foto de perfil pela câmera ou pela galeria.", "PM Canvas"),
 ("RF-11", "Troca de senha", "Trocar a senha.", "PM Canvas"),
 ("RF-12", "Exclusão de conta", "Excluir a conta de forma permanente, com confirmação explícita.", "PM Canvas"),
 ("RF-13", "Endereço de referência", "Editar o endereço ou a região aproximada usada como referência de localização.", "PM Canvas"),
 ("RF-14", "Cadastro de pet", "Cadastrar pet com nome, espécie, porte, idade, alergias, necessidades médicas e temperamento. Toda conta de Tutor precisa ter ao menos 1 pet.", "PM Canvas"),
 ("RF-15", "Listagem de pets", "Listar os pets do tutor em cards, em grade de 2 por linha.", "PM Canvas"),
 ("RF-16", "Detalhes do pet", "Mostrar os detalhes do pet em uma gaveta (drawer) aberta ao tocar no card.", "PM Canvas"),
 ("RF-17", "Edição de pet", "Editar os dados de um pet cadastrado.", "PM Canvas"),
 ("RF-18", "Remoção de pet", "Remover o cadastro de um pet de forma definitiva.", "PM Canvas"),
 ("RF-19", "Óbito do pet", "Declarar o óbito do pet como alternativa à remoção: o perfil é arquivado (sem excluir e sem aparecer em buscas) e o sistema mostra uma tela de acolhimento.", "PM Canvas"),
 ("RF-20", "Busca por período", "Buscar cuidadores definindo um período (data de/até).", "PM Canvas"),
 ("RF-21", "Ordenação por proximidade", "Ordenar os resultados por proximidade, pela geolocalização do navegador.", "PM Canvas"),
 ("RF-22", "Filtro de compatibilidade", "Filtrar cuidadores compatíveis com o perfil do pet (espécie, porte, medicação e quantidade de animais).", "PM Canvas"),
 ("RF-23", "Dados do resultado da busca", "Mostrar no resultado: foto, nome, distância, preço e selo (quando houver).", "PM Canvas"),
 ("RF-24", "Perfil público do cuidador", "Mostrar o perfil completo do cuidador: avaliações, preço e restrições de aceite.", "PM Canvas"),
 ("RF-25", "Valor do serviço", "Configurar o valor por hora ou por diária (opcional).", "PM Canvas"),
 ("RF-26", "Dias de atendimento", "Configurar os dias disponíveis na semana.", "PM Canvas"),
 ("RF-27", "Filtros de aceite", "Configurar filtros de aceite: espécie, porte, medicação e número máximo de animais por vez.", "PM Canvas"),
 ("RF-28", "Solicitação do selo", "Anexar comprovação de formação técnica para pedir o selo de profissional capacitado.", "PM Canvas"),
 ("RF-29", "Exibição do selo", "Mostrar o selo no perfil e nos resultados de busca.", "PM Canvas"),
 ("RF-30", "Edição do perfil do cuidador", "Editar ou remover qualquer configuração do perfil a qualquer momento.", "PM Canvas"),
 ("RF-31", "Espécies atendidas", "Indicar as espécies atendidas, além de cão e gato (coelho, periquito, hamster etc.).", "PM Canvas"),
 ("RF-32", "Granularidade da disponibilidade", "Configurar a disponibilidade em horas, dias ou semanas.", "PM Canvas"),
 ("RF-33", "Tipos de serviço", "Separar a solicitação por tipo de serviço: hospedagem, passeio e busca/entrega do pet.", "PM Canvas"),
 ("RF-34", "Taxa de busca e entrega", "Informar a taxa de busca e entrega do pet quando o cuidador oferece esse serviço.", "GitLab (Milestone 2)"),
 ("RF-35", "Chat interno", "Abrir chat interno, em tempo real, entre tutor e cuidador.", "PM Canvas"),
 ("RF-36", "Envio da solicitação", "Enviar, pelo chat, uma solicitação formal de serviço com o período desejado.", "PM Canvas"),
 ("RF-37", "Aceite ou recusa da solicitação", "O cuidador aceita ou recusa a solicitação recebida.", "PM Canvas"),
 ("RF-38", "Indicação de compatibilidade", "Indicar, na solicitação, se o pet é compatível com os filtros do cuidador.", "PM Canvas"),
 ("RF-39", "Cancelamento da solicitação", "O tutor cancela a solicitação antes da confirmação.", "PM Canvas"),
 ("RF-40", "Aceite dos termos", "Exigir o aceite do termo de responsabilidade pelo tutor e pelo cuidador antes de confirmar.", "PM Canvas"),
 ("RF-41", "Confirmação do serviço", "Marcar o serviço como \"Confirmado\" só depois que as duas partes aceitarem o termo.", "PM Canvas"),
 ("RF-42", "Tela de confirmação", "Mostrar a tela de confirmação com os dados combinados (data e valor).", "PM Canvas"),
 ("RF-43", "Avaliação do cuidador", "O tutor avalia o cuidador (nota e comentário) depois do serviço concluído.", "PM Canvas"),
 ("RF-44", "Avaliação do tutor e do pet", "O cuidador avalia o tutor e o comportamento do pet (nota e comentário) depois do serviço concluído.", "PM Canvas"),
 ("RF-45", "Categorias de avaliação", "Avaliar o tutor com categorias (\"atrasou\", \"não avisou sobre o comportamento do pet\", \"Outro: detalhe aqui\").", "PM Canvas"),
 ("RF-46", "Reputação do cuidador", "Mostrar a nota média e o número de avaliações no perfil do cuidador.", "PM Canvas"),
 ("RF-47", "Retorno sobre o pet", "Ao encerrar o serviço, o cuidador pode enviar ao tutor um retorno sobre o pet (alimentação, comportamento, medicação).", "PM Canvas"),
 ("RF-48", "Tela inicial do tutor", "A tela inicial do tutor mostra os pets e as solicitações com status (pendente, confirmado, concluído).", "PM Canvas"),
 ("RF-49", "Agenda do cuidador", "A tela inicial do cuidador funciona como agenda: quais pets buscar ou receber em cada dia.", "PM Canvas"),
 ("RF-50", "Notificações", "Avisar sobre novas mensagens, aceite ou recusa de solicitação e avaliações recebidas.", "PM Canvas"),
 ("RF-51", "Denúncia de usuário", "Denunciar um usuário pelo chat ou pelo perfil.", "PM Canvas"),
 ("RF-52", "Bloqueio de usuário", "Bloquear usuários com denúncias graves ou avaliações recorrentes de inadimplência ou maus-tratos (RN05).", "PM Canvas"),
 ("RF-53", "Proteção de dados sensíveis", "Criptografar CPF, endereço exato e histórico de conversas, expostos só com autorização no fechamento do serviço (RNF05).", "PM Canvas"),
 ("RF-54", "Forma de pagamento do tutor", "O tutor cadastra a forma de pagamento.", "GitLab (Milestone 2)"),
 ("RF-55", "Pagamento do serviço", "O tutor paga o serviço pela plataforma.", "GitLab (Milestone 2)"),
 ("RF-56", "Repasse ao cuidador", "O cuidador recebe o repasse ao concluir o serviço.", "GitLab (Milestone 2)"),
 ("RF-57", "Comprovante de transação", "Mostrar o comprovante de cada transação.", "GitLab (Milestone 2)"),
 ("RF-58", "Estorno", "Estornar o valor de um serviço cancelado.", "GitLab (Milestone 2)"),
 ("RF-59", "Cobrança extra", "O cuidador cobra um valor extra por dano durante o serviço, e o tutor pode contestar.", "GitLab (Milestone 2)"),
 ("RF-60", "Histórico financeiro", "Consultar e exportar o histórico financeiro.", "GitLab (Milestone 2)"),
 ("RF-61", "Dados de recebimento", "O cuidador cadastra os dados de recebimento.", "GitLab (Milestone 2)"),
]
RNF = [
 ("RNF-01", "Usabilidade mobile-first", "Funcionar no navegador do celular, sem exigir app nativo. A decisão entre app nativo e site responsivo segue em aberto (sugestão da mentoria)."),
 ("RNF-02", "Identidade visual", "Interface limpa. O protótipo usa roxo para o papel de tutor e verde para o de cuidador."),
 ("RNF-03", "Geolocalização", "Buscar pela geolocalização do navegador, calculando a distância dentro de um raio e ordenando por proximidade."),
 ("RNF-04", "Chat em tempo real", "Mensagens em tempo real (WebSockets ou polling otimizado)."),
 ("RNF-05", "Privacidade e LGPD", "CPF, endereço exato e histórico de conversas criptografados no banco, expostos só com autorização no fechamento do serviço."),
 ("RNF-06", "Segurança de pagamento", "Tratar os dados de cartão com segurança e permitir pagar sem digitar o cartão de novo (US-068, US-069)."),
]
RN = [
 ("RN02", "Aceite do termo de responsabilidade: para formalizar o serviço, tutor e cuidador precisam aceitar o termo (incidentes, danos ou fuga) antes da confirmação.", "service_term_acceptances (imutável por trigger)"),
 ("RN04", "Restrição de capacidade e saúde: só é possível solicitar o serviço se o pet for 100% compatível com os filtros do cuidador (espécie, porte, medicação, quantidade de animais).", "caregiver_species, caregiver_sizes, caregiver_profiles, compat_block_attempts"),
 ("RN05", "Política de banimento: usuários (CPF) com denúncias graves ou avaliações recorrentes de inadimplência ou maus-tratos são bloqueados.", "reports, account_blocks, banned_cpfs"),
 ("RN06", "Selo de profissional capacitado: cuidadores com formação técnica comprovada (ex.: Medicina Veterinária) recebem um selo, visível na busca.", "badge_requests"),
 ("RN07", "Cuidador e Tutor são fluxos de conta separados. Quem se cadastra como cuidador não solicita serviço pelo mesmo cadastro; para deixar o próprio pet com alguém, precisa de uma conta de Tutor à parte.", "user_roles, users.active_role (ver pendência P2)"),
 ("RN08", "O cadastro exige CPF, para dificultar que um usuário banido volte com outra conta.", "users.cpf_hash (único), banned_cpf_attempts"),
 ("RN11", "Avaliação baixa recorrente do tutor pode levar cuidadores a recusarem os pedidos dele, sem bloqueio automático. O bloqueio automático é só o da RN05.", "tutor_reviews, tutor_review_tags"),
]

us = [l.split("|") for l in open(os.path.join(S, "us.txt"), encoding="utf-8").read().strip().split("\n")]
US_OF = {}
for code, rf, t in us:
    US_OF.setdefault(rf, []).append(code)

def rf_table():
    L = ["| IDENTIFICADOR | NOME | DESCRIÇÃO | HISTÓRIAS | ORIGEM |", "|:---|:---|:---|:---|:---|"]
    for c, n, d, o in RF:
        L.append(f"| **{c}** | {n} | {d} | {', '.join(US_OF.get(c, [])) or '—'} | {o} |")
    return "\n".join(L)

def rnf_table():
    L = ["| IDENTIFICADOR | NOME | DESCRIÇÃO | HISTÓRIAS |", "|:---|:---|:---|:---|"]
    for c, n, d in RNF:
        L.append(f"| **{c}** | {n} | {d} | {', '.join(US_OF.get(c, [])) or '—'} |")
    return "\n".join(L)

def rn_table():
    L = ["| IDENTIFICADOR | REGRA | ONDE O BANCO GARANTE |", "|:---|:---|:---|"]
    for c, d, b in RN:
        L.append(f"| **{c}** | {d} | {b} |")
    return "\n".join(L)

def us_table():
    L = ["| ID | HISTÓRIA | REQUISITO |", "|:---|:---|:---|"]
    for code, rf, t in us:
        L.append(f"| {code} | {t} | {rf} |")
    return "\n".join(L)

UCSPEC = [
 ("UC01", "Criar conta e entrar", "Tutor, Cuidador", "Visitante sem conta.", "Conta criada com o papel escolhido e aceite dos termos de uso registrado.",
  ["Visitante passa pelas telas de boas-vindas (RF06) ou pula a apresentação.", "Informa nome, telefone, e-mail (opcional), senha, CPF e o papel (tutor ou cuidador).", "O sistema gera o hash do CPF e confere a lista de CPFs banidos.", "O sistema cria o usuário, o papel e o aceite dos termos de uso.", "O sistema abre a tela inicial do papel escolhido."],
  [("A1: CPF banido", ["No passo 3, o CPF está em `banned_cpfs`.", "O sistema registra a tentativa em `banned_cpf_attempts` e recusa o cadastro (RN05, RN08)."]),
   ("A2: Contato já usado", ["E-mail ou telefone já existe.", "O sistema avisa e mantém os dados preenchidos para correção (US-002)."])]),
 ("UC03", "Gerenciar pets", "Tutor", "Tutor autenticado.", "Pet cadastrado, alterado, removido ou arquivado por óbito.",
  ["Tutor abre \"Meus pets\" (grade de 2 por linha).", "Toca em \"Adicionar pet\" e informa nome, espécie, porte, data de nascimento (pode ser estimada), alergias, medicações e temperamento.", "O sistema valida e salva o pet.", "Tutor toca no card para ver os detalhes na gaveta, com alergias e medicação em destaque."],
  [("A1: Declarar óbito", ["Tutor escolhe \"Declarar óbito\" no detalhe.", "O sistema grava `deceased_at`, tira o pet das buscas e mostra a tela de acolhimento (RF19)."]),
   ("A2: Remover pet", ["Tutor confirma a remoção.", "O sistema grava `deleted_at`. O pet continua nos serviços antigos pela cópia em `service_pets.pet_snapshot`."])]),
 ("UC04", "Buscar cuidadores", "Tutor", "Tutor autenticado com ao menos 1 pet.", "Lista de cuidadores compatíveis, ordenada por distância.",
  ["Tutor escolhe o pet, o tipo de serviço e o período.", "O sistema usa o endereço de referência ou a localização do navegador e o raio padrão.", "O sistema filtra por espécie, porte, medicação, disponibilidade e pausa do perfil.", "O sistema mostra foto, nome, distância, preço, nota e selo.", "Tutor abre o perfil completo de um cuidador."],
  [("A1: Nenhum resultado", ["O sistema oferece aumentar o raio ou criar um alerta de busca (`search_alerts`)."])]),
 ("UC06", "Solicitar serviço", "Tutor", "Conversa aberta com o cuidador (UC05).", "Serviço criado com status `pending` e cartão da solicitação no chat.",
  ["Tutor preenche tipo de serviço, período, pets e quem leva o pet.", "O sistema verifica a compatibilidade dos pets com os filtros do cuidador (UC07).", "O sistema cria o serviço com prazo de resposta e guarda a cópia dos pets.", "O sistema envia o cartão da solicitação no chat e notifica o cuidador."],
  [("A1: Pet incompatível", ["No passo 2, algum filtro barra o pedido.", "O sistema registra a tentativa em `compat_block_attempts` e mostra o motivo (RN04, US-047)."])]),
 ("UC13", "Aceitar ou recusar solicitação", "Cuidador", "Serviço com status `pending`.", "Serviço `accepted` ou `refused`.",
  ["Cuidador abre a solicitação pelo chat ou pela agenda.", "Confere pets, período e valor.", "Aceita a solicitação.", "O sistema muda o status para `accepted`, grava o histórico por trigger e notifica o tutor."],
  [("A1: Recusar", ["Cuidador recusa e escolhe o motivo (agenda cheia, pet incompatível, outro).", "O sistema muda para `refused` e notifica o tutor."]),
   ("A2: Prazo vencido", ["Sem resposta até `expires_at`, o serviço passa para `expired`."])]),
 ("UC09", "Aceitar termo de serviço", "Tutor, Cuidador", "Serviço com status `accepted`.", "Serviço `confirmed` depois dos dois aceites.",
  ["Cada parte abre o termo vigente e rola o texto até o fim.", "A parte marca o aceite.", "O sistema registra o aceite com a versão do termo, a hora da leitura e o IP. O registro não pode ser alterado nem apagado.", "Quando as duas partes aceitam, o sistema confirma o serviço e mostra a tela de confirmação com data e valor (RF42)."],
  [("A1: Só uma parte aceitou", ["O serviço continua `accepted` e a tela mostra o que falta para confirmar (US-053)."])]),
 ("UC15", "Avaliar tutor e pet", "Cuidador", "Serviço `completed`.", "Avaliação do tutor e de cada pet registrada.",
  ["Cuidador dá a nota de 1 a 5 ao tutor e marca as categorias de problema, se houver.", "Avalia cada pet do serviço.", "O sistema valida o escopo das categorias e a nota por trigger."],
  [("A1: Categoria \"Outro\"", ["Sem texto livre, o banco recusa a categoria (RF45)."])]),
 ("UC20", "Analisar denúncia e bloquear conta", "Equipe da plataforma", "Denúncia com status `under_review`.", "Denúncia decidida e, se for o caso, conta bloqueada e CPF banido.",
  ["A equipe abre a denúncia pelo protocolo e confere as provas.", "Decide se procede (`upheld`) ou arquiva (`dismissed`).", "Em caso grave ou reincidente, aplica o bloqueio da conta e inclui o CPF na lista de banidos (RN05).", "O sistema avisa as partes pela notificação."],
  []),
]

def uc_specs():
    L = []
    for code, name, actors, pre, post, flow, alts in UCSPEC:
        L.append(f"### {code} - {name}\n")
        L.append(f"|{code} - {name}|")
        L.append("|:---|")
        L.append(f"|*Atores:* {actors}|")
        L.append(f"|*Pré-condições:* {pre}|")
        L.append(f"|*Pós-condições:* {post}|")
        L.append("|*FLUXO PRINCIPAL:*|")
        for i, f in enumerate(flow, 1):
            L.append(f"|{i}. {f}|")
        if alts:
            L.append("|*FLUXOS ALTERNATIVOS / EXCEÇÕES:*|")
            for t, steps in alts:
                L.append(f"|*{t}:*|")
                for i, s in enumerate(steps, 1):
                    L.append(f"|{i}. {s}|")
        L.append("")
    return "\n".join(L)

tpl = open(os.path.join(S, "projeto_tpl.md"), encoding="utf-8").read()
doc = (tpl.replace("{{RF_TABLE}}", rf_table()).replace("{{RNF_TABLE}}", rnf_table())
          .replace("{{RN_TABLE}}", rn_table()).replace("{{US_TABLE}}", us_table())
          .replace("{{UC_SPECS}}", uc_specs()).replace("{{N_US}}", str(len(us))))
assert "{{" not in doc
open(out, "w", encoding="utf-8").write(doc)
print("ok", doc.count("\n"))
