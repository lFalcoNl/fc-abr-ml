"""X3 decision-screen subset D (pre-registered): 200 slow + 100 normal SEL windows, random.Random(31400).sample per stratum of cand15/lists/sel.json
(sorted by i).  D600 (fallback if the validation fails): Random(31401), 400 slow + 200 normal, a superset of D.   python3 -I make_lists.py"""
import hashlib, json, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
sel = json.loads((HERE.parents[0] / "w3/cand15/lists/sel.json").read_text())["windows"]
by = {s: sorted([w for w in sel if w["stratum"] == s], key=lambda w: w["i"]) for s in ("slow", "normal")}
d = random.Random(31400).sample(by["slow"], 200) + random.Random(31400).sample(by["normal"], 100)
ids = {w["i"] for w in d}
rest = {s: [w for w in by[s] if w["i"] not in ids] for s in by}
d6 = d + random.Random(31401).sample(rest["slow"], 200) + random.Random(31401).sample(rest["normal"], 100)
for name, ws in (("D300", d), ("D600", d6)):
    ws = sorted(ws, key=lambda w: w["i"])
    p = HERE / "lists" / f"{name}.json"
    p.write_text(json.dumps({"windows": ws, "rule": __doc__}, indent=0))
    print(name, len(ws), sum(w["stratum"] == "slow" for w in ws), hashlib.sha256(p.read_bytes()).hexdigest()[:16])
