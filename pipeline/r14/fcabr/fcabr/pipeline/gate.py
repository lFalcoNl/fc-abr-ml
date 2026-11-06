"""The gate stage: the registered analysis (main's analysis14) on the scored rows of the ML arm and the comparators.

    python3 -m fcabr.pipeline gate --arm ml=GLOB --arm dashjs_throughput=GLOB ... [--ref REF] [--b B] --out gate.json

Arms are the screen's row files (one row per window; ``m`` = the final scored metrics). Arm names follow the screen
(``released_robustmpc``, ``released_fugu``) and are mapped to the analysis' names. The decision is analysis14's
``gate()["gate_holds"]``: all 10 registered primaries Holm-rejected, and no comparator significantly better on the
secondary / regime / tail family. The per-test z, min z and informational fields are those of the experimental
stack's ``gate14/score_gate14.py``, so the output can be compared field by field.
"""

from __future__ import annotations

import glob
import json
from collections.abc import Mapping, Sequence
from pathlib import Path
from types import ModuleType
from typing import Any

ARM_MAP = {
    "ml": "ml",
    "dashjs_throughput": "dashjs_throughput",
    "dashjs_bola": "dashjs_bola",
    "released_robustmpc": "robustmpc",
    "released_fugu": "fugu",
}
DESCRIPTIVE = {"released_bba": "bba", "released_mpc": "mpc"}
SEC_EXCLUDED = ("startup_time_s",)
SECONDARY_RULE = (
    "no comparator significantly better (two-sided 95% clustered CI of ML advantage entirely < 0) on any pooled "
    "secondary metric; startup_time_s excluded"
)


def read_arm(pattern: str) -> list[dict[str, Any]]:
    """Rows of one arm (files matching ``pattern``, .jsonl or .jsonl.gz), one per window, sorted by window."""
    import gzip

    rows: dict[int, dict[str, Any]] = {}
    for f in sorted(glob.glob(pattern)):
        opener: Any = gzip.open if f.endswith(".gz") else open
        with opener(f, "rt") as fh:
            for line in fh:
                if line.strip():
                    r = json.loads(line)
                    rows[r["i"]] = r
    return [rows[i] for i in sorted(rows)]


def _stratum(r: Mapping[str, Any]) -> str:
    if "slow" in r:
        return "slow" if r["slow"] else "normal"
    return str(r["stratum"])


def gate(
    analysis: ModuleType, by_arm: Mapping[str, Sequence[Mapping[str, Any]]], seed: int = 14050, b: int = 10000
) -> dict[str, Any]:
    """analysis14 on the arms' rows; the decision and the per-test statistics."""
    a = analysis
    rows: list[dict[str, Any]] = []
    desc_rows: list[dict[str, Any]] = []
    for arm, rs in by_arm.items():
        name = ARM_MAP.get(arm) or DESCRIPTIVE[arm]
        for r in rs:
            o = {"i": r["i"], "name": r["name"], "arm": name, "score": r["m"], "stratum": _stratum(r)}
            (rows if arm in ARM_MAP else desc_rows).append(o)
    res = a.analyse(rows, seed=seed, b=b, tests=a.default_tests())
    prim_ok = all(t["reject"] for t in res["primary"])
    sec = res["secondary"]["metrics"]
    losses, cells = [], 0
    for m in a.SECONDARY:
        if m in SEC_EXCLUDED or sec[m].get("missing"):
            continue
        for c, adv in sec[m]["ml_advantage"].items():
            if adv is None:
                continue
            cells += 1
            if adv["ci95"][1] < 0:
                losses.append({"metric": m, "comparator": c, "ml_advantage": adv["mean"], "ci95": adv["ci95"]})
    g = res["gate"]
    zs = {f"{t['comparator']}:{t['metric']}": t["z"] for t in res["primary"]}
    desc: dict[str, Any] = {}
    if desc_rows:
        ws = [w for w in a.windows(rows + desc_rows, "imod") if all(x in w["arms"] for x in ("ml", "bba", "mpc"))]
        boot = a.Boot([w["recording"] for w in ws], b, seed)
        for c in ("bba", "mpc"):
            desc[c] = {}
            for m in a.PRIMARY:
                dv = a.advantage(a.column(ws, "ml", m), a.column(ws, c, m), m)
                bm = boot.means_many([dv])[0]
                desc[c][m] = {
                    "n": len(ws),
                    "ml_mean": float(a.column(ws, "ml", m).mean()),
                    "comp_mean": float(a.column(ws, c, m).mean()),
                    "advantage": float(dv.mean()),
                    "ci95": a._ci(bm),
                }
    return {
        "decision": "PASS" if g["gate_holds"] else "FAIL",
        "gate_holds": g["gate_holds"],
        "primary_all_rejected": g["primary_all_rejected"],
        "secondary_ok": g["secondary_ok"],
        "primary_z": zs,
        "primary_min_z": min(zs.values()),
        "excluded_cells_descriptive": res.get("excluded_cells"),
        "w3_rule_primary_all_rejected": prim_ok,
        "primary_passed": res["passed"],
        "primary_of": res["of"],
        "w3_secondary_losses_informational": losses,
        "secondary_cells_checked": cells,
        "secondary_rule": SECONDARY_RULE,
        "seed": seed,
        "B": b,
        "n_windows": res["n_windows"],
        "n_recordings": res["n_recordings"],
        "rows_per_arm": {x: len(by_arm.get(x, ())) for x in (*ARM_MAP, *DESCRIPTIVE)},
        "analysis14_gate_crosscheck": {
            "pass": g["pass"],
            "n_violations": g["n_violations"],
            "family_size": g["family_size"],
            "violations": g["violations"],
        },
        "descriptive_bba_mpc": desc,
        "analysis": res,
    }


def run(arms: Mapping[str, str], ref: str | None, seed: int, b: int, out: Path) -> dict[str, Any]:
    from fcabr.analysis import SCORER, scorer, scorer_at

    a = scorer_at(ref) if ref else scorer()
    by_arm = {arm: read_arm(p) for arm, p in arms.items()}
    res = gate(a, by_arm, seed, b)
    res["analysis14_ref"] = ref or f"working tree ({SCORER})"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1))
    return res
