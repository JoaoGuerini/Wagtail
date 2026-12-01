import json, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from astah import *
from domain import AREAS, CLASS_PT

schema = json.load(open(sys.argv[1], encoding="utf-8"))
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
T = {t["name"]: t for t in schema["tables"]}
AREA_OF = {tn: key for key, _, tabs in AREAS for tn in tabs}
AREA_TITLE = {key: title for key, title, _ in AREAS}

def save(name, svg):
    s, w, h = svg.render()
    open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8").write(s)
    print(name, w, h)

def uml_type(t):
    t = t.upper()
    if t.startswith("CHAR(36)"): return "UUID"
    if t.startswith(("VARCHAR", "TEXT", "CHAR")): return "String"
    if t.startswith("TINYINT(1)"): return "Boolean"
    if t.startswith(("INT", "SMALLINT", "BIGINT")): return "Integer"
    if t.startswith("DECIMAL"): return "Decimal"
    if t.startswith("DATETIME"): return "DateTime"
    if t.startswith("DATE"): return "Date"
    if t.startswith("TIME"): return "Time"
    if t.startswith("ENUM"): return "Enum{" + t[5:-1].replace("'", "").replace(" ", "") + "}" if len(t) < 46 else "Enum"
    if t.startswith(("BLOB", "VARBINARY")): return "Bytes"
    return t.title()

def er_type(t):
    t = t.replace("TINYINT(1)", "BOOLEAN")
    if t.startswith("ENUM"): return "ENUM"
    return t

def fk_cols(t):
    return {c for f in t["fks"] for c in f["cols"]}

# ---------------------------------------------------------------- layouts por área
LAYOUT = {
    "conta": [["user_roles", "user_sessions", "verification_codes"], ["users"],
              ["user_addresses", "push_devices", "data_deletion_requests"],
              ["user_term_acceptances", "terms_versions", "terms_sections"],
              ["user_blocks", "banned_cpfs", "banned_cpf_attempts"]],
    "pets": [["species", "search_alerts"], ["pets"], ["pet_temperaments", "pet_allergies", "pet_medications"]],
    "cuidador": [["service_types", "caregiver_services", "caregiver_weekly_availability", "caregiver_unavailability"],
                 ["caregiver_profiles", "favorite_caregivers"], ["caregiver_species", "caregiver_sizes", "compat_block_attempts"],
                 ["badge_requests", "staff_users"]],
    "servico": [["conversations", "messages"], ["services"],
                ["service_pets", "service_status_history", "service_term_acceptances"],
                ["service_pet_reports", "address_access_logs"]],
    "avaliacao": [["caregiver_reviews", "caregiver_review_tags"], ["review_tags"],
                  ["tutor_reviews", "tutor_review_tags"], ["pet_reviews", "pet_review_tags"]],
    "moderacao": [["reports", "report_evidence", "account_blocks"], ["disputes", "dispute_entries"],
                  ["notifications", "notification_types", "notification_preferences", "platform_settings"]],
}

def externals(area):
    own = {x for col in LAYOUT[area] for x in col}
    ext = []
    for tn in own:
        for f in T[tn]["fks"]:
            if f["ref"] not in own and f["ref"] not in ext:
                ext.append(f["ref"])
    return sorted(ext)

from grid import grid_diagram

def table_edges(tables, present, mode, roles_all=False):
    out = []
    for tn in tables:
        t = T[tn]
        cnt = {}
        for f in t["fks"]:
            cnt[f["ref"]] = cnt.get(f["ref"], 0) + 1
        for f in t["fks"]:
            if f["ref"] not in present:
                continue
            nullable = any(c["null"] for c in t["columns"] if c["name"] in f["cols"])
            unique = (sorted(f["cols"]) == sorted(t["pk"])) or any(sorted(u) == sorted(f["cols"]) for u in t["uniques"])
            role = None
            if mode == "uml" and (cnt[f["ref"]] > 1 or f["ref"] == tn):
                role = f["cols"][0].replace("_id", "") if len(f["cols"]) == 1 else None
            out.append((tn, f["ref"], "0..1" if unique else "*", "0..1" if nullable else "1", not unique, nullable, role))
    return out

def box_fns(mode, compact_set, keys_only=False, minh={}):
    def cols_of(tn):
        t = T[tn]
        fk = fk_cols(t)
        cl = [(c["name"], c["name"] in t["pk"], c["name"] in fk, er_type(c["type"]), not c["null"]) for c in t["columns"]]
        if keys_only:
            cl = [c for c in cl if c[1] or c[2]]
        return cl
    def attrs_of(tn):
        t = T[tn]
        return [f"- {c['name']} : {uml_type(c['type'])}" for c in t["columns"] if c["name"] not in fk_cols(t)]
    def measure(tn):
        tmp = Svg()
        if mode == "uml":
            b = class_box(tmp, 0, 0, CLASS_PT[tn], attrs_of(tn), compact=tn in compact_set, minh=minh.get(tn, 0))
        else:
            b = er_table(tmp, 0, 16, tn, cols_of(tn), compact=tn in compact_set, minh=minh.get(tn, 0))
        return b[2], b[3]
    def draw(svg, tn, x, y):
        if mode == "uml":
            return class_box(svg, x, y, CLASS_PT[tn], attrs_of(tn), compact=tn in compact_set, minh=minh.get(tn, 0))
        return er_table(svg, x, y + 16, tn, cols_of(tn), compact=tn in compact_set, minh=minh.get(tn, 0))
    return measure, draw

def area_diagram(area, mode):
    ext = externals(area)
    cols = ([ext] if ext else []) + LAYOUT[area]
    present = {x for c in cols for x in c}
    own = [x for col in LAYOUT[area] for x in col]
    edges = table_edges(own, present, mode)
    cnt = {}
    for e in edges:
        cnt[e[1]] = cnt.get(e[1], 0) + 1
    minh = {x: cnt.get(x, 0) * 22 for x in ext}
    measure, draw = box_fns(mode, set(ext), minh=minh)
    svg, boxes = grid_diagram(cols, measure, draw, edges, mode)
    if ext:
        b = boxes[ext[0]]
        svg.text(b[0], b[1] - (8 if mode == "uml" else 22), "De outras áreas:", 10, italic=True, color="#555555")
    W, Hh = svg.w + 20, svg.h + 20
    svg.frame(10, 10, W - 10, Hh - 10, "class" if mode == "uml" else "er", AREA_TITLE[area])
    return svg

for key, _, _ in AREAS:
    save(f"classes_{key}", area_diagram(key, "uml"))
    save(f"modelo_logico_{key}", area_diagram(key, "er"))

def overview():
    order = ["pets", "conta", "servico", "cuidador", "avaliacao", "moderacao"]
    cols = []
    for k in order:
        cols.append(LAYOUT_FLAT[k])
    allt = [x for c in cols for x in c]
    edges = table_edges(allt, set(allt), "er")
    cnt = {}
    for e in edges:
        cnt[e[0]] = cnt.get(e[0], 0) + 1
        cnt[e[1]] = cnt.get(e[1], 0) + 1
    minh = {k: v * 9 for k, v in cnt.items() if v > 4}
    measure, draw = box_fns("er", set(), keys_only=True, minh=minh)
    svg, boxes = grid_diagram(cols, measure, draw, edges, "er", GX=150, GY=34, LANE=5)
    for k, col in zip(order, cols):
        b = boxes[col[0]]
        svg.text(b[0], b[1] - 12, AREA_TITLE[k].upper(), 12, bold=True, color="#555555")
    W, H = svg.w + 20, svg.h + 20
    svg.frame(10, 10, W - 10, H - 10, "er", "Petsitter · modelo lógico completo (v5)")
    return svg

LAYOUT_FLAT = {k: [x for c in LAYOUT[k] for x in c] for k in LAYOUT}
save("modelo_logico_bd", overview())

# ---------------------------------------------------------------- casos de uso
UCS = {
    "UC01": "Criar conta e entrar\n(RF01–RF07)", "UC02": "Gerenciar a própria conta\n(RF08–RF13)",
    "UC03": "Gerenciar pets\n(RF14–RF19)", "UC04": "Buscar cuidadores\n(RF20–RF24)",
    "UC05": "Conversar pelo chat\n(RF35)", "UC06": "Solicitar serviço\n(RF33, RF36)",
    "UC07": "Verificar compatibilidade\ndo pet (RF38, RN04)", "UC08": "Cancelar solicitação\n(RF39)",
    "UC09": "Aceitar termo de serviço\n(RF40–RF42, RN02)", "UC10": "Avaliar cuidador\n(RF43, RF45)",
    "UC11": "Configurar perfil e agenda\n(RF25–RF27, RF30–RF32)", "UC12": "Pedir selo de\nprofissional (RF28, RN06)",
    "UC13": "Aceitar ou recusar\nsolicitação (RF37)", "UC14": "Acompanhar agenda\ne serviços (RF48, RF49)",
    "UC15": "Avaliar tutor e pet\n(RF44)", "UC16": "Enviar retorno\nsobre o pet (RF47)",
    "UC17": "Denunciar ou bloquear\nusuário (RF51)", "UC18": "Receber notificações\n(RF50)",
    "UC19": "Analisar pedido de selo\n(RF29)", "UC20": "Analisar denúncia e\nbloquear conta (RF52, RN05)",
    "UC21": "Mediar disputa\ndo serviço",
}

def uc_diagram(name, title, left, right, bottom, cases, links, incl, colsx=None):
    """cases: dict code->(cx,cy) dentro da fronteira. links: (ator, code). incl: (de, para, estereótipo)."""
    svg = Svg()
    bx, by = 200, 60
    maxx = max(p[0] for p in cases.values()) + 130
    maxy = max(p[1] for p in cases.values()) + 50
    svg.rect(bx, by, maxx - bx, maxy - by, fill="#FFFFFF")
    svg.text(bx + 10, by + 18, "Wagtail · Petsitter de Bairro", 12, bold=True)
    boxes = {c: usecase(svg, *p, UCS[c]) for c, p in cases.items()}
    actors = {}
    ah = (maxy - by)
    for i, a in enumerate(left):
        actors[a] = actor(svg, 110, by + ah * (i + 1) / (len(left) + 1) - 40, a)
    for i, a in enumerate(right):
        actors[a] = actor(svg, maxx + 90, by + ah * (i + 1) / (len(right) + 1) - 40, a)
    for i, a in enumerate(bottom):
        actors[a] = actor(svg, maxx + 90, maxy - 90, a)
    for a, c in links:
        ab = actors[a]
        ac = (ab[0] + ab[2] / 2, ab[1] + 35)
        ub = boxes[c]
        ucx, ucy = ub[0] + ub[2] / 2, ub[1] + ub[3] / 2
        ex, ey = ellipse_edge(ub, *ac)
        sx = ac[0] + (22 if ex > ac[0] else -22)
        svg.line(sx, ac[1], ex, ey)
    for a, b, st in incl:
        A, B = boxes[a], boxes[b]
        ac = (A[0] + A[2] / 2, A[1] + A[3] / 2)
        bc = (B[0] + B[2] / 2, B[1] + B[3] / 2)
        p1 = ellipse_edge(A, *bc)
        p2 = ellipse_edge(B, *ac)
        svg.arrow([p1, p2], "open", dash="6,4")
        svg.text((p1[0] + p2[0]) / 2 + 4, (p1[1] + p2[1]) / 2 - 5, f"«{st}»", 11)
    W, H = svg.w + 20, svg.h + 20
    svg.frame(10, 10, W - 10, H - 10, "uc", title)
    save(name, svg)

# geral: ator abstrato Usuário generaliza Tutor e Cuidador; casos comuns ficam embaixo
def uc_general():
    svg = Svg()
    BX, BY, BW, BH = 190, 150, 1060, 780
    svg.rect(BX, BY, BW, BH, fill="#FFFFFF")
    svg.text(BX + 10, BY + 18, "Wagtail · Petsitter de Bairro", 12, bold=True)
    L, M, R = 380, 710, 1050
    cases = {
        "UC19": (480, 220), "UC20": (720, 220), "UC21": (950, 220),
        "UC03": (L, 320), "UC04": (L, 400), "UC08": (L, 480), "UC06": (L, 560), "UC10": (L, 640),
        "UC07": (M, 560),
        "UC11": (R, 320), "UC12": (R, 400), "UC14": (R, 480), "UC13": (R, 560), "UC15": (R, 640), "UC16": (R, 720),
        "UC01": (L, 790), "UC02": (600, 820), "UC05": (820, 790), "UC09": (M, 680),
        "UC17": (L, 880), "UC18": (R, 880),
    }
    boxes = {c: usecase(svg, *p, UCS[c]) for c, p in cases.items()}
    actors = {
        "Equipe da plataforma": actor(svg, 720, 40, "Equipe da plataforma"),
        "Tutor": actor(svg, 95, 440, "Tutor"),
        "Cuidador": actor(svg, 1345, 440, "Cuidador"),
        "Usuário": actor(svg, 720, 960, "Usuário"),
    }
    def link(a, c):
        ab = actors[a]
        ax, ay = ab[0] + ab[2] / 2, ab[1] + 35
        if a == "Equipe da plataforma":
            ay = ab[1] + 84
        if a == "Usuário":
            ay = ab[1] - 2
        ex, ey = ellipse_edge(boxes[c], ax, ay)
        sx = ax + (22 if ex > ax + 5 else (-22 if ex < ax - 5 else 0)) if a in ("Tutor", "Cuidador") else ax
        svg.line(sx, ay, ex, ey)
    for c in ["UC03", "UC04", "UC06", "UC08", "UC10"]: link("Tutor", c)
    for c in ["UC11", "UC12", "UC13", "UC14", "UC15", "UC16"]: link("Cuidador", c)
    for c in ["UC19", "UC20", "UC21"]: link("Equipe da plataforma", c)
    for c in ["UC01", "UC02", "UC05", "UC09", "UC17", "UC18"]: link("Usuário", c)
    for a2, b2 in (("UC06", "UC07"), ("UC13", "UC09")):
        A, B = boxes[a2], boxes[b2]
        p1 = ellipse_edge(A, B[0] + B[2] / 2, B[1] + B[3] / 2)
        p2 = ellipse_edge(B, A[0] + A[2] / 2, A[1] + A[3] / 2)
        svg.arrow([p1, p2], "open", dash="6,4")
        svg.text((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2 - 6, "«include»", 11, anchor="middle")
    # generalizações (seta de triângulo vazado) por fora da fronteira
    svg.arrow([(95, 522), (95, 1000), (690, 1000)], "hollow")
    svg.arrow([(1345, 522), (1345, 1000), (750, 1000)], "hollow")
    W, H = svg.w + 20, svg.h + 20
    svg.frame(10, 10, W - 10, H - 10, "uc", "Wagtail · visão geral")
    save("diagrama_casos_de_uso", svg)

uc_general()

# detalhados
uc_diagram("caso_uso_conta_e_pets", "Conta e pets",
           ["Tutor"], ["Cuidador"], [],
           {"UC01": (480, 130), "UC02": (480, 230), "UC03": (480, 330), "UC18": (480, 430)},
           [("Tutor", "UC01"), ("Tutor", "UC02"), ("Tutor", "UC03"), ("Tutor", "UC18"),
            ("Cuidador", "UC01"), ("Cuidador", "UC02"), ("Cuidador", "UC18")], [])
uc_diagram("caso_uso_busca_e_contratacao", "Busca, chat e contratação",
           ["Tutor"], ["Cuidador"], [],
           {"UC04": (420, 120), "UC05": (560, 210), "UC06": (420, 300), "UC07": (700, 300), "UC08": (420, 390),
            "UC13": (700, 400), "UC09": (560, 490), "UC11": (700, 120), "UC12": (700, 580)},
           [("Tutor", "UC04"), ("Tutor", "UC05"), ("Tutor", "UC06"), ("Tutor", "UC08"), ("Tutor", "UC09"),
            ("Cuidador", "UC05"), ("Cuidador", "UC13"), ("Cuidador", "UC09"), ("Cuidador", "UC11"), ("Cuidador", "UC12")],
           [("UC06", "UC07", "include"), ("UC13", "UC09", "include")])
uc_diagram("caso_uso_pos_servico_e_moderacao", "Pós-serviço e moderação",
           ["Tutor"], ["Cuidador"], ["Equipe da plataforma"],
           {"UC14": (560, 110), "UC10": (420, 200), "UC15": (700, 200), "UC16": (700, 290), "UC17": (560, 380),
            "UC19": (700, 470), "UC20": (560, 560), "UC21": (420, 470)},
           [("Tutor", "UC14"), ("Tutor", "UC10"), ("Tutor", "UC17"), ("Tutor", "UC21"),
            ("Cuidador", "UC14"), ("Cuidador", "UC15"), ("Cuidador", "UC16"), ("Cuidador", "UC17"),
            ("Equipe da plataforma", "UC19"), ("Equipe da plataforma", "UC20"), ("Equipe da plataforma", "UC21")], [])

# ---------------------------------------------------------------- sequência
def sequence(name, title, parts, steps):
    """parts: [(nome, 'actor'|'obj')]. steps: ('m', de, para, texto) chamada; ('r', de, para, texto) retorno;
    ('s', quem, texto) auto-mensagem; ('alt', [(cond, n_passos), ...]) fragmento sobre os próximos passos; ('note', texto)."""
    svg = Svg()
    gap = 175
    xs = {}
    x = 90
    for n, k in parts:
        xs[n] = x
        x += max(gap, tw(n, 12) + 50)
    top = 60
    head_y = top + 10
    for n, k in parts:
        if k == "actor":
            actor(svg, xs[n], top, n)
        else:
            w = tw(n, 12) + 24
            svg.rect(xs[n] - w / 2, head_y + 10, w, 34)
            svg.text(xs[n], head_y + 32, n, 12, anchor="middle")
    y = top + 110
    rows = []
    frags = []
    open_frag = None
    for st in steps:
        if st[0] == "alt":
            frags.append({"start": y - 14, "ops": [], "spec": st[1], "kind": st[2] if len(st) > 2 else "alt"})
            open_frag = frags[-1]
            open_frag["left"] = st[3] if len(st) > 3 else None
            remaining = [n for _, n in st[1]]
            open_frag["counts"] = remaining
            open_frag["idx"] = 0
            open_frag["done"] = 0
            y += 26
            open_frag["seps"] = [y - 20]
            continue
        rows.append((y, st))
        if open_frag:
            open_frag["done"] += 1
            if open_frag["done"] == open_frag["counts"][open_frag["idx"]]:
                open_frag["idx"] += 1
                open_frag["done"] = 0
                if open_frag["idx"] == len(open_frag["counts"]):
                    open_frag["end"] = y + 16
                    open_frag = None
                    y += 26
                else:
                    y += 30
                    open_frag["seps"].append(y - 22)
                    continue
        y += 38 if st[0] != "s" else 52
    end_y = y + 10
    for n, k in parts:
        sy = top + 82 if k == "actor" else head_y + 44
        svg.line(xs[n], sy, xs[n], end_y, dash="6,4")
    # ativações simples: do primeiro ao último passo em que o objeto aparece como destino/origem (exceto atores)
    for n, k in parts:
        if k == "actor": continue
        ys = [yy for yy, st in rows if (st[0] in "mr" and n in (st[1], st[2]) and not (st[0] == "r" and st[2] == n)) or (st[0] == "s" and st[1] == n)]
        if ys:
            svg.rect(xs[n] - 5, min(ys) - 4, 10, max(ys) - min(ys) + 22, fill="#FFFFFF")
    num = 1
    for yy, st in rows:
        if st[0] in "mr":
            a, b, txt = st[1], st[2], st[3]
            x1, x2 = xs[a], xs[b]
            d = 1 if x2 > x1 else -1
            x1 += 5 * d if parts[[p[0] for p in parts].index(a)][1] != "actor" else 0
            x2 -= 5 * d
            if st[0] == "m":
                svg.arrow([(x1, yy), (x2, yy)], "filled")
                label = f"{num}: {txt}"
                num += 1
            else:
                svg.arrow([(x1, yy), (x2, yy)], "open", dash="6,4")
                label = txt
            svg.text((x1 + x2) / 2, yy - 5, label, 11, anchor="middle")
        elif st[0] == "s":
            a, txt = st[1], st[2]
            x1 = xs[a] + 5
            svg.arrow([(x1, yy), (x1 + 40, yy), (x1 + 40, yy + 18), (x1 + 2, yy + 18)], "filled")
            svg.text(x1 + 46, yy + 6, f"{num}: {txt}", 11)
            num += 1
    xmin = min(xs.values()) - 60
    xmax = max(xs.values()) + 80
    for f in frags:
        x0 = xs[f["left"]] - 40 if f.get("left") else xmin + 40
        svg.rect(x0, f["start"], xmax - x0, f["end"] - f["start"], fill="none")
        lab = f["kind"]
        lw = tw(lab, 12, True) + 16
        svg.add(f'<polygon points="{x0},{f["start"]} {x0+lw},{f["start"]} {x0+lw},{f["start"]+10} {x0+lw-8},{f["start"]+18} {x0},{f["start"]+18}" fill="#FFFFFF" stroke="#000"/>')
        svg.text(x0 + 5, f["start"] + 13, lab, 12, bold=True)
        for i, (cond, _) in enumerate(f["spec"]):
            sy = f["seps"][i]
            if i > 0:
                svg.line(x0, sy - 6, xmax, sy - 6, dash="6,4")
            svg.text(x0 + lw + 8 if i == 0 else x0 + 8, sy + 8, f"[{cond}]", 11)
    W, H = svg.w + 20, svg.h + 20
    svg.frame(10, 10, W - 10, H - 10, "sd", title)
    save(name, svg)

sequence("sequencia_cadastrar_conta", "Criar conta com CPF (UC01)",
         [("Visitante", "actor"), (":TelaCadastro", "obj"), (":ControleConta", "obj"), (":CpfBanido", "obj"),
          (":Usuario", "obj"), (":AceiteTermosUso", "obj")],
         [("m", "Visitante", ":TelaCadastro", "preencher(nome, contato, senha, CPF, tipo)"),
          ("m", ":TelaCadastro", ":ControleConta", "cadastrar(dados)"),
          ("s", ":ControleConta", "gerarHash(cpf)"),
          ("m", ":ControleConta", ":CpfBanido", "existe(cpf_hash)"),
          ("r", ":CpfBanido", ":ControleConta", "resultado"),
          ("alt", [("CPF banido", 2), ("CPF liberado", 4)], "alt", ":TelaCadastro"),
          ("m", ":ControleConta", ":CpfBanido", "registrarTentativa(cpf_hash, contato)"),
          ("r", ":ControleConta", ":TelaCadastro", "cadastro recusado (RN05, RN08)"),
          ("m", ":ControleConta", ":Usuario", "criar(dados, cpf_encrypted, papel)"),
          ("m", ":ControleConta", ":AceiteTermosUso", "registrar(versão vigente)"),
          ("r", ":ControleConta", ":TelaCadastro", "conta criada"),
          ("r", ":TelaCadastro", "Visitante", "boas-vindas (RF06)"),
          ])

sequence("sequencia_solicitar_servico", "Solicitar serviço pelo chat (UC06)",
         [("Tutor", "actor"), (":TelaChat", "obj"), (":ControleServico", "obj"), (":PerfilCuidador", "obj"),
          (":Servico", "obj"), (":Mensagem", "obj"), (":Notificacao", "obj")],
         [("m", "Tutor", ":TelaChat", "preencherSolicitacao(tipo, período, pets)"),
          ("m", ":TelaChat", ":ControleServico", "solicitar(dados)"),
          ("m", ":ControleServico", ":PerfilCuidador", "verificarCompatibilidade(pets)"),
          ("r", ":PerfilCuidador", ":ControleServico", "restrições encontradas"),
          ("alt", [("pet incompatível", 2), ("pet compatível", 5)], "alt", ":TelaChat"),
          ("m", ":ControleServico", ":PerfilCuidador", "registrarTentativaBarrada(restrições)"),
          ("r", ":ControleServico", ":TelaChat", "aviso de incompatibilidade (RN04)"),
          ("m", ":ControleServico", ":Servico", "criar(status = pending, expires_at)"),
          ("s", ":Servico", "salvarSnapshotDosPets()"),
          ("m", ":ControleServico", ":Mensagem", "criar(kind = service_request)"),
          ("m", ":ControleServico", ":Notificacao", "notificar(cuidador)"),
          ("r", ":ControleServico", ":TelaChat", "cartão da solicitação no chat"),
          ])

sequence("sequencia_confirmar_servico", "Aceitar solicitação e confirmar serviço (UC13, UC09)",
         [("Cuidador", "actor"), ("Tutor", "actor"), (":TelaServico", "obj"), (":ControleServico", "obj"),
          (":Servico", "obj"), (":AceiteTermoServico", "obj"), (":Notificacao", "obj")],
         [("m", "Cuidador", ":TelaServico", "aceitar(servico)"),
          ("m", ":TelaServico", ":ControleServico", "aceitar(id)"),
          ("m", ":ControleServico", ":Servico", "status = accepted"),
          ("s", ":Servico", "trigger grava histórico"),
          ("m", ":ControleServico", ":Notificacao", "notificar(tutor)"),
          ("m", "Tutor", ":TelaServico", "lerTermo() e aceitar()"),
          ("m", ":TelaServico", ":ControleServico", "aceitarTermo(tutor, versão)"),
          ("m", ":ControleServico", ":AceiteTermoServico", "registrar(party = tutor)"),
          ("m", "Cuidador", ":TelaServico", "lerTermo() e aceitar()"),
          ("m", ":TelaServico", ":ControleServico", "aceitarTermo(cuidador, versão)"),
          ("m", ":ControleServico", ":AceiteTermoServico", "registrar(party = caregiver)"),
          ("alt", [("os dois aceites registrados", 3)], "opt", ":TelaServico"),
          ("m", ":ControleServico", ":Servico", "status = confirmed, confirmed_at"),
          ("m", ":ControleServico", ":Notificacao", "notificar(tutor e cuidador)"),
          ("r", ":TelaServico", "Tutor", "tela de confirmação com data e valor (RF42)"),
          ])

# ---------------------------------------------------------------- atividades
def activity(name, title, lanes, nodes, edges, H):
    """lanes: [nome]. nodes: id->(tipo, lane, y, texto). tipos: start, end, action, decision, bar."""
    svg = Svg()
    LW = 300
    x0, y0 = 30, 50
    for i, ln in enumerate(lanes):
        svg.rect(x0 + i * LW, y0, LW, H, fill="#FFFFFF")
        svg.rect(x0 + i * LW, y0, LW, 28, fill="#FFFFFF")
        svg.text(x0 + i * LW + LW / 2, y0 + 19, ln, 12, anchor="middle", bold=True)
    box = {}
    for nid, (kind, lane, y, txt) in nodes.items():
        cx = x0 + lanes.index(lane) * LW + LW / 2 if isinstance(lane, str) else x0 + lane * LW
        yy = y0 + y
        if kind == "start":
            svg.circle(cx, yy, 10)
            box[nid] = (cx - 10, yy - 10, 20, 20)
        elif kind == "end":
            svg.circle(cx, yy, 12, fill="#FFFFFF")
            svg.circle(cx, yy, 7)
            box[nid] = (cx - 12, yy - 12, 24, 24)
        elif kind == "action":
            lines = txt.split("\n")
            w = max(tw(l) for l in lines) + 30
            h = 14 + LH * len(lines)
            svg.rect(cx - w / 2, yy - h / 2, w, h, rx=12)
            for i, l in enumerate(lines):
                svg.text(cx, yy - (len(lines) - 1) * LH / 2 + 4 + i * LH, l, anchor="middle")
            box[nid] = (cx - w / 2, yy - h / 2, w, h)
        elif kind == "decision":
            svg.poly([(cx, yy - 16), (cx + 20, yy), (cx, yy + 16), (cx - 20, yy)], fill=FILL, closed=True)
            box[nid] = (cx - 20, yy - 16, 40, 32)
            if txt:
                svg.text(cx - 24, yy - 12, txt, 11, anchor="end")
        elif kind == "bar":
            w = txt if isinstance(txt, (int, float)) else 160
            svg.rect(cx - w / 2, yy - 3, w, 6, fill=STROKE)
            box[nid] = (cx - w / 2, yy - 3, w, 6)
    for e in edges:
        a, b = e[0], e[1]
        guard = e[2] if len(e) > 2 else None
        via = e[3] if len(e) > 3 else None
        A, B = box[a], box[b]
        ac = (A[0] + A[2] / 2, A[1] + A[3] / 2)
        bc = (B[0] + B[2] / 2, B[1] + B[3] / 2)
        if via:
            via = [(vx, vy + y0) for vx, vy in via]
            pts = [clip_to_box(*ac, *via[0], A)] + via + [clip_to_box(*bc, *via[-1], B)]
        else:
            if abs(ac[0] - bc[0]) < 2 or abs(ac[1] - bc[1]) < 2:
                pts = [clip_to_box(*ac, *bc, A), clip_to_box(*bc, *ac, B)]
            else:
                mid = (ac[0], bc[1]) if A[3] < 40 and nodes[a][0] in ("decision",) else (bc[0], ac[1])
                if nodes[a][0] == "bar":
                    pts = [(bc[0], A[1] + A[3]), clip_to_box(*bc, bc[0], A[1], B)]
                elif nodes[b][0] == "bar":
                    pts = [clip_to_box(*ac, ac[0], B[1], A), (ac[0], B[1])]
                else:
                    pts = [clip_to_box(*ac, *mid, A), mid, clip_to_box(*bc, *mid, B)]
        svg.arrow(pts, "open")
        if guard:
            gx, gy = pts[0]
            svg.text(gx + 6, gy + 14 if pts[1][1] > gy else gy - 6, f"[{guard}]", 11)
    W, Hh = svg.w + 20, svg.h + 20
    svg.frame(10, 10, W - 10, Hh - 10, "act", title)
    save(name, svg)

activity("atividades_ciclo_do_servico", "Ciclo do serviço, da busca à avaliação",
         ["Tutor", "Sistema", "Cuidador"],
         {
             "i": ("start", "Tutor", 60, ""),
             "a1": ("action", "Tutor", 115, "Buscar cuidador\npor período e raio"),
             "a2": ("action", "Tutor", 195, "Combinar pelo chat"),
             "a3": ("action", "Tutor", 265, "Enviar solicitação\nformal"),
             "d1": ("decision", "Sistema", 265, "pet compatível?"),
             "a4": ("action", "Sistema", 345, "Registrar tentativa\nbarrada (RN04)"),
             "f0": ("end", "Sistema", 415, ""),
             "a5": ("action", "Sistema", 195, "Criar serviço\n(pending)"),
             "d2": ("decision", "Cuidador", 195, "aceita?"),
             "a6": ("action", "Cuidador", 115, "Recusar com motivo"),
             "f1": ("end", "Cuidador", 60, ""),
             "b1": ("bar", 1.5, 470, 640),
             "a7": ("action", "Tutor", 530, "Ler e aceitar o\ntermo de serviço"),
             "a8": ("action", "Cuidador", 530, "Ler e aceitar o\ntermo de serviço"),
             "b2": ("bar", 1.5, 600, 640),
             "a9": ("action", "Sistema", 655, "Confirmar serviço\n(confirmed)"),
             "a10": ("action", "Cuidador", 735, "Receber o pet e\nrealizar o serviço"),
             "a11": ("action", "Cuidador", 815, "Devolver o pet e enviar\nretorno (opcional, RF47)"),
             "a12": ("action", "Tutor", 815, "Confirmar conclusão"),
             "a13": ("action", "Sistema", 895, "Concluir serviço\n(completed)"),
             "b3": ("bar", 1.5, 960, 640),
             "a14": ("action", "Tutor", 1015, "Avaliar cuidador"),
             "a15": ("action", "Cuidador", 1015, "Avaliar tutor e pet"),
             "b4": ("bar", 1.5, 1075, 640),
             "f2": ("end", "Sistema", 1120, ""),
         },
         [("i", "a1"), ("a1", "a2"), ("a2", "a3"), ("a3", "d1"), ("d1", "a4", "não"), ("a4", "f0"),
          ("d1", "a5", "sim"), ("a5", "d2"), ("d2", "a6", "não"), ("a6", "f1"),
          ("d2", "b1", "sim"),
          ("b1", "a7"), ("b1", "a8"), ("a7", "b2"), ("a8", "b2"), ("b2", "a9"),
          ("a9", "a10"), ("a10", "a11"), ("a11", "a12"),
          ("a12", "a13", None, [(180, 895)]), ("a13", "b3"),
          ("b3", "a14"), ("b3", "a15"), ("a14", "b4"), ("a15", "b4"), ("b4", "f2")],
         1170)

activity("atividades_denuncia", "Denúncia e bloqueio de conta",
         ["Usuário", "Sistema", "Equipe da plataforma"],
         {
             "i": ("start", "Usuário", 60, ""),
             "a1": ("action", "Usuário", 120, "Abrir denúncia pelo\nchat ou pelo perfil"),
             "a2": ("action", "Usuário", 200, "Escolher motivo, descrever\ne anexar provas"),
             "a3": ("action", "Sistema", 200, "Gerar protocolo\n(under_review)"),
             "a4": ("action", "Equipe da plataforma", 200, "Analisar denúncia\ne provas"),
             "d1": ("decision", "Equipe da plataforma", 290, "procede?"),
             "a5": ("action", "Equipe da plataforma", 370, "Arquivar (dismissed)"),
             "a6": ("action", "Sistema", 370, "Marcar upheld"),
             "d2": ("decision", "Sistema", 450, "caso grave ou\nreincidente? (RN05)"),
             "a7": ("action", "Sistema", 530, "Bloquear conta e\nbanir o CPF"),
             "a8": ("action", "Usuário", 450, "Receber retorno\npela notificação"),
             "f": ("end", "Usuário", 610, ""),
         },
         [("i", "a1"), ("a1", "a2"), ("a2", "a3"), ("a3", "a4"), ("a4", "d1"),
          ("d1", "a5", "não"), ("d1", "a6", "sim"), ("a6", "d2"),
          ("d2", "a7", "sim"), ("d2", "a8", "não"), ("a7", "a8"),
          ("a5", "a8", None, [(780, 415), (180, 415)]), ("a8", "f")],
         660)

# ---------------------------------------------------------------- máquina de estados do serviço
def states():
    svg = Svg()
    S = {
        "pending": (260, 140, "Pendente\n(pending)"), "accepted": (560, 140, "Aceito\n(accepted)"),
        "confirmed": (860, 140, "Confirmado\n(confirmed)"), "in_progress": (1160, 140, "Em andamento\n(in_progress)"),
        "completed": (1160, 330, "Concluído\n(completed)"),
        "refused": (420, 330, "Recusado\n(refused)"), "expired": (180, 330, "Expirado\n(expired)"),
        "cancelled": (700, 330, "Cancelado\n(cancelled)"),
    }
    box = {}
    for k, (cx, cy, t) in S.items():
        lines = t.split("\n")
        w, h = 130, 50
        svg.rect(cx - w / 2, cy - h / 2, w, h, rx=12)
        svg.text(cx, cy - 3, lines[0], 12, anchor="middle", bold=True)
        svg.text(cx, cy + 13, lines[1], 11, anchor="middle")
        box[k] = (cx - w / 2, cy - h / 2, w, h)
    svg.circle(90, 140, 10)
    svg.arrow([(100, 140), (195, 140)], "open")
    svg.text(110, 130, "solicitar (RF36)", 11)
    def tr(a, b, label, via=None, off=(0, -6)):
        A, B = box[a], box[b]
        ac = (A[0] + A[2] / 2, A[1] + A[3] / 2)
        bc = (B[0] + B[2] / 2, B[1] + B[3] / 2)
        if via:
            pts = [clip_to_box(*ac, *via[0], A)] + via + [clip_to_box(*bc, *via[-1], B)]
        else:
            pts = [clip_to_box(*ac, *bc, A), clip_to_box(*bc, *ac, B)]
        svg.arrow(pts, "open")
        m = pts[len(pts) // 2 - 1] if len(pts) > 2 else ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
        svg.text(m[0] + off[0], m[1] + off[1], label, 11, anchor="middle")
    tr("pending", "accepted", "aceitar (RF37)")
    tr("accepted", "confirmed", "dois aceites do termo (RF41)")
    tr("confirmed", "in_progress", "receber o pet")
    tr("in_progress", "completed", "concluir", off=(40, 0))
    tr("pending", "refused", "recusar [motivo]", off=(-70, 0))
    tr("pending", "expired", "prazo vencido", off=(-50, -4))
    tr("pending", "cancelled", "", via=[(260, 250), (700, 250)])
    svg.text(500, 244, "cancelar antes da confirmação (RF39)", 11, anchor="middle")
    tr("accepted", "cancelled", "cancelar", off=(30, 0))
    tr("confirmed", "cancelled", "cancelar [política]", off=(40, 10))
    for k in ("refused", "expired", "cancelled", "completed"):
        cx, cy = box[k][0] + 65, box[k][1] + 50
        svg.arrow([(cx, cy), (cx, cy + 45)], "open")
        svg.circle(cx, cy + 57, 12, fill="#FFFFFF")
        svg.circle(cx, cy + 57, 7)
    W, H = svg.w + 20, svg.h + 20
    svg.frame(10, 10, W - 10, H - 10, "stm", "Estados do serviço (services.status)")
    save("estados_do_servico", svg)

states()
