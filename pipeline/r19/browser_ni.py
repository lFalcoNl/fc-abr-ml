"""The 12-cell non-inferiority bar (startup <= 0.25 s, stall_count <= 0.05, vmaf_p5 <= 1.0 worse; vs each comparator; pooled; one-sided 95% bootstrap lower bound; Holm over 12)
on the R18 BROWSER data of frozen R15 (slot `ml` of pipeline/r18/IDENTITY_R18.json), assembled by the kit's realdash14/r18_report.py (verified-pair rule, one source branch per window).
Failed sessions are handled as the kit's binding policy (rows_for_policy 'asym': ARM failure of ML -> worst value of the arms that played; of a comparator -> best; HARNESS_PERSIST -> complete case).
  python3 -I browser_ni.py REPORT_DIR      -> BROWSER_NI_R15.json/.md
"""
import collections
import gzip
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "realdash14"), str(ROOT / "pipeline" / "r14" / "w3" / "gate14"), str(ROOT / "pipeline" / "r14" / "w3" / "r18")]
import r18_identity as ID  # noqa: E402
import r18_verdict as V  # noqa: E402
import score_gate14 as SG  # noqa: E402
import score_r19 as SC  # noqa: E402

rep = Path(sys.argv[1])
prov = json.loads((rep / "provenance.json").read_text())
wins = json.loads((rep / "windows.json").read_text())
scores = {r["i"]: r for r in map(json.loads, gzip.open(rep / "scores.jsonl.gz", "rt"))}
ident = ID.load(str(ROOT / "pipeline" / "r18" / "IDENTITY_R18.json"))
A, _ = SG.load_analysis("origin/main", Path(tempfile.mkdtemp()))
vals, acct, no_ok = V.rows_for_policy(wins, scores, ident, A, "asym")
comp_slot = {"dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "robustmpc": "robustmpc", "fugu": "fugu"}
by_i = {w["i"]: w for w in wins}
ids = sorted(i for i in vals["ml"] if all(i in vals[s] for s in comp_slot.values()))
ml = {i: {"m": vals["ml"][i], "stratum": by_i[i]["stratum"]} for i in ids}
comps = {key: {i: {"m": vals[s][i]} for i in ids} for key, s in (("dashjs_throughput", "dashjs_throughput"), ("dashjs_bola", "dashjs_bola"), ("released_robustmpc", "robustmpc"), ("released_fugu", "fugu"))}
boot = A.Boot([by_i[i]["recording"] for i in ids], 10000, 14050)
ni = SC.ni_bar(A, ml, comps, ids, boot)
res = {"source": "R18 browser, frozen R15 (slot ml), kit report r18_report.py", "report_verdict_input": prov.get("verdict_input"), "refusal_reasons": prov.get("refusal_reasons"), "n_windows_complete_case": len(ids),
       "n_recordings": boot.k, "accounting": {s: dict(v) for s, v in acct.items()}, "NI": ni}
by_stratum = {}
for st in ("normal", "slow"):
    sid = [i for i in ids if by_i[i]["stratum"] == st]
    if len({by_i[i]["recording"] for i in sid}) > 1:
        b2 = A.Boot([by_i[i]["recording"] for i in sid], 10000, 14050)
        by_stratum[st] = SC.ni_bar(A, {i: ml[i] for i in sid}, {k: {i: c[i] for i in sid} for k, c in comps.items()}, sid, b2)
        by_stratum[st]["n"] = len(sid)
res["NI_by_stratum_descriptive"] = by_stratum
(HERE / "BROWSER_NI_R15.json").write_text(json.dumps(res, indent=1) + "\n")
L = [f"# R15 under the 12-cell NI bar on the R18 browser data ({len(ids)} complete windows, {boot.k} recordings)", "", f"Kit report verdict_input: {prov.get('verdict_input')} {prov.get('refusal_reasons') or ''}", "",
     f"**NI bar (Holm over 12): {'MET' if ni['all_noninferior_holm'] else 'NOT MET'}**", "", "| comparator | metric | margin | ML advantage | lower 95% bound | headroom | Holm p | non-inferior |", "|---|---|---|---|---|---|---|---|"]
L += [f"| {o['comparator']} | {o['metric']} | {o['margin']} | {o['advantage']:.4g} | {o['lower95_onesided']:.4g} | {o['headroom']:.4g} | {o['p_holm']:.4f} | {o['noninferior_holm']} |" for o in ni["cells"]]
for st, r in by_stratum.items():
    L += ["", f"## {st} stratum (n={r['n']}, descriptive)", "", "| comparator | metric | lower 95% bound (margin) |", "|---|---|---|"]
    L += [f"| {o['comparator']} | {o['metric']} | {o['lower95_onesided']:.4g} ({-o['margin']:g}) |" for o in r["cells"]]
(HERE / "BROWSER_NI_R15.md").write_text("\n".join(L) + "\n")
print("\n".join(L[:30]))
