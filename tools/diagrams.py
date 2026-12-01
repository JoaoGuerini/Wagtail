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

# nome interno -> caminho dentro de docs/ (estrutura do professor)
def target(name):
    if name.startswith("modelo_logico_"):
        area = name[len("modelo_logico_"):]
        return os.path.join("06-banco-de-dados", "modelo-logico.svg" if area == "bd" else f"modelo-logico-{area}.svg")
    if name.startswith("classes_"):
        return os.path.join("05-modelagem", "classes-" + name[len("classes_"):] + ".svg")
    return os.path.join("05-modelagem", name + ".svg")

def save(name, svg):
    s, w, h = svg.render()
    path = os.path.join(OUT, target(name))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(s)
    print(target(name), w, h)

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
# Catálogo do grupo (tools/wdata.py): UC-01 a UC-08 do PM Canvas, UC-09 a UC-11 de pagamento
# (fora do banco v5, pendência P1) e UC-12 a UC-17 acrescentados na M3.
UCS = {
    "UC-01": "UC-01 Cadastrar pet\n(RF-14 a RF-19)", "UC-02": "UC-02 Buscar cuidadores\n(RF-20 a RF-24)",
    "UC-03": "UC-03 Solicitar serviço\nvia chat (RF-33, RF-35,\nRF-36, RF-38, RF-39)",
    "UC-04": "UC-04 Avaliar prestação\nde serviço (RF-43, RF-46)",
    "UC-05": "UC-05 Configurar perfil\ne agenda (RF-25 a RF-27,\nRF-30 a RF-32)",
    "UC-06": "UC-06 Gerenciar\nsolicitações (RF-37, RF-49)",
    "UC-07": "UC-07 Avaliar tutor e pet\n(RF-44, RF-45, RF-47)",
    "UC-08": "UC-08 Assinar termos de\nresponsabilidade\n(RF-40 a RF-42, RF-53)",
    "UC-09": "UC-09 Cadastrar forma\nde pagamento (RF-54)", "UC-10": "UC-10 Pagar serviço\nconfirmado (RF-55 a RF-60)",
    "UC-11": "UC-11 Liquidar e repassar\nao cuidador (RF-56, RF-61)",
    "UC-12": "UC-12 Criar conta\ne acessar (RF-01 a RF-07)", "UC-13": "UC-13 Gerenciar a própria\nconta (RF-08 a RF-13)",
    "UC-14": "UC-14 Pedir selo de\nprofissional (RF-28, RF-29)",
    "UC-15": "UC-15 Acompanhar serviços\ne notificações (RF-48, RF-50)",
    "UC-16": "UC-16 Denunciar ou\nbloquear usuário (RF-51)",
    "UC-17": "UC-17 Moderar denúncias,\nselos e disputas (RF-52)",
}
PAY = {"UC-09", "UC-10", "UC-11"}

def payment_zone(svg, boxes):
    """Moldura tracejada em volta dos casos de pagamento (fora do banco v5)."""
    bs = [boxes[c] for c in PAY if c in boxes]
    if not bs:
        return
    x0 = min(b[0] for b in bs) - 16; y0 = min(b[1] for b in bs) - 30
    x1 = max(b[0] + b[2] for b in bs) + 16; y1 = max(b[1] + b[3] for b in bs) + 12
    svg.rect(x0, y0, x1 - x0, y1 - y0, fill="none", dash="6,4")
    svg.text(x1 - 8, y0 + 16, "Pagamento · fora do banco v5 (pendência P1)", 11, anchor="end", italic=True, color="#555555")

def rel(svg, boxes, a, b, st):
    A, B = boxes[a], boxes[b]
    p1 = ellipse_edge(A, B[0] + B[2] / 2, B[1] + B[3] / 2)
    p2 = ellipse_edge(B, A[0] + A[2] / 2, A[1] + A[3] / 2)
    svg.arrow([p1, p2], "open", dash="6,4")
    svg.text((p1[0] + p2[0]) / 2 + 6, (p1[1] + p2[1]) / 2 - 6, f"«{st}»", 11)

def uc_diagram(name, title, left, right, bottom, cases, links, incl):
    """cases: dict code->(cx,cy) dentro da fronteira. links: (ator, code). incl: (de, para, estereótipo)."""
    svg = Svg()
    bx, by = 200, 60
    svg.text(bx + 10, by + 18, "Wagtail · Petsitter de Bairro", 12, bold=True)
    boxes = {c: usecase(svg, *p, UCS[c]) for c, p in cases.items()}
    maxx = max(b[0] + b[2] for b in boxes.values()) + 40
    maxy = max(b[1] + b[3] for b in boxes.values()) + 30
    svg.parts.insert(0, f'<rect x="{bx}" y="{by}" width="{maxx - bx:.1f}" height="{maxy - by:.1f}" fill="#FFFFFF" stroke="#000" stroke-width="1"/>')
    svg.grow(maxx + 90 + (70 if right or bottom else 0), maxy + 10)
    payment_zone(svg, boxes)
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
        ex, ey = ellipse_edge(boxes[c], *ac)
        sx = ac[0] + (22 if ex > ac[0] else -22)
        svg.line(sx, ac[1], ex, ey)
    for a, b, st in incl:
        rel(svg, boxes, a, b, st)
    W, H = svg.w + 20, svg.h + 20
    svg.frame(10, 10, W - 10, H - 10, "uc", title)
    save(name, svg)

# geral: ator abstrato Usuário generaliza Tutor e Cuidador; casos comuns ficam embaixo
def uc_general():
    svg = Svg()
    BX, BY, BW, BH = 190, 150, 1080, 900
    svg.rect(BX, BY, BW, BH, fill="#FFFFFF")
    svg.text(BX + 10, BY + 18, "Wagtail · Petsitter de Bairro", 12, bold=True)
    L, M, R = 390, 730, 1070
    cases = {
        "UC-17": (M, 215),
        "UC-01": (L, 290), "UC-02": (L, 370), "UC-03": (L, 455), "UC-04": (L, 548),
        "UC-05": (R, 290), "UC-14": (R, 375), "UC-06": (R, 455), "UC-07": (R, 600),
        "UC-08": (M, 520),
        "UC-09": (L, 785), "UC-10": (640, 735), "UC-11": (R, 760),
        "UC-12": (380, 960), "UC-13": (600, 960), "UC-15": (860, 960), "UC-16": (1080, 960),
    }
    boxes = {c: usecase(svg, *p, UCS[c]) for c, p in cases.items()}
    payment_zone(svg, boxes)
    actors = {
        "Equipe da plataforma": actor(svg, M, 40, "Equipe da plataforma"),
        "Tutor": actor(svg, 95, 440, "Tutor"),
        "Cuidador": actor(svg, 1365, 440, "Cuidador"),
        "Usuário": actor(svg, M, 1085, "Usuário"),
        "Visitante": actor(svg, 95, 925, "Visitante"),
    }
    def link(a, c):
        ab = actors[a]
        ax, ay = ab[0] + ab[2] / 2, ab[1] + 35
        if a == "Equipe da plataforma":
            ay = ab[1] + 84
        if a == "Usuário":
            ay = ab[1] - 2
        ex, ey = ellipse_edge(boxes[c], ax, ay)
        sx = ax + (22 if ex > ax + 5 else (-22 if ex < ax - 5 else 0)) if a in ("Tutor", "Cuidador", "Visitante") else ax
        svg.line(sx, ay, ex, ey)
    for c in ["UC-01", "UC-02", "UC-03", "UC-04", "UC-08", "UC-09", "UC-10"]: link("Tutor", c)
    for c in ["UC-05", "UC-14", "UC-06", "UC-07", "UC-08", "UC-11"]: link("Cuidador", c)
    link("Equipe da plataforma", "UC-17")
    link("Visitante", "UC-12")
    for c in ["UC-12", "UC-13", "UC-15", "UC-16"]: link("Usuário", c)
    rel(svg, boxes, "UC-06", "UC-08", "include")
    rel(svg, boxes, "UC-10", "UC-08", "extend")
    # generalizações (seta de triângulo vazado) por fora da fronteira
    svg.arrow([(95, 525), (95, 540), (45, 540), (45, 1125), (705, 1125)], "hollow")
    svg.arrow([(1365, 525), (1365, 540), (1415, 540), (1415, 1125), (755, 1125)], "hollow")
    W, H = svg.w + 20, svg.h + 20
    svg.frame(10, 10, W - 10, H - 10, "uc", "Wagtail · visão geral (UC-01 a UC-17)")
    save("casos-de-uso", svg)

uc_general()

# detalhados por área
uc_diagram("casos-de-uso-conta-e-pets", "Conta e pets",
           ["Visitante", "Tutor"], ["Cuidador"], [],
           {"UC-12": (500, 140), "UC-13": (500, 250), "UC-01": (500, 360)},
           [("Visitante", "UC-12"), ("Tutor", "UC-12"), ("Tutor", "UC-13"), ("Tutor", "UC-01"),
            ("Cuidador", "UC-12"), ("Cuidador", "UC-13")], [])
uc_diagram("casos-de-uso-busca-e-contratacao", "Busca, chat e contratação",
           ["Tutor"], ["Cuidador"], [],
           {"UC-02": (420, 150), "UC-03": (420, 290), "UC-05": (760, 130), "UC-14": (760, 230),
            "UC-06": (760, 330), "UC-08": (590, 500)},
           [("Tutor", "UC-02"), ("Tutor", "UC-03"), ("Tutor", "UC-08"),
            ("Cuidador", "UC-05"), ("Cuidador", "UC-14"), ("Cuidador", "UC-06"), ("Cuidador", "UC-08")],
           [("UC-06", "UC-08", "include")])
uc_diagram("casos-de-uso-pos-servico-e-moderacao", "Pós-serviço e moderação",
           ["Tutor"], ["Cuidador"], ["Equipe da plataforma"],
           {"UC-15": (580, 130), "UC-04": (420, 260), "UC-07": (740, 330), "UC-16": (580, 430), "UC-17": (740, 540)},
           [("Tutor", "UC-15"), ("Tutor", "UC-04"), ("Tutor", "UC-16"),
            ("Cuidador", "UC-15"), ("Cuidador", "UC-07"), ("Cuidador", "UC-16"),
            ("Equipe da plataforma", "UC-17")], [])
uc_diagram("casos-de-uso-pagamento", "Pagamento (fora do banco v5)",
           ["Tutor"], [], ["Cuidador"],
           {"UC-09": (430, 150), "UC-10": (430, 270), "UC-11": (430, 390), "UC-08": (780, 210)},
           [("Tutor", "UC-09"), ("Tutor", "UC-10"), ("Cuidador", "UC-11")],
           [("UC-10", "UC-08", "extend"), ("UC-11", "UC-10", "include")])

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

sequence("seq-criar-conta", "Criar conta com CPF (UC-12)",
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
          ("r", ":TelaCadastro", "Visitante", "boas-vindas (RF-06)"),
          ])

sequence("seq-solicitar-servico", "Solicitar serviço pelo chat (UC-03)",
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

sequence("seq-confirmar-servico", "Aceitar solicitação e confirmar serviço (UC-06, UC-08)",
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
          ("r", ":TelaServico", "Tutor", "tela de confirmação com data e valor (RF-42)"),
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

activity("ativ-ciclo-do-servico", "Ciclo do serviço, da busca à avaliação",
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
             "a11": ("action", "Cuidador", 815, "Devolver o pet e enviar\nretorno (opcional, RF-47)"),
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

activity("ativ-denuncia", "Denúncia e bloqueio de conta",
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
    svg.text(110, 130, "solicitar (RF-36)", 11)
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
    tr("pending", "accepted", "aceitar (RF-37)")
    tr("accepted", "confirmed", "dois aceites do termo (RF-41)")
    tr("confirmed", "in_progress", "receber o pet")
    tr("in_progress", "completed", "concluir", off=(40, 0))
    tr("pending", "refused", "recusar [motivo]", off=(-70, 0))
    tr("pending", "expired", "prazo vencido", off=(-50, -4))
    tr("pending", "cancelled", "", via=[(260, 250), (700, 250)])
    svg.text(500, 244, "cancelar antes da confirmação (RF-39)", 11, anchor="middle")
    tr("accepted", "cancelled", "cancelar", off=(30, 0))
    tr("confirmed", "cancelled", "cancelar [política]", off=(40, 10))
    for k in ("refused", "expired", "cancelled", "completed"):
        cx, cy = box[k][0] + 65, box[k][1] + 50
        svg.arrow([(cx, cy), (cx, cy + 45)], "open")
        svg.circle(cx, cy + 57, 12, fill="#FFFFFF")
        svg.circle(cx, cy + 57, 7)
    W, H = svg.w + 20, svg.h + 20
    svg.frame(10, 10, W - 10, H - 10, "stm", "Estados do serviço (services.status)")
    save("estado-servico", svg)

states()
