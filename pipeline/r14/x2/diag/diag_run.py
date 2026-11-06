"""DIAG R15 runs (LEDGER_X2.md section DIAG; descriptive).  cand15/lists/d300.json, instance i mod 5, K76, R15-0 (env R15_FC_DIR / R15_RQ_MAP = progF/lc/models/r150).
  n3c       N3c kappa 5.59 (cand15/variants15_s2.json) through the X2 harness, every decision labelled with the N3-extended oracle (D3):
            Jt_on = the cell's search on the TRUE future with the first step's fastSwitch on, Jt_off = the same with it off, swdb = switch_db (dB) per rung;
            oracle value of rung r = max(Jt_on, Jt_off)[r] - kappa * swdb[r]  (Jt_on only while not playing).  Must reproduce W3's rows (copies).
  clv_n3c   the same cell with every scenario replaced by the true future (progF blend:1 world; D2)
  clv_pick  the pick (no N3 / kappa) the same way (D2 reference)
Rows (v2 layout, scored inline by fcabr InlineScorer = V4 + switch/rung-mix split) -> x2/diag/rows/<mode>.s<k>of<n>.jsonl; decision records (n3c) -> x2/diag/dec/
  R15_PLAN_K=76 R15_FC_DIR=... R15_RQ_MAP=... R15_SELNPZ=... python3 -I diag_run.py MODE K/N"""
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
X2 = HERE.parent
W3 = X2.parent / "w3"
sys.path[:0] = [str(X2)]
sys.path.insert(0, os.environ.get("FCABR_PATH", "/home/user/fc-abr-w6/pipeline/r14/fcabr"))
import harness as H  # noqa: E402

N3C = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk5.59"


def main():
    mode = sys.argv[1]
    k, n = map(int, sys.argv[2].split("/"))
    assert os.environ.get("R15_PLAN_K") == "76" and "r150" in os.environ.get("R15_FC_DIR", "")
    H.init()
    S, R, FB = H.S, H.R, H.FB
    lv_n3c = {v["name"]: v["levers"] for v in json.loads((W3 / "cand15" / "variants15_s2.json").read_text())["variants"]}[N3C]
    lv = dict(H._LV) if mode == "clv_pick" else lv_n3c
    key = f"diag_{mode}"
    S.VARIANTS[key] = lv
    from fcabr.pipeline.scoring import InlineScorer
    sc = InlineScorer(W3)
    dec = {}

    def post(rec, traces, St, St_t, tr, probe):
        srch = probe.srch
        rec["fs"] = bool(srch.last.get("fs", True)) if srch.last else True
        if getattr(srch, "fs_action", False) and St.playing:
            srch._first_fs = False
            try:
                rec["Jt_off"] = np.asarray(srch.values_on([tr], St_t), float)[0]
            finally:
                srch._first_fs = True
        else:
            rec["Jt_off"] = np.full(8, -np.inf)
        rec["swdb"] = np.asarray(srch.switch_db(St_t), float) if (srch.swk and St.ptr > 0) else np.zeros(8)
        rec["swk"] = float(srch.swk)

    def ml_session(w_, seed, lv_, o=None):
        c, pr = H.probe_for(seed, lv)
        if mode.startswith("clv"):
            c.policy.set_f0(FB.BlendWorld(w_, "blend:1", pr.srch.K))
        pr.post = post if mode == "n3c" else None
        try:
            recs, s = H.run(w_, seed, "pick", label=(mode == "n3c"), lv=lv)
        finally:
            pr.post = None
            c.policy._dbg = None
        dec["recs"] = recs
        return s
    R.ml_session = ml_session
    mk = S.loader()
    wins = [w for w in json.loads((W3 / "cand15" / "lists" / "d300.json").read_text())["windows"] if w["i"] % n == k]
    (HERE / "rows").mkdir(exist_ok=True); (HERE / "dec").mkdir(exist_ok=True)
    f = HERE / "rows" / f"{mode}.s{k}of{n}.jsonl"
    done = {json.loads(l)["i"] for l in f.read_text().splitlines() if l.strip()} if f.exists() else set()
    D = {c: [] for c in ("win", "k", "t", "buf", "last", "playing", "r", "fs", "Jt_on", "Jt_off", "swdb", "swk")}
    for w in wins:
        if w["i"] in done:
            continue
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"]
        t1 = time.perf_counter()
        m, alt, st = S.play_one_v2(tr, key, w["i"] % 5)
        row = sc.finalize({"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": key, "v": 2, "m": m, "alt": alt, "st": st,
                           "secs": round(time.perf_counter() - t1, 3)})
        with f.open("a") as fh:
            fh.write(json.dumps(row) + "\n")
        if mode == "n3c":
            for r in dec["recs"]:
                D["win"].append(w["i"]); D["k"].append(r["k"]); D["t"].append(r.get("t", np.nan)); D["buf"].append(r["buf"]); D["last"].append(r["last"])
                D["playing"].append(r["playing"]); D["r"].append(r["r"]); D["fs"].append(r["fs"]); D["Jt_on"].append(r["Jt"]); D["Jt_off"].append(r["Jt_off"])
                D["swdb"].append(r["swdb"]); D["swk"].append(r["swk"])
    sc.close()
    if mode == "n3c" and D["win"]:
        np.savez_compressed(HERE / "dec" / f"n3c.s{k}of{n}.{int(time.time())}.npz", **{c: np.asarray(v) for c, v in D.items()})
    print("DONE", mode, k, n, flush=True)


if __name__ == "__main__":
    main()
