"""Assemble stattia_fcabr_uk_final.md from src/article_src.md: fill {{PLACEHOLDERS}} from src/fills.json, number the
[@key] citations in order of first appearance from src/refs.json (dstu + apa strings), then write the tables.
Fails if a cited key is missing from refs.json; lists refs that are never cited (they are left out)."""
import json, re, subprocess, sys
from pathlib import Path
SRC = Path(__file__).resolve().parent; OUT = SRC.parent / "stattia_fcabr_uk_final.md"
s = (SRC / "article_src.md").read_text(); fills = json.loads((SRC / "fills.json").read_text()); refs = json.loads((SRC / "refs.json").read_text())
for k, v in fills.items(): s = s.replace("{{" + k + "}}", v)
order = []
for grp in re.findall(r"\[@[^\]]+\]", s):
    for k in re.findall(r"@([A-Za-z0-9_]+)", grp):
        if k not in order: order.append(k)
missing = [k for k in order if k not in refs]
if missing: sys.exit(f"missing refs: {missing}")
num = {k: i + 1 for i, k in enumerate(order)}
def cite(m):
    ns = sorted(num[k] for k in re.findall(r"@([A-Za-z0-9_]+)", m.group(0)))
    out, i = [], 0
    while i < len(ns):
        j = i
        while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1: j += 1
        out.append(f"{ns[i]}–{ns[j]}" if j - i >= 2 else ", ".join(str(x) for x in ns[i:j + 1])); i = j + 1
    return "[" + ", ".join(out) + "]"
s = re.sub(r"\[@[^\]]+\]", cite, s)
s = s.replace("{{REFS_DSTU}}", "\n".join(f"{num[k]}. {refs[k]['dstu']}" for k in order))
s = s.replace("{{REFS_APA}}", "\n".join(f"{num[k]}. {refs[k]['apa']}" for k in order))
left = re.findall(r"\{\{[A-Z0-9_]+\}\}", s)
if left: sys.exit(f"unfilled placeholders: {sorted(set(left))}")
OUT.write_text(s)
print("cited", len(order), "| uncited in refs.json:", [k for k in refs if k not in num])
subprocess.check_call([sys.executable, str(SRC.parent / "figures/scripts/make_tables_v2.py")], cwd=SRC.parent / "figures/scripts")
body = OUT.read_text(); main = body.split("## Список використаних джерел")[0]
print("chars total", len(body), "| main text chars", len(main))
