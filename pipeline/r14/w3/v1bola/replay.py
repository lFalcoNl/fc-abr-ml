"""Teacher-forced decision replay of the dashjs14 port on the BROWSER's own request sequence (every request, replacement requests included):
before request n the port sees the downloads 0..n-1, the browser's buffer, idle gap and playing state, and its answer is compared with the rung
the browser actually requested for n.  Separates the port's rule logic from the simulator's network physics.  Sessions are cut at their first
abandonment (the aborted partial transfer is not in the log).
   python3 -I replay.py WINDOWS.json W1RO OUT.json [--fix]"""
import json, sys
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, str(Path(__file__).resolve().parent))
import v1lib as V

SEG = 2.0
EXACTBUF = "--exactbuf" in sys.argv
QC = 0.36 if "--qc" in sys.argv else 0.0


def replay_session(arm, log, fix, ff_clock):
    import dashjs14 as D
    S = V.sim_init()
    ev, rq = log["events"], log["extra"]["requests"]
    ab = log["extra"].get("abandons") or []
    ff = next((e["t"] for e in ev if e["type"] == "first_frame"), None)
    if ff is None:
        return []
    reqs = [{**q, "p_start": q["t_end"] - (q["end"] - q["start"]), "p_end": q["t_end"]} for q in rq]
    ab_idx = min((a.get("index", 10**9) for a in ab), default=None)
    pol = D.build(arm)
    pol.reset()
    D._HOOK["bola_fix"], D._HOOK["rep"] = fix, False
    rows = []
    mx = -1
    for n in range(1, min(len(reqs), 120)):
        last, cur = reqs[n - 1], reqs[n]
        rep_last = last["index"] <= mx
        mx = max(mx, last["index"])
        if ab_idx is not None and cur["index"] >= ab_idx and not any(r["index"] > cur["index"] for r in reqs[:n]):
            break                                                # cut at the first abandonment (the abandoned index)
        if ab_idx is not None and last["index"] == ab_idx:
            break
        gap = max(0.0, (cur["p_start"] - last["p_end"]) / 1000.0)
        if QC and cur["rung"] != last["rung"]:
            gap = max(0.0, gap - QC)                             # the consult precedes the quality-change dead time that sits inside the request gap
        playing = cur["p_start"] > ff
        b_post = (last["buffer_s"] or 0.0) + (0.0 if rep_last else SEG)
        stt = SimpleNamespace(buffer_s=b_post, last_rung=last["rung"], size_history_kbit=(last["bytes"] * 8 / 1000.0,),
                              download_history_s=((last["end"] - last["start"]) / 1000.0,), rtt_ms=(last["first_byte"] - last["start"]) * 1.0,
                              playing=playing, wait_override=gap if playing else 0.0, force_quality=cur["rung"])
        D._HOOK["rep"] = rep_last
        if EXACTBUF and pol.prev_playing:                        # feed the logged buffer at the end of the last download as the port's b_dip (b_dip = prev_b_req - dl)
            pol.prev_b_req = (last["buffer_s"] or 0.0) + (last["end"] - last["start"]) / 1000.0
        pol.quality = last["rung"]
        pol.decide(stt)
        mx_before = max(r["index"] for r in reqs[:n])
        rows.append(dict(n=n, idx=cur["index"], new=cur["index"] > mx_before, rep_last=rep_last, gap=gap, buf=b_post, pol=pol.decisions[-1], br=cur["rung"], last=last["rung"],
                         reason=pol.reasons[-1], ph=(pol.bola or {}).get("placeholder")))
    return rows


def main():
    wl = json.load(open(sys.argv[1]))
    w1 = sys.argv[2]
    fix = "--fix" in sys.argv
    V.sim_init()
    byrun = {}
    for x in wl:
        byrun.setdefault(x["run"], {})[x["i"]] = x
    out = {}
    for run, m in sorted(byrun.items()):
        for w in V.browser_logs(w1, run, ""):
            x = m.get(w["i"])
            if x is None or not all(a in w["logs"] for a in ("dashjs_bola", "dashjs_throughput")):
                continue
            key = f"{x['set']}:{x['pos']}"
            out[key] = dict(slow=x["slow"])
            for arm in ("dashjs_bola", "dashjs_throughput"):
                out[key][arm] = replay_session(arm, w["logs"][arm], fix, None)
    Path(sys.argv[3]).write_text(json.dumps(out))
    for arm in ("dashjs_bola", "dashjs_throughput"):
        for st in ("slow", "normal"):
            rs = [r for v in out.values() if (v["slow"] == (st == "slow")) for r in v[arm]]
            ag = sum(r["pol"] == r["br"] for r in rs)
            nw = [r for r in rs if r["new"]]; rp = [r for r in rs if not r["new"]]
            print(arm, st, len(rs), f"agree {100*ag/len(rs):.1f}%", f"new-seg {100*sum(r['pol']==r['br'] for r in nw)/max(1,len(nw)):.1f}% ({len(nw)})", f"replacement-req {100*sum(r['pol']==r['br'] for r in rp)/max(1,len(rp)):.1f}% ({len(rp)})")

main()
