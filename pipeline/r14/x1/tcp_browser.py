"""R14 X1 B-fix descriptive: browser Fugu TCP_INFO (server log at request arrival) vs the trace capacity and the previous chunk's goodput, on burned
windows (v1bola/windows.py list: pilot, parity40, precheck).   python3 -I tcp_browser.py BURNED.json W1RO OUT.json"""
import gzip, json, sys
from pathlib import Path
import numpy as np
sys.path[:0] = ["/home/user/fc-abr/pipeline"]
from puffer4 import CACHE
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "w3" / "v1bola"))
import v1lib as V  # noqa: E402  (W3 tolerant reader of multi-member / truncated gz logs)

L = json.load(open(sys.argv[1])); w1 = sys.argv[2]
z = {s: np.load(CACHE / f"windows6_{s}.npz") for s in ("rp13", "rp9")}
byrun = {}
for x in L:
    byrun.setdefault(x["run"], {})[x["i"]] = x
rows = []
for run, m in sorted(byrun.items()):
    kind = run.split("_")[0]
    p = Path(f"{w1}/realdash14/results/{kind}/{run}.jsonl.logs.jsonl.gz")
    for d in V.iter_windows(p):
        x = m.get(d["i"])
        if x is None or "fugu" not in d["logs"]:
            continue
        f = d["logs"]["fugu"]
        cap = np.asarray(z[x["set"]]["cap"][x["pos"]], float)
        req = f["extra"]["requests"]
        t0 = req[0]["start"] / 1e3
        srv = f["server"]
        for j in range(1, len(req)):
            a, b = req[j - 1], req[j]
            # server reading for request j: match by order (server log is in request order)
            if j >= len(srv):
                break
            s = srv[j]
            if s["seg"] != b["index"] or s["rung"] != b["rung"]:
                continue
            tc = s["tcp"]
            if tc is None:
                continue
            gp = a["bytes"] * 8 / 1e3 / max((a["end"] - a["first_byte"]) / 1e3, 1e-3)        # kbit/s, browser goodput of the previous chunk
            te = a["end"] / 1e3 - t0
            ci = int(max(0.0, te - 1e-3)) % len(cap)
            rows.append(dict(slow=x["slow"], dr=tc["delivery_rate_Bps"] * 8 / 1e3, gp=gp, cap_end=cap[ci], dur=(a["end"] - a["first_byte"]) / 1e3,
                             idle=(b["start"] - a["end"]) / 1e3, rtt=tc["rtt_us"] / 1e3, minrtt=tc["min_rtt_us"] / 1e3, infl=tc["in_flight"], cwnd=tc["cwnd"]))
R = {k: np.array([r[k] for r in rows], float) for k in rows[0]}
out = {"n": len(rows)}
def q(v): return [round(float(x), 3) for x in np.quantile(v, [0.1, 0.25, 0.5, 0.75, 0.9])]
for nm, msk in (("all", np.ones(len(rows), bool)), ("slow", R["slow"] == 1), ("normal", R["slow"] == 0)):
    lr_gp = np.log(R["dr"][msk] / R["gp"][msk]); lr_cap = np.log(R["dr"][msk] / R["cap_end"][msk]); lgc = np.log(R["gp"][msk] / R["cap_end"][msk])
    out[nm] = {"n": int(msk.sum()), "log(dr/gp) q10..q90": q(lr_gp), "log(dr/cap_end) q10..q90": q(lr_cap), "log(gp/cap_end)": q(lgc),
               "corr(log dr, log cap_end)": round(float(np.corrcoef(np.log(R['dr'][msk]), np.log(R['cap_end'][msk]))[0, 1]), 3),
               "corr(log gp, log cap_end)": round(float(np.corrcoef(np.log(R['gp'][msk]), np.log(R['cap_end'][msk]))[0, 1]), 3),
               "in_flight==0 share": round(float((R["infl"][msk] == 0).mean()), 3)}
    for lo, hi in ((0, 0.5), (0.5, 2), (2, 1e9)):
        mm = msk & (R["dur"] >= lo) & (R["dur"] < hi)
        if mm.sum() > 20:
            out[nm][f"dur[{lo},{hi}) n={int(mm.sum())} log(dr/cap_end)"] = q(np.log(R["dr"][mm] / R["cap_end"][mm]))
            out[nm][f"dur[{lo},{hi}) log(gp/cap_end)"] = q(np.log(R["gp"][mm] / R["cap_end"][mm]))
Path(sys.argv[3]).write_text(json.dumps(out, indent=1))
np.savez(Path(sys.argv[3]).with_suffix(".npz"), lr=np.log(R["dr"] / R["cap_end"]), dur=R["dur"], slow=R["slow"])   # B0 noise samples
print(json.dumps(out, indent=1))
