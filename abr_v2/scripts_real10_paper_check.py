"""Independent check of the paper's numbers.

1. Re-reads evidence/real10/test/report.md (written by the CI test run, not by the paper scripts) and
   compares every value the paper quotes from it with evidence/real10/paper/numbers.json.
2. Checks that the .docx quotes those values (in Ukrainian decimal-comma form), that it has no em or en
   dash, and that every reference is cited and every citation exists.

    PYTHONPATH=src python scripts_real10_paper_check.py <paper.docx>
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import docx

EV = Path(__file__).resolve().parent / "evidence" / "real10"
N = json.loads((EV / "paper" / "numbers.json").read_text())
REPORT = (EV / "test" / "report.md").read_text()
COMP = ["dashjs_throughput", "bola", "dashjs_dynamic", "bba0", "hlsjs", "festive", "robustmpc"]
ML = "riskctl_ml"
fails: list[str] = []


def ok(cond: bool, what: str) -> None:
    print(("ok   " if cond else "FAIL ") + what)
    if not cond:
        fails.append(what)


def ua(x: float, nd: int = 2) -> str:
    return f"{x:.{nd}f}".replace("-", "−").replace(".", ",")


def section(title: str) -> str:
    i = REPORT.index(title)
    j = REPORT.find("\n## ", i + len(title))
    return REPORT[i: j if j > 0 else None]


# --- 1. report.md against numbers.json
eff = section("## Pooled effect sizes")
for c in COMP:
    m = re.search(rf"^\| {c} \| ([-\d.]+) \| \+([\d.]+) \| \[\+([\d.]+), \+([\d.]+)\] \| [^|]+ \| (\d+)/(\d+) \|", eff, re.M)
    t = next(t for t in N["tests"] if t["scope"] == "pooled" and t["comp"] == c)
    ok(m is not None and abs(float(m[1]) - N["qoe"][c]["pooled"]) < 6e-4 and abs(float(m[2]) - t["diff"]) < 6e-4
       and abs(float(m[3]) - t["ci"][0]) < 6e-4 and abs(float(m[4]) - t["ci"][1]) < 6e-4 and int(m[5]) == t["won"],
       f"pooled effect vs {c}")
summ = section("## Summary")
ok(f"{ML}: beats the best competitor in {len(N['wins'][ML])}/10 scenarios" in summ, "8/10 scenarios")
first = section("## Primary metric")
for n in COMP + [ML]:
    m = re.search(rf"^\| {n} \| \**([-\d.]+)\** \| \**([-\d.]+)\** \| \**([-\d.]+)\** \|", first, re.M)
    ok(m is not None and all(abs(float(m[i + 1]) - N["qoe"][n][lv]) < 6e-4 for i, lv in enumerate(("easy", "medium",
                                                                                                     "hard"))),
       f"level means {n}")
tests = section("## riskctl_ml minus each baseline")
ok("Significantly better than every baseline: pooled: YES, easy: YES, medium: YES, hard: YES" in tests,
   "BETTER vs all 7 in every scope")
for name, title in [(ML, "## Stall budget per client stream"), ("stress_x2_regime_budgets", "## Stream check: stress_x2_regime_budgets"),
                    ("stress_x2_global_level_only", "## Stream check: stress_x2_global_level_only"),
                    ("stress_x2_fixed_level", "## Stream check: stress_x2_fixed_level")]:
    sec = section(title)
    for g, r in N["streams"][name].items():
        m = re.search(rf"^\| all scenarios, one client \| {g} \| (\d+) \| ([\d.]+) \|.*\| ([\d.]+) \| (yes|NO) \|", sec, re.M)
        ok(m is not None and int(m[1]) == r["segments"] and abs(float(m[2]) - r["stall_share"]) < 6e-5
           and abs(float(m[3]) - r["bound"]) < 6e-5 and (m[4] == "yes") == r["holds"], f"stream {name} {g}")

# --- 2. the paper quotes these values
if len(sys.argv) > 1:
    d = docx.Document(sys.argv[1])
    text = "\n".join(p.text for p in d.paragraphs) + "\n" + "\n".join(
        c.text for t in d.tables for r in t.rows for c in r.cells)
    ok(not re.search("[–—]", text), "no em or en dash")
    for n in COMP + [ML]:
        ok(ua(N["qoe"][n]["pooled"]) in text, f"paper quotes pooled QoE of {n}")
    for t in N["tests"]:
        if t["scope"] == "pooled":
            ok(f"[{ua(t['ci'][0])}; {ua(t['ci'][1])}]" in text, f"paper quotes CI vs {t['comp']}")
    for name in N["streams"]:
        ok(ua(100 * N["streams"][name]["global"]["stall_share"], 1) + "%" in text, f"paper quotes stall share {name}")
    nref = len([p for p in d.paragraphs if re.match(r"^\d+\. ", p.text)])
    cited = {int(x) for m in re.finditer(r"\[([0-9, ]+)\]", text) for x in m.group(1).split(",")}
    ok(cited == set(range(1, nref + 1)), f"all {nref} references cited, no citation out of range")
    ok(f"n = {N['n_sessions']}" in text, "session count")

print(f"\n{len(fails)} failure(s)")
sys.exit(1 if fails else 0)
