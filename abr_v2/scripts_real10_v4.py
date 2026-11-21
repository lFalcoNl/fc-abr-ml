"""RC-ABR v4: a new unseen test dataset and a session-level stall limit.

The v3 test (evidence/real10/v3/VERDICTS.md) used the last unseen dataset we had. v4 develops on every
recording scored so far and is tested once on a public dataset that no version has touched.

Stages (run in CI, real10.yml):

* ``probe``: record the public metadata (title, licence, file list) of candidate datasets. Downloads no
  measurement data. Output: evidence/real10/v4/probe/<name>.json.
* ``inspect``: download the CSV files of the CC BY 4.0 candidates (checked against the sha256 Mendeley
  publishes) and record their structure: columns, categories, sampling, contiguous runs and throughput
  numbers per group. No controller runs. Output: evidence/real10/v4/inspect/<name>.{json,md}.
* ``dev <spec.json>``: score v4 variants and the 7 competitors on the v4 DEVELOPMENT pool: the v3 pool
  (v1 validation, v2 external, v1 test windows) plus the Irish 4G windows scored once by the v3 test.
  Every window in it has been seen by an earlier report; the v4 test set is never loaded here.

    PYTHONPATH=src python scripts_real10_v4.py probe | inspect | dev <spec.json>
"""

from __future__ import annotations

import hashlib
import json
import sys
import time
import urllib.request
from dataclasses import replace
from pathlib import Path
from typing import Any

import numpy as np
import scripts_real10_v2 as V2  # noqa: N812
import scripts_real10_v3 as V3  # noqa: N812

from abr.config import Config
from abr.data.real_scenarios import WINDOW_S, _ranks
from abr.data.real_traces import recording_digest, windows
from abr.data.traces import Trace

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "evidence" / "real10" / "v4"

# candidate datasets never used by v1 to v3 (Mendeley Data records of the Sunway, Malaysia measurements)
CANDIDATES = {
    # Multi-Operator Dataset for Throughput Prediction Across Diverse Mobility Modes
    "mendeley_8vvn3k3hmz": "8vvn3k3hmz",
    "mendeley_dx5xyyfz2y": "dx5xyyfz2y",   # An Urban Multi-Operator QoE-Aware Dataset for Cellular Networks
}


def _get(url: str) -> Any:
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "fc-abr-research"})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read().decode("utf-8", "replace")
    try:
        return json.loads(body)
    except json.JSONDecodeError:
        return {"non_json": body[:4000]}


def cmd_probe() -> None:
    """Metadata only: what each candidate holds and under which licence."""
    out = OUT / "probe"
    out.mkdir(parents=True, exist_ok=True)
    for name, ds in CANDIDATES.items():
        rec: dict[str, Any] = {}
        for key, url in (("dataset", f"https://data.mendeley.com/public-api/datasets/{ds}"),
                         ("files", f"https://data.mendeley.com/public-api/datasets/{ds}/files?folder_id=root"),
                         ("folders", f"https://data.mendeley.com/public-api/datasets/{ds}/folders")):
            try:
                rec[key] = _get(url)
            except Exception as e:  # noqa: BLE001 - record any failure as data
                rec[key] = {"error": repr(e)}
        (out / f"{name}.json").write_text(json.dumps(rec, indent=1))
        print(name, json.dumps(rec)[:3000], flush=True)


# --------------------------------------------------------------------------------------- inspection

DATA = ROOT.parent / "datasets" / "real_traces" / "malaysia"
# file -> (dataset, file id, sha256 published by Mendeley Data); probe/*.json holds the full records
FILES = {
    "8vvn3k3hmz_Final_Clean_All_anonymized.csv": (
        "8vvn3k3hmz", "e2899827-63dd-429e-9d02-df0bdf41249a",
        "6d5b4b03da97b932916b4a63382a6b2899cab6be43cc05700b4d810e47aa374c"),
    "dx5xyyfz2y_processed_data_cleaned.v2.csv": (
        "dx5xyyfz2y", "67019218-ccf8-4a39-b62f-9014ef47ccde",
        "9ebc16c2b626f3c6eb2eff9e6b5c11737a33e916cb1b86b025d0abfb6a36bdde"),
    "dx5xyyfz2y_README.txt": (
        "dx5xyyfz2y", "b618640d-0be2-4ee6-9582-08d5823b5ced",
        "f041ffae0508b675eca415366005bc582d0020d20f736ef3dc46550fb237fbe3"),
}


def fetch(name: str) -> Path | None:
    """One candidate file, downloaded once and checked against its published sha256 (None: mismatch)."""
    ds, fid, digest = FILES[name]
    path = DATA / name
    if path.exists() and V3.sha256(path) == digest:
        return path
    DATA.mkdir(parents=True, exist_ok=True)
    url = f"https://data.mendeley.com/public-files/datasets/{ds}/files/{fid}/file_downloaded"
    body = b""
    for attempt in range(6):          # the file host sometimes answers with a short error page
        req = urllib.request.Request(url, headers={"User-Agent": "fc-abr-research"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                body = r.read()
        except Exception as e:  # noqa: BLE001 - retried, then reported
            print(f"{name}: attempt {attempt + 1}: {e!r}", flush=True)
            body = b""
        if hashlib.sha256(body).hexdigest() == digest:
            path.write_bytes(body)
            return path
        print(f"{name}: attempt {attempt + 1}: {len(body)} bytes, sha256 differs; starts {body[:200]!r}", flush=True)
        time.sleep(20 * (attempt + 1))
    print(f"{name}: no copy matching the published sha256 {digest}; not used", flush=True)
    return None


def _num(x: str) -> float:
    try:
        return float(x)
    except ValueError:
        return float("nan")


def describe_csv(path: Path) -> dict[str, Any]:
    """Columns, a few rows, the categories of every low-cardinality column and numeric summaries."""
    import csv
    with path.open(newline="", encoding="utf-8", errors="replace") as f:
        rows = list(csv.reader(f))
    head, body = rows[0], rows[1:]
    cols: dict[str, Any] = {}
    for j, c in enumerate(head):
        vals = [r[j] for r in body if j < len(r)]
        uniq = sorted(set(vals))
        nums = np.asarray([_num(v) for v in vals])
        fin = nums[np.isfinite(nums)]
        info: dict[str, Any] = {"distinct": len(uniq), "empty": sum(v == "" for v in vals)}
        if len(uniq) <= 40:
            info["counts"] = {u: vals.count(u) for u in uniq}
        if len(fin) > 0.5 * len(vals):
            info["numeric"] = {"min": float(fin.min()), "p50": float(np.median(fin)), "max": float(fin.max()),
                               "mean": float(fin.mean())}
        else:
            info["examples"] = uniq[:5]
        cols[c] = info
    return {"file": path.name, "rows": len(body), "columns": head, "first_rows": body[:5], "col": cols}


def cmd_inspect() -> None:
    """Structure of every candidate file; bandwidth-only numbers; no controller."""
    out = OUT / "inspect"
    out.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        path = fetch(name)
        if path is None:
            (out / f"{name}.json").write_text(json.dumps({"sha256_mismatch": True, "published": FILES[name][2]}))
            continue
        if name.endswith(".txt"):
            (out / f"{name}").write_text(path.read_text(errors="replace"))
            continue
        d = {"sha256": V3.sha256(path), **describe_csv(path)}
        (out / f"{name}.json").write_text(json.dumps(d, indent=1))
        print(json.dumps(d)[:6000], flush=True)


def cmd_sessions() -> None:
    """Bandwidth-only structure of 8vvn3k3hmz per use case x operator x mobility mode (no controller runs).

    Sampling, contiguous sessions (a gap over 3 s starts a new one), lengths, 240 s windows, median,
    outage share, NR share: decides how the v4 scenarios can be built.
    """
    import csv
    from collections import defaultdict
    path = fetch("8vvn3k3hmz_Final_Clean_All_anonymized.csv")
    if path is None:              # reported by fetch; later stages of the job still run
        return
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    groups: dict[tuple[str, str, str], list[tuple[float, float, str]]] = defaultdict(list)
    for r in rows:
        groups[(r["Use_Case"], r["Operator"], r["Mobility_Mode"])].append(
            (float(r["Time_Seconds"]), float(r["Throughput_Mbps"]), r["System"]))
    out: dict[str, Any] = {}
    lines = ["| use case | operator | mode | rows | median dt s | sessions | total s | longest s | sessions >= 240 s "
             "| windows 240 s | same-time rows | median Mb/s | share < 0.3 Mb/s | NR rows |", "|---" * 14 + "|"]
    for key in sorted(groups):
        g = sorted(groups[key])
        t = np.asarray([x[0] for x in g])
        thr = np.asarray([x[1] for x in g])
        dt = np.diff(t)
        cuts = np.flatnonzero(dt > 3.0)
        starts = np.concatenate([[0], cuts + 1])
        ends = np.concatenate([cuts, [len(t) - 1]])
        lens = t[ends] - t[starts]
        rec = {"rows": len(g), "median_dt": float(np.median(dt)) if len(dt) else 0.0,
               "dt_p90": float(np.percentile(dt, 90)) if len(dt) else 0.0, "sessions": len(lens),
               "total_s": float(lens.sum()), "longest_s": float(lens.max()), "long_sessions": int((lens >= 240).sum()),
               "windows": int(np.sum(np.floor(lens / 240.0))), "same_time": int(np.sum(dt == 0)),
               "lengths": sorted((round(float(x), 1) for x in lens), reverse=True)[:30],
               "median_mbps": float(np.median(thr)), "outage": float(np.mean(thr < 0.3)),
               "nr_rows": float(np.mean([x[2] == "NR" for x in g]))}
        out["|".join(key)] = rec
        lines.append(f"| {key[0]} | {key[1]} | {key[2]} | {rec['rows']} | {rec['median_dt']:.2f} | {rec['sessions']} | "
                     f"{rec['total_s']:.0f} | {rec['longest_s']:.0f} | {rec['long_sessions']} | {rec['windows']} | "
                     f"{rec['same_time']} | {rec['median_mbps']:.2f} | {rec['outage']:.3f} | {rec['nr_rows']:.2f} |")
    o = OUT / "inspect"
    (o / "sessions_8vvn3k3hmz.json").write_text(json.dumps(out, indent=1))
    (o / "sessions_8vvn3k3hmz.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)


# --------------------------------------------------------------------------------------- development

PARTS = ("v1_val", "external", "v1_test", "irish4g")


def policy(name: str, spec: dict[str, Any]) -> Any:
    """v1 to v4 controller from a spec (kind "mlp": the learned policy network of abr.policy.mlp_policy)."""
    if spec.get("kind") == "mlp":
        from abr.policy.mlp_policy import from_spec
        return from_spec(name, spec, V2._predictor(spec), Config().ladder)
    if spec.get("kind") == "fugu":                 # the Fugu-style competitor (abr.policy.fugu), weights from a JSON file
        import json as _json
        from abr.policy.fugu import TTP, FuguPolicy
        from abr.policy.mlp_policy import mpc_first_rule
        ttp = TTP.from_json(_json.loads((Path(__file__).resolve().parent.parent / spec["ttp"]).read_text()))
        lad, fd = Config().ladder, spec["first_decision"]
        return FuguPolicy(ttp, lad, mu=float(spec.get("mu", 16.0)), name=name,
                          first_rule=mpc_first_rule(lad, int(fd["horizon"]), float(fd["mu"])))
    if spec.get("kind") != "v4":
        return _V3_POLICY(name, spec)
    from abr.policy.riskctl4 import SessionConfig, SessionRiskMPC
    cfg = dict(spec["cfg"])
    for k in ("z0_cells", "clean_z_cells"):
        if k in cfg:
            cfg[k] = tuple(float(z) for z in cfg[k])
    for k in ("recourse_cells", "hold_cells"):
        if k in cfg:
            cfg[k] = tuple(cfg[k])
    lad = Config().ladder
    if spec.get("sizes") == "nominal":             # information parity: plan with nominal sizes, as MPC does
        lad = replace(lad, real_sizes=())
    pol = SessionRiskMPC(V2._predictor(spec), lad, replace(SessionConfig(), **cfg), name=name)
    fd = spec.get("first_decision")
    if fd is not None:                             # the pre-measurement decision by MPC's own planner
        from abr.policy.mlp_policy import FirstDecisionDelegate, mpc_first_rule
        if fd.get("rule") != "mpc":
            raise ValueError(f"unknown first-decision rule {fd!r}")
        pol = FirstDecisionDelegate(pol, mpc_first_rule(Config().ladder, int(fd["horizon"]), float(fd["mu"])))
    if (int(spec.get("dwell", 0)) > 0 or int(spec.get("osc_hold", 0)) > 0
            or float(spec.get("safe_buf", 0)) > 0):                          # switch hysteresis (DwellGuard)
        from abr.policy.mlp_policy import DwellGuard
        pol = DwellGuard(pol, int(spec.get("dwell", 0)), int(spec.get("osc_hold", 0)), int(spec.get("osc_window", 0)),
                         float(spec.get("safe_buf", 0)))
    return pol


_V3_POLICY = V3.policy
V2.policy = policy          # V2.score builds every controller through V2.policy

# Learned competitors added to the 7 real-world ones (FalcoN, 2026-10-08: "add Pensieve into tests").
# Both were trained in the fixed (real-time) physics on synthetic train seeds + the expanded Norway train
# split, never on a real10 development or test window: pensieve_v12 (A2C, 3 seeds, released seed 123,
# plateaued) and pensieve_ctrl13 (pensieve_v12 trained further with the same data and schedule, the
# stronger of the two in the v13 study). The locked v1 to v3 scripts are not edited: the list is patched
# here, and through REAL10_EXTRA for the worker processes (spawn re-imports this module).
EXTRA_COMPETITORS = {"pensieve_v12": "evidence/real10/models/pensieve_v12.pt",
                     "pensieve_ctrl13": "evidence/real10/models/pensieve_ctrl13.pt"}
_ORIG_COMPETITORS = V2.V1.competitors
_ORIG_NAMES = tuple(V2.V1.COMPETITORS)


def add_competitors(names: list[str]) -> None:
    """Make the named learned competitors part of every competitor list and of V1.competitors()."""
    import os
    names = [n for n in names if n]
    os.environ["REAL10_EXTRA"] = ",".join(names)

    def competitors() -> dict[str, Any]:
        from abr.policy.pensieve import PensievePolicy
        from abr.training.pensieve_rl import load_pensieve
        pols = _ORIG_COMPETITORS()
        for n in names:
            net, _ = load_pensieve(str(Path(__file__).resolve().parent / EXTRA_COMPETITORS[n]))
            pols[n] = PensievePolicy(net, Config().ladder, name=n)
        return pols

    V2.V1.competitors = competitors
    V2.V1.COMPETITORS = V2.COMPETITORS = (*_ORIG_NAMES, *names)


def _env_extra() -> list[str]:
    import os
    return [n for n in os.environ.get("REAL10_EXTRA", "").split(",") if n]


if _env_extra():
    add_competitors(_env_extra())


def dev_pool() -> tuple[list[tuple[str, Any]], dict[str, str], dict[str, str]]:
    """The v3 development pool plus the Irish 4G windows of the (already scored) v3 test."""
    suite, level, part = V3.dev_pool()
    irish, irish_level = V3.fresh_suite()
    level.update(irish_level)
    part.update({w.name: "irish4g" for _, w in irish})
    return suite + irish, level, part


def cmd_dev(spec_path: str) -> None:
    """Score v4 variants on the v4 development pool (never the v4 test set).

    Per part: the QoE and the share of sessions with a stall; weak-spot and secondary checks on the whole
    pool, on the Irish 4G part and on the v3 pool.
    """
    spec = json.loads(Path(spec_path).read_text())
    t0 = time.time()
    add_competitors(list(spec.get("extra_competitors", [])))
    suite, level, part = dev_pool()
    keep = set(spec.get("parts", PARTS))
    suite = [(k, w) for k, w in suite if part[w.name] in keep]
    base = spec["base"]
    specs: dict[str, dict[str, Any]] = {}
    for v in spec["variants"]:
        if v.get("kind") == "v1":
            specs[v["tag"]] = {k: x for k, x in v.items() if k != "tag"}
            continue
        s = {**base, "kind": v.get("kind", "v4"), "cfg": {**base["cfg"], **v.get("cfg", {})}}
        if "net" in v:
            s["net"] = v["net"]
        specs[v["tag"]] = s
    print(f"[v4 dev] {len(suite)} development windows, {len(specs)} variants", flush=True)
    rows = V2.score(specs, suite)
    rows = [{**r, "level": level[r["group"]], "part": part[r["name"]]} for r in rows]
    ml = spec.get("primary", next(iter(specs)))
    txt, _ = V2.report(rows, ml, [k for k in specs if k != ml], f"v4 development run {spec['name']}")
    parts = [p for p in PARTS if p in keep]
    names = [*V2.COMPETITORS, *specs]
    lines = ["\n## Per part: mean QoE / share of sessions with a stall / rebuffer s\n",
             "| controller | " + " | ".join(f"{p} (n={sum(r['part'] == p for r in rows)})" for p in parts) + " |",
             "|---|" + "---|" * len(parts)]
    for n in names:
        cells = []
        for p in parts:
            rp = [r["m"][n] for r in rows if r["part"] == p]
            cells.append(f"{np.mean([m['qoe'] for m in rp]):.3f} / {np.mean([m['any_stall'] for m in rp]):.3f} / "
                         f"{np.mean([m['rebuffer_s'] for m in rp]):.2f}")
        lines.append(f"| {n} | " + " | ".join(cells) + " |")
    scopes = {"all": rows, **({"irish4g": [r for r in rows if r["part"] == "irish4g"]} if "irish4g" in keep else {}),
              **({"v3pool": [r for r in rows if r["part"] != "irish4g"]} if len(keep) > 1 else {})}
    gate = spec.get("gate", list(specs))
    out_ws: dict[str, Any] = {}
    for scope, sr in scopes.items():
        ws = {tag: V3.weak_spots(sr, tag) for tag in gate}
        sec = {tag: V3.secondary_spots(sr, tag) for tag in gate}
        out_ws[scope] = {tag: {**ws[tag], "secondary": sec[tag]} for tag in gate}
        lines += [f"\n## Weak-spot check on {scope} (n={len(sr)})\n",
                  "| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | "
                  "worse mean n.s. |", "|---|---|---|---|---|---|---|---|---|"]
        for tag, w in ws.items():
            q = w["qoe"]
            lines.append(f"| {tag} | {w['pooled_qoe']:.3f} | {q.get('easy', float('nan')):.3f} | "
                         f"{q.get('medium', float('nan')):.3f} | {q.get('hard', float('nan')):.3f} | "
                         f"{w['scenarios_won']}/{w['n_scen']} | {len(w['fails'])} | {len(sec[tag]['worse'])} | "
                         f"{len(sec[tag]['worse_ns'])} |")
        lines += [f"\n### Secondary metrics on {scope}, pooled means\n", *V3.secondary_table(sr, gate)]
        for tag in gate:
            lines += [f"\n### {scope} / {tag}: failed checks\n", *([f"* {f}" for f in ws[tag]["fails"]] or ["* none"]),
                      *[f"* secondary, significantly worse: {f}" for f in sec[tag]["worse"]],
                      *[f"* secondary, worse mean (n.s.): {f}" for f in sec[tag]["worse_ns"]]]
    txt += "\n" + "\n".join(lines)
    out = OUT / "dev" / spec["name"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "rows.json").write_text(json.dumps({"rows": rows, "specs": specs, "weak_spots": out_ws}, indent=0))
    (out / "summary.md").write_text(txt + "\n")
    print(txt, flush=True)
    print(f"[v4 dev] done in {time.time() - t0:.0f}s", flush=True)

# --------------------------------------------------------------------------------------- fresh v4 test set

MALAYSIA_FILE = "8vvn3k3hmz_Final_Clean_All_anonymized.csv"
MALAYSIA_RTT_MS = 45.0      # the LTE / NR value used for the Belgian, Irish 4G and 5G sets (not tuned)
MALAYSIA_GAP_S = 3.0        # a gap over 3 s between samples starts a new session (as in the sessions stage)
# 9 operator x mobility-mode groups exist (MALAYSIA_NOTES.md), so the v1 rule's 2 easy / 3 medium / 5 hard
# cannot be met; the hard count is kept (FalcoN asks for a significant win on hard scenarios) and medium
# gets one fewer. Fixed from bandwidth facts only, before any controller runs on the set.
M_EASY, M_MEDIUM, M_HARD = 2, 2, 5


def malaysia_recordings() -> dict[str, list[Trace]]:
    """Scenario key (malaysia:<operator>_<mode>) -> 1 Hz download sessions of at least one window.

    Download rows only (YouTube and Upload rows are app-limited or uplink). Samples about every 0.5 s are
    averaged into 1 s bins; a bin without a sample inside a session holds the previous rate.
    """
    import csv
    from collections import defaultdict
    from abr.data.traces import TraceSample
    path = fetch(MALAYSIA_FILE)
    if path is None:
        sys.exit("Malaysian test file missing or its sha256 differs; refusing to build the test set")
    groups: dict[str, list[tuple[float, float]]] = defaultdict(list)
    with path.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["Use_Case"] != "Download":
                continue
            key = f"malaysia:{r['Operator'].split()[-1]}_{r['Mobility_Mode'].lower()}"
            groups[key].append((float(r["Time_Seconds"]), float(r["Throughput_Mbps"])))
    out: dict[str, list[Trace]] = {}
    for key in sorted(groups):
        g = sorted(groups[key])
        t = np.asarray([x[0] for x in g])
        v = np.asarray([x[1] for x in g])
        cuts = np.flatnonzero(np.diff(t) > MALAYSIA_GAP_S)
        for i, (a, b) in enumerate(zip(np.concatenate([[0], cuts + 1]), np.concatenate([cuts + 1, [len(t)]]))):
            ts, vs = t[a:b] - t[a], v[a:b]
            n = int(np.floor(ts[-1])) + 1 if len(ts) else 0
            if n < WINDOW_S:
                continue
            bins = np.floor(ts).astype(int)
            rate = np.full(n, np.nan)
            for k in range(n):
                m = bins == k
                if m.any():
                    rate[k] = float(vs[m].mean())
            for k in range(n):
                if np.isnan(rate[k]):
                    rate[k] = rate[k - 1] if k else float(vs[0])
            samples = tuple(TraceSample(bandwidth_kbps=max(50.0, float(x) * 1000.0), rtt_ms=MALAYSIA_RTT_MS,
                                        queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
                            for x in rate)
            out.setdefault(key, []).append(Trace(name=f"{key.replace(':', '/')}_s{i}", seed=0, samples=samples))
    return out


def malaysia_manifest() -> dict[str, Any]:
    """Bandwidth-only difficulty per scenario (the v1 index) and the levels 2 easy / 2 medium / 5 hard."""
    recs = malaysia_recordings()
    keys = sorted(recs)
    num = {}
    for k in keys:
        bw = np.concatenate([np.asarray([s.bandwidth_kbps for s in w.samples]) for w in windows(recs[k], WINDOW_S)])
        num[k] = {"outage_share": float(np.mean(bw < 300.0)), "cov": float(np.std(bw) / max(np.mean(bw), 1e-9)),
                  "median_kbps": float(np.median(bw))}
    r1 = _ranks([num[k]["outage_share"] for k in keys])
    r2 = _ranks([num[k]["cov"] for k in keys])
    r3 = _ranks([-num[k]["median_kbps"] for k in keys])
    for k, a, b, d in zip(keys, r1, r2, r3, strict=True):
        num[k]["index"] = (a + b + d) / 3.0
    order = sorted(keys, key=lambda k: (num[k]["index"], k))
    level = {k: "medium" for k in keys}
    for k in order[:M_EASY]:
        level[k] = "easy"
    for k in order[len(order) - M_HARD:]:
        level[k] = "hard"
    return {"file": MALAYSIA_FILE, "file_sha256": FILES[MALAYSIA_FILE][2], "window_s": WINDOW_S,
            "rtt_ms": MALAYSIA_RTT_MS, "levels": [M_EASY, M_MEDIUM, M_HARD], "scenarios": [{
                "key": k, "level": level[k], **num[k], "sessions": len(recs[k]),
                "windows": len(windows(recs[k], WINDOW_S)),
                "window_digests": [f"{w.name}|{recording_digest(w)[:16]}" for w in windows(recs[k], WINDOW_S)],
            } for k in order]}


def cmd_fresh() -> None:
    """Fix and record the v4 test scenarios (bandwidth only; no controller runs)."""
    out = OUT / "fresh"
    path = out / "scenarios.json"
    if path.exists():
        sys.exit("the v4 test scenarios are already fixed")
    man = malaysia_manifest()
    out.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(man, indent=1))
    lines = ["# v4 test scenarios (Malaysian multi-operator set; bandwidth only; fixed before any controller ran)\n",
             f"File {man['file']}, sha256 {man['file_sha256']}. Scenario = operator x mobility mode. Levels by "
             "the v1 index (mean rank of outage share, CoV, minus median): 2 easiest easy, 5 hardest hard, the "
             "rest medium.\n", "| scenario | level | sessions | windows | outage share | CoV | median kbit/s | index |",
             "|---|---|---|---|---|---|---|---|"]
    lines += [f"| {s['key']} | {s['level']} | {s['sessions']} | {s['windows']} | {s['outage_share']:.3f} | "
              f"{s['cov']:.2f} | {s['median_kbps']:.0f} | {s['index']:.2f} |" for s in man["scenarios"]]
    (out / "scenarios.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)


def fresh_suite() -> tuple[list[tuple[str, Trace]], dict[str, str]]:
    """(scenario, window) pairs of the v4 test set, checked against the committed scenarios.json."""
    committed = json.loads((OUT / "fresh" / "scenarios.json").read_text())
    if malaysia_manifest() != committed:
        sys.exit("rebuilt v4 test scenarios differ from evidence/real10/v4/fresh/scenarios.json; refusing to run")
    recs = malaysia_recordings()
    level = {s["key"]: s["level"] for s in committed["scenarios"]}
    return [(k, w) for k in level for w in windows(recs[k], WINDOW_S)], level


def cmd_test(lock_path: str, stage: str) -> None:
    """The one-shot v4 test (RULE.md), in two pre-registered stages that never rescore anything.

    stage "seed1": the locked ML (forecaster seed 1 = lock["ml"]) and every competitor; this may stop the
    test for FUTILITY only. stage "seeds5": the 4 other forecaster seeds on the same windows; the final
    report combines both stages' rows (seed 1 is not scored again).
    """
    lock = json.loads(Path(lock_path).read_text())
    for path, digest in lock["sha256"].items():
        if V3.sha256(Path(path)) != digest:
            sys.exit(f"{path} does not match the committed digest; refusing to score")
    add_competitors(list(lock.get("extra_competitors", [])))
    out = OUT / "test"
    out.mkdir(parents=True, exist_ok=True)
    s1 = out / "seed1_rows.json"
    ml = lock["ml_name"]
    suite, level = fresh_suite()
    t0 = time.time()
    if stage == "seed1":
        if s1.exists():
            sys.exit("stage seed1 has already been scored")
        rows = [{**r, "level": level[r["group"]]} for r in V2.score({ml: lock["ml"]}, suite)]
        s1.write_text(json.dumps({"lock": lock, "rows": rows}, indent=0))
        tags = [ml]
        title = "v4 TEST stage 1: forecaster seed 1 (scored once)"
    elif stage == "seeds5":
        if not s1.exists():
            sys.exit("stage seed1 must be scored first")
        if (out / "seeds5_rows.json").exists():
            sys.exit("stage seeds5 has already been scored")
        seeds = dict(lock["seeds"])
        new = {r["name"]: r for r in V2.score(seeds, suite)}
        rows = []
        for r in json.loads(s1.read_text())["rows"]:
            rows.append({**r, "m": {**r["m"], **{k: v for k, v in new[r["name"]]["m"].items() if k in seeds}}})
        (out / "seeds5_rows.json").write_text(json.dumps({"lock": lock, "rows": rows}, indent=0))
        tags = [ml, *seeds]
        title = "v4 TEST stage 2: all 5 forecaster seeds (seed 1 from stage 1, not rescored)"
    else:
        sys.exit(f"unknown stage {stage}")
    txt, _ = V2.report(rows, ml, [t for t in tags if t != ml], title)
    lines = ["\n## Weak-spot check per seed (CRITERION.md A1)\n",
             "| controller | pooled QoE | easy | medium | hard | scenarios won | failed QoE checks |", "|---|---|---|---|---|---|---|"]
    ws = {tag: V3.weak_spots(rows, tag) for tag in tags}
    for tag, w in ws.items():
        q = w["qoe"]
        lines.append(f"| {tag} | {w['pooled_qoe']:.3f} | {q.get('easy', float('nan')):.3f} | "
                     f"{q.get('medium', float('nan')):.3f} | {q.get('hard', float('nan')):.3f} | "
                     f"{w['scenarios_won']}/{w['n_scen']} | {len(w['fails'])} |")
    for tag in tags:
        lines += [f"\n### {tag}: failed checks\n", *([f"* {f}" for f in ws[tag]["fails"]] or ["* none"])]
    (out / f"{stage}_report.md").write_text(txt + "\n" + "\n".join(lines) + "\n")
    print(txt + "\n" + "\n".join(lines), flush=True)
    print(f"[v4 test {stage}] done in {time.time() - t0:.0f}s", flush=True)



if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "probe":
        cmd_probe()
    elif cmd == "inspect":
        cmd_inspect()
    elif cmd == "sessions":
        cmd_sessions()
    elif cmd == "dev":
        cmd_dev(sys.argv[2])
    elif cmd == "fresh":
        cmd_fresh()
    elif cmd == "test":
        cmd_test(sys.argv[2], sys.argv[3])
    else:
        sys.exit(f"unknown command {cmd}")
