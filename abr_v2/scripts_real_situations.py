#!/usr/bin/env python3
"""DESCRIPTIVE (post hoc) breakdown of the already-scored real GPS test pool by situation.

The pool was scored once (evidence/v12/test_scoring_1.json). Splitting it afterwards is not a
confirmatory test (REGIME_STUDY_RULE.md); this only shows where on real traces the ML tends to
gain or lose. Situations come from each window's bandwidth (project loader), never from scores:
  outage-heavy   >= 20% of seconds below the lowest rung (0.2 Mb/s)
  poor           median < 1.5 Mb/s
  medium         1.5 <= median < 5 Mb/s
  good-volatile  median >= 5 Mb/s and coefficient of variation >= 0.6
  good-stable    median >= 5 Mb/s and coefficient of variation < 0.6
Usage (abr_v2/): ABR_REAL_SPLIT=expanded_norway PYTHONPATH=src:. python scripts_real_situations.py
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.argv = sys.argv[:1]
import scripts_score_gps_scenarios as S  # noqa: E402

ORDER = ["good-stable", "good-volatile", "medium", "poor", "outage-heavy"]


def situation(trace) -> str:
    bw = np.array([s.bandwidth_kbps for s in trace.samples]) / 1000.0
    med, cv, dead = float(np.median(bw)), float(bw.std() / max(bw.mean(), 1e-9)), float((bw < 0.2).mean())
    if dead >= 0.20:
        return "outage-heavy"
    if med < 1.5:
        return "poor"
    if med < 5.0:
        return "medium"
    return "good-volatile" if cv >= 0.6 else "good-stable"


def main() -> None:
    d = json.loads(Path("evidence/v12/test_scoring_1.json").read_text())
    T = S._traces(Path(".").resolve().parent)
    by_name = {}
    for k, t in T.items():
        by_name[t.name] = t
    rows = d["rows"]
    for r in rows:
        r["situation"] = situation(by_name[r["name"]])
    names = list(rows[0]["q"])
    base = [k for k in names if k != "arbiter"]
    lines = ["# Real GPS test pool by situation (DESCRIPTIVE, post hoc; pool scored once)\n",
             "| situation | windows | recordings | " + " | ".join(names) + " | ML minus best baseline | ML rank |",
             "|---|---|---|" + "---|" * len(names) + "---|---|"]
    out = {}
    for s in ORDER:
        R = [r for r in rows if r["situation"] == s]
        if not R:
            continue
        m = {k: float(np.mean([r["q"][k] for r in R])) for k in names}
        best_b = max(base, key=m.get)
        rank = 1 + sum(m[k] > m["arbiter"] for k in base)
        recs = len({re.sub(r"_p\d+$", "", r["cluster"]) for r in R})
        lines.append(f"| {s} | {len(R)} | {recs} | " + " | ".join(f"{m[k]:.2f}" for k in names)
                     + f" | {m['arbiter'] - m[best_b]:+.2f} vs {best_b} | {rank}/{len(names)} |")
        out[s] = {"windows": len(R), "recordings": recs, "means": m}
    nets = defaultdict(lambda: defaultdict(int))
    for r in rows:
        nets[r["situation"]][r["group"]] += 1
    lines.append("\nWindows per situation and network: " + "; ".join(
        f"{s}: " + ", ".join(f"{g} {n}" for g, n in nets[s].items()) for s in ORDER if s in nets))
    txt = "\n".join(lines)
    Path("evidence/v12/real_situations_descriptive.md").write_text(txt + "\n")
    Path("evidence/v12/real_situations_descriptive.json").write_text(json.dumps(out, indent=1))
    print(txt)


if __name__ == "__main__":
    main()
