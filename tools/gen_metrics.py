"""Gera os CSV de métricas (M2 e M3) e as estatísticas a partir do export do GitLab."""
import csv, io, json, os, re, statistics, sys
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wdata as w

BRT = timezone(timedelta(hours=-3))
def dt(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(BRT) if s else None

NAME = {"amara-liz": "Amara Liz", "joao-pasquali": "João Guerini", "mariana-zorzi": "Mariana Zorzi", "erik-beatto": "Erik Vinícius"}

def rows_for(pred):
    out = []
    for i in w.ISSUES:
        if not pred(i):
            continue
        criado = dt(i["created"])
        ini = dt(i["doing"][0]) if i["doing"] else None
        fim = dt(i["closed"][-1]) if i["closed"] else None
        wf = next((l.split("::")[1] for l in i["labels"] if l.startswith("workflow::")), "")
        if wf != "Closed":
            fim = None
        lab = ";".join(l.split("::")[1] if "::" in l else l for l in i["labels"] if not l.startswith(("workflow", "type")))
        out.append({"id": i["iid"], "titulo": i["title"].replace("·", "-"), "label": lab,
                    "criado": criado.strftime("%Y-%m-%d"), "iniciado": ini.strftime("%Y-%m-%d") if ini else "",
                    "fechado": fim.strftime("%Y-%m-%d") if fim else "", "responsavel": NAME.get(i["assignee"], i["assignee"] or ""),
                    "_c": criado, "_i": ini, "_f": fim, "_reopen": len(i["doing"]) > 1})
    return sorted(out, key=lambda r: r["id"])

M2 = rows_for(lambda i: i["milestone"] == "Milestone 2")
M3 = rows_for(lambda i: i["milestone"] == "Milestone 3 (Final)" or re.match(r"D[CI]-", i["title"]))

def stats(rows):
    fech = [r for r in rows if r["_f"]]
    lead = [(r["_f"] - r["_c"]).total_seconds() / 86400 for r in fech]
    cyc = [(r["_f"] - r["_i"]).total_seconds() / 86400 for r in fech if r["_i"]]
    esp = [(r["_i"] - r["_c"]).total_seconds() / 86400 for r in rows if r["_i"]]
    if fech:
        d0 = min(r["_f"] for r in fech); d1 = max(r["_f"] for r in fech)
        semanas = max(1, ((d1 - d0).days + 1) / 7)
    else:
        semanas = 1
    by_week = {}
    for r in fech:
        k = r["_f"].strftime("%G-S%V")
        by_week[k] = by_week.get(k, 0) + 1
    f = lambda xs: (round(statistics.mean(xs), 1), round(statistics.median(xs), 1)) if xs else (None, None)
    # WIP pico diário
    days = {}
    for r in rows:
        if r["_i"]:
            a = r["_i"].date(); b = (r["_f"] or datetime.now(BRT)).date()
            d = a
            while d <= b:
                days[d] = days.get(d, 0) + 1
                d += timedelta(days=1)
    return {"total": len(rows), "fechadas": len(fech), "lead": f(lead), "cycle": f(cyc), "espera": f(esp),
            "vazao": round(len(fech) / semanas, 1), "semanas": by_week, "wip_pico": max(days.values()) if days else 0,
            "retrabalho": sum(r["_reopen"] for r in rows),
            "periodo": (min(r["_c"] for r in rows).strftime("%d/%m/%Y"), max((r["_f"] or r["_c"]) for r in rows).strftime("%d/%m/%Y")),
            "por_pessoa": {p: sum(1 for r in fech if r["responsavel"] == p) for p in sorted(set(r["responsavel"] for r in rows))}}

def to_csv(rows):
    s = io.StringIO()
    wr = csv.DictWriter(s, ["id", "titulo", "label", "criado", "iniciado", "fechado", "responsavel"], extrasaction="ignore", lineterminator="\n")
    wr.writeheader()
    for r in rows:
        wr.writerow(r)
    return s.getvalue()

S2, S3 = stats(M2), stats(M3)

if __name__ == "__main__":
    import pprint
    pprint.pprint(S2); pprint.pprint(S3)
