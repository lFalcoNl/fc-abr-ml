"""Write round3/grid.json: variants as deltas from h2 (= g8 + lam x4), per-seed full specs, sha256s, sample, selection rule."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R1, R2 = HERE.parent / "round1", HERE.parent / "round2"
sys.path.insert(0, str(R1))
import r1common as C  # noqa: E402

LAM2 = 4 * 0.09441
AD = {"a": 2.0, "T0": 3000.0}
# id, delta from h2, why
DEFS = [
    ("k2", {"price_scale": 0.0}, "stall_price 0: price blocked 11-16% of the below-comparator decisions (g8 had x0.5)"),
    ("k3", {"overrides": {"low_dl_ratio": 1.0}, "price_scale": 0.0}, "low_dl_ratio 1.0 + stall_price 0: the slow-link plateau (cap 45%/25% of the buffer 12-20 s blocks) plus the price"),
    ("k5", {"adaptive": AD}, "regime-adaptive VMAF weight: lam_eff = lam*(1+2*clip((3000-thr_est)/3000,0,1)), thr_est = median capacity forecast of the next segment"),
    ("k6", {"adaptive": AD, "price_scale": 0.0}, "k5 + stall_price 0"),
]


def canon(o) -> str:
    return json.dumps(o, sort_keys=True, separators=(",", ":"))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def build() -> list[dict]:
    g2 = json.loads((R2 / "grid.json").read_text())
    h2 = next(v for v in g2["variants"] if v["id"] == "h2")
    out = []
    for vid, delta, why in DEFS:
        ov = {**h2["overrides"], **delta.get("overrides", {})}
        ps = delta.get("price_scale", h2["price_scale"])
        var = {**h2["variant"], "lam": delta.get("lam", h2["variant"]["lam"])}
        if "adaptive" in delta:
            var["adaptive"] = delta["adaptive"]
        seeds = {}
        for s in range(5):
            spec = C.ml_specs(ov, seeds=(s,))[f"ml_s{s}"]
            spec["stall_price"] = spec["stall_price"] * ps
            seeds[f"ml_s{s}"] = spec
        out.append({"id": vid, "why": why, "delta_from_h2": delta, "overrides": ov, "price_scale": ps, "variant": var, "specs": seeds,
                    "sha256": hashlib.sha256(canon({"variant": var, "specs": seeds}).encode()).hexdigest()})
    return out


def main() -> None:
    g2 = json.loads((R2 / "grid.json").read_text())
    h2 = next(v for v in g2["variants"] if v["id"] == "h2")
    variants = build()
    smp = json.loads(C.SAMPLE.read_text())
    g = {
        "round": "R14 W3 round 3, Step B grid (development only; dev-train = EVEN positions)",
        "base": "h2 of round2/grid.json = g8 + lam x4 (lam 0.37764); every variant is a delta from h2; nets unchanged",
        "reference": {"id": "h2", "sha256": h2["sha256"], "note": "rows reused from round2/runs (h2_s0..s4.jsonl.gz)"},
        "variants": variants,
        "dropped_after_lever_check": {"k1 (stall_weight 6)": "hard VMAF -0.29 vs h2 [-0.44,-0.16], rebuffer vs robustmpc +1.1e-4 higher than h2", "k4 (lam x8)": "hard VMAF +0.02 vs h2 [-0.10,0.15] < 0.3", "k7 (stall_weight 6 + lam x8)": "composed of the two dropped levers"},
        "lever_check": "see check/CHECK.md: k1, k2, k4 replayed on the 150 hard windows, seed 0, before this grid was written",
        "sample": {"file": "../round1/devtrain_sample.json", "sha256": sha(C.SAMPLE), "note": "unchanged from rounds 1-2"},
        "arms": {"comparators": ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"], "descriptive_only": ["released_bba", "released_mpc"],
                 "reused_rows": "dash.js and g8: round1/runs; h2: round2/runs; released_*: released_l14/rows"},
        "stages": {"1": "the variants x seed 0 x 300 windows (est. 7 x 300 x 1.4 s = ~2900 CPU-s, 3 workers nice 19)",
                   "2": "the selected variant on seeds 1-4 (h2 reused); 5-seed means"},
        "target": "hard/released_fugu/vmaf_mean (-3.52 for h2 on 5 seeds) without losing hard rebuffer vs released_robustmpc / dash.js or any other scored cell",
        "selection_rule": json.loads((R2 / "grid.json").read_text())["selection_rule"].replace("Pool = the 8 new variants (g8 is the reference", "Pool = the new variants of this grid (h2 is the reference").replace("plus g8 seeds 1-4 (reused)", "plus h2 seeds 1-4 (reused)"),
        "code_sha256": {f: sha(HERE / f) for f in ("build_grid3.py", "grid_run3.py", "grid_analyze3.py", "variants3.py", "r3common.py", "lever_check.py")},
        "round2_code_sha256": {f: sha(R2 / f) for f in ("grid_analyze2.py", "grid_run2.py")},
        "round1_code_sha256": {f: sha(R1 / f) for f in ("r1common.py", "variants.py")},
        "status": "NOT RUN: awaiting LEDGER line",
    }
    (HERE / "grid.json").write_text(json.dumps(g, indent=1))
    print({v["id"]: v["sha256"][:12] for v in variants})


if __name__ == "__main__":
    main()
