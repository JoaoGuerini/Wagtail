"""Gera as figuras de docs/ que não saem direto do banco: PM Canvas, fluxo do processo, BPMN as-is,
métricas do Kanban, rastreabilidade, site map, IFML, modelo conceitual e malha de rastreabilidade.

Uso (de dentro de tools/):  python -I gen_figs.py ../docs
"""
import math, os, sys
from xml.sax.saxutils import escape
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from astah import Svg, tw, FILL, STROKE, FONT, clip_to_box, actor
import wdata as w
import gen_metrics as gm
from docs_common import *

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "docs"))


def save(rel, svg, margin=20):
    s, W, H = svg.render(margin)
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)
    print(rel, W, H)


def wrap(text, width, fs=11):
    """Quebra o texto em linhas que caibam em width px (estimativa de tw)."""
    out, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if tw(t, fs) <= width:
            cur = t
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def box(svg, cx, cy, lines, w=None, h=None, fill=FILL, stroke=STROKE, rx=8, fs=11, bold_first=False, sw=1, dash=None):
    lines = lines if isinstance(lines, list) else lines.split("\n")
    w = w or max(tw(l, fs, bold_first and i == 0) for i, l in enumerate(lines)) + 24
    h = h or 12 + 14 * len(lines)
    svg.rect(cx - w / 2, cy - h / 2, w, h, fill=fill, stroke=stroke, rx=rx, sw=sw, dash=dash)
    y0 = cy - (len(lines) - 1) * 7 + 4
    for i, l in enumerate(lines):
        svg.text(cx, y0 + i * 14, l, fs, anchor="middle", bold=bold_first and i == 0)
    return (cx - w / 2, cy - h / 2, w, h)


def center(b):
    return (b[0] + b[2] / 2, b[1] + b[3] / 2)


def link(svg, a, b, kind="open", dash=None, label=None, via=None, loff=(4, -5)):
    ac, bc = center(a), center(b)
    if via:
        pts = [clip_to_box(*ac, *via[0], a)] + via + [clip_to_box(*bc, *via[-1], b)]
    else:
        pts = [clip_to_box(*ac, *bc, a), clip_to_box(*bc, *ac, b)]
    svg.arrow(pts, kind, dash=dash)
    if label:
        i = len(pts) // 2
        m = ((pts[i - 1][0] + pts[i][0]) / 2, (pts[i - 1][1] + pts[i][1]) / 2)
        svg.text(m[0] + loff[0], m[1] + loff[1], label, 10)
    return pts


# ====================================================================== PM Canvas
def pm_canvas():
    svg = Svg()
    cols = [
        ("POR QUÊ?", "#E8F0FB", [
            ("Justificativas", ["Tutores não têm com quem deixar o pet ao viajar ou trabalhar.", "A combinação atual é informal (conhecidos, grupos de bairro).",
                                "Não há avaliação, filtro de compatibilidade nem termo de responsabilidade."], 230),
            ("Objetivo SMART", ["Entregar até 08/12/2026 o protótipo do sistema que permita ao tutor cadastrar pets e solicitar serviços."], 140),
            ("Benefícios", ["Busca ágil por profissionais capacitados, para os tutores.", "Visibilidade e renda extra para os cuidadores.",
                            "Segurança: termos, CPF, avaliação mútua e selo profissional."], 230)]),
        ("O QUÊ?", "#FDF1E7", [
            ("Produto", ["Plataforma com perfis separados de Tutor e Cuidador.", "Serviços: hospedagem, passeio e busca/entrega.",
                         "Formato em aberto: app nativo ou site responsivo."], 250),
            ("Requisitos", ["Conta e acesso com CPF (RF-01 a RF-13)", "Pets (RF-14 a RF-19)", "Busca por período, raio e compatibilidade (RF-20 a RF-24)",
                            "Oferta do cuidador e selo (RF-25 a RF-34)", "Chat, solicitação e termo (RF-35 a RF-42)", "Avaliações e acompanhamento (RF-43 a RF-50)",
                            "Denúncia, bloqueio e LGPD (RF-51 a RF-53)", "RNF-01 a RNF-05 (RNF-06 fora do escopo)"], 350)]),
        ("QUEM?", "#E7F6EF", [
            ("Stakeholders e fatores externos", ["Cliente: Matheus.", "Orientação da disciplina.", "Tutores e cuidadores de Vilhena.", "Próximo grupo que pode herdar o projeto.",
                                                 "Concorrentes: DogHero, PetBacker, hotéis para pets e grupos informais."], 330),
            ("Equipe", ["Amara Liz", "Erik Vinícius", "João Guerini", "Mariana Zorzi", "Todos na elicitação de requisitos, na modelagem de dados e nos wireframes."], 270)]),
        ("COMO?", "#FDF6E0", [
            ("Premissas", ["Cliente disponível para validar decisões.", "Demanda real em Vilhena.", "Usuários com smartphone, navegador atualizado e GPS."], 200),
            ("Grupo de entregas", ["E1 (15/09): PM Canvas, requisitos e métricas.", "E2 (20/10): wireframes, protótipos e site map.", "E3 (08/12): modelagem do banco de dados."], 210),
            ("Restrições", ["Prazo do calendário da disciplina.", "Orçamento fixo de R$ 12.613,20."], 190)]),
        ("QUANDO? QUANTO?", "#F3EEFC", [
            ("Riscos", ["Complexidade do chat em tempo real.", "Banimento por CPF contornado com documento de terceiro.", "Perda de contexto na troca de grupo.",
                        "Exposição de dados sensíveis (LGPD)."], 230),
            ("Linha do tempo", ["21 encontros às terças, de 4 h.", "M1 15/09 · M2 20/10 · M3 08/12/2026.", "Avaliação da Fábrica: 15/12/2026."], 170),
            ("Custos", ["Equipe: 4 × 150 h × R$ 20,00 = R$ 12.000,00.", "Ferramenta de IA: 6 × US$ 20,00 = R$ 613,20.", "Total: R$ 12.613,20."], 200)]),
    ]
    CW, X0, Y0 = 280, 30, 90
    svg.text(X0, 40, "Wagtail · Petsitter de Bairro · Project Model Canvas", 18, bold=True)
    svg.text(X0, 62, "Fábrica de Software I · Milestone 1 · IFRO Campus Vilhena · 2026/2", 12, color="#555555")
    for ci, (title, fill, blocks) in enumerate(cols):
        x = X0 + ci * (CW + 10)
        svg.rect(x, Y0, CW, 30, fill="#FFFFFF", rx=4)
        svg.text(x + CW / 2, Y0 + 20, title, 13, anchor="middle", bold=True)
        y = Y0 + 40
        for name, items, h in blocks:
            svg.rect(x, y, CW, h, fill=fill, rx=6)
            svg.text(x + 12, y + 20, name, 12, bold=True)
            ty = y + 40
            for it in items:
                ls = wrap(it, CW - 34)
                svg.text(x + 12, ty, "•", 11)
                for l in ls:
                    svg.text(x + 24, ty, l, 11)
                    ty += 15
                ty += 4
            y += h + 10
    save("01-visao/pm-canvas.svg", svg)


# ====================================================================== fluxo do processo (Kanban)
def fluxo_processo():
    svg = Svg()
    ZW, Y0, H = 330, 60, 640
    zones = [("workflow::Opened", "#F2F2F2"), ("workflow::Doing", "#E8F0FB"), ("workflow::Closed", "#E7F6EF")]
    for i, (z, f) in enumerate(zones):
        x = 30 + i * ZW
        svg.rect(x, Y0, ZW, H, fill=f, stroke="#999999")
        svg.rect(x, Y0, ZW, 30, fill="#FFFFFF", stroke="#999999")
        svg.text(x + ZW / 2, Y0 + 20, z, 12, anchor="middle", bold=True)
    cx = [30 + ZW / 2 + i * ZW for i in range(3)]
    svg.circle(cx[0], 120, 10)
    s = (cx[0] - 10, 110, 20, 20)
    a1 = box(svg, cx[0], 185, ["Abrir o card de entrega da", "milestone (template do GitLab)"])
    a2 = box(svg, cx[0], 265, ["Quebrar em cards DC", "(guarda-chuva) e DI (itens)"])
    a3 = box(svg, cx[0], 345, ["Definir prio:: e size::", "e o responsável"])
    b1 = box(svg, cx[1], 185, ["Mover para Doing quando", "o trabalho começa (WIP 1)"])
    b2 = box(svg, cx[1], 265, ["Produzir o artefato", "(docs/, Figma ou banco)"])
    b3 = box(svg, cx[1], 345, ["Pedir revisão a outro", "integrante do grupo"])
    d = (cx[1] - 20, 420 - 16, 40, 32)
    svg.poly([(cx[1], 404), (cx[1] + 20, 420), (cx[1], 436), (cx[1] - 20, 420)], fill=FILL, closed=True)
    svg.text(cx[1], 452, "Definition of Done completo?", 10, anchor="middle")
    c1 = box(svg, cx[2], 420, ["Mover para Closed"])
    c2 = box(svg, cx[2], 500, ["Fechar o DC quando todas", "as filhas estiverem fechadas"])
    c3 = box(svg, cx[2], 580, ["Entregar na milestone", "(monitoria e apresentação)"])
    svg.circle(cx[2], 650, 12, fill="#FFFFFF"); svg.circle(cx[2], 650, 7)
    e = (cx[2] - 12, 638, 24, 24)
    link(svg, s, a1); link(svg, a1, a2); link(svg, a2, a3)
    link(svg, a3, b1, via=[(cx[0], 400), (cx[0] + ZW / 2, 400), (cx[0] + ZW / 2, 185)])
    link(svg, b1, b2); link(svg, b2, b3); link(svg, b3, d)
    link(svg, d, b2, via=[(cx[1] - 120, 420), (cx[1] - 120, 265)])
    svg.text(cx[1] - 60, 414, "[não]", 10, anchor="middle")
    link(svg, d, c1)
    svg.text(cx[1] + 40, 414, "[sim]", 10)
    link(svg, c1, c2); link(svg, c2, c3); link(svg, c3, e)
    svg.text(30, 30, "Fluxo de um card no board (Kanban no GitLab)", 15, bold=True)
    svg.text(30, H + Y0 + 24, "Cards DC (guarda-chuva) não contam no limite de WIP. Famílias de card: RF/RNF e US (M1), PT e TP (M2), DC e DI (M3).", 11, color="#555555")
    svg.grow(1020, H + Y0 + 30)
    save("02-processo/fluxo-processo.svg", svg)


# ====================================================================== BPMN as-is
BPMN_LANES = [("lane_tutor", "Tutor"), ("lane_grupo", "Grupo do bairro"), ("lane_cuidador", "Cuidador (vizinho)")]
BPMN_NODES = [  # id, tipo, lane, cx, nome
    ("start", "startEvent", "lane_tutor", 150, "Precisa deixar o pet"),
    ("t_postar", "task", "lane_tutor", 270, "Postar pedido no grupo do bairro"),
    ("t_indicar", "task", "lane_grupo", 400, "Indicar conhecidos"),
    ("t_chamar", "task", "lane_tutor", 560, "Chamar indicados no privado"),
    ("t_responder", "task", "lane_cuidador", 720, "Responder disponibilidade e preço"),
    ("g_achou", "exclusiveGateway", "lane_tutor", 870, "Encontrou alguém?"),
    ("t_combinar", "task", "lane_tutor", 1010, "Combinar datas e valor (verbalmente)"),
    ("t_levar", "task", "lane_tutor", 1170, "Levar o pet ao cuidador"),
    ("t_cuidar", "task", "lane_cuidador", 1170, "Cuidar do pet"),
    ("t_devolver", "task", "lane_cuidador", 1330, "Devolver o pet"),
    ("t_pagar", "task", "lane_tutor", 1330, "Pagar em dinheiro ou Pix"),
    ("end", "endEvent", "lane_tutor", 1470, "Pet de volta"),
]
BPMN_FLOWS = [("f1", "start", "t_postar", ""), ("f2", "t_postar", "t_indicar", ""), ("f3", "t_indicar", "t_chamar", ""),
              ("f4", "t_chamar", "t_responder", ""), ("f5", "t_responder", "g_achou", ""), ("f6", "g_achou", "t_combinar", "sim"),
              ("f7", "g_achou", "t_postar", "não"), ("f8", "t_combinar", "t_levar", ""), ("f9", "t_levar", "t_cuidar", ""),
              ("f10", "t_cuidar", "t_devolver", ""), ("f11", "t_devolver", "t_pagar", ""), ("f12", "t_pagar", "end", "")]
BPMN_NOTE = ("note", "Sem avaliação de quem cuida, sem filtro de compatibilidade, sem registro do combinado e sem termo de responsabilidade.", 1010)


def bpmn_geometry():
    PX, PY, LBL, LH = 40, 40, 30, 150
    lanes = {lid: (PX + LBL, PY + i * LH, 1520 - LBL, LH) for i, (lid, _) in enumerate(BPMN_LANES)}
    shapes = {}
    for nid, kind, lane, cx, name in BPMN_NODES:
        cy = lanes[lane][1] + LH / 2
        if kind == "task":
            shapes[nid] = (cx - 60, cy - 32, 120, 64)
        elif kind == "exclusiveGateway":
            shapes[nid] = (cx - 25, cy - 25, 50, 50)
        else:
            shapes[nid] = (cx - 18, cy - 18, 36, 36)
    edges = {}
    for fid, a, b, _ in BPMN_FLOWS:
        A, B = shapes[a], shapes[b]
        ac, bc = center(A), center(B)
        if fid == "f7":  # volta para o post
            pts = [(ac[0], A[1]), (ac[0], PY + 14), (bc[0], PY + 14), (bc[0], B[1])]
        elif abs(ac[1] - bc[1]) < 1:
            pts = [(A[0] + A[2], ac[1]), (B[0], bc[1])]
        elif abs(ac[0] - bc[0]) < 1:
            pts = [(ac[0], A[1] + A[3]) if bc[1] > ac[1] else (ac[0], A[1]), (bc[0], B[1]) if bc[1] > ac[1] else (bc[0], B[1] + B[3])]
        else:
            pts = [(A[0] + A[2], ac[1]), (bc[0], ac[1]), (bc[0], B[1] if bc[1] > ac[1] else B[1] + B[3])]
        edges[fid] = pts
    note = (BPMN_NOTE[2] - 60, PY + LH + 40, 230, 70)
    pool = (PX, PY, 1520, 3 * LH)
    return pool, lanes, shapes, edges, note


def bpmn():
    pool, lanes, shapes, edges, note = bpmn_geometry()
    names = {n[0]: n for n in BPMN_NODES}
    # ---- XML BPMN 2.0
    X = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" '
         'xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" xmlns:di="http://www.omg.org/spec/DD/20100524/DI" '
         'id="defs_wagtail_as_is" targetNamespace="https://github.com/JoaoGuerini/Wagtail">',
         '  <bpmn:collaboration id="collab_as_is">',
         '    <bpmn:participant id="pool_as_is" name="Combinação informal do cuidado com o pet (as-is)" processRef="proc_as_is" />',
         '    <bpmn:textAnnotation id="note"><bpmn:text>' + escape(BPMN_NOTE[1]) + '</bpmn:text></bpmn:textAnnotation>',
         '    <bpmn:association id="assoc_note" sourceRef="t_combinar" targetRef="note" />',
         '  </bpmn:collaboration>',
         '  <bpmn:process id="proc_as_is" isExecutable="false">',
         '    <bpmn:laneSet id="lanes_as_is">']
    for lid, lname in BPMN_LANES:
        X.append(f'      <bpmn:lane id="{lid}" name="{escape(lname)}">')
        X += [f'        <bpmn:flowNodeRef>{n[0]}</bpmn:flowNodeRef>' for n in BPMN_NODES if n[2] == lid]
        X.append('      </bpmn:lane>')
    X.append('    </bpmn:laneSet>')
    for nid, kind, lane, cx, name in BPMN_NODES:
        inc = [f for f in BPMN_FLOWS if f[2] == nid]
        out = [f for f in BPMN_FLOWS if f[1] == nid]
        X.append(f'    <bpmn:{kind} id="{nid}" name="{escape(name)}">')
        X += [f'      <bpmn:incoming>{f[0]}</bpmn:incoming>' for f in inc]
        X += [f'      <bpmn:outgoing>{f[0]}</bpmn:outgoing>' for f in out]
        X.append(f'    </bpmn:{kind}>')
    for fid, a, b, nm in BPMN_FLOWS:
        X.append(f'    <bpmn:sequenceFlow id="{fid}" sourceRef="{a}" targetRef="{b}"' + (f' name="{nm}"' if nm else "") + ' />')
    X += ['  </bpmn:process>', '  <bpmndi:BPMNDiagram id="diagram_as_is">', '    <bpmndi:BPMNPlane id="plane_as_is" bpmnElement="collab_as_is">']
    def bounds(b):
        return f'<dc:Bounds x="{b[0]:.0f}" y="{b[1]:.0f}" width="{b[2]:.0f}" height="{b[3]:.0f}" />'
    X.append(f'      <bpmndi:BPMNShape id="pool_as_is_di" bpmnElement="pool_as_is" isHorizontal="true">{bounds(pool)}</bpmndi:BPMNShape>')
    for lid, b in lanes.items():
        X.append(f'      <bpmndi:BPMNShape id="{lid}_di" bpmnElement="{lid}" isHorizontal="true">{bounds(b)}</bpmndi:BPMNShape>')
    for nid, b in shapes.items():
        extra = ' isMarkerVisible="true"' if names[nid][1] == "exclusiveGateway" else ""
        X.append(f'      <bpmndi:BPMNShape id="{nid}_di" bpmnElement="{nid}"{extra}>{bounds(b)}</bpmndi:BPMNShape>')
    X.append(f'      <bpmndi:BPMNShape id="note_di" bpmnElement="note">{bounds(note)}</bpmndi:BPMNShape>')
    for fid, pts in edges.items():
        X.append(f'      <bpmndi:BPMNEdge id="{fid}_di" bpmnElement="{fid}">' + "".join(f'<di:waypoint x="{x:.0f}" y="{y:.0f}" />' for x, y in pts) + '</bpmndi:BPMNEdge>')
    tc = center(shapes["t_combinar"])
    X.append(f'      <bpmndi:BPMNEdge id="assoc_note_di" bpmnElement="assoc_note"><di:waypoint x="{tc[0]:.0f}" y="{shapes["t_combinar"][1] + 64:.0f}" />'
             f'<di:waypoint x="{tc[0]:.0f}" y="{note[1]:.0f}" /></bpmndi:BPMNEdge>')
    X += ['    </bpmndi:BPMNPlane>', '  </bpmndi:BPMNDiagram>', '</bpmn:definitions>']
    p = os.path.join(OUT, "02-processo/bpmn/processo-as-is.bpmn")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write("\n".join(X) + "\n")
    print("02-processo/bpmn/processo-as-is.bpmn")
    # ---- SVG com a mesma geometria
    svg = Svg()
    px, py, pw, ph = pool
    svg.rect(px, py, pw, ph, fill="#FFFFFF")
    svg.line(px + 30, py, px + 30, py + ph)
    svg.add(f'<text x="{px + 19}" y="{py + ph / 2}" font-family="{FONT}" font-size="12" font-weight="bold" text-anchor="middle" '
            f'transform="rotate(-90 {px + 19} {py + ph / 2})">Combinação informal (as-is)</text>')
    for (lid, lname) in BPMN_LANES:
        x, y, lw, lh = lanes[lid]
        svg.rect(x, y, lw, lh, fill="none")
        svg.add(f'<text x="{x + 16}" y="{y + lh / 2}" font-family="{FONT}" font-size="12" text-anchor="middle" '
                f'transform="rotate(-90 {x + 16} {y + lh / 2})">{escape(lname)}</text>')
        svg.line(x + 30, y, x + 30, y + lh, color="#BBBBBB")
    for nid, kind, lane, cx, name in BPMN_NODES:
        b = shapes[nid]
        c = center(b)
        if kind == "task":
            svg.rect(*b, fill="#FFFFFF", rx=10)
            ls = wrap(name, 104)
            for i, l in enumerate(ls):
                svg.text(c[0], c[1] - (len(ls) - 1) * 7 + 4 + i * 14, l, 11, anchor="middle")
        elif kind == "exclusiveGateway":
            svg.poly([(c[0], b[1]), (b[0] + 50, c[1]), (c[0], b[1] + 50), (b[0], c[1])], fill="#FFFFFF", closed=True)
            svg.line(c[0] - 9, c[1] - 9, c[0] + 9, c[1] + 9, sw=3); svg.line(c[0] - 9, c[1] + 9, c[0] + 9, c[1] - 9, sw=3)
            svg.text(c[0] - 30, c[1] - 18, name, 11, anchor="end")
        else:
            svg.circle(c[0], c[1], 18, fill="#FFFFFF", sw=1.5 if kind == "startEvent" else 4)
            svg.text(c[0], b[1] + 52, name, 11, anchor="middle")
    for fid, a, b, nm in BPMN_FLOWS:
        pts = edges[fid]
        svg.arrow(pts, "filled")
        if nm:
            svg.text(pts[0][0] + 6, pts[0][1] - 6 if fid != "f7" else pts[1][1] - 4, nm, 10)
    nx, ny, nw, nh = note
    svg.poly([(nx + 12, ny), (nx, ny), (nx, ny + nh), (nx + 12, ny + nh)])
    for i, l in enumerate(wrap(BPMN_NOTE[1], nw - 14, 10)):
        svg.text(nx + 8, ny + 14 + i * 13, l, 10, italic=True)
    svg.line(tc[0], shapes["t_combinar"][1] + 64, tc[0], ny, dash="3,3")
    save("02-processo/bpmn/processo-as-is.svg", svg)


# ====================================================================== métricas do Kanban
def kanban_metricas():
    TXT, TXT2, GRID, S1C, S2C = "#191919", "#666666", "#E5E5E5", "#257de0", "#f47230"
    svg = Svg()
    svg.add(f'<rect x="0" y="0" width="1" height="1" fill="#FFFFFF"/>')
    svg.text(30, 34, "Métricas do Kanban · Wagtail", 16, bold=True, color=TXT)
    svg.text(30, 54, "Fonte: export das issues do board (eventos de label), calculado por tools/gen_metrics.py", 11, color=TXT2)
    # painel A: throughput semanal M3
    S3 = gm.S3
    ws = sorted(S3["semanas"])
    y0, w0 = map(int, ws[0].split("-S")); _, w1 = map(int, ws[-1].split("-S"))
    weeks = [f"{y0}-S{n:02d}" for n in range(w0, w1 + 1)]
    from datetime import date
    X0, Y0, PW, PH = 40, 100, 420, 220
    svg.text(X0, Y0 - 16, "Cards fechados por semana · Milestone 3", 13, bold=True, color=TXT)
    mx = max(S3["semanas"].values())
    top = math.ceil(mx / 2) * 2
    for v in range(0, top + 1, 2):
        y = Y0 + PH - PH * v / top
        svg.line(X0 + 30, y, X0 + PW, y, color=GRID)
        svg.text(X0 + 22, y + 4, str(v), 10, anchor="end", color=TXT2)
    band = (PW - 40) / len(weeks)
    for i, k in enumerate(weeks):
        v = S3["semanas"].get(k, 0)
        cx = X0 + 40 + band * (i + 0.5)
        h = PH * v / top
        if v:
            y = Y0 + PH - h
            svg.add(f'<path d="M{cx - 12:.1f},{Y0 + PH:.1f} V{y + 4:.1f} Q{cx - 12:.1f},{y:.1f} {cx - 8:.1f},{y:.1f} H{cx + 8:.1f} Q{cx + 12:.1f},{y:.1f} {cx + 12:.1f},{y + 4:.1f} V{Y0 + PH:.1f} Z" fill="{S1C}"/>')
        svg.text(cx, Y0 + PH - h - 6, str(v), 11, anchor="middle", bold=True, color=TXT)
        d = date.fromisocalendar(int(k[:4]), int(k[-2:]), 1)
        svg.text(cx, Y0 + PH + 16, k[-3:], 10, anchor="middle", color=TXT2)
        svg.text(cx, Y0 + PH + 29, d.strftime("%d/%m"), 9, anchor="middle", color=TXT2)
    svg.line(X0 + 30, Y0 + PH, X0 + PW, Y0 + PH, color="#999999")
    svg.text(X0 + 30, Y0 + PH + 48, f"{S3['fechadas']} de {S3['total']} cards DC/DI fechados; semana ISO (segunda-feira de início).", 10, color=TXT2)
    # painel B: lead e cycle time médios
    X1 = 520
    svg.text(X1, Y0 - 16, "Lead time e cycle time médios (dias)", 13, bold=True, color=TXT)
    svg.rect(X1 + 250, Y0 - 30, 10, 10, fill=S1C, stroke=S1C, rx=2); svg.text(X1 + 265, Y0 - 21, "Lead time", 11, color=TXT)
    svg.rect(X1 + 335, Y0 - 30, 10, 10, fill=S2C, stroke=S2C, rx=2); svg.text(X1 + 350, Y0 - 21, "Cycle time", 11, color=TXT)
    cats = [("Milestone 1", gm.stats(gm.rows_for(lambda i: i["milestone"] == "Milestone 1"))), ("Milestone 2*", gm.S2), ("Milestone 3", gm.S3)]
    LX, BW = X1 + 100, 300
    vmax = 20
    for v in range(0, vmax + 1, 5):
        x = LX + BW * v / vmax
        svg.line(x, Y0, x, Y0 + PH, color=GRID)
        svg.text(x, Y0 + PH + 16, str(v), 10, anchor="middle", color=TXT2)
    for i, (nm, s) in enumerate(cats):
        cy = Y0 + 30 + i * 70
        svg.text(LX - 10, cy + 12, nm, 11, anchor="end", color=TXT)
        for j, (val, col) in enumerate(((s["lead"][0], S1C), (s["cycle"][0], S2C))):
            y = cy + j * 16
            wv = max(2, BW * val / vmax)
            svg.add(f'<path d="M{LX:.1f},{y:.1f} H{LX + wv - 4:.1f} Q{LX + wv:.1f},{y:.1f} {LX + wv:.1f},{y + 4:.1f} V{y + 10:.1f} Q{LX + wv:.1f},{y + 14:.1f} {LX + wv - 4:.1f},{y + 14:.1f} H{LX:.1f} Z" fill="{col}"/>')
            svg.text(LX + wv + 6, y + 11, f"{val:.1f}".replace(".", ","), 10, color=TXT)
    svg.line(LX, Y0, LX, Y0 + PH, color="#999999")
    svg.text(X1, Y0 + PH + 48, "* Milestone 2: cards de protótipo registrados em lote (12 e 13/10), depois do trabalho.", 10, color=TXT2)
    svg.text(X1, Y0 + PH + 62, "Os slides usaram o painel do FSLab: lead time médio de 10,7 dias.", 10, color=TXT2)
    save("02-processo/metricas/kanban-metricas.svg", svg)


# ====================================================================== rastreabilidade RF x UC
def rastreabilidade_requisitos():
    svg = Svg()
    RF = [c for c in sorted(w.REQS, key=w.rnum) if c.startswith("RF-")]
    UCs = [u[0] for u in w.UCS]
    LW, CW, RH, X0, Y0 = 250, 30, 15, 30, 120
    NX = X0 + LW + CW * len(UCs) + 10
    svg.text(X0, 32, "Rastreabilidade · requisitos funcionais × casos de uso", 15, bold=True)
    svg.text(X0, 52, "Célula marcada: o caso de uso realiza o requisito. À direita: histórias, telas da ML3 (T-*) e tabelas do banco v5.", 11, color="#555555")
    for j, u in enumerate(UCs):
        if u in w.PAYMENT_UCS:
            svg.rect(X0 + LW + j * CW, Y0 - 50, CW, 50 + RH * len(RF), fill="#F0F0F0", stroke="none")
    for j, u in enumerate(UCs):
        x = X0 + LW + j * CW
        svg.add(f'<text x="{x + CW / 2 + 4:.1f}" y="{Y0 - 8}" font-family="{FONT}" font-size="10" transform="rotate(-60 {x + CW / 2 + 4:.1f} {Y0 - 8})">{u}</text>')
    for k, h in enumerate(["US", "Telas", "Tabelas"]):
        svg.text(NX + 22 + k * 50, Y0 - 8, h, 10, anchor="middle", bold=True)
    for i, rf in enumerate(RF):
        y = Y0 + i * RH
        if i % 2 == 0:
            svg.rect(X0, y, NX + 150 - X0, RH, fill="#F7F7F7", stroke="none")
        nm = w.REQS[rf]["name"]
        nm = nm if len(nm) <= 34 else nm[:33] + "…"
        svg.text(X0 + 4, y + 11, f"{rf}  {nm}", 10)
        for j, u in enumerate(UCs):
            if rf in next(x[3] for x in w.UCS if x[0] == u):
                x = X0 + LW + j * CW
                svg.rect(x + 8, y + 2, CW - 16, RH - 4, fill="#257de0", stroke="none", rx=2)
        tabs = len(w.TABLES_OF_RF.get(rf, []))
        vals = [len(w.US_OF_REQ.get(rf, [])), len(w.TELAS_OF_RF.get(rf, [])), tabs]
        for k, v in enumerate(vals):
            svg.text(NX + 22 + k * 50, y + 11, str(v) if (k < 2 or v) else "P1", 10, anchor="middle", italic=(k == 2 and not v), color="#191919" if v else "#888888")
    for j in range(len(UCs) + 1):
        x = X0 + LW + j * CW
        svg.line(x, Y0, x, Y0 + RH * len(RF), color="#DDDDDD")
    yb = Y0 + RH * len(RF) + 22
    svg.rect(X0 + LW, yb - 10, 14, 10, fill="#F0F0F0", stroke="#CCCCCC")
    svg.text(X0 + LW + 20, yb, "UC-09 a UC-11: pagamento, fora do banco v5 (pendência P1). \"P1\" na coluna Tabelas: requisito sem tabela.", 10, color="#555555")
    save("03-requisitos/rastreabilidade-requisitos.svg", svg)


# ====================================================================== site map
PURPLE, PURPLE_F, GREEN, GREEN_F, GRAY, GRAY_F = "#6a4ce2", "#EFEAFD", "#008a17", "#E6F4E8", "#666666", "#F2F2F2"


def site_map():
    from astah import tw as _tw
    svg = Svg()
    svg.text(30, 32, "Wagtail · site map (página ML3 - FLUXO - SD do Figma, sem pagamento)", 15, bold=True)
    svg.text(30, 52, "Roxo: tutor · verde: cuidador · cinza: área pública. Cada caixa lista os códigos das telas da seção no Figma.", 11, color="#555555")
    cores = {"pub": ("Público", GRAY, GRAY_F), "tutor": ("Tutor", PURPLE, PURPLE_F), "cuidador": ("Cuidador", GREEN, GREEN_F)}
    secs = {s[0]: s for s in w.SECOES}
    XR, XA, XS, XT, WT = 40, 200, 380, 600, 560
    y = 90
    area_y = []
    for p, (nome, st, fi) in cores.items():
        ts = [t for t in w.TELAS if t[0].startswith({"pub": "T-PUB", "tutor": "T-TUT", "cuidador": "T-CUI"}[p])]
        ordem = []
        for t in ts:
            if t[7] not in ordem:
                ordem.append(t[7])
        sec_y = []
        for num in ordem:
            codes = [t[6] for t in ts if t[7] == num]
            lines, cur = [], ""
            for c in codes:
                nxt = (cur + " · " + c) if cur else c
                if _tw(nxt, 10) > WT - 20:
                    lines.append(cur); cur = c
                else:
                    cur = nxt
            lines.append(cur)
            h = 12 + 14 * len(lines)
            svg.rect(XT, y, WT, h, fill=fi, stroke=st, rx=4)
            for i, l in enumerate(lines):
                svg.text(XT + 10, y + 17 + i * 14, l, 10)
            cy = y + h / 2
            label = f"{num} · {secs[num][1]}"
            label = label if len(label) <= 30 else label[:29] + "…"
            svg.rect(XS, cy - 16, 200, 32, fill="#FFFFFF", stroke=st, rx=6)
            svg.text(XS + 100, cy - 2, label, 10, anchor="middle", bold=True)
            svg.text(XS + 100, cy + 11, f"{len(codes)} telas", 10, anchor="middle", color="#555555")
            svg.line(XS + 200, cy, XT, cy, color="#999999")
            sec_y.append(cy)
            y += h + 12
        ay = (sec_y[0] + sec_y[-1]) / 2
        svg.rect(XA, ay - 18, 130, 36, fill=fi, stroke=st, rx=8, sw=1.5)
        svg.text(XA + 65, ay - 1, nome, 12, anchor="middle", bold=True)
        svg.text(XA + 65, ay + 13, f"{len(ts)} telas", 10, anchor="middle", color="#555555")
        for sy in sec_y:
            svg.poly([(XA + 130, ay), (XA + 150, ay), (XA + 150, sy), (XS, sy)], stroke="#999999")
        area_y.append(ay)
        y += 20
    ry = (area_y[0] + area_y[-1]) / 2
    svg.rect(XR - 10, ry - 22, 140, 44, fill="#FFFFFF", stroke=STROKE, rx=8, sw=1.5)
    svg.text(XR + 60, ry - 3, "Wagtail", 12, anchor="middle", bold=True)
    svg.text(XR + 60, ry + 12, "boas-vindas (A01)", 10, anchor="middle")
    for ay in area_y:
        svg.poly([(XR + 130, ry), (XR + 145, ry), (XR + 145, ay), (XA, ay)], stroke="#999999")
    save("04-prototipo/site-map.svg", svg)


# ====================================================================== IFML
def ifml_container(svg, x, y, w, title, comps, fill="#FFFFFF", stroke=STROKE):
    h = 34 + sum(40 for _ in comps) + 6
    svg.rect(x, y, w, h, fill=fill, stroke=stroke, rx=2, sw=1.5)
    svg.text(x + 8, y + 18, title, 11, bold=True)
    cy = y + 30
    for st, nm in comps:
        svg.rect(x + 10, cy, w - 20, 32, fill="#FFFFFF", stroke="#555555")
        svg.text(x + 18, cy + 13, f"«{st}»", 9, color="#555555")
        svg.text(x + 18, cy + 26, nm, 10)
        cy += 40
    return (x, y, w, h)


def ifml_action(svg, cx, cy, name):
    w_ = tw(name, 10) + 34
    h = 34
    pts = [(cx - w_ / 2, cy), (cx - w_ / 2 + 12, cy - h / 2), (cx + w_ / 2 - 12, cy - h / 2), (cx + w_ / 2, cy), (cx + w_ / 2 - 12, cy + h / 2), (cx - w_ / 2 + 12, cy + h / 2)]
    svg.poly(pts, fill="#FFFFFF", closed=True, sw=1.5)
    svg.text(cx, cy + 4, name, 10, anchor="middle")
    return (cx - w_ / 2, cy - h / 2, w_, h)


def ifml_event(svg, x, y, name, side="right"):
    svg.circle(x, y, 6, fill="#FFFFFF", sw=1.5)
    if side == "right":
        svg.text(x + 9, y - 8, name, 10, italic=True)
    elif side == "left":
        svg.text(x - 9, y - 8, name, 10, italic=True, anchor="end")
    else:
        svg.text(x, y + (18 if side == "below" else -10), name, 10, italic=True, anchor="middle")
    return (x - 6, y - 6, 12, 12)


def ifml_tutor():
    svg = Svg()
    svg.text(30, 32, "IFML · Tutor solicita serviço (UC-02, UC-03)", 15, bold=True)
    W = 220
    c1 = ifml_container(svg, 40, 70, W, f"{w.TELA_DO_CODIGO['B01'][0]} B01 Período", [("Form", "Pet, serviço e período")], fill=PURPLE_F, stroke=PURPLE)
    c2 = ifml_container(svg, 340, 70, W, f"{w.TELA_DO_CODIGO['B06'][0]} B06 Resultados", [("List", "Cuidadores compatíveis"), ("Details", "Distância, preço, nota, selo")], fill=PURPLE_F, stroke=PURPLE)
    c3 = ifml_container(svg, 640, 70, W, f"{w.TELA_DO_CODIGO['B07'][0]} B07 Perfil", [("Details", "Perfil e restrições de aceite"), ("List", "Avaliações com comentários")], fill=PURPLE_F, stroke=PURPLE)
    c4 = ifml_container(svg, 640, 300, W, f"{w.TELA_DO_CODIGO['CH01'][0]} CH01 Chat", [("List", "Mensagens da conversa"), ("Form", "Nova mensagem")], fill=PURPLE_F, stroke=PURPLE)
    c5 = ifml_container(svg, 340, 300, W, f"{w.TELA_DO_CODIGO['REQ01'][0]} REQ01 Solicitar", [("Form", "Tipo, período, pets, quem leva")], fill=PURPLE_F, stroke=PURPLE)
    c6 = ifml_container(svg, 40, 300, W, f"{w.TELA_DO_CODIGO['REQ03'][0]} REQ03 Revisar", [("Details", "Resumo e valor")], fill=PURPLE_F, stroke=PURPLE)
    a1 = ifml_action(svg, 300, 500, "Verificar compatibilidade (RN04)")
    a2 = ifml_action(svg, 600, 595, "Criar solicitação (pending)")
    e1 = ifml_event(svg, c1[0] + W, c1[1] + 50, "Buscar")
    svg.arrow([(e1[0] + 12, e1[1] + 6), (c2[0], e1[1] + 6)], "open")
    e2 = ifml_event(svg, c2[0] + W, c2[1] + 50, "Ver perfil")
    svg.arrow([(e2[0] + 12, e2[1] + 6), (c3[0], e2[1] + 6)], "open")
    svg.arrow([(c2[0] + W - 30, c2[1] + 72), (c3[0], c2[1] + 92)], "open", dash="5,4")
    svg.text(c2[0] + W + 10, c2[1] + 100, "cuidador", 9, color="#555555")
    e3 = ifml_event(svg, c3[0] + W / 2, c3[1] + c3[3], "Conversar", side="right")
    svg.arrow([(e3[0] + 6, e3[1] + 12), (e3[0] + 6, c4[1])], "open")
    e4 = ifml_event(svg, c4[0], c4[1] + 50, "Solicitar", side="left")
    svg.arrow([(e4[0], e4[1] + 6), (c5[0] + W, e4[1] + 6)], "open")
    e5 = ifml_event(svg, c5[0] + W / 2, c5[1] + c5[3], "Revisar", side="right")
    svg.arrow([(e5[0] + 6, e5[1] + 12), (e5[0] + 6, a1[1] + 17), (a1[0] + a1[2], a1[1] + 17)], "open")
    svg.arrow([(a1[0], a1[1] + 17), (c6[0] + W / 2, a1[1] + 17), (c6[0] + W / 2, c6[1] + c6[3])], "open")
    svg.text(a1[0] - 70, a1[1] + 12, "[compatível]", 10)
    svg.arrow([(a1[0] + a1[2] / 2, a1[1] + a1[3]), (a1[0] + a1[2] / 2, a1[1] + a1[3] + 30), (c5[0] + W - 20, a1[1] + a1[3] + 30), (c5[0] + W - 20, c5[1] + c5[3])], "open")
    svg.text(a1[0] + a1[2] / 2 + 6, a1[1] + a1[3] + 24, "[incompatível: REQ02 mostra o motivo e registra a tentativa]", 10)
    e6 = ifml_event(svg, c6[0] + 30, c6[1] + c6[3], "Enviar", side="left")
    svg.arrow([(e6[0] + 6, e6[1] + 12), (e6[0] + 6, a2[1] + 17), (a2[0], a2[1] + 17)], "open")
    svg.arrow([(a2[0] + a2[2], a2[1] + 17), (c4[0] + W / 2, a2[1] + 17), (c4[0] + W / 2, c4[1] + c4[3])], "open")
    svg.text(c4[0] + W / 2 + 6, a2[1] + 12, "cartão no chat (REQ04)", 10)
    svg.grow(c4[0] + W / 2 + 160, 0)
    legend(svg, 40, 670)
    save("04-prototipo/ifml/ifml-tutor-solicitar-servico.svg", svg)


def ifml_cuidador():
    svg = Svg()
    svg.text(30, 32, "IFML · Cuidador responde ao pedido (UC-06)", 15, bold=True)
    W = 230
    c1 = ifml_container(svg, 40, 80, W, f"{w.TELA_DO_CODIGO['C01'][0]} C01 Agenda de hoje", [("List", "Serviços do dia"), ("List", "Pedidos pendentes")], fill=GREEN_F, stroke=GREEN)
    c2 = ifml_container(svg, 360, 80, W, f"{w.TELA_DO_CODIGO['SV01c'][0]} SV01c Pedido pendente", [("Details", "Pets, período e valor"), ("Details", "Compatibilidade do pet")], fill=GREEN_F, stroke=GREEN)
    c3 = ifml_container(svg, 360, 330, W, f"{w.TELA_DO_CODIGO['REQ_RECUSAR'][0]} REQ_RECUSAR Recusar", [("Form", "Motivo da recusa")], fill=GREEN_F, stroke=GREEN)
    c4 = ifml_container(svg, 840, 80, W, f"{w.TELA_DO_CODIGO['SV05c'][0]} SV05c Aceitar termos", [("Details", "Termo de serviço vigente"), ("Form", "Aceite")], fill=GREEN_F, stroke=GREEN)
    a1 = ifml_action(svg, 715, 130, "Aceitar pedido")
    a2 = ifml_action(svg, 155, 400, "Recusar pedido")
    e1 = ifml_event(svg, c1[0] + W, c1[1] + 90, "Abrir pedido")
    svg.arrow([(e1[0] + 12, e1[1] + 6), (c2[0], e1[1] + 6)], "open")
    svg.arrow([(c1[0] + W - 40, c1[1] + 104), (c2[0], c1[1] + 115)], "open", dash="5,4")
    svg.text(c1[0] + W + 12, c1[1] + 122, "serviço", 9, color="#555555")
    e2 = ifml_event(svg, c2[0] + W, c2[1] + 50, "Aceitar")
    svg.arrow([(e2[0] + 12, e2[1] + 6), (a1[0], e2[1] + 6)], "open")
    svg.arrow([(a1[0] + a1[2], a1[1] + 17), (c4[0], a1[1] + 17)], "open")
    svg.text(a1[0] + a1[2] / 2, a1[1] + a1[3] + 16, "accepted · notifica o tutor", 10, anchor="middle")
    e3 = ifml_event(svg, c2[0] + W / 2, c2[1] + c2[3], "Recusar", side="right")
    svg.arrow([(e3[0] + 6, e3[1] + 12), (e3[0] + 6, c3[1])], "open")
    e4 = ifml_event(svg, c3[0], c3[1] + 50, "Confirmar", side="left")
    svg.arrow([(e4[0], e4[1] + 6), (a2[0] + a2[2], e4[1] + 6)], "open")
    svg.arrow([(a2[0] + a2[2] / 2, a2[1]), (a2[0] + a2[2] / 2, c1[1] + c1[3])], "open")
    svg.text(a2[0] + a2[2] / 2 + 6, a2[1] - 20, "refused · notifica o tutor (SV02c)", 10)
    legend(svg, 40, 500)
    save("04-prototipo/ifml/ifml-cuidador-responder-pedido.svg", svg)


def legend(svg, x, y):
    svg.text(x, y, "Legenda:", 10, bold=True)
    svg.rect(x + 60, y - 10, 22, 14, fill="#FFFFFF", sw=1.5); svg.text(x + 88, y, "ViewContainer (tela)", 10)
    svg.circle(x + 215, y - 3, 6, fill="#FFFFFF", sw=1.5); svg.text(x + 226, y, "Event", 10)
    ifml_action(svg, x + 300, y - 3, "Action")
    svg.arrow([(x + 345, y - 3), (x + 385, y - 3)], "open"); svg.text(x + 390, y, "NavigationFlow", 10)
    svg.arrow([(x + 480, y - 3), (x + 520, y - 3)], "open", dash="5,4"); svg.text(x + 525, y, "DataFlow (parâmetro)", 10)


# ====================================================================== modelo conceitual (Chen)
def modelo_conceitual():
    svg = Svg()
    svg.text(30, 32, "Modelo conceitual · Wagtail (notação de Chen, sem atributos)", 15, bold=True)
    svg.text(30, 52, "Entidades principais do banco v5 e seus relacionamentos. Detalhes de cada tabela no modelo lógico e no dicionário de dados.", 11, color="#555555")
    A, B, C, D, E = 130, 420, 710, 1000, 1290
    R1, R2, R3, R4 = 120, 300, 480, 660
    ent = {"Mensagem": (A, R1), "Conversa": (B, R1), "Papel": (C, R1), "Denúncia": (D, R1), "Equipe": (E, R1),
           "Espécie": (A, R2), "Notificação": (B, R2), "Usuário": (C, R2), "Perfil de cuidador": (E, R2),
           "Pet": (A, R3), "Serviço": (C, R3), "Pedido de selo": (E, R3),
           "Termo de serviço": (A, R4), "Disputa": (B, R4), "Avaliação": (C, R4), "Tipo de serviço": (D, R4)}
    rels = [  # nome, entidade1, card1, entidade2, card2, posição do losango
        ("contém", "Conversa", "1", "Mensagem", "N", ((A + B) / 2, R1)),
        ("participa", "Usuário", "2", "Conversa", "N", ((B + C) / 2, (R1 + R2) / 2)),
        ("possui", "Usuário", "1", "Papel", "1..2", (C, (R1 + R2) / 2)),
        ("denuncia", "Usuário", "1", "Denúncia", "N", ((C + D) / 2, (R1 + R2) / 2)),
        ("modera", "Equipe", "1", "Denúncia", "N", ((D + E) / 2, R1)),
        ("recebe", "Usuário", "1", "Notificação", "N", ((B + C) / 2, R2)),
        ("classifica", "Espécie", "1", "Pet", "N", (A, (R2 + R3) / 2)),
        ("cadastra", "Usuário", "1", "Pet", "N", (B, (R2 + R3) / 2)),
        ("atua como", "Usuário", "1", "Perfil de cuidador", "0..1", (D, R2)),
        ("pede", "Perfil de cuidador", "1", "Pedido de selo", "N", (E, (R2 + R3) / 2)),
        ("oferece", "Perfil de cuidador", "N", "Tipo de serviço", "N", ((D + E) / 2, R3)),
        ("solicita", "Usuário", "1", "Serviço", "N", (C - 70, (R2 + R3) / 2)),
        ("presta", "Usuário", "1", "Serviço", "N", (C + 70, (R2 + R3) / 2)),
        ("inclui", "Serviço", "N", "Pet", "N", (B, R3)),
        ("é do tipo", "Serviço", "N", "Tipo de serviço", "1", ((C + D) / 2, (R3 + R4) / 2)),
        ("aceite", "Serviço", "N", "Termo de serviço", "1", (B, (R3 + R4) / 2)),
        ("origina", "Serviço", "1", "Disputa", "N", ((B + C) / 2, (R3 + R4) / 2 + 30)),
        ("gera", "Serviço", "1", "Avaliação", "N", (C, (R3 + R4) / 2)),
    ]
    eb = {}
    for n, (x, y) in ent.items():
        w_ = max(110, tw(n, 12, True) + 24)
        eb[n] = (x - w_ / 2, y - 18, w_, 36)
    rb = {}
    for i, (nm, e1, c1, e2, c2, (x, y)) in enumerate(rels):
        w_ = tw(nm, 11) + 44
        rb[i] = (x - w_ / 2, y - 17, w_, 34)
    for i, (nm, e1, c1, e2, c2, (x, y)) in enumerate(rels):
        for e, c in ((e1, c1), (e2, c2)):
            ec = center(eb[e])
            p1 = clip_to_box(x, y, *ec, rb[i])
            p2 = clip_to_box(*ec, x, y, eb[e])
            svg.line(*p1, *p2)
            dx, dy = p1[0] - p2[0], p1[1] - p2[1]
            L = math.hypot(dx, dy) or 1
            lx, ly = p2[0] + dx / L * 16, p2[1] + dy / L * 16
            svg.text(lx + (-dy / L) * 9, ly + (dx / L) * 9 + 4, c, 11, anchor="middle", bold=True)
    for n, b in eb.items():
        svg.rect(*b, fill=FILL)
        svg.text(b[0] + b[2] / 2, b[1] + 23, n, 12, anchor="middle", bold=True)
    for i, (nm, e1, c1, e2, c2, (x, y)) in enumerate(rels):
        b = rb[i]
        svg.poly([(x, b[1]), (b[0] + b[2], y), (x, b[1] + b[3]), (b[0], y)], fill="#FFFFFF", closed=True)
        svg.text(x, y + 4, nm, 11, anchor="middle")
    svg.text(30, R4 + 60, "Usuário participa de conversas e serviços como tutor ou como cuidador (papel em user_roles). A equipe também decide pedidos de selo e media disputas (UC-17).", 11, color="#555555")
    svg.grow(1360, R4 + 66)
    save("06-banco-de-dados/modelo-conceitual.svg", svg)


# ====================================================================== malha de rastreabilidade
def malha():
    svg = Svg()
    svg.text(30, 32, "Malha de rastreabilidade · atores → casos de uso → áreas do banco e diagramas", 15, bold=True)
    svg.text(30, 52, "Cada caso de uso mostra quantos requisitos, histórias e telas ele cobre. Linhas tracejadas: casos de uso de pagamento (fora do banco v5).", 11, color="#555555")
    XA, XU, XB, XD = 40, 300, 760, 1100
    Y0, UH = 90, 46
    ucs = w.UCS
    ub = {}
    for i, u in enumerate(ucs):
        y = Y0 + i * UH
        rfs = u[3]
        nus = sum(len(w.US_OF_REQ.get(r, [])) for r in rfs)
        nt = len({t for r in rfs for t in w.TELAS_OF_RF.get(r, [])})
        pay = u[0] in w.PAYMENT_UCS
        b = (XU, y, 330, 38)
        svg.rect(*b, fill="#F2F2F2" if pay else FILL, rx=19, dash="5,4" if pay else None)
        svg.text(XU + 16, y + 16, f"{u[0]} {u[1]}", 11, bold=True)
        svg.text(XU + 16, y + 30, f"{len(rfs)} RF · {nus} US · {nt} telas", 10, color="#555555")
        ub[u[0]] = b
    H = Y0 + len(ucs) * UH
    acts = w.ACTORS
    ab = {}
    for i, a in enumerate(acts):
        cy = Y0 + (H - Y0) * (i + 0.5) / len(acts) - 40
        actor(svg, XA + 60, cy, a[1])
        ab[a[0]] = (XA + 40, cy, 40, 80)
    areas = AREAS
    bb = {}
    for i, (k, title, tabs) in enumerate(areas):
        y = Y0 + i * ((H - Y0) / len(areas)) + 20
        b = (XB, y, 230, 44)
        svg.rect(*b, fill="#FFFFFF")
        svg.text(XB + 12, y + 18, title, 11, bold=True)
        svg.text(XB + 12, y + 33, f"{len(tabs)} tabelas · modelo-logico-{k}.svg", 10, color="#555555")
        bb[k] = b
    diags = [("seq-criar-conta.svg", "Sequência: criar conta"), ("seq-solicitar-servico.svg", "Sequência: solicitar serviço"),
             ("seq-confirmar-servico.svg", "Sequência: confirmar serviço"), ("ativ-ciclo-do-servico.svg", "Atividades: ciclo do serviço"),
             ("ativ-denuncia.svg", "Atividades: denúncia"), ("estado-servico.svg", "Estados do serviço")]
    db = {}
    for i, (f, t) in enumerate(diags):
        y = Y0 + i * ((H - Y0) / len(diags)) + 30
        b = (XD, y, 220, 40)
        svg.rect(*b, fill="#FFFFFF", rx=2)
        svg.text(XD + 12, y + 17, t, 11, bold=True)
        svg.text(XD + 12, y + 31, f, 10, color="#555555")
        db[f] = b
    def curve(p, q, color, dash=None, sw=1):
        mx = (p[0] + q[0]) / 2
        d = f' stroke-dasharray="{dash}"' if dash else ""
        svg.add(f'<path d="M{p[0]:.1f},{p[1]:.1f} C{mx:.1f},{p[1]:.1f} {mx:.1f},{q[1]:.1f} {q[0]:.1f},{q[1]:.1f}" fill="none" stroke="{color}" stroke-width="{sw}"{d}/>')
    for u in ucs:
        b = ub[u[0]]
        pay = u[0] in w.PAYMENT_UCS
        for a in u[2].split(","):
            A_ = ab[a.strip()]
            curve((A_[0] + 50, A_[1] + 35), (b[0], b[1] + 19), "#555555", "5,4" if pay else None)
        areas_uc = []
        for t in tables_of_uc(u[0]):
            k = AREA_OF_TABLE[t]
            if k not in areas_uc:
                areas_uc.append(k)
        for k in areas_uc:
            q = bb[k]
            curve((b[0] + b[2], b[1] + 19), (q[0], q[1] + 22), "#9DB8E0")
        for m in (w.SEQ_OF_UC, w.ATIV_OF_UC, w.EST_OF_UC):
            if u[0] in m:
                q = db[m[u[0]]]
                curve((b[0] + b[2], b[1] + 19), (q[0], q[1] + 20), "#F3B08C", "2,3")
    svg.text(XB - 460, H + 30, "Azul: caso de uso → área do banco (tabelas dos seus requisitos). Laranja pontilhado: caso de uso → diagrama comportamental.", 10, color="#555555")
    svg.grow(1320, H + 36)
    save("07-rastreabilidade/malha-rastreabilidade.svg", svg)


if __name__ == "__main__":
    pm_canvas(); fluxo_processo(); bpmn(); kanban_metricas(); rastreabilidade_requisitos()
    site_map(); ifml_tutor(); ifml_cuidador(); modelo_conceitual(); malha()
