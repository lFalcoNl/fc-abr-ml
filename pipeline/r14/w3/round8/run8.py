"""W3 round 8: re-baseline on the corrected simulator sim14 (K=50, start after 1 segment, no first-download model, dashjs14 arms, pinned W2 metrics).
Development only: dev-train EVEN positions (round1/devtrain_sample.json). Resumable (rows keyed by i in runs/<arm>.shard<K>.jsonl).

  python3 -I run8.py freeze                      write frozen/<vid>_variant.json + frozen/<vid>_shared.json (round-8 copies of candidate14.freeze output)
  python3 -I run8.py play --shard K/N [--smoke 3]  (smoke: first 3 sample cells, rows -> smoke/)
  python3 -I run8.py gzip
Arms: dashjs_throughput dashjs_bola released_robustmpc released_fugu released_bba released_mpc  +  ml_g0 ml_h2 ml_k3 ml_n2 (ML unit = seed i%5 only).
"""
from __future__ import annotations

import gzip
import json
import os
import sys
import time
from pathlib import Path

os.environ["SIM14_DASHJS"] = "dashjs14"
HERE = Path(__file__).resolve().parent
W3 = HERE.parent
SIM = W3 / "sim14"
sys.path.insert(0, str(SIM))
import sim14  # noqa: E402
import candidate14 as CAND  # noqa: E402

VIDS = {"g0": "round1/grid.json", "h2": "round2/grid.json", "k3": "round3/grid.json", "n2": "round4/grid_v2.json"}
COMP = sim14.COMPARATORS
ARMS = COMP + [f"ml_{v}" for v in VIDS]


def variant(vid):
    return next(v for v in json.loads((W3 / VIDS[vid]).read_text())["variants"] if v["id"] == vid)


def freeze():
    for vid in VIDS:
        v = variant(vid)
        vp = HERE / "frozen" / f"{vid}_variant.json"
        vp.write_text(json.dumps(v, indent=1, sort_keys=True))
        cfg = {"name": f"r8_shared_{vid}", "variant_id": v["id"], "variant_sha256": CAND.variant_sha(v), "variant_source_sha256": v.get("sha256"),
               "media": CAND._media_block(),
               "models_sha256": {m: CAND.sha((CAND.L.BASE / m).read_bytes()) for m in CAND.model_paths(v["specs"])},
               "code_sha256": {f"{r}:{f}": CAND.sha((CAND._root(r) / f).read_bytes()) for r, f in CAND.CODE_FILES},
               "abr_v2_src_tree_sha256": CAND.src_tree_sha256()}
        cfg["sha256"] = CAND.config_sha(cfg)
        (HERE / "frozen" / f"{vid}_shared.json").write_text(json.dumps(cfg, indent=1, sort_keys=True) + "\n")
        print(vid, cfg["sha256"][:12], v.get("sha256", "")[:12])


_C = {}


def install_ml():
    def ml_candidate(seed):
        key = (sim14_cur[0], seed)
        if key not in _C:
            vid = sim14_cur[0]
            _C[key] = CAND.build(f"ml_s{seed}", HERE / "frozen" / f"{vid}_variant.json", HERE / "frozen" / f"{vid}_shared.json")
        return _C[key]
    sim14.ml_candidate = ml_candidate
    # sim14.policy_for expects ladder14/dashjs.py class names (DashThroughput/DashBola); dashjs14 exposes build(arm). Build the dashjs14 arms here
    # (strategy throughput / bola, AbandonRequestsRule as fetch rule) and add dashjs14's BOLA-pause / 500 ms polling player_step hook
    # (install_sim with first_rung=None: sim14's own wrapper forces the first rung, DASH_FIRST_RUNG=2).
    import dashjs14 as D
    D.install_sim(startup_buffer_s=2.0, first_rung=None, first_dl=False)
    orig = sim14.policy_for

    def policy_for(arm, seed=0):
        if arm in ("dashjs_throughput", "dashjs_bola"):
            if arm not in sim14._D["pols"]:
                sim14._D["pols"][arm] = D.build(arm)
            pol = sim14._D["pols"][arm]
            return sim14._watch(pol), pol.fetch_rule, sim14.DASH_FIRST_RUNG
        return orig(arm, seed)
    sim14.policy_for = policy_for


sim14_cur = [None]


def play(arm, split, i, w):
    n0 = sim14.STATS["not_playing"]
    if arm.startswith("ml_"):
        sim14_cur[0] = arm[3:]
        seed = i % 5
        m = sim14.score14.score14(sim14.session("ml", w, seed), sim14.K)
        row = {"arm": arm, "split": split, "i": i, "name": w.name, "seed": seed, "m": m, "ml": m}
    else:
        m = sim14.score14.score14(sim14.session(arm, w), sim14.K)
        row = {"arm": arm, "split": split, "i": i, "name": w.name, "m": m}
    row["not_playing_decisions"] = sim14.STATS["not_playing"] - n0
    return row


def cells(smoke=0):
    smp = json.loads((W3 / "round1/devtrain_sample.json").read_text())
    seen, out = set(), []
    for st in ("all", "hard"):
        for s, i in smp[st]:
            assert i % 2 == 0, (s, i)                          # dev-train even positions only
            if (s, i) not in seen:
                seen.add((s, i)); out.append((s, i))
    return out[:smoke] if smoke else out


def run(shard, n, smoke):
    out = HERE / ("smoke" if smoke else "runs")
    out.mkdir(exist_ok=True)
    sim14.init(); install_ml()
    print("pins vs git:", sim14.score14.verify_against_git(), "manifest source:", sim14.score14._SRC.get("source"), flush=True)
    todo = [c for k, c in enumerate(cells(smoke)) if k % n == shard]
    files = {a: out / f"{a}.shard{shard}.jsonl" for a in ARMS}
    done = {a: ({(json.loads(l)["split"], json.loads(l)["i"]) for l in f.read_text().splitlines() if l.strip()} if f.exists() else set()) for a, f in files.items()}
    for split, i in todo:
        need = [a for a in ARMS if (split, i) not in done[a]]
        if not need:
            continue
        w = sim14._D["C"].window(split, i)
        for a in need:
            t0 = time.perf_counter()
            r = play(a, split, i, w); r["secs"] = round(time.perf_counter() - t0, 2)
            with files[a].open("a") as f:
                f.write(json.dumps(r) + "\n")
        print(time.strftime("%H:%M:%S"), "done", split, i, f"stats {sim14.STATS}", flush=True)
    print("SHARD DONE", shard, flush=True)


def gz():
    for d in ("runs", "smoke"):
        for a in ARMS:
            fs = sorted((HERE / d).glob(f"{a}.shard*.jsonl"))
            if not fs: continue
            rows = {}
            for f in fs:
                for l in f.read_text().splitlines():
                    if l.strip():
                        r = json.loads(l); rows[(r["split"], r["i"])] = r
            with gzip.open(HERE / d / f"{a}.jsonl.gz", "wt") as g:
                for i in sorted(rows): g.write(json.dumps(rows[i]) + "\n")
            for f in fs: f.unlink()


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "freeze": freeze()
    elif c == "gzip": gz()
    else:
        sh = sys.argv[sys.argv.index("--shard") + 1] if "--shard" in sys.argv else "0/1"
        k, n = map(int, sh.split("/"))
        sm = int(sys.argv[sys.argv.index("--smoke") + 1]) if "--smoke" in sys.argv else 0
        run(k, n, sm)
