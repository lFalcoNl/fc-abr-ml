"""R15 Stage 0 (offline, no simulation; pipeline/r15/AUDIT_RELEASES_R9_R14.md section 5; LEDGER R15 Stage 0): from the committed SEL rows (K76 imod, V4) and the
media ssim_table (main pipeline/r14/media/ssim_table.json via sim15 score_main's own copy):
  1. split |dSSIM| (ssim_db_abs_change, V4 primary copy per index, exactly the scorer's selection) of the ML pick-f100 and of Fugu (mode c) into
     a rung-mix part (consecutive played segments at the SAME rung: content variation only) and a switch part (rung differs), slow / normal / pooled;
  2. Fugu's smoothness bought per Yin: (ML |dSSIM| - Fugu |dSSIM|) / (ML Yin - Fugu Yin), pooled (dB per Yin point given up);
  3. offline re-pick bound on the ML's own played sequences: remove every one-segment excursion (r[i-1] == r[i+1] != r[i] -> r[i] := r[i-1]) and every
     two-step there-and-back; recompute |dSSIM| and the Yin bitrate term (nominal rate, same stalls/startup: an optimistic bound, no throughput feasibility);
  4. #7 count: decisions taken while an earlier index's replacement copy was still in flight (copies with > 1 entry: a decision for index j at the
     arrival wall time of j-1's first copy, with some i < j whose later copy arrives after that time).
  python3 -I stage0.py"""
import glob
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "sim15"))
import score_main as SM  # noqa: E402

P = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2"
ARMS = {"ML pick f100": f"sel_v2imod_f100k76/{P}.s*of32.jsonl", "Fugu (mode c)": "sel_v2_x1ck76/released_fugu.s*",
        "RobustMPC": "sel_v2k76imod/released_robustmpc.s*"}
K = 50


def v4_rungs(row):
    S = SM.load()
    st = row["st"]
    ph = st["playhead"]
    stalls = [(t0, t1) for (t0, p0), (t1, p1) in zip(ph, ph[1:]) if abs(p1 - p0) < 1e-9 and t1 > t0 + 1e-9 and 1e-9 < p0 < 2.0 * K - 1e-6]
    cb = {i: [{"t": a, "rung": r, "bytes": int(S["sizes"][str(r)][i]), "index": i, "ord": j} for j, (r, a) in enumerate(cs)] for i, cs in enumerate(st["copies"][:K])}
    for cs in cb.values():
        cs.sort(key=lambda c: c["t"])
    r = S["w1v4"].onscreen(cb, ph[0][0], stalls, 2.0 * K, 2.0, ticks_per_s=1.0)
    return [c["rung"] for c, _ in r["slices"]["primary"]]


def split(rungs, ss):
    sd = [ss[str(r)][i] for i, r in enumerate(rungs)]
    n = len(sd) - 1
    mix = sum(abs(b - a) for (a, b), r0, r1 in zip(zip(sd, sd[1:]), rungs, rungs[1:]) if r0 == r1) / n
    sw = sum(abs(b - a) for (a, b), r0, r1 in zip(zip(sd, sd[1:]), rungs, rungs[1:]) if r0 != r1) / n
    return mix, sw


def smooth(r):
    r = list(r)
    for _ in range(2):
        for i in range(1, len(r) - 1):
            if r[i - 1] == r[i + 1] != r[i]:
                r[i] = r[i - 1]
        for i in range(1, len(r) - 2):
            if r[i - 1] == r[i + 2] and r[i] == r[i + 1] != r[i - 1]:
                r[i] = r[i + 1] = r[i - 1]
    return r


def main():
    S = SM.load()
    ss = S["ssim"]["ssim_db"]
    nom = S["ladder"]
    import yin_qoe as Y  # noqa: E402  (score_main put metrics_main on the path)
    out = {}
    for arm, pat in ARMS.items():
        rows = {}
        for f in glob.glob(str(HERE / "runs" / pat)):
            for line in open(f):
                r = json.loads(line)
                rows[r["i"]] = r
        ok, rec = 0, []
        for i in sorted(rows):
            r = rows[i]
            rg = v4_rungs(r)
            mix, sw = split(rg, ss)
            ok += abs(mix + sw - r["m"]["ssim_db_abs_change"]) < 1e-9
            d = {"i": i, "slow": r["stratum"] == "slow", "mix": mix, "sw": sw, "abs": r["m"]["ssim_db_abs_change"], "yin": r["m"]["yin_qoe_bitrate"],
                 "nsw": sum(a != b for a, b in zip(rg, rg[1:]))}
            if arm == "ML pick f100":
                rs = smooth(rg)
                m2, s2 = split(rs, ss)
                qn, qs = [float(nom[x]) for x in rg], [float(nom[x]) for x in rs]
                # Yin bitrate term change only (stalls/startup unchanged): mean nominal rate - LAMBDA * sum |rate change| / n (yin_qoe.linear_qoe)
                dyin = (np.mean(qs) - Y.LAMBDA * np.sum(np.abs(np.diff(qs))) / len(qs)) - (np.mean(qn) - Y.LAMBDA * np.sum(np.abs(np.diff(qn))) / len(qn))
                d.update(abs_s=m2 + s2, dyin_s=float(dyin), nsw_s=sum(a != b for a, b in zip(rs, rs[1:])))
                # #7: decisions while an earlier replacement copy is in flight
                cp = r["st"]["copies"][:K]
                first = [min(a for _, a in c) for c in cp]
                d["n7"] = sum(any(len(cp[q]) > 1 and max(a for _, a in cp[q]) > first[j - 1] for q in range(j - 1)) for j in range(1, len(cp)))
                d["ndec"] = len(cp)
            rec.append(d)
        out[arm] = (rec, ok, len(rows))
    L = ["# R15 Stage 0 (offline, SEL 1200 imod K76 V4)", ""]
    pooled = lambda rec, k: 0.5 * np.mean([d[k] for d in rec if d["slow"]]) + 0.5 * np.mean([d[k] for d in rec if not d["slow"]])   # noqa: E731
    L.append("| arm | V4 match | |dSSIM| slow / normal / pooled | rung-mix part s/n/p | switch part s/n/p | switches/session p | Yin p |")
    L.append("|---|---|---|---|---|---|---|")
    for arm, (rec, ok, n) in out.items():
        cell = lambda k: " / ".join(f"{v:.4f}" for v in (np.mean([d[k] for d in rec if d["slow"]]), np.mean([d[k] for d in rec if not d["slow"]]), pooled(rec, k)))   # noqa: E731
        L.append(f"| {arm} | {ok}/{n} | {cell('abs')} | {cell('mix')} | {cell('sw')} | {pooled(rec, 'nsw'):.2f} | {pooled(rec, 'yin'):.1f} |")
    ml, fu = out["ML pick f100"][0], out["Fugu (mode c)"][0]
    gap = pooled(ml, "abs") - pooled(fu, "abs")
    gsw = pooled(ml, "sw") - pooled(fu, "sw")
    gmix = pooled(ml, "mix") - pooled(fu, "mix")
    dyin = pooled(ml, "yin") - pooled(fu, "yin")
    L += ["", f"Gap ML - Fugu |dSSIM| {gap:+.4f} dB = rung-mix {gmix:+.4f} ({100 * gmix / gap:.0f}%) + switch {gsw:+.4f} ({100 * gsw / gap:.0f}%).",
          f"Fugu's dB per Yin: gap {gap:.4f} dB at ML - Fugu Yin {dyin:+.1f} -> {gap / dyin:.2e} dB per Yin point (Fugu is smoother by {gap:.4f} dB while {abs(dyin):.0f} Yin {'lower' if dyin > 0 else 'higher'}).",
          f"Offline re-pick bound (ML, one/two-segment excursions removed): |dSSIM| {pooled(ml, 'abs'):.4f} -> {pooled(ml, 'abs_s'):.4f} "
          f"({pooled(ml, 'abs_s') - pooled(ml, 'abs'):+.4f} dB, {100 * (pooled(ml, 'abs') - pooled(ml, 'abs_s')) / gap:.0f}% of the Fugu gap); Yin bitrate term {pooled(ml, 'dyin_s'):+.1f}; "
          f"switches/session {pooled(ml, 'nsw'):.2f} -> {pooled(ml, 'nsw_s'):.2f}. Efficiency {(pooled(ml, 'abs') - pooled(ml, 'abs_s')) / max(-pooled(ml, 'dyin_s'), 1e-9):.2e} dB per Yin "
          f"(vs Fugu {gap / dyin:.2e}; ratio {((pooled(ml, 'abs') - pooled(ml, 'abs_s')) / max(-pooled(ml, 'dyin_s'), 1e-9)) / (gap / dyin):.1f}x).",
          f"#7: decisions taken while an earlier index's replacement copy was in flight: {sum(d['n7'] for d in ml)} of {sum(d['ndec'] for d in ml)} "
          f"({100 * sum(d['n7'] for d in ml) / sum(d['ndec'] for d in ml):.2f}%); windows with any: {sum(d['n7'] > 0 for d in ml)} / {len(ml)}."]
    txt = "\n".join(L) + "\n"
    (HERE / "results" / "STAGE0_R15.md").write_text(txt)
    print(txt)


if __name__ == "__main__":
    main()
