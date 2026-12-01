"""Recorta as telas da página ML3 - FLUXO a partir das capturas de cada seção.

Uso (de dentro de tools/):  python -I export_wireframes.py PASTA_DAS_CAPTURAS ../docs
PASTA_DAS_CAPTURAS tem um PNG por seção, com o nome sec_<id da seção com hífen>.png (ex.: sec_2731-4.png),
capturado em escala 1 pelo Figma MCP (get_screenshot do nó da seção, maxDimension = maior lado da seção).
A captura vem com margem igual nos quatro lados; o script desconta essa margem e salva cada tela em
docs/04-prototipo/wireframes/<perfil>/, com o nome definido em wdata.TELAS. Requer Pillow.
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wdata as w

src, out = sys.argv[1], os.path.join(sys.argv[2], "04-prototipo", "wireframes")
frames = {f["id"]: (sec, f) for sec in w.FIGMA["sections"] for f in sec["frames"]}
cache = {}
n = 0
for tid, fn, title, rfs, uss, node, code, num in w.TELAS:
    sec, f = frames[node]
    if sec["id"] not in cache:
        img = Image.open(os.path.join(src, f"sec_{sec['id'].replace(':', '-')}.png")).convert("RGB")
        off = ((img.width - sec["w"]) / 2, (img.height - sec["h"]) / 2)
        cache[sec["id"]] = (img, off)
    img, (ox, oy) = cache[sec["id"]]
    box = tuple(round(v) for v in (f["x"] + ox, f["y"] + oy, f["x"] + ox + f["w"], f["y"] + oy + f["h"]))
    p = os.path.join(out, fn)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.crop(box).quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(p, optimize=True)
    n += 1
print(n, "telas recortadas em", out)
