"""Browser vs sim on the burned windows.   python3 -I analyze.py WINDOWS.json CFG [CFG ...] [--md OUT]"""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
B = json.load(open(HERE / "results" / "browser.json"))
ARMS = ("dashjs_bola", "dashjs_throughput")
rng = np.random.default_rng(14)


def boot(vals, rec, n=4000):
    """mean and recording-clustered percentile bootstrap 95% CI of paired per-window values."""
    vals, rec = np.asarray(vals, float), np.asarray(rec)
    u, inv = np.unique(rec, return_inverse=True)
    s = np.bincount(inv, vals); c = np.bincount(inv)
    idx = rng.integers(0, len(u), (n, len(u)))
    m = s[idx].sum(1) / c[idx].sum(1)
    return vals.mean(), np.percentile(m, 2.5), np.percentile(m, 97.5)


def table(wl, cfgs):
    ws = [x for x in wl if len(B[f"{x['set']}:{x['pos']}"]) == 2]
    res = {c: json.load(open(HERE / "results" / f"sim_{c}.json")) for c in cfgs}
    rows = []
    for arm in ARMS:
        for strat in ("slow", "normal", "all"):
            sel = [x for x in ws if strat == "all" or (x["slow"] == (strat == "slow"))]
            rec = [x["rec"] for x in sel]
            b = [B[f"{x['set']}:{x['pos']}"][arm] for x in sel]
            sc = [x["browser"][arm] for x in sel]                     # W1's official scored rows for the browser's VMAF / kbps / stalls
            bv = np.array([v["vmaf_mean"] for v in sc]); bk = np.array([v["delivered_bitrate_kbps"] for v in sc]); bs = np.array([v["stall_duration_s"] for v in sc])
            br = [v["rungs"] for v in b]
            line = dict(arm=arm, strat=strat, n=len(sel), browser=dict(vmaf=bv.mean(), kbps=bk.mean(), stall=bs.mean(), redo=np.mean([v["redo"] for v in b]),
                                                                          abandons=np.mean([v["abandons"] for v in b])))
            for c in cfgs:
                s = [res[c][f"{x['set']}:{x['pos']}"][arm] for x in sel]
                sv = np.array([v["vmaf"] for v in s]); sk = np.array([v["kbps"] for v in s]); ss = np.array([v["stall_s"] for v in s])
                pr = [[(a, b_) for a, b_ in zip(v["rungs"], r) if a is not None and b_ is not None] for v, r in zip(s, br)]     # indices played in both
                ag = np.array([np.mean([a == b_ for a, b_ in p]) for p in pr])
                ag1 = np.array([np.mean([abs(a - b_) <= 1 for a, b_ in p]) for p in pr])
                line[c] = dict(vmaf=sv.mean(), dv=boot(sv - bv, rec), kbps=sk.mean(), dk=boot(sk - bk, rec)[0], stall=ss.mean(), dstall=boot(ss - bs, rec),
                               agree=ag.mean(), agree_ci=boot(ag, rec)[1:], agree1=ag1.mean(), agree_win_ge90=float((ag >= 0.9).mean()),
                               rr=boot(ss / (ss + 100) - bs / (bs + 100), rec), rr_s=float(np.mean(ss / (ss + 100))), rr_b=float(np.mean(bs / (bs + 100))), dkci=boot(sk - bk, rec), redo=np.mean([v["redo"] for v in s]), abandons=np.mean([v["abandons"] for v in s]),
                               mean_rung_b=float(np.mean([np.mean([b_ for _, b_ in p]) for p in pr])), mean_rung_s=float(np.mean([np.mean([a for a, _ in p]) for p in pr])))
            rows.append(line)
    return rows


def fmt(rows, cfgs):
    out = []
    for r in rows:
        bw = r["browser"]
        out.append(f"{r['arm']:18s} {r['strat']:6s} n={r['n']:3d} | browser VMAF {bw['vmaf']:.2f}  kbps {bw['kbps']:.0f}  stall {bw['stall']:.3f}s  redownloads {bw['redo']:.1f}  abandons {bw['abandons']:.2f}")
        for c in cfgs:
            v = r[c]
            out.append(f"   {c:10s} VMAF {v['vmaf']:.2f} (sim-browser {v['dv'][0]:+.2f} [{v['dv'][1]:+.2f},{v['dv'][2]:+.2f}])  kbps {v['kbps']:.0f} ({v['dk']:+.0f} [{v['dkci'][1]:+.0f},{v['dkci'][2]:+.0f}])  "
                       f"stall {v['stall']:.3f}s ({v['dstall'][0]:+.3f} [{v['dstall'][1]:+.3f},{v['dstall'][2]:+.3f}])  rebuf-ratio {100*v['rr_s']:.3f}% ({100*v['rr'][0]:+.3f}pp [{100*v['rr'][1]:+.3f},{100*v['rr'][2]:+.3f}])")
            out.append(f"              rung agreement {100*v['agree']:.1f}% [{100*v['agree_ci'][0]:.1f},{100*v['agree_ci'][1]:.1f}], within 1 rung {100*v['agree1']:.1f}%, windows >=90%: {100*v['agree_win_ge90']:.0f}%;  "
                       f"redownloads {v['redo']:.1f}, abandons {v['abandons']:.2f}, mean rung browser/sim {v['mean_rung_b']:.2f}/{v['mean_rung_s']:.2f}")
    return "\n".join(out)


if __name__ == "__main__":
    wl = json.load(open(sys.argv[1]))
    cfgs = [a for a in sys.argv[2:] if not a.startswith("--")]
    rows = table(wl, cfgs)
    print(fmt(rows, cfgs))
    if "--json" in sys.argv:
        pass
