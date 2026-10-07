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
* ``test <lock.json>``: the one-shot final test on the fresh set (refuses a second run or a changed file).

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
    for k in scen:
        rk = [r for r in rows if r["group"] == k]
        if len(rk) < 10:
            continue
        for c in V2.COMPETITORS:
            d = np.asarray([r["m"][tag]["qoe"] - r["m"][c]["qoe"] for r in rk])
            if np.median(d) <= 0:
                fails.append(f"scenario {k} per-session vs {c}: won {int((d > 0).sum())}/{len(d)}, "
                             f"median {np.median(d):+.3f}")
    lost = [k for k in scen if k not in num["wins"][tag]]
    fails += [f"scenario {k}: {num['scenario_qoe'][tag][k]:.3f} vs best competitor "
              f"{max(num['scenario_qoe'][c][k] for c in V2.COMPETITORS):.3f}" for k in lost]
    return {"pooled_qoe": num["qoe"][tag]["pooled"], "qoe": num["qoe"][tag], "scenarios_won": len(scen) - len(lost),
            "n_scen": len(scen), "fails": fails, "tests": num["tests"], "metrics": num["metrics"]}


# secondary benchmark metrics a reviewer reads next to the QoE (key, label, +1 higher is better / -1 lower)
SECONDARY = (("rebuffer_s", "rebuffer s", -1), ("stall_events", "stall events", -1),
             ("any_stall", "sessions with a stall", -1), ("longest_stall_s", "longest stall s", -1),
             ("startup_s", "startup s", -1), ("switches", "switches", -1), ("smoothness", "smoothness penalty", -1),
             ("oscillations", "oscillations", -1), ("bitrate_mbps", "bitrate Mb/s", +1),
             ("p1203_o46", "P.1203 O46 MOS", +1), ("qoe_mu50", "QoE mu 50", +1), ("log_qoe", "log QoE", +1),
             ("qoe_sw2", "QoE, switch weight 2", +1), ("qoe_sw4", "QoE, switch weight 4", +1))


def _metric(r: dict[str, Any], name: str, key: str) -> float:
    m = r["m"][name]
    if key == "qoe_sw2":            # the faithful QoE with the smoothness penalty counted twice / four times
        return float(m["qoe"] - m["smoothness"])
    if key == "qoe_sw4":
        return float(m["qoe"] - 3.0 * m["smoothness"])
    return float(m.get(key, np.nan))      # P.1203 is missing where the standard model cannot run


def secondary_spots(rows: list[dict[str, Any]], tag: str) -> dict[str, Any]:
    """Pooled per-session comparison on every secondary metric against each competitor: Wilcoxon signed
    rank, BH over all metric x competitor tests. 'worse' = significantly worse; 'worse_ns' = worse mean."""
    tests = []
    for key, label, sign in SECONDARY:
        for c in V2.COMPETITORS:
            d = np.asarray([_metric(r, tag, key) - _metric(r, c, key) for r in rows])
            d = d[np.isfinite(d)]
            if not len(d):
                continue
            tests.append({"key": key, "label": label, "comp": c, "diff": float(d.mean()), "sign": sign,
                          "pw": V2._wilcoxon(d), "won": int((sign * d > 0).sum()), "lost": int((sign * d < 0).sum())})
    for t, pa in zip(tests, V2.bh(np.asarray([t["pw"] for t in tests])), strict=True):
        t["pw_adj"] = float(pa)
        good = t["sign"] * t["diff"]
        t["verdict"] = ("better" if good > 0 and pa < 0.05 else "worse" if good < 0 and pa < 0.05
                        else "worse_ns" if good < 0 else "tie")
    worse = [f"{t['label']} vs {t['comp']}: {t['diff']:+.3f} (p {t['pw_adj']:.2g})" for t in tests
             if t["verdict"] == "worse"]
    worse_ns = [f"{t['label']} vs {t['comp']}: {t['diff']:+.3f} (p {t['pw_adj']:.2g})" for t in tests
                if t["verdict"] == "worse_ns"]
    return {"tests": tests, "worse": worse, "worse_ns": worse_ns}


def secondary_table(rows: list[dict[str, Any]], tags: list[str]) -> list[str]:
    """Pooled means of the secondary metrics for every competitor and variant."""
    names = [*V2.COMPETITORS, *tags]
    lines = ["| metric | " + " | ".join(names) + " |", "|---|" + "---|" * len(names)]
    for key, label, _ in SECONDARY:
        lines.append(f"| {label} | " + " | ".join(f"{np.nanmean([_metric(r, n, key) for r in rows]):.3f}"
                                                  for n in names) + " |")
    return lines


_BANKS: dict[tuple[str, tuple[str, ...]], tuple[Any, Any]] = {}


def train_recordings(extra: list[str]) -> list[Trace]:
    """v1 TRAIN recordings plus, for cross-fitted development, recordings of already-scored parts."""
    scen, splits = V1.load_split()
    out = [t for s in scen for t in splits[s["key"]]["train"]]
    if "v1_val" in extra:
        out += [t for s in scen for t in splits[s["key"]]["val"]]
    if "v1_test" in extra:
        out += [t for s in scen for t in splits[s["key"]]["test"]]
    if "external" in extra:
        committed = json.loads((V2.OUT / "pool.json").read_text())
        _, recs = V2.external_pool()
        out += [t for k in committed["external_test"] for t in recs[k]]
    return out


def train_net(tag: str, t: dict[str, Any]) -> str:
    """One forecaster: {"seed", "epochs", "hidden", "onpolicy": net path or null, "extra": [parts]}."""
    from concurrent.futures import ProcessPoolExecutor
    extra = tuple(sorted(t.get("extra", [])))
    if t.get("windows"):              # the v2 recipe: the 240 s TRAIN windows (V2.cmd_dev), not whole recordings
        extra = ("train_windows",)
    key = (t.get("onpolicy") or "", extra)
    if key not in _BANKS:
        if t.get("windows"):
            scen, splits = V1.load_split()
            recs = [w for _, w in V1.suite_of(scen, splits, "train")]
        else:
            recs = train_recordings(list(extra))
        if key[0]:
            w = V1.workers()
            with ProcessPoolExecutor(w) as ex:
                parts = list(ex.map(V2._bank_part_onpolicy, [(recs[i::w], key[0]) for i in range(w)]))
            _BANKS[key] = (np.concatenate([p[0] for p in parts]).astype(np.float32),
                           np.concatenate([p[1] for p in parts]).astype(np.float32))
        else:
            _BANKS[key] = V1.real_bank(recs)
        print(f"[v3 dev] bank {key}: {len(recs)} recordings, {_BANKS[key][0].shape[0]} situations", flush=True)
    x, fut = _BANKS[key]
    return V1.train_forecaster(tag, x[:, :9], fut, int(t.get("seed", 0)), int(t.get("epochs", 12)),
                               int(t.get("hidden", 128)))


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
        if "train" in v:
            s["net"] = train_net(v["tag"], v["train"])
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
    eval_parts = spec.get("eval_parts", parts)
    ev_rows = [r for r in rows if r["part"] in eval_parts]
    ws = {tag: weak_spots(ev_rows, tag) for tag in spec.get("gate", list(specs))}
    lines += [f"\n## Weak-spot check per variant on {', '.join(eval_parts)} (n={len(ev_rows)}): mean AND "
              "per-session significance, every level; scenarios\n",
              "| variant | pooled QoE | easy | medium | hard | scenarios won | failed checks |", "|---|---|---|---|---|---|---|"]
    for tag, w in ws.items():
        q = w["qoe"]
        lines.append(f"| {tag} | {w['pooled_qoe']:.3f} | {q.get('easy', float('nan')):.3f} | "
                     f"{q.get('medium', float('nan')):.3f} | {q.get('hard', float('nan')):.3f} | "
                     f"{w['scenarios_won']}/{w['n_scen']} | {len(w['fails'])} |")
    sec = {tag: secondary_spots(ev_rows, tag) for tag in ws}
    lines += ["\n## Secondary metrics, pooled means (QoE with switch weight k counts the smoothness penalty k "
              "times)\n", *secondary_table(ev_rows, list(ws)),
              "\n## Secondary weak spots per variant (pooled Wilcoxon, BH over metrics x competitors)\n",
              "| variant | QoE fails | significantly worse | worse mean, not significant |", "|---|---|---|---|"]
    for tag, w in ws.items():
        lines.append(f"| {tag} | {len(w['fails'])} | {len(sec[tag]['worse'])} | {len(sec[tag]['worse_ns'])} |")
    for tag, w in ws.items():
        w["secondary"] = sec[tag]
        lines += [f"\n### {tag}: failed checks\n", *([f"* {f}" for f in w["fails"]] or ["* none"]),
                  *[f"* secondary, significantly worse: {f}" for f in sec[tag]["worse"]],
                  *[f"* secondary, worse mean (n.s.): {f}" for f in sec[tag]["worse_ns"]]]
    txt += "\n" + "\n".join(lines)
    out = OUT / "dev" / spec["name"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "rows.json").write_text(json.dumps({"rows": rows, "specs": specs, "weak_spots": ws}, indent=0))
    (out / "summary.md").write_text(txt + "\n")
    print(txt, flush=True)
    print(f"[v3 dev] done in {time.time() - t0:.0f}s", flush=True)


# --------------------------------------------------------------------------------------- diagnosis

def _diag_ep(args: tuple[dict[str, Any], Trace]) -> dict[str, Any]:
    """One session of the ML and of BOLA, segment by segment, with the ML's cell, PIT and median forecast."""
    import torch

    from abr.policy.riskctl2 import cell_of
    torch.set_num_threads(1)
    spec, tr = args
    cfg = Config()
    ml = policy("ml", spec)
    log: list[dict[str, Any]] = []
    orig = ml.decide

    def decide(state: Any) -> int:
        hist = [x for x in state.throughput_history_kbps if x > 0]
        rung = orig(state)
        if hist:
            from abr.policy.lookahead import causal_features
            feats, lvl = causal_features(hist, ml._rtts, ml._pred.use_rtt)
            table = ml._pred(feats, hist, lvl)
            spread = float(np.std(np.log(np.maximum(hist[-5:], 1.0) / lvl)))
            recent = any(ml.losses[-3:]) if ml.losses else False
            log.append({"cell": cell_of(lvl, spread, state.buffer_s, bool(recent)), "lvl": lvl,
                        "med4": float(np.exp(table[10][3]) * lvl), "q05_4": float(np.exp(table[3][3]) * lvl),
                        "buf": state.buffer_s})
        else:
            log.append({"cell": "start", "lvl": 0.0, "med4": 0.0, "q05_4": 0.0, "buf": state.buffer_s})
        return rung
    ml.decide = decide  # type: ignore[method-assign]
    s_ml = V2.simulate(ml, tr, cfg.ladder, V2.SimConfig(policy=cfg.policy))
    bola = V1.competitors()["bola"]
    s_b = V2.simulate(bola, tr, cfg.ladder, V2.SimConfig(policy=cfg.policy))
    from abr.eval.metrics import faithful_qoe
    return {"name": tr.name, "ml": list(s_ml.rungs), "bola": list(s_b.rungs), "ml_reb": list(s_ml.rebuffer_s),
            "bola_reb": list(s_b.rebuffer_s), "ml_dl": list(s_ml.download_s), "bola_dl": list(s_b.download_s),
            "log": log, "pit": list(ml.recal_pit), "qoe_ml": faithful_qoe(s_ml, 16.0).qoe,
            "qoe_bola": faithful_qoe(s_b, 16.0).qoe, "startup_ml": s_ml.startup_s, "startup_bola": s_b.startup_s}


def cmd_diag(spec_path: str) -> None:
    """Why the ML loses typical slow-link sessions to BOLA (development data only)."""
    from concurrent.futures import ProcessPoolExecutor
    spec = json.loads(Path(spec_path).read_text())
    suite, level, part = dev_pool()
    pick = [w for g, w in suite if g in spec["scenarios"]]
    with ProcessPoolExecutor(V1.workers()) as ex:
        res = list(ex.map(_diag_ep, [(spec["ml"], w) for w in pick]))
    lad = Config().ladder
    q = [b / 1000 for b in lad.bitrates_kbps]
    lines = [f"# Diagnosis {spec['name']}: ML vs BOLA on {', '.join(spec['scenarios'])} (n={len(res)})\n"]
    lose = [r for r in res if r["qoe_ml"] < r["qoe_bola"]]
    lines.append(f"ML below BOLA in {len(lose)}/{len(res)} sessions\n")
    for grp, rs in (("all", res), ("ML loses", lose)):
        n_seg = sum(len(r["ml"]) for r in rs)
        lower = sum(a < b for r in rs for a, b in zip(r["ml"], r["bola"], strict=True))
        higher = sum(a > b for r in rs for a, b in zip(r["ml"], r["bola"], strict=True))
        lines += [f"## {grp} ({len(rs)} sessions, {n_seg} segments)\n",
                  f"* ML rung lower than BOLA's at the same index: {lower / n_seg:.3f}; higher: {higher / n_seg:.3f}",
                  f"* mean bitrate ML {np.mean([q[x] for r in rs for x in r['ml']]):.3f}, "
                  f"BOLA {np.mean([q[x] for r in rs for x in r['bola']]):.3f} Mb/s",
                  f"* rebuffer s per session ML {np.mean([sum(r['ml_reb']) for r in rs]):.3f}, "
                  f"BOLA {np.mean([sum(r['bola_reb']) for r in rs]):.3f}; startup ML "
                  f"{np.mean([r['startup_ml'] for r in rs]):.2f}, BOLA {np.mean([r['startup_bola'] for r in rs]):.2f}",
                  f"* switches per session ML {np.mean([sum(a != b for a, b in zip(r['ml'], r['ml'][1:], strict=False)) for r in rs]):.2f}, "
                  f"BOLA {np.mean([sum(a != b for a, b in zip(r['bola'], r['bola'][1:], strict=False)) for r in rs]):.2f}",
                  f"* ML rung histogram {np.bincount([x for r in rs for x in r['ml']], minlength=8).tolist()}",
                  f"* BOLA rung histogram {np.bincount([x for r in rs for x in r['bola']], minlength=8).tolist()}"]
        stalls = [(r["log"][i], r["ml"][i]) for r in rs for i in range(len(r["ml"])) if r["ml_reb"][i] > 1e-6
                  and i < len(r["log"])]
        cells = Counter(c["cell"] for c, _ in stalls)
        lines.append(f"* ML stall segments {len(stalls)}: by cell {dict(cells)}, by rung "
                     f"{dict(Counter(int(x) for _, x in stalls))}, mean buffer before {np.mean([c['buf'] for c, _ in stalls]) if stalls else 0:.2f} s")
        bst = [(r["bola"][i]) for r in rs for i in range(len(r["bola"])) if r["bola_reb"][i] > 1e-6]
        lines.append(f"* BOLA stall segments {len(bst)}: by rung {dict(Counter(int(x) for x in bst))}")
        pits = [u for r in rs for u in r["pit"]]
        lines.append(f"* PIT of realised capacity under the raw forecast: mean {np.mean(pits):.3f}, "
                     f"share below 0.05 {np.mean(np.asarray(pits) < 0.05):.3f}, above 0.95 {np.mean(np.asarray(pits) > 0.95):.3f}")
        by_cell: dict[str, list[float]] = {}
        for r in rs:
            for i, c in enumerate(r["log"][1:len(r["pit"]) + 1]):
                by_cell.setdefault(c["cell"], []).append(r["pit"][i])
        lines.append("* mean PIT by cell: " + ", ".join(f"{k} {np.mean(v):.3f} (n={len(v)})" for k, v in by_cell.items()))
        dec = Counter(c["cell"] for r in rs for c in r["log"])
        lines.append(f"* ML decisions by cell: {dict(dec)}")
    for r in lose[:3]:
        lines += [f"\n### {r['name']}: QoE ML {r['qoe_ml']:.3f}, BOLA {r['qoe_bola']:.3f}\n",
                  "| i | cell | level kbps | median fc 4s | q05 fc 4s | buf | ML rung | ML dl s | ML reb | BOLA rung | BOLA dl s | BOLA reb |",
                  "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for i in range(min(len(r["ml"]), 60)):
            c = r["log"][i]
            lines.append(f"| {i} | {c['cell']} | {c['lvl']:.0f} | {c['med4']:.0f} | {c['q05_4']:.0f} | {c['buf']:.1f} | "
                         f"{r['ml'][i]} | {r['ml_dl'][i]:.2f} | {r['ml_reb'][i]:.2f} | {r['bola'][i]} | "
                         f"{r['bola_dl'][i]:.2f} | {r['bola_reb'][i]:.2f} |")
    out = OUT / "diag"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{spec['name']}.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:60]), flush=True)


def cmd_train(spec_path: str) -> None:
    """Train forecasters only (TRAIN windows of the 10 v1 scenarios, no development or test data):
    {"nets": [{"tag", "seed", "epochs", "hidden", "onpolicy"}]}; writes evidence/real10/v3/models.json."""
    spec = json.loads(Path(spec_path).read_text())
    t0 = time.time()
    out = OUT / "models.json"
    done = json.loads(out.read_text()) if out.exists() else {}
    for t in spec["nets"]:
        path = train_net(t["tag"], t)
        done[path] = {**t, "sha256": V1.sha256(path)}
        out.write_text(json.dumps(done, indent=1))
        print(f"[v3 train] {path} in {time.time() - t0:.0f}s", flush=True)


# --------------------------------------------------------------------------------------- final test

def cmd_test(lock_path: str) -> None:
    """Score the locked v3 ONCE on the fresh Irish 4G set: the ML, its other forecaster seeds, the
    ablations and the 7 competitors; every check of RULE.md is computed here and nothing else is run."""
    lock = json.loads(Path(lock_path).read_text())
    for path, digest in lock["sha256"].items():
        if V1.sha256(path) != digest:
            sys.exit(f"{path} does not match the committed digest; refusing to score")
    res = OUT / "test" / "rows.json"
    if res.exists():
        sys.exit("the v3 test has already been scored")
    t0 = time.time()
    ml = lock["ml_name"]
    seeds = dict(lock.get("seeds", {}))
    abl = dict(lock.get("ablations", {}))
    specs = {ml: lock["ml"], **seeds, **abl}
    suite, level = fresh_suite()
    print(f"[v3 test] {len(suite)} fresh windows, {len(specs)} controllers", flush=True)
    rows = [{**r, "level": level[r["group"]]} for r in V2.score(specs, suite)]
    txt, num = V2.report(rows, ml, [*seeds, *abl], "v3 TEST on the fresh Irish 4G set (scored once)")
    t_gate, gate = V2.gate_table(rows, [ml, *seeds])
    t_pair, pairs = V2.pair_tests(rows, lock.get("pairs", []))
    ws = {tag: weak_spots(rows, tag) for tag in [ml, *seeds]}
    sec = {tag: secondary_spots(rows, tag) for tag in [ml, *seeds]}
    lines = ["", t_gate, "", t_pair, "",
             "## Weak-spot check per seed: mean AND per-session significance against each of the 7, pooled and "
             "every level; per-scenario median; scenario means\n",
             "| controller | pooled QoE | easy | medium | hard | scenarios won | failed QoE checks | "
             "secondary significantly worse | secondary worse mean (n.s.) |", "|---|---|---|---|---|---|---|---|---|"]
    for tag, w in ws.items():
        q = w["qoe"]
        lines.append(f"| {tag} | {w['pooled_qoe']:.3f} | {q.get('easy', float('nan')):.3f} | "
                     f"{q.get('medium', float('nan')):.3f} | {q.get('hard', float('nan')):.3f} | "
                     f"{w['scenarios_won']}/{w['n_scen']} | {len(w['fails'])} | {len(sec[tag]['worse'])} | "
                     f"{len(sec[tag]['worse_ns'])} |")
    lines += ["\n## Secondary metrics, pooled means\n", *secondary_table(rows, [ml, *seeds, *abl])]
    for tag in ws:
        lines += [f"\n### {tag}: failed checks\n", *([f"* {f}" for f in ws[tag]["fails"]] or ["* none"]),
                  *[f"* secondary, significantly worse: {f}" for f in sec[tag]["worse"]],
                  *[f"* secondary, worse mean (n.s.): {f}" for f in sec[tag]["worse_ns"]]]
    streams = {"fresh, one client": [w for _, w in suite]}
    sres: dict[str, Any] = {}
    for name, sp in {ml: lock["ml"], **lock.get("stream_checks", {})}.items():
        sres[name], st = V2.stream_check(sp, streams)
        lines += [f"\n## Stall budget per client stream and per cell: {name}\n", st]
    txt += "\n" + "\n".join(lines)
    res.parent.mkdir(parents=True, exist_ok=True)
    res.write_text(json.dumps({"lock": lock, "rows": rows, "numbers": num, "gate": gate, "pairs": pairs,
                               "weak_spots": ws, "secondary": sec, "streams": sres,
                               "seconds": time.time() - t0}, indent=0))
    (OUT / "test" / "report.md").write_text(txt + "\n")
    print(txt, flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "inspect":
        cmd_inspect()
    elif cmd == "fresh":
        cmd_fresh()
    elif cmd == "dev":
        cmd_dev(sys.argv[2])
    elif cmd == "diag":
        cmd_diag(sys.argv[2])
    elif cmd == "train":
        cmd_train(sys.argv[2])
    elif cmd == "test":
        cmd_test(sys.argv[2])
    else:
        sys.exit(f"unknown command {cmd}")
