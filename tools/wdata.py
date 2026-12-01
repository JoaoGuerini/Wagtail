"""Catálogos do Wagtail (fonte única para todos os documentos de docs/)."""
import json, os, re
S = os.path.dirname(os.path.abspath(__file__))
GL = json.load(open(os.path.join(S, "gitlab.json"), encoding="utf-8"))
SCHEMA = json.load(open(os.path.join(S, "schema.json"), encoding="utf-8"))
ISSUES = GL["issues"]

ACTORS = [
    ("ACT-01", "Tutor", "tutor", "Dono do pet. Cadastra pets, busca cuidadores, conversa, solicita, aceita o termo e avalia o cuidador"),
    ("ACT-02", "Cuidador", "caregiver", "Pessoa do bairro que hospeda, passeia ou busca e entrega pets. Configura a oferta, aceita ou recusa pedidos e avalia tutor e pet"),
    ("ACT-03", "Equipe da plataforma", "staff_users (analyst, support, admin)", "Analisa pedidos de selo, denúncias e disputas e aplica bloqueios"),
    ("ACT-04", "Visitante", "—", "Pessoa sem conta. Vê as boas-vindas e cria a conta"),
]

# Catálogo de casos de uso. UC-01 a UC-11 vêm do PM Canvas e das issues RF (catálogo do grupo).
# UC-12 a UC-17 foram acrescentados na M3 para cobrir RF que não tinham caso de uso.
UCS = [
    ("UC-01", "Cadastrar pet", "ACT-01", ["RF-14", "RF-15", "RF-16", "RF-17", "RF-18", "RF-19"], "Grupo (PM Canvas)"),
    ("UC-02", "Buscar cuidadores", "ACT-01", ["RF-20", "RF-21", "RF-22", "RF-23", "RF-24"], "Grupo (PM Canvas)"),
    ("UC-03", "Solicitar serviço via chat", "ACT-01", ["RF-33", "RF-35", "RF-36", "RF-38", "RF-39"], "Grupo (PM Canvas)"),
    ("UC-04", "Avaliar prestação de serviço", "ACT-01", ["RF-43", "RF-46"], "Grupo (PM Canvas)"),
    ("UC-05", "Configurar perfil e agenda", "ACT-02", ["RF-25", "RF-26", "RF-27", "RF-30", "RF-31", "RF-32"], "Grupo (PM Canvas)"),
    ("UC-06", "Gerenciar solicitações", "ACT-02", ["RF-37", "RF-49"], "Grupo (PM Canvas)"),
    ("UC-07", "Avaliar tutor e pet", "ACT-02", ["RF-44", "RF-45", "RF-47"], "Grupo (PM Canvas)"),
    ("UC-08", "Assinar termos de responsabilidade", "ACT-01, ACT-02", ["RF-34", "RF-40", "RF-41", "RF-42", "RF-53"], "Grupo (PM Canvas)"),
    ("UC-09", "Cadastrar forma de pagamento", "ACT-01", ["RF-54"], "Grupo (issues RF de pagamento)"),
    ("UC-10", "Pagar serviço confirmado", "ACT-01", ["RF-55", "RF-57", "RF-58", "RF-59", "RF-60"], "Grupo (issues RF de pagamento)"),
    ("UC-11", "Liquidar e repassar ao cuidador", "ACT-02", ["RF-56", "RF-61"], "Grupo (issues RF de pagamento)"),
    ("UC-12", "Criar conta e acessar", "ACT-04, ACT-01, ACT-02", ["RF-01", "RF-02", "RF-03", "RF-04", "RF-05", "RF-06", "RF-07"], "Acrescentado na M3"),
    ("UC-13", "Gerenciar a própria conta", "ACT-01, ACT-02", ["RF-08", "RF-09", "RF-10", "RF-11", "RF-12", "RF-13"], "Acrescentado na M3"),
    ("UC-14", "Pedir selo de profissional", "ACT-02", ["RF-28", "RF-29"], "Acrescentado na M3"),
    ("UC-15", "Acompanhar serviços e notificações", "ACT-01, ACT-02", ["RF-48", "RF-50"], "Acrescentado na M3"),
    ("UC-16", "Denunciar ou bloquear usuário", "ACT-01, ACT-02", ["RF-51"], "Acrescentado na M3"),
    ("UC-17", "Moderar denúncias, selos e disputas", "ACT-03", ["RF-52"], "Acrescentado na M3"),
]
UC_OF_RF = {rf: uc for uc, _, _, rfs, _ in UCS for rf in rfs}
PAYMENT_UCS = {"UC-09", "UC-10", "UC-11"}

# Telas do protótipo: página ML3 - FLUXO do Figma (figma_ml3.json), com RF e US de telas_ml3.py.
# Cada item: (ID T-<perfil>-NN, arquivo em wireframes/, nome no Figma, RF, US, nó do Figma, código no Figma, seção)
import unicodedata
import telas_ml3 as _tm
FIGMA = json.load(open(os.path.join(S, "figma_ml3.json"), encoding="utf-8"))
PERFIL_PREFIXO = {"pub": "T-PUB", "tutor": "T-TUT", "cuidador": "T-CUI"}


def _slug(s, n=48):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\((rf|rnf|us|rn)[^)]*\)", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:n].rstrip("-")


def _telas():
    por_perfil = {p: [] for p in PERFIL_PREFIXO}
    frames = {}
    for sec in FIGMA["sections"]:
        num = sec["name"][:2]
        for f in sec["frames"]:
            code, _, title = f["name"].partition(" · ")
            frames[code] = (num, f, title.strip())
    pend = {}
    for p, nums in _tm.ORDEM_SECOES.items():
        for num in nums:
            for sec in FIGMA["sections"]:
                if sec["name"][:2] != num:
                    continue
                for f in sec["frames"]:
                    code = f["name"].split(" · ")[0]
                    perfil = _tm.PERFIL_EXCECAO.get(code, (_tm.PERFIL_DA_SECAO[num],))[0]
                    if perfil != p or code in por_perfil[p]:
                        continue
                    por_perfil[p].append(code)
                    for ex, (pp, after) in _tm.PERFIL_EXCECAO.items():
                        if pp == p and after == code and ex not in por_perfil[p]:
                            por_perfil[p].append(ex)
    out = []
    for p, codes in por_perfil.items():
        for i, code in enumerate(codes, 1):
            num, f, title = frames[code]
            rfs, uss = _tm.RF_US[code]
            tid = f"{PERFIL_PREFIXO[p]}-{i:02d}"
            fn = f"{p}/{i:02d}-{_slug(code, 20)}-{_slug(title)}.png"
            out.append((tid, fn, title, rfs, uss, f["id"], code, num))
    assert len(out) == sum(len(s["frames"]) for s in FIGMA["sections"]), "tela sem perfil"
    return out


TELAS = _telas()
TELA_DO_CODIGO = {t[6]: t for t in TELAS}
SECOES = [(s["name"][:2], s["name"].split(" · ", 1)[1].split(" (")[0], s["subtitle"], s["id"], len(s["frames"])) for s in FIGMA["sections"]]

# RF -> tabelas do banco v5 (vazio = sem tabela, ver lacunas)
TABLES_OF_RF = {
    "RF-01": ["users", "user_term_acceptances"], "RF-02": ["user_roles", "users"], "RF-03": ["users", "user_sessions"],
    "RF-04": ["verification_codes"], "RF-05": ["user_sessions"], "RF-06": ["users"], "RF-07": ["users", "banned_cpfs", "banned_cpf_attempts"],
    "RF-08": ["users", "user_roles"], "RF-09": ["users", "verification_codes"], "RF-10": ["users"], "RF-11": ["users", "verification_codes"],
    "RF-12": ["users", "data_deletion_requests"], "RF-13": ["user_addresses"],
    "RF-14": ["pets", "pet_temperaments", "pet_allergies", "pet_medications", "species"], "RF-15": ["pets"], "RF-16": ["pets", "pet_allergies", "pet_medications", "pet_temperaments"],
    "RF-17": ["pets"], "RF-18": ["pets", "service_pets"], "RF-19": ["pets"],
    "RF-20": ["caregiver_weekly_availability", "caregiver_unavailability", "search_alerts"], "RF-21": ["user_addresses"],
    "RF-22": ["caregiver_species", "caregiver_sizes", "caregiver_profiles"], "RF-23": ["caregiver_services", "caregiver_reviews", "badge_requests"],
    "RF-24": ["caregiver_profiles", "caregiver_reviews", "caregiver_services"],
    "RF-25": ["caregiver_services"], "RF-26": ["caregiver_weekly_availability"], "RF-27": ["caregiver_profiles", "caregiver_sizes", "caregiver_species"],
    "RF-28": ["badge_requests"], "RF-29": ["badge_requests"], "RF-30": ["caregiver_profiles", "caregiver_unavailability"],
    "RF-31": ["caregiver_species", "species"], "RF-32": ["caregiver_services", "caregiver_unavailability"],
    "RF-33": ["service_types", "services"], "RF-34": ["caregiver_profiles", "services"], "RF-35": ["conversations", "messages"],
    "RF-36": ["services", "service_pets", "messages"], "RF-37": ["services", "service_status_history"], "RF-38": ["compat_block_attempts"],
    "RF-39": ["services", "service_status_history"], "RF-40": ["service_term_acceptances", "terms_versions", "terms_sections"],
    "RF-41": ["services", "service_term_acceptances"], "RF-42": ["services"],
    "RF-43": ["caregiver_reviews", "caregiver_review_tags", "review_tags"], "RF-44": ["tutor_reviews", "pet_reviews"],
    "RF-45": ["tutor_review_tags", "pet_review_tags", "review_tags"], "RF-46": ["caregiver_reviews"], "RF-47": ["service_pet_reports"],
    "RF-48": ["pets", "services"], "RF-49": ["services"], "RF-50": ["notifications", "notification_types", "notification_preferences", "push_devices"],
    "RF-51": ["reports", "report_evidence", "user_blocks"], "RF-52": ["account_blocks", "banned_cpfs", "reports"],
    "RF-53": ["user_addresses", "address_access_logs", "messages", "users"],
    "RF-54": [], "RF-55": [], "RF-56": [], "RF-57": [], "RF-58": [], "RF-59": [], "RF-60": [], "RF-61": [],
}

# UC -> diagramas
SEQ_OF_UC = {"UC-12": "seq-criar-conta.svg", "UC-03": "seq-solicitar-servico.svg", "UC-06": "seq-confirmar-servico.svg", "UC-08": "seq-confirmar-servico.svg"}
ATIV_OF_UC = {"UC-02": "ativ-ciclo-do-servico.svg", "UC-03": "ativ-ciclo-do-servico.svg", "UC-06": "ativ-ciclo-do-servico.svg",
              "UC-08": "ativ-ciclo-do-servico.svg", "UC-04": "ativ-ciclo-do-servico.svg", "UC-07": "ativ-ciclo-do-servico.svg",
              "UC-16": "ativ-denuncia.svg", "UC-17": "ativ-denuncia.svg"}
EST_OF_UC = {"UC-03": "estado-servico.svg", "UC-06": "estado-servico.svg", "UC-08": "estado-servico.svg"}


def issue(prefix_regex):
    return [i for i in ISSUES if re.match(prefix_regex, i["title"])]


def parse_req(i):
    ds = i["description"]
    code = re.match(r"(RN?F-\d+)", i["title"]).group(1)
    name = i["title"].split("·", 1)[1].strip()
    body = ds.split("\n\n", 2)
    desc = ""
    for para in ds.split("\n\n")[1:]:
        p = para.strip()
        if p and not p.startswith(("#", "**", "-", "|")):
            desc = p
            break
    m = lambda r: (re.search(r, ds).group(1).strip() if re.search(r, ds) else "")
    prova = ""
    pm = re.search(r"### Como se prova\s*\n+(.+?)(\n\n|\n#|$)", ds, re.S)
    if pm:
        prova = pm.group(1).strip()
    return {
        "code": code, "name": name, "desc": desc,
        "tipo": m(r"\*\*Tipo:\*\*\s*([^*\n]+)"), "prio": m(r"\*\*Prioridade:\*\*\s*([^*\n]+)").replace(" (a acordar com o cliente)", ""),
        "origem": m(r"\*\*Origem:\*\*\s*([^*\n]+)"), "epico": m(r"\*\*Épico:\*\*\s*([^*\n]+)"), "prova": prova,
        "labels": i["labels"], "milestone": i["milestone"], "state": i["state"], "iid": i["iid"],
    }


REQS = {}
for i in issue(r"RN?F-\d+ ·"):
    r = parse_req(i)
    REQS[r["code"]] = r

# Ajustes ao texto do board depois da ADR-002 (pagamento combinado no chat). O board continua com o texto original.
REQ_AJUSTES = {
    "RF-02": {"desc": "O visitante escolhe no cadastro o papel inicial — Tutor ou Cuidador. A conta é única por CPF e pode receber o outro papel depois, "
                      "sem novo cadastro; o papel em uso fica na própria conta (ADR-001).",
              "prova": "Criar uma conta de Tutor, ativar o papel de Cuidador na mesma conta e conferir que não é possível criar outra conta com o mesmo CPF."},
    "RF-34": {"epico": "Negociação",
              "desc": "A solicitação com busca/entrega do pet deve mostrar a taxa de busca e entrega como valor de referência, "
                      "informada antes da confirmação e somada ao valor total combinado do serviço. O pagamento é combinado no chat (ADR-002).",
              "prova": "Solicitar um serviço com busca/entrega e conferir que a taxa aparece no resumo da confirmação e compõe o valor total de referência."},
    "RNF-05": {"desc": "Dados pessoais sensíveis — CPF, endereço exato e histórico de conversas — devem ser armazenados criptografados "
                       "e expostos apenas mediante autorização decorrente de serviço confirmado, conforme a LGPD."},
}
for _c, _a in REQ_AJUSTES.items():
    REQS[_c].update(_a)


def parse_us(i):
    ds = i["description"]
    code = re.search(r"US-\d+", i["title"]).group(0)
    req = re.match(r"(RN?F ?- ?\d+)", i["title"]).group(1).replace(" ", "")
    title = i["title"].split("·", 1)[1].strip()
    story = ""
    sm = re.search(r"\*\*Como\*\*.+", ds)
    if sm:
        story = sm.group(0).strip()
    g = re.search(r"```gherkin\n(.+?)```", ds, re.S)
    m = lambda r: (re.search(r, ds).group(1).strip() if re.search(r, ds) else "")
    return {"code": code, "req": req, "title": title, "story": story, "gherkin": g.group(1).rstrip() if g else "",
            "prio": m(r"\*\*Prioridade:\*\*\s*([^*\n]+)").replace(" (a acordar com o cliente)", "").rstrip("\\ "), "tam": m(r"\*\*Tamanho:\*\*\s*([^*\n]+)"),
            "labels": i["labels"], "milestone": i["milestone"], "state": i["state"], "iid": i["iid"]}


USS = sorted([parse_us(i) for i in ISSUES if re.search(r"US-\d+", i["title"])], key=lambda u: int(u["code"][3:]))
# Histórias ajustadas pela decisão da P2 (ADR-001: uma conta por CPF com os dois papéis). O board continua com o texto original.
US_AJUSTES = {
    "US-003": {"gherkin": "Dado   que estou na tela de cadastro\nQuando escolho o perfil \"Tutor\" e concluo\nEntão  minha conta é criada com o papel Tutor\n"
                          "E      vejo a tela inicial de quem contrata serviços\n\nDado   que criei minha conta como Tutor\n"
                          "Quando ativo o papel de Cuidador no meu perfil\nEntão  a mesma conta passa a ter os dois papéis\nE      não preciso fazer outro cadastro"},
    "US-004": {"title": "Atuar nos dois papéis com a mesma conta",
               "story": "**Como** cuidadora que também tem gatos em casa, **quero** usar a mesma conta como Cuidador e como Tutor, "
                        "**para** não misturar minhas avaliações de prestadora com meus pedidos pessoais.",
               "gherkin": "Dado   que minha conta tem os papéis de Cuidador e de Tutor\nQuando troco o papel em uso\n"
                          "Então  vejo as telas e os pedidos do papel escolhido\n\nDado   que estou usando o papel de Cuidador\n"
                          "Quando abro minhas avaliações\nEntão  vejo apenas as avaliações recebidas como prestadora"},
}
for _u in USS:
    _u.update(US_AJUSTES.get(_u["code"], {}))

US_OF_REQ = {}
for u in USS:
    US_OF_REQ.setdefault(u["req"], []).append(u["code"])

TELAS_OF_RF = {}
for t in TELAS:
    for rf in t[3]:
        TELAS_OF_RF.setdefault(rf, []).append(t[0])

CLASS_PT = __import__("domain").CLASS_PT


def rnum(c):
    return int(re.search(r"\d+", c).group(0))
