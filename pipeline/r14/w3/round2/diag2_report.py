"""Round 2 Step A report from diag/dec.jsonl -> diag/DIAG2.md, diag/diag2.json."""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
R1 = HERE.parent / "round1"
sys.path.insert(0, str(R1))
sys.path.insert(0, str(HERE.parent / "ladder14"))
import ladder14 as L  # noqa: E402

OUT = HERE / "diag"
TOP = 7
CMPS = ["released_mpc", "released_bba"]
BINS = [(0, 2), (2, 4), (4, 8), (8, 12), (12, 20), (20, 99)]
CFS = ["noprice", "nochance", "tau02", "mu0", "mu24", "sw0", "sw2", "sw4", "lam2", "lam4", "mu24lam2", "cap_real", "cap_real_lam2", "nodrain"]


def vm(r: int, k: int) -> float:
    return L.VMAF[r][k % L.N_SEG]


def bin_of(b: float) -> int:
    return next(j for j, (lo, hi) in enumerate(BINS) if lo <= b < hi)


def bname(j: int) -> str:
    lo, hi = BINS[j]
    return f"[{lo},{hi if hi < 99 else '31'})"


def osc(r: list[int]) -> tuple[int, int, int]:
    """(switches, reversals within 3 segments, switches that belong to a reversal)."""
    ch = [(k, r[k] - r[k - 1]) for k in range(1, len(r)) if r[k] != r[k - 1]]
    rev, inrev = 0, set()
    for a, b in zip(ch, ch[1:]):
        if a[1] * b[1] < 0 and b[0] - a[0] <= 3:
            rev += 1
            inrev |= {a[0], b[0]}
    return len(ch), rev, len(inrev)


def main() -> None:
    import gzip
    p = OUT / "dec.jsonl.gz"
    rows = [json.loads(x) for x in (gzip.open(p, "rt") if p.exists() else (OUT / "dec.jsonl").open()) if x.strip()]
    W = len(rows)
    md = [f"# Round 2 Step A: g8 (seed 0) vs released_mpc / released_bba, 'hard' even windows (n {W})\n"]
    js: dict = {"n_windows": W}
    # per-segment table
    seg = []
    for r in rows:
        n = len(r["rungs"])
        lg = r["log"]
        off = n - len(lg)
        for k in range(n):
            d = lg[k - off] if k >= off else None
            seg.append({"w": (r["split"], r["i"]), "k": k, "n": n, "g": r["rungs"][k], "greb": r["reb"][k], "d": d,
                        "gbuf": d["buf"] if d and "cf" in d else None, "playing": bool(d and d.get("playing"))})
            for c in CMPS:
                cc = r[c]
                co = len(cc["rungs"]) - len(cc["buf"])
                seg[-1][c] = {"r": cc["rungs"][k], "reb": cc["reb"][k], "buf": cc["buf"][k - co] if k >= co else None}
    # (a) VMAF
    md.append("## 1. VMAF accounting (per-window mean over segments of VMAF(g8) - VMAF(comparator), by segment category; sums to the mean-VMAF difference)\n")
    md.append("| comparator | total diff | startup segments (g8 not yet playing) | a stall in either | g8 rung < comp, no stall | g8 rung > comp, no stall | equal rung |\n|---|---|---|---|---|---|---|")
    js["vmaf"] = {}
    for c in CMPS:
        cat = Counter()
        cnt = Counter()
        for s in seg:
            dv = vm(s["g"], s["k"]) - vm(s[c]["r"], s["k"])
            if not s["playing"]:
                key = "startup"
            elif s["greb"] > 1e-6 or s[c]["reb"] > 1e-6:
                key = "stall"
            elif s["g"] < s[c]["r"]:
                key = "below"
            elif s["g"] > s[c]["r"]:
                key = "above"
            else:
                key = "equal"
            cat[key] += dv
            cnt[key] += 1
        tot = sum(cat.values()) / W / 100.0
        f = lambda k: f"{cat[k] / W / 100.0:+.3f} ({cnt[k] / W:.1f} seg/win)"      # noqa: E731
        md.append(f"| {c} | {tot:+.3f} | {f('startup')} | {f('stall')} | {f('below')} | {f('above')} | {f('equal')} |")
        js["vmaf"][c] = {"total": tot, **{k: cat[k] / W / 100.0 for k in cat}, "count_per_window": {k: cnt[k] / W for k in cnt}}
    md.append("\n(the per-segment unit is VMAF points x segments / 100; 'startup' = segments before g8's first playing decision, i.e. the startup fill at rung 0 or the dp6 startup choice.)\n")
    # (b) rung distribution per buffer level
    md.append("## 2. Rung distribution per decision-buffer level (share of playing decisions; buffer = state buffer at decision)\n")
    md.append("| buffer (s) | arm | n | share at top (7) | share 5-6 | share 3-4 | share 0-2 | mean rung | mean VMAF |\n|---|---|---|---|---|---|---|---|---|")
    js["rungdist"] = {}
    for j in range(len(BINS)):
        for arm in ["g8", *CMPS]:
            rs, vs = [], []
            for s in seg:
                if arm == "g8":
                    if s["gbuf"] is None or not s["playing"] or bin_of(s["gbuf"]) != j:
                        continue
                    rs.append(s["g"]); vs.append(vm(s["g"], s["k"]))
                else:
                    b = s[arm]["buf"]
                    if b is None or bin_of(b) != j or not s["playing"]:
                        continue
                    rs.append(s[arm]["r"]); vs.append(vm(s[arm]["r"], s["k"]))
            if not rs:
                continue
            a = np.array(rs)
            md.append(f"| {bname(j)} | {arm} | {len(a)} | {np.mean(a == TOP):.3f} | {np.mean((a >= 5) & (a < TOP)):.3f} | {np.mean((a >= 3) & (a < 5)):.3f} | {np.mean(a < 3):.3f} | {a.mean():.2f} | {np.mean(vs):.1f} |")
            js["rungdist"][f"{bname(j)}|{arm}"] = {"n": len(a), "top": float(np.mean(a == TOP)), "mean_rung": float(a.mean()), "mean_vmaf": float(np.mean(vs))}
    # (c) drops below comparator
    md.append("\n## 3. Playing decisions where g8's rung < comparator's rung at the same segment index, neither stalling (share of such decisions in the g8-buffer bin)\n")
    md.append("| comparator | " + " | ".join(bname(j) for j in range(len(BINS))) + " | all | mean rungs below | comp at top when g8 below |\n|---|" + "---|" * (len(BINS) + 3))
    js["below"] = {}
    for c in CMPS:
        cells = []
        for j in range(len(BINS)):
            ss = [s for s in seg if s["gbuf"] is not None and s["playing"] and bin_of(s["gbuf"]) == j and s["greb"] <= 1e-6 and s[c]["reb"] <= 1e-6]
            cells.append(f"{np.mean([s['g'] < s[c]['r'] for s in ss]):.3f} (n {len(ss)})" if ss else "-")
        ss = [s for s in seg if s["gbuf"] is not None and s["playing"] and s["greb"] <= 1e-6 and s[c]["reb"] <= 1e-6]
        bl = [s for s in ss if s["g"] < s[c]["r"]]
        md.append(f"| {c} | " + " | ".join(cells) + f" | {len(bl) / len(ss):.3f} | {np.mean([s[c]['r'] - s['g'] for s in bl]):.2f} | {np.mean([s[c]['r'] == TOP for s in bl]):.2f} |")
        js["below"][c] = {"share": len(bl) / len(ss), "n_below": len(bl), "n": len(ss)}
    # (d) oscillation
    md.append("\n## 4. Oscillation (per session means over the 150 windows)\n")
    md.append("| arm | switches | reversals (up-down or down-up within 3 segments) | switches inside a reversal | mean |switch| (rungs) | segments below top |\n|---|---|---|---|---|---|")
    js["osc"] = {}
    for arm in ["g8", *CMPS]:
        sw, rv, ir, mag, bt = [], [], [], [], []
        for r in rows:
            rr = r["rungs"] if arm == "g8" else r[arm]["rungs"]
            a, b, c2 = osc(rr)
            sw.append(a); rv.append(b); ir.append(c2)
            mag += [abs(rr[k] - rr[k - 1]) for k in range(1, len(rr)) if rr[k] != rr[k - 1]]
            bt.append(sum(x < TOP for x in rr))
        md.append(f"| {arm} | {np.mean(sw):.1f} | {np.mean(rv):.1f} | {np.mean(ir):.1f} | {np.mean(mag):.2f} | {np.mean(bt):.1f} |")
        js["osc"][arm] = {"switches": float(np.mean(sw)), "reversals": float(np.mean(rv)), "in_reversal": float(np.mean(ir)), "mag": float(np.mean(mag))}
    # g8 switching decisions: which g8 switches would go away
    pl = [s for s in seg if s["d"] and "cf" in s["d"] and s["playing"] and s["k"] > 0]
    sw_dec = [s for s in pl if s["g"] != s["d"]["last"]]
    md.append(f"\nPlaying decisions {len(pl)}; g8 switching decisions {len(sw_dec)} (rung != last). Under a one-decision counterfactual the share of switching decisions that would stay on the last rung: "
              + ", ".join(f"{cf}: {np.mean([s['d']['cf'][cf] == s['d']['last'] for s in sw_dec]):.3f}" for cf in ["sw0", "sw2", "sw4", "lam2", "lam4", "mu24lam2"]) + "\n")
    # (e) blockers
    md.append("## 5. Which planner term holds g8 below the comparator's rung T (decisions as in 3; one-decision counterfactual: the term is removed/changed and the argmax is re-taken over the same allowed-set logic; flip = argmax >= T)\n")
    js["blockers"] = {}
    for c in CMPS:
        bl = [s for s in seg if s["d"] and "cf" in s["d"] and s["playing"] and s["greb"] <= 1e-6 and s[c]["reb"] <= 1e-6 and s["g"] < s[c]["r"]]
        T = lambda s: s[c]["r"]      # noqa: E731
        ex = Counter()
        for s in bl:
            cf, t = s["d"]["cf"], T(s)
            if not s["d"]["chance"][t] and cf["nochance"] >= t:
                ex["chance_constraint (risk_tau 0.1)"] += 1
            elif cf["noprice"] >= t:
                ex["stall_price * p_stall"] += 1
            elif cf["mu0"] >= t:
                ex["stall_weight (DP)"] += 1
            elif cf["sw0"] >= t:
                ex["switch cost"] += 1
            elif cf["cap_real"] >= t:
                ex["12-s planning cap"] += 1
            elif cf["nodrain"] >= t:
                ex["low-rung no-drain cap (low_dl_ratio 0.75)"] += 1
            elif cf["lam4"] >= t:
                ex["only a larger VMAF weight (lam x4) flips"] += 1
            else:
                ex["none of the single changes flips it"] += 1
        md.append(f"### vs {c}: {len(bl)} below-comparator decisions\n")
        md.append("By g8 buffer bin: share of below-comparator decisions whose exclusive blocker is stall_weight / stall_price / none-single, and mu0 flip share\n")
        md.append("| buffer | n below | stall_weight | stall_price | switch | none of single | mu0 flips | lam4 flips | sw4 flips |\n|---|---|---|---|---|---|---|---|---|")
        for j in range(len(BINS)):
            bb = [s for s in bl if bin_of(s["gbuf"]) == j]
            if not bb:
                continue
            def ex1(s: dict) -> str:
                cf, t = s["d"]["cf"], T(s)
                return ("chance" if not s["d"]["chance"][t] and cf["nochance"] >= t else "price" if cf["noprice"] >= t else "mu" if cf["mu0"] >= t
                        else "sw" if cf["sw0"] >= t else "cap" if cf["cap_real"] >= t else "drain" if cf["nodrain"] >= t else "lam" if cf["lam4"] >= t else "none")
            e = Counter(ex1(s) for s in bb)
            md.append(f"| {bname(j)} | {len(bb)} | {e['mu'] / len(bb):.3f} | {e['price'] / len(bb):.3f} | {e['sw'] / len(bb):.3f} | {(e['none'] + e['lam'] + e['cap'] + e['drain']) / len(bb):.3f} ({e['drain'] / len(bb):.3f} of them: no-drain cap) | "
                      f"{np.mean([s['d']['cf']['mu0'] >= T(s) for s in bb]):.3f} | {np.mean([s['d']['cf']['lam4'] >= T(s) for s in bb]):.3f} | {np.mean([s['d']['cf']['sw4'] >= T(s) for s in bb]):.3f} |")
        md.append("")
        md.append("exclusive attribution (in this order): " + ", ".join(f"{k}: {v} ({v / len(bl):.3f})" for k, v in ex.most_common()) + "\n")
        md.append("| counterfactual | flips to >= T (share) | argmax rung up (share of all playing decisions) | down | mean VMAF change at the decision (all playing) |\n|---|---|---|---|---|")
        js["blockers"][c] = {"n": len(bl), "exclusive": dict(ex), "flip": {}}
        for cf in CFS:
            fl = np.mean([s["d"]["cf"][cf] >= T(s) for s in bl]) if bl else float("nan")
            up = np.mean([s["d"]["cf"][cf] > s["g"] for s in pl])
            dn = np.mean([s["d"]["cf"][cf] < s["g"] for s in pl])
            dv = np.mean([vm(s["d"]["cf"][cf], s["k"]) - vm(s["g"], s["k"]) for s in pl])
            md.append(f"| {cf} | {fl:.3f} | {up:.3f} | {dn:.3f} | {dv:+.3f} |")
            js["blockers"][c]["flip"][cf] = float(fl)
        gaps = [(s["d"]["v"][s["g"]] - s["d"]["v"][T(s)], s["d"]["price"][T(s)] - s["d"]["price"][s["g"]], s["d"]["p"][T(s)]) for s in bl]
        g = np.array(gaps)
        md.append(f"\nValue gap v[chosen]-v[T] (DP, before price): median {np.median(g[:, 0]):.2f}, p90 {np.percentile(g[:, 0], 90):.2f}; price[T]-price[chosen] median {np.median(g[:, 1]):.2f}, p90 {np.percentile(g[:, 1], 90):.2f}; p_stall[T] median {np.median(g[:, 2]):.4f}, p90 {np.percentile(g[:, 2], 90):.4f}; chance forbids T in {np.mean([not s['d']['chance'][T(s)] for s in bl]):.3f}; g8 buffer median {np.median([s['gbuf'] for s in bl]):.1f}s, share > 12 s: {np.mean([s['gbuf'] > 12 for s in bl]):.3f}; T is top: {np.mean([T(s) == TOP for s in bl]):.3f}\n")
    # (f) buffer vs planner cap
    hi = [s for s in pl if s["gbuf"] > 12]
    md.append(f"## 6. Planner cap: {len(hi)}/{len(pl)} playing decisions ({len(hi) / len(pl):.3f}) have real buffer > 12 s (the planner's grid ends at 12 s, buffer index clipped); g8 at top there: {np.mean([s['g'] == TOP for s in hi]):.3f}; cap_real flips the action in {np.mean([s['d']['cf']['cap_real'] != s['g'] for s in hi]):.3f} of them (up {np.mean([s['d']['cf']['cap_real'] > s['g'] for s in hi]):.3f}, down {np.mean([s['d']['cf']['cap_real'] < s['g'] for s in hi]):.3f}).\n")
    # sessions: stalls
    md.append("## 7. Stalls per session (hard)\n")
    for arm in ["g8", *CMPS]:
        st = [sum(x > 1e-6 for x in (r["reb"] if arm == "g8" else r[arm]["reb"])) for r in rows]
        md.append(f"- {arm}: stalled segments/session {np.mean(st):.3f}, sessions with a stall {np.mean(np.array(st) > 0):.3f}")
    (OUT / "DIAG2.md").write_text("\n".join(md) + "\n")
    (OUT / "diag2.json").write_text(json.dumps(js, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    main()
