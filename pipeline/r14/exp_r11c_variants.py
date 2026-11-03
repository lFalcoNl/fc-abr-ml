#!/usr/bin/env python3
"""R14F-dev-2: r11c rule/planner variants against the R14 pool on development data (rp9's D1 windows; confirmation on trainsel).

    cd abr_v2 && python3 ../pipeline/r14/exp_r11c_variants.py play  [--split rp9|trainsel] [--n 1500] [--workers 3] [--dry]
    cd abr_v2 && python3 ../pipeline/r14/exp_r11c_variants.py score [--split rp9]

Variants (each applied to all 5 r11c seeds; everything else as r11c):
  v_thr20   abandon11 thr_scale 2.0 instead of 1.5 (fewer trigger fires: the false-alarm lever of rp13risk-1)
  v_pers2   abandon11 persist 2 instead of 1 (two consecutive positive checks before an abandonment)
  v_sw32    planner stall_weight / stall_weight_after 32 instead of 24 (a more stall-averse planner)
  v_sp15    each seed's stall_price x 1.5 (the planner's price of a classified stall)
Comparator rows: the R14 pool as played in D1 (results_from_findings/full/arms_rows.tgz: a1_<six>, a1_ttp_mpc, cons_<three>)
on the same rp9 windows (even positions 0..2998, first 1500); r11c's own D1 rows (ml_s0..4) are the reference.
Scoring: the R14 primary design (DRAFT, as in claim14 / T3): superiority on qoe_lin and the 5 stall metrics vs the seven
comparators, NON-INFERIORITY on the stall metrics vs the three stall-conservative comparators (margins NI_STALL), NI on
startup/bitrate/ssim vs all; units = 5-seed mean and each seed; common.clustered_bootstrap, alpha 0.05, seed 14050.
The acceptance rule is the LEDGER R14F-dev-2 hypothesis line (committed before the run) and is printed by ``score``.
Rows: results_r11c_variants/<split>/<arm>.jsonl (resumable). Development data only; nothing sealed is read.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import tarfile
from pathlib import Path
from typing import Any

os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
REPO = Path(os.environ.get("FCABR_REPO") or HERE.parent.parent)
for p in (REPO / "pipeline", REPO / "abr_v2" / "src", HERE):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
os.environ.setdefault("FINDINGS_REPO", str(REPO))
import from_findings14 as ff  # noqa: E402

OUT = HERE / "results_r11c_variants"
D1 = HERE / "results_from_findings" / "full" / "arms_rows.tgz"
COMPS = ("a1_fugu", "a1_bba", "a1_mpc", "a1_robustmpc", "a1_bola", "a1_pensieve_puffer", "a1_ttp_mpc",
         "cons_robustmpc_h8", "cons_mpc_h8", "cons_bola_bt12")
CONS = ("cons_robustmpc_h8", "cons_mpc_h8", "cons_bola_bt12")
SUP = ("qoe_lin", "rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled")
STALL = SUP[1:]
NI = {"startup_s": (0.10, 0.25), "bitrate_mbps": (0.02, 0.0), "ssim_db": (0.0, 0.2)}
NI_STALL = {"rebuffer_s": 0.02, "rebuffer_ratio": 0.0001, "stall_count": 0.01, "longest_stall_s": 0.02, "stalled": 0.005}
HIGHER = {"qoe_lin", "bitrate_mbps", "ssim_db"}
ALPHA, SEED = 0.05, 14050
VARIANTS = ("v_thr20", "v_pers2", "v_sw32", "v_sp15")


def variant_specs(name: str) -> dict[str, Any]:
    import cand13
    base = cand13.specs("r11c")
    out = {}
    for k, v in base.items():
        v = json.loads(json.dumps(v))
        rule, args = v["abandon"]
        args = list(args)
        if name == "v_thr20":
            args[0] = 2.0
        elif name == "v_pers2":
            args[6] = 2
        elif name == "v_sw32":
            v["stall_weight"] = 32.0
            v["stall_weight_after"] = 32.0
        elif name == "v_sp15":
            v["stall_price"] = float(v["stall_price"]) * 1.5
        elif name != "r11c":
            raise SystemExit(f"unknown variant {name}")
        v["abandon"] = (rule, tuple(args))
        out[f"{name}_s{k[-1]}"] = {"spec": v, "rule": "own"}
    return out


def positions(split: str, n: int) -> list[int]:
    return list(range(0, 3000, 2))[:n] if split == "rp9" else list(range(n))


def cmd_play(a: argparse.Namespace) -> None:
    arms: dict[str, dict[str, Any]] = {}
    for v in (VARIANTS if not a.dry else VARIANTS[:1]):
        arms.update(variant_specs(v))
    if a.split != "rp9":                       # the reference and the comparators are not in D1 for this split
        arms.update(variant_specs("r11c"))
        arms.update({k: v for k, v in ff.arms_def(0).items() if k in COMPS})
    pos = positions(a.split, 5 if a.dry else a.n)
    out = OUT / (a.split + ("_dry" if a.dry else ""))
    secs = ff.play_arms(a.split, pos, arms, out, a.workers, variants=False)
    print(json.dumps({"split": a.split, "n": len(pos), "arms": len(arms), "sec_per_window_per_arm": secs}, indent=1))


def _rows(split: str) -> dict[str, dict[int, dict[str, float]]]:
    """arm -> {window index: metrics}; D1's comparator and r11c rows for rp9, this experiment's rows for the rest."""
    R: dict[str, dict[int, dict[str, float]]] = {}

    def add(label: str, text: str) -> None:
        R.setdefault(label, {})
        for x in text.splitlines():
            if x.strip():
                r = json.loads(x)
                R[label][r["i"]] = {**r["m"], "_name": r["name"]}
    if split == "rp9":
        with tarfile.open(D1) as tf:
            for m in tf.getmembers():
                lab = Path(m.name).stem
                if m.name.endswith(".jsonl") and (lab in COMPS or lab.startswith("ml_s")):
                    add("r11c_s" + lab[-1] if lab.startswith("ml_s") else lab, tf.extractfile(m).read().decode())
    for p in sorted((OUT / split).glob("*.jsonl")):
        add(p.stem, p.read_text())
    return R


def cmd_score(a: argparse.Namespace) -> None:
    import numpy as np
    from common import clustered_bootstrap, recording_of
    R = _rows(a.split)
    idx = sorted(set.intersection(*(set(R[k]) for k in R if k.startswith("r11c_s") or k in COMPS)))
    names = [R["r11c_s0"][i]["_name"] for i in idx]
    cl = [recording_of(n) for n in names]
    cands = ["r11c"] + [v for v in VARIANTS if all(f"{v}_s{k}" in R for k in range(5))]
    res: dict[str, Any] = {"split": a.split, "n": len(idx), "candidates": {}}

    def unit_arrays(cand: str) -> dict[str, dict[str, np.ndarray]]:
        per = {f"s{k}": {m: np.array([R[f"{cand}_s{k}"][i][m] for i in idx]) for m in SUP + tuple(NI)} for k in range(5)}
        per["mean"] = {m: np.mean([per[f"s{k}"][m] for k in range(5)], axis=0) for m in SUP + tuple(NI)}
        return per

    def test(x: np.ndarray, y: np.ndarray, m: str, comp: str) -> dict[str, Any]:
        d = (x - y) if m in HIGHER else (y - x)
        if m in NI:
            margin = max(NI[m][0] * abs(y.mean()), NI[m][1])
        elif comp in CONS and m in STALL:
            margin = NI_STALL[m]
        else:
            margin = 0.0
        t = clustered_bootstrap(d, cl, margin, ALPHA, SEED)
        p = t.p_ni if margin > 0 else t.p_sup
        se = (t.ci_high - t.ci_low) / 3.29 if t.ci_high > t.ci_low else float("nan")
        return {"kind": "NI" if margin > 0 else "sup", "diff": float(d.mean()), "margin": margin, "p": float(p),
                "z": float(d.mean() / se) if se == se and se > 0 else float("nan"),
                "pass": bool(p < ALPHA and d.mean() > -margin)}
    comp_arr = {c: {m: np.array([R[c][i][m] for i in idx]) for m in SUP + tuple(NI)} for c in COMPS}
    for cand in cands:
        U = unit_arrays(cand)
        out: dict[str, Any] = {"units": {}, "abandons": {}}
        for u, arr in U.items():
            out["units"][u] = {c: {m: test(arr[m], comp_arr[c][m], m, c) for m in SUP + tuple(NI)} for c in COMPS}
        ab = [np.mean([R[f"{cand}_s{k}"][i].get("abandons", 0.0) for i in idx]) for k in range(5)]
        out["abandons"] = {"per_seed": [float(x) for x in ab], "mean": float(np.mean(ab))}
        out["passed"] = sum(t["pass"] for u in out["units"].values() for c in u.values() for t in c.values())
        out["of"] = sum(len(c) for u in out["units"].values() for c in u.values())
        res["candidates"][cand] = out
    ref = res["candidates"]["r11c"]

    def zfam(cand: str, comp: str, ms: tuple[str, ...], unit: str = "mean") -> float:
        return float(np.nanmean([res["candidates"][cand]["units"][unit][comp][m]["z"] for m in ms]))
    verdicts = {}
    for cand in cands[1:]:
        c = res["candidates"][cand]
        lost = [(u, comp, m) for u in c["units"] for comp in COMPS for m in SUP + tuple(NI)
                if ref["units"][u][comp][m]["pass"] and not c["units"][u][comp][m]["pass"]]
        dz_cons = zfam(cand, "cons_robustmpc_h8", STALL) - zfam("r11c", "cons_robustmpc_h8", STALL)
        dz_qoe = zfam(cand, "a1_ttp_mpc", ("qoe_lin",)) - zfam("r11c", "a1_ttp_mpc", ("qoe_lin",))
        ab_ok = c["abandons"]["mean"] <= 1.10 * ref["abandons"]["mean"]
        verdicts[cand] = {"A1_no_test_lost": not lost, "lost": lost[:20], "A2_dz_stall_vs_cons_robustmpc_h8": dz_cons,
                          "A2_dz_qoe_vs_ttp_mpc": dz_qoe, "A2": bool(dz_cons >= 0.5 and dz_qoe >= -0.25),
                          "A3_abandons_ok": ab_ok, "passed": c["passed"], "of": c["of"],
                          "ACCEPT_on_this_split": bool(not lost and dz_cons >= 0.5 and dz_qoe >= -0.25 and ab_ok)}
    res["verdicts"] = verdicts
    (OUT / f"score_{a.split}.json").write_text(json.dumps(res, indent=1))
    print(f"[score {a.split}] n={len(idx)} windows; r11c passed {ref['passed']} of {ref['of']}; abandons {ref['abandons']['mean']:.3f}")
    for cand, v in verdicts.items():
        print(f"  {cand:9s} passed {v['passed']}/{v['of']}  lost {len(v['lost'])}  dz_stall(cons_rmpc) {v['A2_dz_stall_vs_cons_robustmpc_h8']:+.2f}"
              f"  dz_qoe(ttp) {v['A2_dz_qoe_vs_ttp_mpc']:+.2f}  abandons {res['candidates'][cand]['abandons']['mean']:.3f}"
              f"  -> {'ACCEPT on ' + a.split + ' (confirm on the other split)' if v['ACCEPT_on_this_split'] else 'REJECT'}")
    print("rule: A1 no R14 primary test lost (any unit, any comparator); A2 mean z of the 5 stall tests vs cons_robustmpc_h8 up by >= 0.5 "
          "and QoE z vs ttp_mpc down by at most 0.25 (5-seed mean unit); A3 abandons/window <= 1.10 x r11c; A4 then confirm A1 on trainsel.")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["play", "score"])
    ap.add_argument("--split", default="rp9")
    ap.add_argument("--n", type=int, default=1500)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    (cmd_play if a.cmd == "play" else cmd_score)(a)


if __name__ == "__main__":
    main()
