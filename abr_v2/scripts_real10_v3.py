"""RC-ABR v3: the fresh final-test dataset (Irish 4G LTE) and development beyond v2.

Stages (run in CI, real10.yml):

* ``inspect``: open the fresh zip, record its sha256 and structure, and compute bandwidth-only numbers
  per recording. No controller runs. Output: evidence/real10/v3/fresh/inspect.{md,json}.
* ``fresh``: fix the 10 scenarios of the fresh test set (mobility mode x operator) and their difficulty
  levels from bandwidth alone, with the rule of the v1 study (real_scenarios.select). No controller
  runs. Output: evidence/real10/v3/fresh/scenarios.{json,md}. Every later stage that touches the fresh
  set rebuilds this and refuses to run on a mismatch.
* ``dev <spec.json>``: score v3 planner variants and the 7 competitors on the DEVELOPMENT pool: the v1
  validation windows plus every window already scored by the v1 and v2 tests (the external scenarios and
  the v1 test windows). The fresh set is never loaded here.

    PYTHONPATH=src python scripts_real10_v3.py inspect | fresh | dev <spec.json>
"""

from __future__ import annotations

import hashlib
import json
import sys
import time
import zipfile
from collections import Counter
from dataclasses import replace
from pathlib import Path
from typing import Any

import numpy as np

import scripts_real10 as V1  # noqa: N812
import scripts_real10_v2 as V2  # noqa: N812
from abr.config import Config
from abr.data.real_scenarios import N_EASY, N_HARD, N_MEDIUM, WINDOW_S, _ranks
from abr.data.real_traces import _parse_5g_csv, recording_digest, windows
from abr.data.traces import Trace

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
ZIP = REPO / "datasets" / "real_traces" / "ireland_4g" / "LTE_Dataset.zip"
OUT = ROOT / "evidence" / "real10" / "v3"
RTT_MS = 45.0   # same LTE value as the Belgium set and the 5G NSA anchor (not tuned)


def sha256(path: Path) -> str:
    """File digest."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cmd_inspect() -> None:
    """Structure and bandwidth-only numbers of the fresh dataset; nothing else is computed."""
    out = OUT / "fresh"
    out.mkdir(parents=True, exist_ok=True)
    z = zipfile.ZipFile(ZIP)
    names = [n for n in z.namelist() if not n.startswith("__MACOSX") and not n.endswith("/")]
    ext = Counter(Path(n).suffix.lower() for n in names)
    dirs = Counter(str(Path(n).parent) for n in names)
    csvs = sorted(n for n in names if n.lower().endswith(".csv"))
    head = z.read(csvs[0]).decode("utf-8", "ignore").splitlines()[:4] if csvs else []
    recs: list[dict[str, Any]] = []
    for n in csvs:
        pieces = _parse_5g_csv(z.read(n).decode("utf-8", "ignore"), RTT_MS)
        bw = np.asarray([s.bandwidth_kbps for p in pieces for s in p]) if pieces else np.zeros(0)
        recs.append({"file": n, "pieces": len(pieces), "piece_lengths": [len(p) for p in pieces],
                     "seconds": int(bw.size),
                     "median_kbps": float(np.median(bw)) if bw.size else 0.0,
                     "outage_share": float(np.mean(bw < 300.0)) if bw.size else 0.0,
                     "cov": float(np.std(bw) / max(np.mean(bw), 1e-9)) if bw.size else 0.0})
    info = {"zip": str(ZIP.relative_to(REPO)), "sha256": sha256(ZIP), "files": len(names),
            "extensions": dict(ext), "dirs": dict(dirs), "csv_head": head, "recordings": recs}
    (out / "inspect.json").write_text(json.dumps(info, indent=1))
    lines = ["# Fresh dataset inspection (no controller has run on it)\n",
             f"zip: {info['zip']}, sha256 {info['sha256']}, {len(names)} files\n",
             "## Extensions\n", *[f"* {k or '(none)'}: {v}" for k, v in ext.items()],
             "\n## Directories\n", *[f"* {k}: {v}" for k, v in sorted(dirs.items())],
             "\n## First CSV header\n", "```", *head, "```",
             "\n## Recordings (bandwidth only)\n",
             "| file | pieces | seconds | median kbit/s | outage share | CoV |", "|---|---|---|---|---|---|"]
    for r in recs:
        lines.append(f"| {r['file']} | {r['pieces']} | {r['seconds']} | {r['median_kbps']:.0f} | "
                     f"{r['outage_share']:.3f} | {r['cov']:.2f} |")
    (out / "inspect.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:40]), flush=True)


# --------------------------------------------------------------------------------------- the fresh test set

FRESH_MIN_SAMPLES = WINDOW_S
_MODE_UA = {"bus": "bus", "car": "car", "pedestrian": "pedestrian", "static": "static", "train": "train"}


def fresh_recordings() -> dict[str, list[Trace]]:
    """Scenario key (ireland_4g:<mode>_<operator>) -> recording pieces long enough for one window."""
    z = zipfile.ZipFile(ZIP)
    out: dict[str, list[Trace]] = {}
    for n in sorted(x for x in z.namelist() if x.lower().endswith(".csv") and not x.startswith("__MACOSX")):
        mode = Path(n).parent.name.lower()
        op = Path(n).name.split("_", 1)[0]
        if mode not in _MODE_UA or op not in ("A", "B"):
            continue
        key = f"ireland_4g:{mode}_{op}"
        for i, piece in enumerate(_parse_5g_csv(z.read(n).decode("utf-8", "ignore"), RTT_MS)):
            if len(piece) >= FRESH_MIN_SAMPLES:
                out.setdefault(key, []).append(Trace(name=f"ireland_4g/{mode}/{Path(n).stem}_p{i}", seed=0,
                                                     samples=tuple(piece)))
    return out


def fresh_manifest() -> dict[str, Any]:
    """The fresh scenarios with bandwidth-only difficulty numbers and levels (v1's rule), and every window."""
    recs = fresh_recordings()
    keys = sorted(recs)
    num = {}
    for k in keys:
        bw = np.concatenate([np.asarray([s.bandwidth_kbps for s in t.samples]) for t in recs[k]])
        num[k] = {"outage_share": float(np.mean(bw < 300.0)), "cov": float(np.std(bw) / max(np.mean(bw), 1e-9)),
                  "median_kbps": float(np.median(bw))}
    r1 = _ranks([num[k]["outage_share"] for k in keys])
    r2 = _ranks([num[k]["cov"] for k in keys])
    r3 = _ranks([-num[k]["median_kbps"] for k in keys])
    for k, a, b, d in zip(keys, r1, r2, r3, strict=True):
        num[k]["index"] = (a + b + d) / 3.0
    order = sorted(keys, key=lambda k: (num[k]["index"], k))
    level = {k: "" for k in keys}
    if len(order) >= N_EASY + N_MEDIUM + N_HARD:
        for k in order[:N_EASY]:
            level[k] = "easy"
        for k in order[-N_HARD:]:
            level[k] = "hard"
        rest = order[N_EASY:-N_HARD]
        mid = (len(rest) - 1) / 2.0
        for i in sorted(range(len(rest)), key=lambda i: (abs(i - mid), i))[:N_MEDIUM]:
            level[rest[i]] = "medium"
    return {"zip": str(ZIP.relative_to(REPO)), "zip_sha256": sha256(ZIP), "window_s": WINDOW_S,
            "rtt_ms": RTT_MS, "scenarios": [{
                "key": k, "level": level[k], **num[k],
                "recordings": len({t.name.rsplit("_p", 1)[0] for t in recs[k]}),
                "windows": len(windows(recs[k], WINDOW_S)),
                "window_digests": [f"{w.name}|{recording_digest(w)[:16]}" for w in windows(recs[k], WINDOW_S)],
            } for k in order]}


def fresh_suite() -> tuple[list[tuple[str, Trace]], dict[str, str]]:
    """(scenario, window) pairs of the fresh test set, checked against the committed scenarios.json."""
    committed = json.loads((OUT / "fresh" / "scenarios.json").read_text())
    if fresh_manifest() != committed:
        sys.exit("rebuilt fresh scenarios differ from evidence/real10/v3/fresh/scenarios.json; refusing to run")
    recs = fresh_recordings()
    level = {s["key"]: s["level"] for s in committed["scenarios"] if s["level"]}
    return [(k, w) for k in level for w in windows(recs[k], WINDOW_S)], level


def cmd_fresh() -> None:
    """Fix and record the fresh scenarios (bandwidth only)."""
    out = OUT / "fresh"
    path = out / "scenarios.json"
    if path.exists():
        sys.exit("fresh scenarios are already fixed")
    man = fresh_manifest()
    path.write_text(json.dumps(man, indent=1))
    lines = ["# Fresh final-test scenarios (bandwidth only; fixed before any controller ran on them)\n",
             f"Irish 4G LTE dataset (Raca et al., MMSys 2018; Zenodo 1219679, CC BY 4.0), zip sha256 "
             f"{man['zip_sha256']}. Scenario = mobility mode x operator. Levels by the v1 rule: mean rank of "
             "outage share, CoV and minus median; 2 easiest easy, 5 hardest hard, 3 middle medium.\n",
             "| scenario | level | recordings | windows | outage share (< 300 kbit/s) | CoV | median kbit/s | index |",
             "|---|---|---|---|---|---|---|---|"]
    for s in man["scenarios"]:
        lines.append(f"| {s['key']} | {s['level'] or '(not used)'} | {s['recordings']} | {s['windows']} | "
                     f"{s['outage_share']:.3f} | {s['cov']:.2f} | {s['median_kbps']:.0f} | {s['index']:.2f} |")
    (out / "scenarios.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)


# --------------------------------------------------------------------------------------- development

def policy(name: str, spec: dict[str, Any]) -> Any:
    """v1, v2 or v3 controller from a spec."""
    if spec.get("kind") != "v3":
        return _V2_POLICY(name, spec)
    from abr.policy.riskctl3 import PlanCellRiskMPC, PlanConfig
    cfg = dict(spec["cfg"])
    if "z0_cells" in cfg:
        cfg["z0_cells"] = tuple(float(z) for z in cfg["z0_cells"])
    return PlanCellRiskMPC(V2._predictor(spec), Config().ladder, replace(PlanConfig(), **cfg), name=name)


_V2_POLICY = V2.policy
V2.policy = policy          # V2.score builds every controller through V2.policy


def dev_pool() -> tuple[list[tuple[str, Trace]], dict[str, str], dict[str, str]]:
    """(scenario, window), level per scenario, and part per window name: v1 validation, external, v1 test."""
    scen, splits = V1.load_split()
    level = {s["key"]: s["level"] for s in scen}
    val = V1.suite_of(scen, splits, "val")
    v1t = V1.suite_of(scen, splits, "test")
    ext, ext_level = V2.external_suite()
    level.update(ext_level)
    part = {**{w.name: "v1_val" for _, w in val}, **{w.name: "external" for _, w in ext},
            **{w.name: "v1_test" for _, w in v1t}}
    return val + ext + v1t, level, part


def weak_spots(rows: list[dict[str, Any]], tag: str) -> dict[str, Any]:
    """Every check FalcoN asked for: significant mean win AND significant per-session dominance (Wilcoxon,
    positive median difference) over each competitor, pooled and in every level; scenario wins."""
    _, num = V2.report(rows, tag, [], f"gate {tag}")
    fails = []
    for t in num["tests"]:
        d = V2._vals([r for r in rows if t["scope"] == "pooled" or r["level"] == t["scope"]], tag, "qoe") - \
            V2._vals([r for r in rows if t["scope"] == "pooled" or r["level"] == t["scope"]], t["comp"], "qoe")
        t["median_diff"] = float(np.median(d))
        t["dominates"] = bool(t["median_diff"] > 0 and t["pw_adj"] < 0.05)
        if t["verdict"] != "BETTER":
            fails.append(f"mean {t['scope']} vs {t['comp']}: {t['verdict']} ({t['diff']:+.3f}, p {t['p_adj']:.2g})")
        if not t["dominates"]:
            fails.append(f"per-session {t['scope']} vs {t['comp']}: won {t['won']}/{t['n']}, median "
                         f"{t['median_diff']:+.3f}, p {t['pw_adj']:.2g}")
    scen = list(num["scenario_qoe"][tag])
    lost = [k for k in scen if k not in num["wins"][tag]]
    fails += [f"scenario {k}: {num['scenario_qoe'][tag][k]:.3f} vs best competitor "
              f"{max(num['scenario_qoe'][c][k] for c in V2.COMPETITORS):.3f}" for k in lost]
    return {"pooled_qoe": num["qoe"][tag]["pooled"], "qoe": num["qoe"][tag], "scenarios_won": len(scen) - len(lost),
            "n_scen": len(scen), "fails": fails, "tests": num["tests"], "metrics": num["metrics"]}


def cmd_dev(spec_path: str) -> None:
    """Score v3 variants on the development pool; never touches the fresh set."""
    spec = json.loads(Path(spec_path).read_text())
    t0 = time.time()
    suite, level, part = dev_pool()
    base = spec["base"]
    specs: dict[str, dict[str, Any]] = {}
    for v in spec["variants"]:
        if v.get("kind") == "v1":
            specs[v["tag"]] = {k: x for k, x in v.items() if k != "tag"}
            continue
        s = {**base, "kind": v.get("kind", "v3"), "cfg": {**base["cfg"], **v.get("cfg", {})}}
        if "net" in v:
            s["net"] = v["net"]
        specs[v["tag"]] = s
    print(f"[v3 dev] {len(suite)} development windows, {len(specs)} variants", flush=True)
    rows = V2.score(specs, suite)
    rows = [{**r, "level": level[r["group"]], "part": part[r["name"]]} for r in rows]
    ml = spec.get("primary", next(iter(specs)))
    txt, _ = V2.report(rows, ml, [k for k in specs if k != ml], f"v3 development run {spec['name']}")
    parts = ["v1_val", "external", "v1_test"]
    lines = ["\n## Mean QoE per part of the development pool\n",
             "| controller | " + " | ".join(f"{p} (n={sum(r['part'] == p for r in rows)})" for p in parts) + " |",
             "|---|" + "---|" * len(parts)]
    for n in [*V2.COMPETITORS, *specs]:
        lines.append(f"| {n} | " + " | ".join(
            f"{np.mean([r['m'][n]['qoe'] for r in rows if r['part'] == p]):.3f}" for p in parts) + " |")
    ws = {tag: weak_spots(rows, tag) for tag in spec.get("gate", list(specs))}
    lines += ["\n## Weak-spot check per variant (mean AND per-session significance, every level; scenarios)\n",
              "| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |", "|---|---|---|---|---|---|---|"]
    for tag, w in ws.items():
        q = w["qoe"]
        lines.append(f"| {tag} | {w['pooled_qoe']:.3f} | {q.get('easy', float('nan')):.3f} | "
                     f"{q.get('medium', float('nan')):.3f} | {q.get('hard', float('nan')):.3f} | "
                     f"{w['scenarios_won']}/{w['n_scen']} | {len(w['fails'])} |")
    for tag, w in ws.items():
        lines += [f"\n### {tag}: failed checks\n", *([f"* {f}" for f in w["fails"]] or ["* none"])]
    txt += "\n" + "\n".join(lines)
    out = OUT / "dev" / spec["name"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "rows.json").write_text(json.dumps({"rows": rows, "specs": specs, "weak_spots": ws}, indent=0))
    (out / "summary.md").write_text(txt + "\n")
    print(txt, flush=True)
    print(f"[v3 dev] done in {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "inspect":
        cmd_inspect()
    elif cmd == "fresh":
        cmd_fresh()
    elif cmd == "dev":
        cmd_dev(sys.argv[2])
    else:
        sys.exit(f"unknown command {cmd}")
