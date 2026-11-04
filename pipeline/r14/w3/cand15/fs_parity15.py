"""fs_replay parity vs sim15: for every decision k of the wrapped ML (F1 on) compare the PREDICTED replacement episode (n_rep, E[cov]; rcabr15.fs_replay from the
ML's own executed rungs + abandon refetches + the ABANDON_LOAD mirror) with the ACTUAL one in the sim15 request sequence (``sim15['seq']``: the requests before new
segment k that re-fetch an index already requested).  Burned rp13 windows only.
  python3 -I fs_parity15.py --windows precheck_slow [N] [--lv name]     (prints agreement; --json OUT writes the per-decision rows summary)
Actual n_rep(k) = number of replacement requests between new segment k-1 and new segment k;  actual E[cov] = rung of the latest request of index cov_pred at that moment
(reconstructed from the sequence, `last_dl` of sim15).  Agreement is reported over all decisions, over decisions with a predicted or an actual episode, over
decisions right after an abandonment (within 10 s of media time), and for E[cov].
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import candidate15 as C15  # noqa: E402

LVS = {"passive": {"f1": 1, "f1_price": 0}, "f1min": {"f1": 1},
       "f1_qc": {"f1": 1, "qc_s": 0.36},
       "f1_full": {"f1": 1, "credit": 1, "floor_s": 2.0, "tau": "P10eff", "qc_s": 0.36, "switch_weight": 0.75},
       "f1_full05": {"f1": 1, "credit": 0, "floor_s": 1.0, "tau": "P05eff", "qc_s": 0.36, "switch_weight": 1.5}}


def episodes(seq):
    """-> {k: (n_rep, first_replaced_idx or None)} for every NEW index k >= 1, and a list of last_dl snapshots {k: dict idx->rung before the burst}."""
    nmax, last_dl, out, snaps, cur = -1, {}, {}, {}, []
    for idx, rung in seq:
        if idx == nmax + 1:
            if nmax >= 0:
                out[idx] = (len(cur), cur[0] if cur else None)
            snaps[idx] = dict(last_dl) if not cur else snaps.get(idx, {})
            nmax = idx
            cur = []
        else:
            if not cur:
                snaps[nmax + 1] = dict(last_dl)
            cur.append(idx)
        last_dl[idx] = rung
    return out, snaps


def window_rows(tr, w_seed, lv):
    s = R.ml_session(tr, w_seed, lv)
    c = R.cand15(w_seed, lv)
    ep, snaps = episodes(s.sim15["seq"])
    rows = []
    for d in c.policy.log:
        k = d["k"]
        if k not in ep:
            continue
        n_act, first_act = ep[k]
        snap = snaps.get(k, {})
        e_act = snap.get(d["cov"])
        rows.append({"k": k, "pred": d["n_rep"], "act": n_act, "cov_pred": d["cov"], "cov_act": first_act, "ecov_pred": d["rb"], "ecov_act": e_act,
                     "in_ab": d["in_abandon"], "buffer": d["buffer_s"], "rung": d["rung"], "last": d["last"]})
    return rows, int(s.abandons)


def summarize(rows):
    n = len(rows)
    ok = sum(r["pred"] == r["act"] for r in rows)
    ep = [r for r in rows if r["pred"] or r["act"]]
    ok_ep = sum(r["pred"] == r["act"] for r in ep)
    ab = [r for r in rows if r["in_ab"] or r.get("after_ab")]
    ok_cov = [r for r in ep if (r["act"] and r["pred"])]
    cov_ok = sum(r["cov_pred"] == r["cov_act"] for r in ok_cov)
    ec = [r for r in rows if r["ecov_pred"] is not None and r["ecov_act"] is not None]
    ec_ok = sum(r["ecov_pred"] == r["ecov_act"] for r in ec)
    return {"decisions": n, "n_rep_agree": ok, "n_rep_agree_frac": ok / max(n, 1), "decisions_with_episode": len(ep), "episode_agree": ok_ep,
            "episode_agree_frac": ok_ep / max(len(ep), 1), "cov_agree_when_both": f"{cov_ok}/{len(ok_cov)}", "ecov_agree": f"{ec_ok}/{len(ec)}",
            "ecov_agree_frac": ec_ok / max(len(ec), 1), "predicted_episodes": sum(1 for r in rows if r["pred"]), "actual_episodes": sum(1 for r in rows if r["act"]),
            "false_pos": sum(1 for r in rows if r["pred"] and not r["act"]), "false_neg": sum(1 for r in rows if r["act"] and not r["pred"]),
            "wrong_len": sum(1 for r in rows if r["pred"] and r["act"] and r["pred"] != r["act"]), "in_mirror_state": len(ab)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", default="precheck_slow")
    ap.add_argument("--n", type=int, default=60)
    ap.add_argument("--lv", default="f1_full")
    ap.add_argument("--frac", type=float, default=None)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    if a.frac is not None:
        C15.AB_FRAC = a.frac
    R.init()
    mk = S.loader()
    if a.set == "precheck_slow":
        pos = sorted(json.load(open(HERE.parent / "browser14" / "results" / "precheck240_slow.json")))[:a.n]
        wins = [("rp13", p, p % 5) for p in pos]
    else:                                                                    # fit set: screen.json slow rp13 windows NOT in the precheck list
        pre = set(json.load(open(HERE.parent / "browser14" / "results" / "precheck240_slow.json")))
        ws = [w for w in json.loads(S.LIST.read_text())["windows"] if w["stratum"] == "slow" and w["set"] == "rp13" and w["pos"] not in pre][:a.n]
        wins = [(w["set"], w["pos"], w["seed"]) for w in ws]
    lv = LVS[a.lv]
    allrows, nab, nwin = [], 0, 0
    for st, p, sd in wins:
        tr = mk(st, p)
        rows, ab = window_rows(tr, sd, lv)
        for r in rows:
            r["win"] = p
        allrows += rows
        nab += ab
        nwin += 1
    summ = summarize(allrows)
    summ.update({"windows": nwin, "abandons_in_sessions": nab, "lv": a.lv, "ab_frac": C15.AB_FRAC, "set": a.set})
    print(json.dumps(summ))
    if a.json:
        Path(a.json).write_text(json.dumps({"summary": summ, "mismatch": [r for r in allrows if r["pred"] != r["act"]][:200]}, indent=1))


if __name__ == "__main__":
    main()
