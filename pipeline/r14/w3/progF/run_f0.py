"""Program F0 runner: srch anchor (srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2) with the scenario paths replaced per progF/f0_blend.py, on the subB windows of
SEL (oracle15/lists/subB.json: 150 slow + 150 normal).  Rows in cand15's v2 layout (unscored; then cand15/rescore_main.py progF/runs).  Sharded, resumable.
  python3 -I run_f0.py K/N [spec,spec,...]"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "cand15")]
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import f0_blend as FB  # noqa: E402

ANCHOR = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2"
SPECS = ["blend:0", "blend:0.25", "blend:0.5", "blend:0.75", "blend:1", "shift:2", "shift:4", "shift:-2", "shift:-4", "depth:0", "depth:0.5", "smooth:6",
         "level"]
RUNS = HERE / "runs"


def key_of(spec):
    return "f0_" + spec.replace(":", "").replace("-", "m").replace(".", "p").replace("|", "_")


def split(spec):
    """'blend:1|ab_a1' -> ('blend:1', {'ab_a1': 1}): extra levers of the anchor (existing ablation levers only)."""
    base, *ex = spec.split("|")
    assert all(e in ("ab_a1", "srch_abm") for e in ex), ex
    return base, {e: 1 for e in ex}


def done_of(f):
    d = set()
    if f.exists():
        for l in f.read_text().splitlines():
            try:
                d.add(json.loads(l)["i"])
            except ValueError:
                pass
    return d


def main():
    k, n = map(int, sys.argv[1].split("/"))
    specs = sys.argv[2].split(",") if len(sys.argv) > 2 else SPECS
    S.set_list("sel")
    allv = {v["name"]: v["levers"] for v in json.loads((W3 / "cand15" / "variants15.json").read_text())["variants"]}
    lv = allv[ANCHOR]
    RUNS.mkdir(exist_ok=True)
    R.init()
    FB.install_clock()
    mk = S.loader()
    sub = json.loads((W3 / "oracle15" / "lists" / "subB.json").read_text())
    ids = set(sub["slow"]) | set(sub["normal"])
    wins = [w for w in json.loads(S.LIST.read_text())["windows"] if w["i"] in ids and w["i"] % n == k]
    files = {sp: RUNS / f"{key_of(sp)}.s{k}of{n}.jsonl" for sp in specs}
    todo = {sp: done_of(files[sp]) for sp in specs}
    orig = R.ml_session
    for w in wins:
        need = [sp for sp in specs if w["i"] not in todo[sp]]
        if not need:
            continue
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"]
        t0 = time.perf_counter()
        for sp in need:
            def ml_session(w_, seed, lv_, o=R.SCREEN_OPTS, sp=sp):
                c = R.cand15(seed, lv_)
                c.policy.set_f0(FB.BlendWorld(w_, split(sp)[0], c.policy._srch.K))
                return R.sim15.run_session15(R.sim14._watch(c.policy), c.fetch_rule, w_, c.first_rung(), False, o)
            R.ml_session = ml_session
            S.VARIANTS[key_of(sp)] = {**lv, **split(sp)[1]}
            t1 = time.perf_counter()
            try:
                m, alt, st = S.play_one_v2(tr, key_of(sp), w["seed"])
            finally:
                R.ml_session = orig
                for c_ in R._BUILT.values():                                    # cached candidates: drop the world
                    c_.policy._dbg = None
            row = {"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": key_of(sp), "v": 2, "m": m, "alt": alt, "st": st,
                   "secs": round(time.perf_counter() - t1, 3)}
            with files[sp].open("a") as fh:
                fh.write(json.dumps(row) + "\n")
        print(time.strftime("%H:%M:%S"), "window", w["i"], f"{time.perf_counter() - t0:.1f}s", flush=True)
    print("DONE", k, n, flush=True)


main()
