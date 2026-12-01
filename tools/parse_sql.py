import re, json, sys

src = open(sys.argv[1], encoding="utf-8").read()
out = {"tables": [], "triggers": []}

for m in re.finditer(r"CREATE TABLE `(\w+)` \((.*?)\n\) ENGINE", src, re.S):
    name, body = m.group(1), m.group(2)
    t = {"name": name, "columns": [], "pk": [], "fks": [], "uniques": [], "keys": [], "checks": []}
    for raw in body.split("\n"):
        line = raw.strip().rstrip(",")
        if not line:
            continue
        cm = re.match(r"`(\w+)` (.+)", line)
        if cm:
            col, rest = cm.group(1), cm.group(2)
            rest = re.sub(r" CHARACTER SET \w+ COLLATE \w+", "", rest)
            tm = re.match(r"(ENUM\(.*?\)|[A-Z]+(?:\([\d, ]+\))?(?: UNSIGNED)?)(.*)", rest)
            typ, extra = (tm.group(1), tm.group(2).strip()) if tm else (rest, "")
            t["columns"].append({
                "name": col, "type": typ,
                "null": "NOT NULL" not in extra,
                "default": (re.search(r"DEFAULT (\(.*?\)\)?|'[^']*'|\S+)", extra) or [None, None])[1],
                "generated": "GENERATED" in extra,
                "extra": extra,
            })
            continue
        if line.startswith("PRIMARY KEY"):
            t["pk"] = re.findall(r"`(\w+)`", line)
        elif line.startswith("UNIQUE KEY"):
            t["uniques"].append(re.findall(r"`(\w+)`", line)[1:])
        elif line.startswith("KEY"):
            t["keys"].append(re.findall(r"`(\w+)`", line))
        elif "FOREIGN KEY" in line:
            fm = re.search(r"FOREIGN KEY \((.*?)\) REFERENCES `(\w+)` \((.*?)\)(.*)", line)
            t["fks"].append({
                "cols": re.findall(r"`(\w+)`", fm.group(1)),
                "ref": fm.group(2),
                "refcols": re.findall(r"`(\w+)`", fm.group(3)),
                "rule": fm.group(4).strip(),
            })
        elif "CHECK" in line:
            cm2 = re.match(r"CONSTRAINT `(\w+)` CHECK \((.*)\)$", line)
            t["checks"].append({"name": cm2.group(1) if cm2 else "", "expr": cm2.group(2) if cm2 else line})
    out["tables"].append(t)

for m in re.finditer(r"TRIGGER `\w+`\.`(\w+)`\s+(BEFORE|AFTER) (INSERT|UPDATE|DELETE) ON `\w+`\.`(\w+)`(.*?)END\$\$", src, re.S):
    body = m.group(5)
    msg = re.findall(r"MESSAGE_TEXT = '([^']*)'", body)
    out["triggers"].append({"name": m.group(1), "timing": m.group(2), "event": m.group(3),
                            "table": m.group(4), "messages": msg, "body": body.strip()})

json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out["tables"]), "tabelas;", sum(len(t["columns"]) for t in out["tables"]), "colunas;",
      sum(len(t["fks"]) for t in out["tables"]), "FKs;", len(out["triggers"]), "triggers;",
      sum(len(t["checks"]) for t in out["tables"]), "checks")
