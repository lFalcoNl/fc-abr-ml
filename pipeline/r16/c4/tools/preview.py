#!/usr/bin/env python3
"""R16 C4 firing preview (descriptive, decision level, NO outcomes): replay the frozen R15 ML's logged /decide inputs on
calib300 through the refill variants and count decisions whose rung would change (open loop: the logged session's
inputs, so later decisions do not see the changed buffer). Burned data only.

    python pipeline/r16/c4/tools/preview.py --logs DIR --w1 W1 --fcabr FCABR(with fcabr/variants) --split SPLIT --out pipeline/r16/c4
"""
import argparse, collections, json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import characterise as C  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    for a in ("--logs", "--w1", "--fcabr", "--split", "--out"):
        ap.add_argument(a, required=True)
    a = ap.parse_args()
    sys.path[:0] = [str(Path(a.w1) / "realdash14"), a.fcabr]
    import score_rows as SR
    from fcabr.adapters import DeciderSession
    from fcabr.variants import refill as RF
    sp = json.loads(Path(a.split).read_text())
    half = {i: "A" for i in sp["A"]} | {i: "B" for i in sp["B"]}
    starving = set(json.loads((Path(a.out) / "CHARACTERISE.json").read_text())["starving_ids"])
    out = {}
    for vp in sorted(RF.VARIANTS.glob("c4_*.json")):
        cnt = collections.Counter(); down = collections.Counter()
        for f in sorted(Path(a.logs).glob("*.logs.jsonl.gz")):
            wk = "rp13" if "_rp13_" in f.name else "rp9"
            for w in SR.iter_windows(f):
                i = w["i"] + C.OFF[wk]
                if "ml" not in w["logs"] or i not in half:
                    continue
                L = w["logs"]["ml"]; rq = L["extra"]["requests"]; off = rq[0]["end"] - rq[0]["t_end"]
                ff = next(e["t"] for e in L["events"] if e["type"] == "first_frame"); first = C.firsts(L)
                ds = DeciderSession(RF.build_controller(i % 5, vp))
                grp = [f"{half[i]}_{sp['stratum'][str(i)]}"] + (["starving"] if i in starving else [])
                for d in L["extra"]["decisions"]:
                    k = d["k"]; p = first.get(k - 1)
                    if p is None:
                        break
                    t = (p["end"] - p["start"]) / 1000
                    ds.record(type("D", (), {"rung": p["rung"], "size_kbit": p["bytes"] * 8 / 1000, "fetch_s": t, "final_s": t, "rtt_ms": p["first_byte"] - p["start"]})())
                    r = ds.decide(d["buffer_s"], k in first and (first[k]["start"] - off) >= ff)
                    for g in grp:
                        cnt[g] += 1; down[g] += r < d["rung"]
        out[vp.name] = {g: {"decisions": cnt[g], "lowered": down[g], "share": round(down[g] / max(1, cnt[g]), 4)} for g in sorted(cnt)}
    (Path(a.out) / "PREVIEW.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
