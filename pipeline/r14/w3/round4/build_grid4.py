"""Write round4/grid.json: variants as deltas from k3 (= h2 + low_dl_ratio 1.0 + stall_price 0)."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R1, R2, R3 = (HERE.parent / f"round{i}" for i in (1, 2, 3))
sys.path.insert(0, str(R1))
import r1common as C  # noqa: E402

LAM = 4 * 0.09441
DEFS = [
    ("m1", {"overrides": {"low_dl_ratio": 1.5}}, "low-rung cap ratio 1.0 -> 1.5 (k3 vs h2: hard VMAF vs Fugu -3.5 -> -1.4)"),
    ("m2", {"overrides": {"low_dl_ratio": 2.0}}, "cap ratio 2.0"),
    ("m3", {"overrides": {"low_kbps": 0.0}}, "cap off (low_kbps 0)"),
    ("m4", {"overrides": {"low_dl_ratio": 2.0}, "lam": 2 * LAM}, "m2 + lam x2 relative to k3"),
    ("m5", {"overrides": {"low_kbps": 0.0}, "lam": 2 * LAM}, "m3 + lam x2"),
    ("m6", {"overrides": {"low_dl_ratio": 2.0, "stall_weight": 9.0}}, "m2 + stall_weight 9"),
    ("m7", {"overrides": {"low_dl_ratio": 2.0}, "startup": "dp4"}, "m2 with the startup-buffer floor 6 -> 4 s (dp4), aimed at slow-window startup"),
]


CHECKS = [
    ("c_dp0", {"startup": "dp0"}, "k3 with the startup fill scored at the true buffer (dp0)"),
    ("c_thr", {"thr_scale": 1.0}, "k3 with the abandonment trigger's thr_scale 1.0 instead of 1.5"),
]


DEFS2 = [
    ("n1", {"startup": "dp0"}, "k3 + dp0 (startup fill scored at the true buffer): lever check v2 hard startup 4.04 -> 3.24 s, wins vs dash.js on both strata; hard VMAF -0.18 vs k3"),
    ("n2", {"overrides": {"low_dl_ratio": 2.0}, "startup": "dp0"}, "m2 (cap ratio 2.0, +1.2 hard VMAF vs k3) + dp0 (to win back m2's startup/rebuffer cost)"),
    ("n3", {"overrides": {"low_dl_ratio": 2.0, "stall_weight": 18.0}, "startup": "dp0"}, "m2 + dp0 + stall_weight 18 (coordinator's list; rebuffer-safer end)"),
    ("n4", {"overrides": {"low_dl_ratio": 1.5}, "startup": "dp0"}, "ADDED by the worker: m1 (cap ratio 1.5) + dp0; m1 had the smaller startup cost of the cap levers"),
    ("n5", {"overrides": {"low_dl_ratio": 2.0}, "lam": 2 * LAM, "startup": "dp0"}, "ADDED by the worker: m2 + dp0 + lam x2 (= m4 + dp0), to keep VMAF if dp0 costs it"),
]


def canon(o) -> str:
    return json.dumps(o, sort_keys=True, separators=(",", ":"))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def k3() -> dict:
    return next(v for v in json.loads((R3 / "grid.json").read_text())["variants"] if v["id"] == "k3")


def build(ids: list[str] | None = None) -> list[dict]:
    b = k3()
    out = []
    for vid, delta, why in DEFS + CHECKS + DEFS2:
        if ids and vid not in ids:
            continue
        ov = {**b["overrides"], **delta.get("overrides", {})}
        if "thr_scale" in delta:
            ov["thr_scale"] = delta["thr_scale"]
        var = {**b["variant"], "lam": delta.get("lam", b["variant"]["lam"])}
        if "startup" in delta:
            var["startup"] = delta["startup"]
        seeds = {}
        for s in range(5):
            spec = C.ml_specs(ov, seeds=(s,))[f"ml_s{s}"]
            spec["stall_price"] = spec["stall_price"] * b["price_scale"]
            seeds[f"ml_s{s}"] = spec
        out.append({"id": vid, "why": why, "delta_from_k3": delta, "overrides": ov, "price_scale": b["price_scale"], "variant": var, "specs": seeds,
                    "sha256": hashlib.sha256(canon({"variant": var, "specs": seeds}).encode()).hexdigest()})
    return out


def main() -> None:
    variants = build(["n1", "n2", "n3", "n4", "n5"])
    smp = json.loads(C.SAMPLE.read_text())
    g = {
        "round": "R14 W3 round 4 (v2), Step B grid (development only; dev-train = EVEN positions). Supersedes the unlogged grid.json (sha 4e623e9e).",
        "base": "k3 of round3/grid.json = h2 (g8 + lam x4) + low_dl_ratio 1.0 + stall_price 0; every variant is a delta from k3; nets unchanged",
        "reference": {"id": "k3", "sha256": k3()["sha256"], "note": "rows reused from round3/runs (k3_s0..s4.jsonl.gz)"},
        "variants": variants,
        "lever_checks": "check/CHECK.md (m1,m2,m3,m7 vs k3) and check/CHECK_v2.md (dp0 and thr vs k3 and m2); seed 0, 150 hard windows (startup also on the 150 'all' windows)",
        "dropped_after_lever_check": {
            "thr_scale 1.0 (all combinations with it)": "no effect on startup (identical to k3 in both strata), hard VMAF -0.15 vs k3 [-0.24,-0.08], hard rebuffer point estimates not better than k3",
            "m7 x dp0": "m7 is the dp4 startup floor; dp0 replaces the same fix, the combination is undefined",
            "m7, m3, m1, m2 alone, m4, m5, m6": "not carried: m1/m2/m3/m7 alone made hard rebuffer vs dashjs_bola a LOSS and startup worse than k3; dp0 versions are in n1-n5"},
        "sample": {"file": "../round1/devtrain_sample.json", "sha256": sha(C.SAMPLE), "note": "unchanged from rounds 1-3"},
        "arms": {"comparators": ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"], "descriptive_only": ["released_bba", "released_mpc"],
                 "reused_rows": "dash.js and g8: round1/runs; h2: round2/runs; k3: round3/runs; released_*: released_l14/rows"},
        "stages": {"1": "variants x seed 0 x 300 windows, 3 workers nice 19", "2": "the selected variant on seeds 1-4 (k3 reused); 5-seed means",
                   "reported_not_scored": "rebuffer_ratio and startup_s vs all 6 arms per stratum (gate tables in grid_analyze4.py)"},
        "target": "hard/released_fugu/vmaf_mean (-1.42 for k3 on 5 seeds) without losing any other scored cell; startup not worse than k3's (hard 3.99 s)",
        "selection_rule": json.loads((R3 / "grid.json").read_text())["selection_rule"].replace("h2 is the reference", "k3 is the reference").replace("h2 seeds 1-4", "k3 seeds 1-4"),
        "code_sha256": {f: sha(HERE / f) for f in ("build_grid4.py", "grid_run4.py", "grid_analyze4.py", "r4common.py", "lever_check4.py", "lever_check_v2.py")},
        "round3_code_sha256": {f: sha(R3 / f) for f in ("r3common.py", "variants3.py", "grid_analyze3.py")},
        "round2_code_sha256": {f: sha(R2 / f) for f in ("grid_analyze2.py",)},
        "round1_code_sha256": {f: sha(R1 / f) for f in ("r1common.py", "variants.py")},
        "status": "NOT RUN: awaiting LEDGER line",
    }
    (HERE / "grid_v2.json").write_text(json.dumps(g, indent=1))
    print({v["id"]: v["sha256"][:12] for v in variants})


if __name__ == "__main__":
    main()
