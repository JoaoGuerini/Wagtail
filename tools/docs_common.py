"""Dados e utilitários compartilhados pelos geradores de docs/ (gen_docs.py e gen_figs.py)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wdata as w
from domain import AREAS, TABLE_DESC

FIGMA = "https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow"
BOARD = "https://gitlab.fslab.dev/fabrica-de-software-i-2026/projeto7"
CANVAS = "https://fspet-kappa.vercel.app/"

TEAM = [  # nome, usuário no GitLab, frentes registradas no board (cards guarda-chuva DC e fluxos de protótipo PT)
    ("Amara Liz", "amara-liz", "Banco de dados (DC-01) e protótipo de conta e oferta do cuidador (PT-01 a PT-04)"),
    ("Erik Vinícius", "erik-beatto", "Diagramas UML (DC-02) e protótipo de selo, chat, solicitação, termos e pagamento (PT-05 a PT-08)"),
    ("João Guerini", "joao-pasquali", "README, requisitos consolidados e guia de uso (DC-03) e protótipo de pets, avaliações e acompanhamento (PT-09 a PT-12)"),
    ("Mariana Zorzi", "mariana-zorzi", "Site map, glossário e slides (DC-04) e protótipo de conta, busca e segurança (PT-13 a PT-16)"),
]
NAME_OF = {u: n for n, u, _ in TEAM}

MILESTONES = [
    ("Milestone 1", "21/07 a 15/09/2026", "15/09/2026", "PM Canvas, requisitos (RF, RNF, RN), histórias de usuário e métricas", "Concluído"),
    ("Milestone 2", "16/09 a 20/10/2026", "20/10/2026", "Wireframes, protótipo navegável, site map e primeira versão do banco", "Concluído"),
    ("Milestone 3 (Final)", "21/10 a 08/12/2026", "08/12/2026", "Banco de dados final (v5), diagramas UML, processos e documentação do projeto", "Em andamento"),
]

EPIC_ORDER = ["Conta e Acesso", "Meus Pets", "Descoberta", "Oferta de Serviço", "Negociação", "Confiança",
              "Acompanhamento", "Conformidade", "Pagamentos", "Experiência"]

ORIGEM_GITLAB = {"RF-34"} | {f"RF-{n}" for n in range(54, 62)}

# Requisitos fora do escopo pela ADR-002 (pagamento combinado no chat) e requisito adaptado
FORA_ESCOPO = {f"RF-{n}" for n in range(54, 62)} | {"RNF-06"}
ADAPTADO = {"RF-34": "Adaptado (ADR-002): a taxa de busca e entrega é um valor de referência combinado no chat e entra no total do serviço (`total_amount_cents`), sem coluna própria (P3 encerrada)"}


def situacao_req(code):
    if code in FORA_ESCOPO:
        return "Fora do escopo (ADR-002)"
    if code in ADAPTADO:
        return "Adaptado (ADR-002)"
    return "Ativo"


# Cards da M3 que não vieram no export JSON das issues (tools/gitlab.json). Fonte: catálogo dos painéis do GitLab
# exportados em HTML (02-processo/tickets.md da branch _v01_guerini, 01/12/2026). Sem datas de Doing e Closed,
# por isso não entram no cálculo das métricas.
M3_EXTRA = [
    ("DC-02", "Diagramas UML: casos de uso, classes, sequência e atividades", "erik-beatto", "P1", "L", "05-modelagem/README.md"),
    ("DI-006", "Diagrama de casos de uso", "erik-beatto", "—", "M", "05-modelagem/casos-de-uso.md"),
    ("DI-007", "Diagrama de classes", "erik-beatto", "—", "L", "05-modelagem/README.md#classes"),
    ("DI-008", "Diagrama de sequência: fluxo de contratação de serviço", "erik-beatto", "—", "M", "05-modelagem/README.md#sequência"),
    ("DI-009", "Diagrama de atividades: processo de pagamento (adaptado para o ciclo do serviço sem pagamento, ADR-002)", "erik-beatto", "—", "M", "05-modelagem/README.md#atividades-e-estados"),
    ("DI-010", "Revisão de consistência dos diagramas UML", "erik-beatto", "—", "S", "05-modelagem/ocl/divergencias-m2.md"),
]
# Onde cada card da M3 do export é atendido nesta documentação
M3_ONDE = {
    "DC-01": "06-banco-de-dados/README.md", "DI-001": "06-banco-de-dados/modelo-conceitual.svg", "DI-002": "06-banco-de-dados/schema.sql",
    "DI-003": "06-banco-de-dados/dicionario-de-dados.md", "DI-004": "06-banco-de-dados/README.md#triggers",
    "DI-005": "06-banco-de-dados/README.md#índices-de-performance", "DC-03": "README.md", "DI-011": "README.md",
    "DI-012": "03-requisitos/README.md", "DI-013": "04-prototipo/guia-de-uso.md", "DI-014": "04-prototipo/catalogo-telas.md",
    "DC-04": "04-prototipo/site-map.md", "DI-016": "04-prototipo/site-map.md", "DI-017": "01-visao/glossario.md",
    "DI-018": "09-entregas/milestone-3.md",
}

# Regras de negócio (PM Canvas, numeração original)
RNS = [
    ("RN02", "Aceite do termo de responsabilidade", "Para formalizar o serviço, tutor e cuidador precisam aceitar o termo (incidentes, danos ou fuga) antes da confirmação.", "service_term_acceptances (imutável por trigger)", ["RF-40", "RF-41"]),
    ("RN04", "Restrição de capacidade e saúde", "Só é possível solicitar o serviço se o pet for 100% compatível com os filtros do cuidador (espécie, porte, medicação, quantidade de animais).", "caregiver_species, caregiver_sizes, caregiver_profiles, compat_block_attempts", ["RF-22", "RF-27", "RF-38"]),
    ("RN05", "Política de banimento", "Usuários (CPF) com denúncias graves ou avaliações recorrentes de inadimplência ou maus-tratos são bloqueados.", "reports, account_blocks, banned_cpfs", ["RF-07", "RF-52"]),
    ("RN06", "Selo de profissional capacitado", "Cuidadores com formação técnica comprovada (ex.: Medicina Veterinária) recebem um selo, visível na busca.", "badge_requests", ["RF-28", "RF-29"]),
    ("RN07", "Papéis de tutor e cuidador na mesma conta", "Cada pessoa tem uma única conta por CPF, que pode ter os papéis de tutor e de cuidador; o papel em uso é trocado na própria conta, sem novo cadastro. "
     "Texto ajustado em 01/12/2026 pela ADR-001: no PM Canvas a RN07 pedia contas separadas.", "user_roles, users.active_role (ADR-001)", ["RF-02"]),
    ("RN08", "CPF obrigatório", "O cadastro exige CPF, para dificultar que um usuário banido volte com outra conta.", "users.cpf_hash (único), banned_cpf_attempts", ["RF-07"]),
    ("RN11", "Reputação do tutor", "Avaliação baixa recorrente do tutor pode levar cuidadores a recusarem os pedidos dele, sem bloqueio automático. O bloqueio automático é só o da RN05.", "tutor_reviews, tutor_review_tags", ["RF-44", "RF-45"]),
]

PENDENCIAS = [
    ("P1", "Pagamento pela plataforma", "RF-54 a RF-61, RNF-06, UC-09 a UC-11",
     "Não há tabelas de pagamento, repasse, estorno, cobrança extra nem dados de recebimento. O pagamento é combinado direto no chat (ADR-002), "
     "e o protótipo final (página ML3 - FLUXO - SD) segue essa decisão: as telas de confirmação dizem \"Combine o pagamento direto no chat\".",
     "Marcar RF-54 a RF-61 e RNF-06 como fora do escopo no board e no PM Canvas, com o cliente.", "Aberta (board e PM Canvas)"),
    ("P2", "Contas separadas para tutor e cuidador", "RN07, RF-02, US-003, US-004",
     "Uma conta por CPF (`cpf_hash` único) com os dois papéis em `user_roles` e o papel ativo em `users.active_role`. Não é possível ter duas contas com o mesmo CPF.",
     "Decidido pela equipe: vale o modelo do banco (ADR-001). RN07, RF-02, US-003 e US-004 foram reescritos com a troca de papel na mesma conta; falta só ajustar o texto da tela A04 no Figma.",
     "Encerrada em 01/12/2026"),
    ("P3", "Taxa de busca e entrega", "RF-34, US-029, US-030",
     "`caregiver_profiles.offers_pickup_delivery` e `services.pickup_mode` indicam se há busca e entrega; o valor fica só em `total_amount_cents`, sem coluna própria para a taxa.",
     "Decidido pela equipe: o banco fica como está. A taxa é um valor de referência combinado no chat e entra no total do serviço; não haverá coluna nova.",
     "Encerrada em 01/12/2026"),
    ("P4", "Política de cancelamento", "RF-39, US-048, US-049",
     "Guarda quem cancelou, quando e o motivo, mas não há tabela de política (prazos e percentuais).",
     "Definir com o cliente se existe política de cancelamento.", "Aberta"),
    ("P5", "RF-43 duplicado no PM Canvas", "RF-43",
     "O Canvas publicado tem duas linhas RF43. O GitLab usa RF-43 só para a avaliação do cuidador; a avaliação mútua ficou em RF-43 e RF-44.",
     "Corrigir o PM Canvas publicado (a cópia em `pm-canvas.html` não tem a duplicata).", "Aberta"),
]

# Tabelas do banco sem RF próprio, mantidas como suporte operacional (encerra L-06 e L-10, decisão de 01/12/2026)
SUPORTE_OPERACIONAL = [
    ("disputes", "Mediação operacional de conflitos entre tutor e cuidador pela equipe, aberta pela Central de Suporte (SUP01). Sem campos financeiros.", "UC-17, SUP01"),
    ("dispute_entries", "Mensagens e evidências de cada mediação.", "UC-17, SUP01"),
    ("staff_users", "Contas da equipe da plataforma que modera denúncias, selos e mediações.", "UC-17"),
    ("platform_settings", "Parâmetros da plataforma, como o raio padrão da busca.", "RNF-03"),
    ("favorite_caregivers", "Cuidadores favoritos do tutor. Sem tela no fluxo final; mantida para evolução da busca.", "UC-02"),
]

# Índices compostos do banco v5 (mesma lista usada no projeto.md da M3)
IDX = [
    ("services", "tutor_id, status, start_at", "Tela inicial do tutor: solicitações por status e data (RF-48)"),
    ("services", "caregiver_id, status, start_at", "Agenda do cuidador por dia (RF-49)"),
    ("services", "status, expires_at", "Achar pedidos pendentes que passaram do prazo e marcar como expirados"),
    ("service_status_history", "service_id, created_at", "Linha do tempo de um serviço"),
    ("messages", "conversation_id, sent_at", "Histórico do chat em ordem de envio (RF-35)"),
    ("notifications", "user_id, created_at", "Lista de notificações do usuário, das mais novas para as antigas (RF-50)"),
    ("notifications", "user_id, read_at", "Contador de notificações não lidas"),
    ("caregiver_unavailability", "caregiver_id, starts_at, ends_at", "Conferir se o cuidador está livre no período buscado (RF-20)"),
    ("caregiver_weekly_availability", "caregiver_id, weekday", "Disponibilidade do cuidador em cada dia da semana (RF-26)"),
    ("user_addresses", "latitude, longitude", "Busca de cuidadores por raio (RF-21, RNF-03)"),
    ("user_addresses", "user_id, deleted_at", "Endereço atual do usuário, sem os excluídos"),
    ("pets", "tutor_id, deleted_at", "Meus pets, sem os removidos (RF-15)"),
    ("caregiver_reviews", "caregiver_id, created_at, rating", "Nota média e evolução da reputação do cuidador (RF-46, US-089)"),
    ("tutor_reviews", "tutor_id, created_at, rating", "Reputação do tutor vista pelos cuidadores (RN11)"),
    ("pet_reviews", "caregiver_id, created_at", "Avaliações de pets feitas por um cuidador"),
    ("badge_requests", "caregiver_id, status", "Pedido de selo em análise de um cuidador (RF-28)"),
    ("badge_requests", "status, submitted_at", "Fila de análise de selos da equipe, por ordem de envio"),
    ("reports", "reported_id, status", "Denúncias que procedem contra um usuário, para a política de banimento (RN05)"),
    ("reports", "status, created_at", "Fila de denúncias da equipe, por ordem de chegada"),
    ("account_blocks", "user_id, lifted_at", "Saber se o usuário tem bloqueio ativo (RF-52)"),
    ("disputes", "service_id, status", "Disputa aberta de um serviço"),
    ("address_access_logs", "owner_id, accessed_at", "\"Quem acessou meus dados\", em ordem de data (US-131)"),
    ("data_deletion_requests", "status, due_at", "Pedidos de exclusão de dados pendentes, por prazo (LGPD)"),
    ("user_sessions", "user_id, revoked_at, expires_at", "Sessões ativas, para sair de todos os aparelhos (US-010)"),
    ("verification_codes", "user_id, purpose, consumed_at", "Código de verificação ainda válido para a finalidade"),
    ("search_alerts", "species_id, cancelled_at, notified_at", "Alertas de busca ainda pendentes de aviso, por espécie"),
]

# Casos de uso -> diagrama de casos de uso por área
UC_AREA_DIAGRAM = {}
for _f, _ucs in (("casos-de-uso-conta-e-pets.svg", ["UC-12", "UC-13", "UC-01"]),
                 ("casos-de-uso-busca-e-contratacao.svg", ["UC-02", "UC-03", "UC-05", "UC-06", "UC-08", "UC-14"]),
                 ("casos-de-uso-pos-servico-e-moderacao.svg", ["UC-04", "UC-07", "UC-15", "UC-16", "UC-17"])):
    for _u in _ucs:
        UC_AREA_DIAGRAM[_u] = _f

AREA_OF_TABLE = {t: key for key, _, tabs in AREAS for t in tabs}
AREA_TITLE = {key: title for key, title, _ in AREAS}

# ---------------------------------------------------------------- cards de protótipo da M2 (PT/TP)
I = {i["iid"]: i for i in w.ISSUES}
PTS = []
for i in sorted((i for i in w.ISSUES if re.match(r"PT-\d+ ·", i["title"])), key=lambda i: i["title"]):
    ds = i["description"]
    rq = re.search(r"\*\*Requisitos cobertos:\*\*\s*([^\n*]+)", ds).group(1).strip()
    ep = re.search(r"\*\*Épico:\*\*\s*([^\n*]+)", ds).group(1).strip()
    desc = ds.split("\n")[1].strip()
    PTS.append({"code": i["title"].split(" ·")[0], "name": i["title"].split("·", 1)[1].strip(), "rfs": [x.strip() for x in rq.split(",")],
                "epic": ep, "assignee": i["assignee"], "tps": re.findall(r"TP-\d+", ds), "desc": desc})
TPS = {}
for i in w.ISSUES:
    if re.match(r"TP-\d+ ·", i["title"]):
        code = i["title"].split(" ·")[0]
        rf = re.search(r"\*\*Requisito de origem:\*\*\s*([^\n*]+)", i["description"]).group(1).strip()
        tela = re.search(r"\*\*Tela\(s\) do protótipo:\*\*\s*([^\n*]+)", i["description"])
        TPS[code] = {"code": code, "name": i["title"].split("·", 1)[1].strip(), "rf": rf, "tela": tela.group(1).strip() if tela else "",
                     "pt": next(p["code"] for p in PTS if code in p["tps"]), "assignee": i["assignee"]}
TP_OF_RF = {}
for t in sorted(TPS):
    TP_OF_RF.setdefault(TPS[t]["rf"], []).append(t)


def rfs_of_range(codes):
    """['RF-14','RF-15','RF-16'] -> 'RF-14 a RF-16' quando contínuo."""
    if not codes:
        return "—"
    nums = [int(c[3:]) for c in codes]
    if len(codes) > 2 and nums == list(range(nums[0], nums[0] + len(nums))):
        return f"{codes[0]} a {codes[-1]}"
    return ", ".join(codes)


def anchor(h):
    h = h.strip().lower()
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")


def head(title, ms, assunto):
    return f"# {title}\n\nFábrica de Software I · {ms} · {assunto}\n"


def table(headers, rows, align=None):
    align = align or [":---"] * len(headers)
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(align) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)


def uc_name(code):
    return next(u[1] for u in w.UCS if u[0] == code)


def actor_names(s):
    m = {a[0]: a[1] for a in w.ACTORS}
    return ", ".join(m[x.strip()] for x in s.split(","))


def diagrams_of_uc(uc):
    """Diagramas UML (arquivos em 05-modelagem) ligados ao caso de uso."""
    if uc in w.PAYMENT_UCS:  # fora do escopo (ADR-002): sem diagrama
        return []
    d = ["casos-de-uso.svg", UC_AREA_DIAGRAM[uc]]
    for m in (w.SEQ_OF_UC, w.ATIV_OF_UC, w.EST_OF_UC):
        if uc in m and m[uc] not in d:
            d.append(m[uc])
    return d


def tables_of_uc(uc):
    rfs = next(u[3] for u in w.UCS if u[0] == uc)
    out = []
    for rf in rfs:
        for t in w.TABLES_OF_RF.get(rf, []):
            if t not in out:
                out.append(t)
    return out
