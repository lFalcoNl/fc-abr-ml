"""X3 decision screen: the pick (K50) on the windows of an X3 list (default lists/D300.json, a subset of SEL), ML instance = window i mod NS.
Rows exactly like cand15/run_screen.py --v2 (i, name, stratum, key, v, m, alt, st, secs, seed) -> $X3_OUT/rows/TAG/pick.sK of N.jsonl; resumable.
Run under x3run.py for a variant forecaster (R15_FC_DIR / R15_RQ_MAP), plainly for the g8c pick (equivalence check vs W3's committed rows).
  python3 -I x3screen.py TAG K/N [--list lists/D300.json] [--ns 2]"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAND = HERE.parent / "w3" / "cand15"
sys.path.insert(0, str(CAND))
import screen as S  # noqa: E402
import run15 as R  # noqa: E402

PICK = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tag")
    ap.add_argument("shard")
    ap.add_argument("--list", default=str(HERE / "lists" / "D300.json"))
    ap.add_argument("--ns", type=int, default=2)
    a = ap.parse_args()
    plan_k = int(os.environ.get("R15_PLAN_K", "50"))          # N6 (R15 Stage 1): K76
    k, n = map(int, a.shard.split("/"))
    S.set_list("sel")
    R.init()
    mk = S.loader()
    S.VARIANTS.update({v["name"]: v["levers"] for v in json.loads((CAND / "variants15_k76.json").read_text())["variants"]})
    sel = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
    wins = [sel[w["i"]] for w in json.loads(Path(a.list).read_text())["windows"]]
    out = Path(os.environ.get("X3_OUT", "/home/user/x3out")) / "rows" / a.tag
    out.mkdir(parents=True, exist_ok=True)
    f = out / f"{PICK}.s{k}of{n}.jsonl"
    done = {json.loads(l)["i"] for l in open(f)} if f.exists() else set()
    with open(f, "a") as fh:
        for j, w in enumerate(wins):
            if j % n != k or w["i"] in done:
                continue
            t1 = time.perf_counter()
            sd = w["i"] % a.ns
            m, alt, st = S.play_one_v2(mk(w["set"], w["pos"]), PICK, sd, False)
            row = {"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": PICK, "v": 2, "m": m, "alt": alt, "st": st,
                   "secs": round(time.perf_counter() - t1, 3), "seed": sd, "plan_k": plan_k}
            fh.write(json.dumps(row) + "\n")
            fh.flush()
    print("X3SCREEN DONE", a.tag, a.shard)


if __name__ == "__main__":
    main()
