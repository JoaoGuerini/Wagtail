"""Primitivas SVG imitando o visual padrão do Astah (UML/ER)."""
import math
from xml.sax.saxutils import escape

FILL = "#FFFFCC"      # amarelo-claro padrão do Astah
STROKE = "#000000"
FRAME_TAB = "#FFFFFF"
FONT = "Arial, Helvetica, sans-serif"
FS = 12
LH = 15


def tw(s, fs=FS, bold=False):
    return len(s) * fs * (0.60 if bold else 0.55)


class Svg:
    def __init__(self):
        self.parts = []
        self.w = 0
        self.h = 0

    def add(self, s):
        self.parts.append(s)

    def grow(self, x, y):
        self.w = max(self.w, x)
        self.h = max(self.h, y)

    def text(self, x, y, s, fs=FS, anchor="start", bold=False, italic=False, underline=False, color=STROKE):
        st = []
        if bold: st.append("font-weight:bold")
        if italic: st.append("font-style:italic")
        if underline: st.append("text-decoration:underline")
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{fs}" text-anchor="{anchor}" '
                 f'fill="{color}" style="{";".join(st)}">{escape(s)}</text>')

    def rect(self, x, y, w, h, fill=FILL, stroke=STROKE, sw=1, rx=0, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
        self.grow(x + w, y + h)

    def line(self, x1, y1, x2, y2, dash=None, sw=1, color=STROKE):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{sw}"{d}/>')
        self.grow(max(x1, x2), max(y1, y2))

    def poly(self, pts, fill="none", stroke=STROKE, sw=1, dash=None, closed=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        tag = "polygon" if closed else "polyline"
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        self.add(f'<{tag} points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
        for x, y in pts:
            self.grow(x, y)

    def ellipse(self, cx, cy, rx, ry, fill=FILL, sw=1):
        self.add(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{STROKE}" stroke-width="{sw}"/>')
        self.grow(cx + rx, cy + ry)

    def circle(self, cx, cy, r, fill=STROKE, stroke=STROKE, sw=1):
        self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        self.grow(cx + r, cy + r)

    # ---------- setas ----------
    def arrowhead(self, x1, y1, x2, y2, kind="open", size=10):
        ang = math.atan2(y2 - y1, x2 - x1)
        a1, a2 = ang + math.radians(150), ang - math.radians(150)
        p1 = (x2 + size * math.cos(a1), y2 + size * math.sin(a1))
        p2 = (x2 + size * math.cos(a2), y2 + size * math.sin(a2))
        if kind == "open":
            self.poly([p1, (x2, y2), p2])
        elif kind == "filled":
            self.poly([p1, (x2, y2), p2], fill=STROKE, closed=True)
        elif kind == "hollow":
            self.poly([p1, (x2, y2), p2], fill="#FFFFFF", closed=True)

    def arrow(self, pts, kind="open", dash=None):
        self.poly(pts, dash=dash)
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        self.arrowhead(x1, y1, x2, y2, kind)

    # ---------- moldura de diagrama (frame UML) ----------
    def frame(self, x, y, w, h, kind, name):
        label = f"{kind} [{name}]"
        lw = tw(label, 12, True) + 22
        self.rect(x, y, w, h, fill="none")
        self.poly([(x, y + 22), (x + lw - 10, y + 22), (x + lw, y + 12), (x + lw, y)], fill=FRAME_TAB)
        self.add(f'<polygon points="{x},{y} {x+lw},{y} {x+lw},{y+12} {x+lw-10},{y+22} {x},{y+22}" fill="#FFFFFF" stroke="{STROKE}"/>')
        self.text(x + 6, y + 15, kind, 12, bold=True)
        self.text(x + 6 + tw(kind, 12, True) + 4, y + 15, f"[{name}]", 12)

    def render(self, margin=20):
        W, H = math.ceil(self.w + margin), math.ceil(self.h + margin)
        body = "\n".join(self.parts)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n'
                f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>\n{body}\n</svg>'), W, H


def clip_to_box(cx, cy, tx, ty, box):
    """Ponto onde a reta centro->alvo sai do retângulo box=(x,y,w,h)."""
    x, y, w, h = box
    dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0:
        return cx, cy
    sx = (w / 2) / abs(dx) if dx else float("inf")
    sy = (h / 2) / abs(dy) if dy else float("inf")
    s = min(sx, sy)
    return cx + dx * s, cy + dy * s


# ---------- elementos UML ----------
def actor(svg, cx, top, name):
    svg.circle(cx, top + 9, 9, fill=FILL)
    svg.line(cx, top + 18, cx, top + 42)
    svg.line(cx - 16, top + 26, cx + 16, top + 26)
    svg.line(cx, top + 42, cx - 13, top + 62)
    svg.line(cx, top + 42, cx + 13, top + 62)
    svg.text(cx, top + 78, name, 12, anchor="middle")
    return (cx - 20, top, 40, 80)


def usecase(svg, cx, cy, label):
    lines = label.split("\n")
    w = max(tw(l) for l in lines) + 36
    h = 22 + LH * len(lines)
    svg.ellipse(cx, cy, w / 2, h / 2)
    y0 = cy - (len(lines) - 1) * LH / 2 + 4
    for i, l in enumerate(lines):
        svg.text(cx, y0 + i * LH, l, anchor="middle")
    return (cx - w / 2, cy - h / 2, w, h)


def ellipse_edge(box, tx, ty):
    x, y, w, h = box
    cx, cy = x + w / 2, y + h / 2
    a, b = w / 2, h / 2
    ang = math.atan2(ty - cy, tx - cx)
    t = math.atan2(a * math.sin(ang), b * math.cos(ang))
    return cx + a * math.cos(t), cy + b * math.sin(t)


def class_box(svg, x, y, name, attrs, stereotype=None, minw=0, compact=False, minh=0):
    """Caixa de classe do Astah: nome / atributos / operações (vazio)."""
    head = [f"«{stereotype}»"] if stereotype else []
    w = max([tw(name, FS, True)] + [tw(a, 11) for a in attrs] + [tw(s) for s in head] + [minw]) + 20
    hh = 8 + LH * (len(head) + 1)
    if compact:
        hh = max(hh, minh)
    ah = 0 if compact else 6 + 14 * max(1, len(attrs))
    oh = 0 if compact else 12
    svg.rect(x, y, w, hh + ah + oh)
    ty = y + 4 + LH - 2 + (max(0, hh - 8 - LH * (len(head) + 1)) / 2 if compact else 0)
    for s in head:
        svg.text(x + w / 2, ty, s, anchor="middle")
        ty += LH
    svg.text(x + w / 2, ty, name, anchor="middle", bold=True)
    if not compact:
        svg.line(x, y + hh, x + w, y + hh)
        for i, a in enumerate(attrs):
            svg.text(x + 6, y + hh + 15 + i * 14, a, 11)
        svg.line(x, y + hh + ah, x + w, y + hh + ah)
    return (x, y, w, hh + ah + oh)


def er_table(svg, x, y, name, cols, compact=False, minh=0):
    """Entidade ER no estilo do Astah (notação IE): título fora, chaves em cima."""
    pk = [c for c in cols if c[1]]
    rest = [c for c in cols if not c[1]]
    rows = [f"{n}: {t}" + ("" if nn else " (O)") for n, _pk, _fk, t, nn in pk]
    rows2 = [f"{n}: {t}" + (" (FK)" if fk else "") for n, _pk, fk, t, nn in rest]
    if compact:
        rows2 = []
    w = max([tw(name, FS, True)] + [tw(r, 11) for r in rows + rows2]) + 24
    h1 = max(8 + 14 * max(1, len(rows)), minh)
    h2 = 0 if compact else 8 + 14 * max(1, len(rows2))
    svg.text(x, y - 5, name, bold=True)
    svg.rect(x, y, w, h1 + h2, rx=3)
    for i, r in enumerate(rows):
        svg.text(x + 8, y + 16 + i * 14, r + (" (FK)" if pk[i][2] else ""), 11, underline=False)
    if not compact:
        svg.line(x, y + h1, x + w, y + h1)
        for i, r in enumerate(rows2):
            svg.text(x + 8, y + h1 + 16 + i * 14, r, 11)
    return (x, y - 16, w, h1 + h2 + 16)


def crowsfoot(svg, x, y, ang, many, optional):
    """Desenha a terminação IE na ponta (x,y) com a linha chegando no ângulo ang."""
    ux, uy = math.cos(ang), math.sin(ang)
    px, py = -uy, ux
    if many:
        bx, by = x - ux * 12, y - uy * 12
        svg.line(bx, by, x + px * 7, y + py * 7)
        svg.line(bx, by, x - px * 7, y - py * 7)
        svg.line(bx, by, x, y)
    else:
        bx, by = x - ux * 8, y - uy * 8
        svg.line(bx + px * 6, by + py * 6, bx - px * 6, by - py * 6)
    mx, my = x - ux * 18, y - uy * 18
    if optional:
        svg.add(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="4" fill="#FFFFFF" stroke="{STROKE}"/>')
    else:
        svg.line(mx + px * 6, my + py * 6, mx - px * 6, my - py * 6)
