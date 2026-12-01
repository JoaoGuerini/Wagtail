"""Layout em colunas com roteamento ortogonal (corredores entre colunas + canal superior)."""
import math
from astah import Svg, crowsfoot, STROKE


def grid_diagram(columns, measure, draw_box, edges, mode, top_pad=60, GX=130, GY=46, LANE=7, x_start=40):
    """columns: lista de colunas (listas de ids). measure(id)->(w,h). draw_box(svg,id,x,y)->box.
    edges: [(src, dst, src_label, dst_label, many, optional_dst, role)]. Retorna svg e boxes."""
    sizes = {n: measure(n) for col in columns for n in col}
    colw = [max(sizes[n][0] for n in col) for col in columns]
    colh = [sum(sizes[n][1] for n in col) + GY * (len(col) - 1) for col in columns]
    H = max(colh)
    pos = {}
    colx = []
    x = x_start
    for ci, col in enumerate(columns):
        colx.append(x)
        y = 0
        off = (H - colh[ci]) / 2
        for ri, n in enumerate(col):
            pos[n] = (ci, ri, x, off + y)
            y += sizes[n][1] + GY
        x += colw[ci] + GX
    # --- classificar arestas
    routes = []
    channel = []
    gutters = {}  # índice do corredor (entre col g e g+1) -> lista de arestas
    for e in edges:
        s, d = e[0], e[1]
        cs, rs = pos[s][0], pos[s][1]
        cd, rd = pos[d][0], pos[d][1]
        if s == d:
            routes.append(("self", e))
        elif cs == cd and abs(rs - rd) == 1:
            routes.append(("vert", e))
        elif abs(cs - cd) == 1:
            g = min(cs, cd)
            gutters.setdefault(g, []).append(e)
            routes.append(("adj", e, g))
        elif cs == cd:
            g = cs  # corredor à direita da coluna
            gutters.setdefault(g, []).append(e)
            routes.append(("samecol", e, g))
        else:
            step = 1 if cd > cs else -1
            g1 = cs if step == 1 else cs - 1
            g2 = cd - 1 if step == 1 else cd
            gutters.setdefault(g1, []).append(e)
            gutters.setdefault(g2, []).append(e)
            channel.append(e)
            routes.append(("chan", e, g1, g2))
    nchan = len(channel)
    shift = top_pad + 30 + nchan * LANE
    # --- desenho: primeiro as caixas em svg separado para saber posições
    svg = Svg()
    boxes = {}
    box_svg = Svg()
    for n, (ci, ri, bx, by) in pos.items():
        boxes[n] = draw_box(box_svg, n, bx, by + shift)
    def gutter_x0(g):
        if g < 0:
            return x_start - GX + 20
        return colx[g] + colw[g]
    lane_of = {}
    for g, es in gutters.items():
        k = len(es)
        gx0 = gutter_x0(g) + 16
        gw = GX - 32 if g >= 0 else GX - 40
        for i, e in enumerate(es):
            lane_of.setdefault((id(e), g), gx0 + gw * (i + 1) / (k + 1))
    chan_y = {id(e): top_pad + 20 + i * LANE for i, e in enumerate(channel)}
    # --- portas: distribui as pontas pelos lados das caixas
    ends = {}  # (n, side) -> list of [key, other_y]
    plan = []
    for r in routes:
        kind, e = r[0], r[1]
        s, d = e[0], e[1]
        S, D = boxes[s], boxes[d]
        if kind == "self":
            continue
        if kind == "vert":
            up = S[1] > D[1]
            ss, ds = ("top", "bottom") if up else ("bottom", "top")
        elif kind == "adj":
            right = pos[d][0] > pos[s][0]
            ss, ds = ("right", "left") if right else ("left", "right")
        elif kind == "samecol":
            ss, ds = "right", "right"
        else:
            right = pos[d][0] > pos[s][0]
            ss, ds = ("right", "left") if right else ("left", "right")
        ends.setdefault((s, ss), []).append([("s", id(e)), D[1] + D[3] / 2 if ss in ("left", "right") else D[0] + D[2] / 2])
        ends.setdefault((d, ds), []).append([("d", id(e)), S[1] + S[3] / 2 if ds in ("left", "right") else S[0] + S[2] / 2])
        plan.append((r, ss, ds))
    port = {}
    for (n, side), lst in ends.items():
        x0, y0, w, h = boxes[n]
        lst.sort(key=lambda t: t[1])
        k = len(lst)
        for i, (key, _) in enumerate(lst):
            if side in ("left", "right"):
                top = y0 + (18 if mode == "er" else 0)
                hh = h - (18 if mode == "er" else 0)
                py = top + hh * (i + 1) / (k + 1)
                px = x0 if side == "left" else x0 + w
            else:
                px = x0 + w * (i + 1) / (k + 1)
                py = y0 + (16 if mode == "er" else 0) if side == "top" else y0 + h
            port[(key, n)] = (px, py)
    labels = []
    for r, ss, ds in plan:
        kind, e = r[0], r[1]
        s, d = e[0], e[1]
        p1 = port[(("s", id(e)), s)]
        p2 = port[(("d", id(e)), d)]
        if kind == "vert":
            mx = (p1[0] + p2[0]) / 2
            pts = [p1, (p1[0], (p1[1] + p2[1]) / 2), (p2[0], (p1[1] + p2[1]) / 2), p2]
        elif kind == "adj":
            lx = lane_of[(id(e), r[2])]
            pts = [p1, (lx, p1[1]), (lx, p2[1]), p2]
        elif kind == "samecol":
            lx = lane_of[(id(e), r[2])]
            pts = [p1, (lx, p1[1]), (lx, p2[1]), p2]
        else:
            l1 = lane_of[(id(e), r[2])]
            l2 = lane_of[(id(e), r[3])]
            cy = chan_y[id(e)]
            pts = [p1, (l1, p1[1]), (l1, cy), (l2, cy), (l2, p2[1]), p2]
        svg.poly(pts)
        labels.append((e, pts, ss, ds))
    for r in routes:
        if r[0] == "self":
            e = r[1]
            x0, y0, w, h = boxes[e[0]]
            pts = [(x0 + w, y0 + 40), (x0 + w + 28, y0 + 40), (x0 + w + 28, y0 + 70), (x0 + w, y0 + 70)]
            svg.poly(pts)
            labels.append((e, pts, "right", "right"))
    # caixas por cima das linhas
    svg.parts.extend(box_svg.parts)
    svg.grow(box_svg.w, box_svg.h)
    # terminações e multiplicidades
    for e, pts, ss, ds in labels:
        _, _, sl, dl, many, opt_d, role = e
        a0, a1 = pts[0], pts[1]
        b0, b1 = pts[-1], pts[-2]
        if mode == "er":
            crowsfoot(svg, *a0, math.atan2(a0[1] - a1[1], a0[0] - a1[0]), many=many, optional=True)
            crowsfoot(svg, *b0, math.atan2(b0[1] - b1[1], b0[0] - b1[0]), many=False, optional=opt_d)
        else:
            for (p, q, txt) in ((a0, a1, sl), (b0, b1, dl)):
                dx, dy = q[0] - p[0], q[1] - p[1]
                L = math.hypot(dx, dy) or 1
                ux, uy = dx / L, dy / L
                tx = p[0] + ux * 10 + (0 if abs(ux) > 0.5 else 8)
                ty = p[1] + uy * 14 - (4 if abs(ux) > 0.5 else 0)
                anchor = "start" if ux >= 0 else "end"
                if abs(ux) < 0.5:
                    anchor = "start"
                svg.text(tx, ty, txt, 10, anchor=anchor)
        if role:
            mx = (pts[1][0] + pts[2][0]) / 2 if len(pts) > 2 else (a0[0] + b0[0]) / 2
            my = (pts[1][1] + pts[2][1]) / 2 if len(pts) > 2 else (a0[1] + b0[1]) / 2
            svg.text(mx + 4, my - 3, role, 10, color="#333333", italic=True)
    return svg, boxes
