"""DIAG R15 analysis (LEDGER_X2.md section DIAG; descriptive, selects nothing) -> x2/diag/DIAG_R15.md + diag.json.
  python3 -I diag_analyze.py"""
import glob
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
W3 = HERE.parents[1] / "w3"
RUNS = W3 / "cand15" / "runs"
N3C = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2_fs_swk5.59"
MET = [("yin", "yin_qoe_bitrate", 1), ("vmaf", "vmaf_mean", 1), ("reb", "rebuffer_ratio", -1), ("swp", "ssim_db_switch_part", -1)]
R1 = 360.5


def rows(pattern, imod=False):
    out = {}
    for f in glob.glob(str(pattern)):
        for l in open(f):
            if l.strip():
                r = json.loads(l)
                if imod and "seed" in r and r["seed"] != r["i"] % 5:
                    continue
                out[r["i"]] = r
    return out


def regimes(wins):
    z = dict(np.load("/home/user/data/sel_windows.npz"))
    ix = {(str(a), int(b)): i for i, (a, b) in enumerate(zip(z["set"], z["pos"]))}
    out = {}
    for w in wins:
        c = np.asarray(z["cap"][ix[(w["set"], w["pos"])]][:100], float)
        m = c.mean() / 1000.0
        cb = "<2M" if m < 2 else "2-6M" if m < 6 else "6-20M" if m < 20 else ">=20M"
        cv = "cv<0.5" if c.std() / max(c.mean(), 1e-9) < 0.5 else "cv>=0.5"
        below = c < R1
        runs = int(np.sum(below[1:] & ~below[:-1]) + below[0])
        ob = "out0" if runs == 0 else "out>=1"
        out[w["i"]] = {"regime": f"{cb}|{cv}|{ob}", "mean_mbps": round(m, 2), "cv": round(float(c.std() / max(c.mean(), 1e-9)), 2), "outages": runs}
    return out


def boot(d, st, names, B=2000, seed=14):
    rng = np.random.default_rng(seed)
    rec = np.array([n.split("#")[0] for n in names])
    tot = np.zeros(B); est = 0.0
    for s in (True, False):
        m = st == s
        if not m.any():
            continue
        u, inv = np.unique(rec[m], return_inverse=True)
        sums = np.bincount(inv, weights=d[m]); cnt = np.bincount(inv).astype(float)
        idx = rng.integers(0, len(u), (B, len(u)))
        tot += 0.5 * sums[idx].sum(1) / cnt[idx].sum(1)
        est += 0.5 * d[m].mean()
    return float(est), float(np.percentile(tot, 2.5)), float(np.percentile(tot, 97.5))


def main():
    wins = json.loads((W3 / "cand15" / "lists" / "d300.json").read_text())["windows"]
    I = [w["i"] for w in wins]
    st = np.array([w["stratum"] == "slow" for w in wins])
    names = [w["name"] for w in wins]
    ns, nn = int(st.sum()), int((~st).sum())
    wt = np.where(st, 0.5 / ns, 0.5 / nn)
    reg = regimes(wins)
    ml = rows(RUNS / "m" / "d300_r15c_r150k76" / f"{N3C}.s*of4.jsonl")
    comp = {"robustmpc": rows(RUNS / "sel_v2k76imod" / "released_robustmpc*.jsonl"), "fugu": rows(RUNS / "sel_v2_x1ck76" / "released_fugu*.jsonl")}
    out = {"n": len(I), "slow": ns, "normal": nn, "regime_counts": {}}
    for i in I:
        g = reg[i]["regime"]; out["regime_counts"][g] = out["regime_counts"].get(g, 0) + 1
    L = ["# DIAG R15: where N3c κ5.59 @ R15-0 still loses, the remaining headroom, startup", "",
         "X2, 2026-11-06. Descriptive only (LEDGER_X2.md section DIAG). Windows: cand15/lists/d300.json (200 slow + 100 normal SEL windows), instance i mod 5, K76.",
         "N3c rows: W3 runs/m/d300_r15c_r150k76 (reproduced by the X2 harness). Comparators: RobustMPC runs/sel_v2k76imod; Fugu (mode c) runs/sel_v2_x1ck76.",
         "Pooled = 0.5 slow + 0.5 normal. Advantage orientation: + = ML better. CIs are recording-clustered bootstrap (B = 2000).",
         "Regime = mean capacity bin | CV of per-second capacity | outage runs (seconds < 360.5 kb/s), from the first 100 s of the true trace.", ""]
    # ---------------- D1
    L += ["## D1: where we still lose", "", "Pooled advantage of N3c (+ = ML better):", "",
          "| vs | Yin | VMAF | rebuffer | switch part |", "|---|---|---|---|---|"]
    adv = {}
    for cn, C in comp.items():
        cells = []
        for mn, f, sg in MET:
            a = np.array([sg * (ml[i]["m"][f] - C[i]["m"][f]) for i in I])
            adv[(cn, mn)] = a
            e, lo, hi = boot(a, st, names)
            cells.append(f"{e:+.4g} [{lo:+.3g}, {hi:+.3g}]")
        L.append(f"| {cn} | " + " | ".join(cells) + " |")
    L += ["", "Regime counts: " + ", ".join(f"{g} {c}" for g, c in sorted(out["regime_counts"].items(), key=lambda x: -x[1])), ""]
    out["D1"] = {}
    for (cn, mn), a in adv.items():
        contrib = {}
        for g in out["regime_counts"]:
            m = np.array([reg[i]["regime"] == g for i in I])
            contrib[g] = float((wt[m] * a[m]).sum())
        neg = {g: v for g, v in contrib.items() if v < 0}
        negsum = sum(neg.values())
        top = sorted(neg.items(), key=lambda x: x[1])[:3]
        ent = []
        for g, v in top:
            m = np.array([reg[i]["regime"] == g for i in I])
            idx = np.flatnonzero(m)[np.argsort(a[m])[:3]]
            ent.append({"regime": g, "contribution": v, "loss_share": v / negsum if negsum else 0.0, "n": int(m.sum()),
                        "examples": [{"i": I[j], "name": names[j], "stratum": "slow" if st[j] else "normal", "adv": round(float(a[j]), 4), **reg[I[j]]} for j in idx]})
        out["D1"][f"{cn}:{mn}"] = {"pooled": float((wt * a).sum()), "negative_total": negsum, "positive_total": sum(v for v in contrib.values() if v > 0),
                                   "top_losing": ent, "all_regimes": contrib}
    L += ["Top losing regimes per metric × comparator. The contribution is the regime's share of the pooled advantage; the loss share is its share of all negative regime contributions.", ""]
    for key, v in out["D1"].items():
        L.append(f"**{key}**: pooled {v['pooled']:+.4g}; negative regimes sum {v['negative_total']:+.4g}; positive regimes sum {v['positive_total']:+.4g}")
        for e in v["top_losing"]:
            ex = "; ".join(f"SEL {x['i']} ({x['stratum']}, {x['mean_mbps']} Mb/s, cv {x['cv']}, outages {x['outages']}) {x['adv']:+.4g}" for x in e["examples"])
            L.append(f"- {e['regime']} (n={e['n']}): {e['contribution']:+.4g} = {100 * e['loss_share']:.0f}% of losses. Worst: {ex}")
        L.append("")
    # ---------------- D2
    clv = {m: rows(HERE / "rows" / f"{m}.s*of4.jsonl") for m in ("n3c", "clv_n3c", "clv_pick")}
    out["D2"] = {}
    if all(len(clv[m]) == len(I) for m in clv):
        ident = sum(clv["n3c"][i]["st"]["copies"] == ml[i]["st"]["copies"] for i in I)
        L += ["## D2: headroom with the new action (clairvoyant, same rules)", "",
              f"Check: N3c through the X2 harness reproduces W3's rows on {ident}/{len(I)} windows (copies).", "",
              "| clairvoyant − N3c | Yin | VMAF | rebuffer (+ = less) | switch part (+ = less) |", "|---|---|---|---|---|"]
        for cm in ("clv_n3c", "clv_pick"):
            cells = []
            for mn, f, sg in MET:
                d = np.array([sg * (clv[cm][i]["m"][f] - ml[i]["m"][f]) for i in I])
                e, lo, hi = boot(d, st, names)
                out["D2"][f"{cm}:{mn}"] = {"pooled": e, "ci": [lo, hi], "slow": float(d[st].mean()), "normal": float(d[~st].mean()),
                                            "by_regime": {g: float(d[np.array([reg[i]['regime'] == g for i in I])].mean()) for g in out["regime_counts"]}}
                cells.append(f"{e:+.4g} [{lo:+.3g}, {hi:+.3g}] (slow {d[st].mean():+.3g}, normal {d[~st].mean():+.3g})")
            L.append(f"| {cm} | " + " | ".join(cells) + " |")
        L += ["", "Clairvoyant N3c − N3c by regime (mean per window; Yin / VMAF):", ""]
        for g, c in sorted(out["regime_counts"].items(), key=lambda x: -x[1]):
            L.append(f"- {g} (n={c}): Yin {out['D2']['clv_n3c:yin']['by_regime'][g]:+.1f}, VMAF {out['D2']['clv_n3c:vmaf']['by_regime'][g]:+.2f}, "
                     f"rebuffer {out['D2']['clv_n3c:reb']['by_regime'][g]:+.4f}")
        # fastSwitch-off usage
        for cm in ("n3c", "clv_n3c"):
            reps = np.mean([sum(max(0, len(c) - 1) for c in clv[cm][i]["st"]["copies"]) for i in I])
            out["D2"][f"{cm}_replacements_per_session"] = float(reps)
        L += ["", f"Replacement copies per session: N3c {out['D2']['n3c_replacements_per_session']:.2f}, clairvoyant N3c {out['D2']['clv_n3c_replacements_per_session']:.2f}.", ""]
    # ---------------- D3
    fs_ = sorted(glob.glob(str(HERE / "dec" / "n3c.s*.npz")))
    if fs_:
        parts = [dict(np.load(f)) for f in fs_]
        d = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
        on, off, sw, swk = d["Jt_on"], d["Jt_off"], d["swdb"], d["swk"][:, None]
        V = np.maximum(on, off) - swk * sw
        ch = np.where(d["fs"], on[np.arange(len(on)), d["r"]], off[np.arange(len(on)), d["r"]]) - swk[:, 0] * sw[np.arange(len(on)), d["r"]]
        c = np.maximum(V.max(1) - ch, 0.0)
        sl = np.array([dict((w["i"], w["stratum"] == "slow") for w in wins)[int(x)] for x in d["win"]])
        early = d["k"] <= 4
        out["D3"] = {"n_decisions": int(len(c)), "regret_per_window": {"slow": float(c[sl].sum() / ns), "normal": float(c[~sl].sum() / nn)},
                     "share_k<=4": {"slow": float(c[sl & early].sum() / c[sl].sum()), "normal": float(c[~sl & early].sum() / max(c[~sl].sum(), 1e-9))},
                     "fs_off_rate": float((~d["fs"].astype(bool))[d["playing"].astype(bool)].mean())}
        # oracle argmax rung and fs at k <= 4 vs N3c's
        a = V.argmax(1)
        a_fs = on[np.arange(len(on)), a] >= off[np.arange(len(on)), a]
        for s_, nm in ((True, "slow"), (False, "normal")):
            for kk in (1, 2, 3, 4):
                m = (d["k"] == kk) & (sl == s_)
                out["D3"][f"{nm}_k{kk}"] = {"n3c_rung": float(d["r"][m].mean()), "oracle_rung": float(a[m].mean()), "oracle_higher": float((a[m] > d["r"][m]).mean()),
                                            "oracle_lower": float((a[m] < d["r"][m]).mean()), "regret_mean": float(c[m].mean()), "buf": float(d["buf"][m].mean())}
        L += ["## D3: startup (first 4 decisions)", "",
              "Regret uses the N3-extended oracle: per rung, max over fastSwitch on/off of the cell's search on the true future, minus κ·switch dB. Regret = oracle max − the chosen (rung, fs).", "",
              f"Regret per window: slow {out['D3']['regret_per_window']['slow']:.1f}, normal {out['D3']['regret_per_window']['normal']:.1f} J. "
              f"Share in k ≤ 4: slow {100 * out['D3']['share_k<=4']['slow']:.1f}%, normal {100 * out['D3']['share_k<=4']['normal']:.1f}%. "
              f"fastSwitch-off share of playing decisions: {100 * out['D3']['fs_off_rate']:.1f}%.", "",
              "| stratum, k | N3c mean rung | oracle mean rung | oracle higher | oracle lower | mean regret J | buffer s |", "|---|---|---|---|---|---|---|"]
        for nm in ("slow", "normal"):
            for kk in (1, 2, 3, 4):
                e = out["D3"][f"{nm}_k{kk}"]
                L.append(f"| {nm} k{kk} | {e['n3c_rung']:.2f} | {e['oracle_rung']:.2f} | {100 * e['oracle_higher']:.0f}% | {100 * e['oracle_lower']:.0f}% | {e['regret_mean']:.1f} | {e['buf']:.1f} |")
        if clv.get("clv_n3c") and len(clv["clv_n3c"]) == len(I):
            for nm, s_ in (("slow", True), ("normal", False)):
                ii = [i for i, x in zip(I, st) if x == s_]

                def first4(rr):
                    return np.mean([[cc[0][0] for cc in rr[i]["st"]["copies"][1:5]] for i in ii], 0)

                def arr4(rr):
                    return np.mean([rr[i]["st"]["copies"][4][0][1] for i in ii])
                su = (np.mean([clv["clv_n3c"][i]["m"]["startup_time_s"] for i in ii]), np.mean([ml[i]["m"]["startup_time_s"] for i in ii]))
                L.append(f"- {nm}: first-copy rung of segments 1–4, clairvoyant {np.round(first4(clv['clv_n3c']), 2).tolist()} vs N3c {np.round(first4(ml), 2).tolist()}; "
                         f"segment-4 arrival {arr4(clv['clv_n3c']):.2f} s vs {arr4(ml):.2f} s; startup {su[0]:.2f} vs {su[1]:.2f} s")
    (HERE / "diag.json").write_text(json.dumps(out, indent=1))
    (HERE / "DIAG_R15.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
