"""Audit-1 multi-seed rows -> one row per window and ML cell: the mean over the 5 ML seeds of every numeric metric (m, alt, st scalars), so that score_screen.py /
analysis14 (one paired row per window and arm, recording-clustered bootstrap) run unchanged.  Comparator rows (seed-free) are copied from runs/<list>_v2.
Rows must be rescored with main's metrics first (rescore_main.py runs/<list>_v2ms).  A cell is merged only when every window has every seed.
  python3 -I merge_seeds.py LIST [SEEDS=0,1,2,3,4] [--bola-fix] [--out=DIR] [--heldout | --imod]   ->  runs/<DIR or list_v2msavg>/<key>.jsonl (+ comparator files)
--bola-fix: dashjs_bola rows from runs/<list>_v2bf (audit-1 V1 fixed port) instead of runs/<list>_v2."""
import glob
import json
import shutil
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = "main@53b0c107+v4lead0.33"      # rows rescored by rescore_main.py then rescore_v4.py


def mean_dict(ds):
    out = {}
    for k, v in ds[0].items():
        vals = [d.get(k) for d in ds]
        if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in vals):
            out[k] = sum(vals) / len(vals)
        elif all(isinstance(x, dict) for x in vals):
            out[k] = mean_dict(vals)
        elif all(x == vals[0] for x in vals) and not isinstance(vals[0], list):
            out[k] = vals[0]
    return out


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    bf = "--bola-fix" in sys.argv
    lst = args[0]
    seeds = [int(x) for x in (args[1] if len(args) > 1 else "0,1,2,3,4").split(",")]
    src, base = HERE / "runs" / f"{lst}_v2ms", HERE / "runs" / f"{lst}_v2"
    out = next((x.split("=", 1)[1] for x in sys.argv if x.startswith("--out=")), f"{lst}_v2msavg")     # re-check on fresh seeds: own dir
    dst = HERE / "runs" / out
    dst.mkdir(exist_ok=True)
    W = json.loads((HERE / "lists" / f"{lst}.json").read_text())["windows"]
    wins = {w["i"] for w in W}
    ho = "--heldout" in sys.argv          # amendment c6dc66ca+: per window drop its selection instance (1-seed screens use w["seed"]): 4 held-out instances
    sel_seed = {w["i"]: int(w["seed"]) for w in W}
    im = "--imod" in sys.argv                 # audit-2 / DECISIONS 10:20Z: acceptance, gates and stop use analysis14's imod rule; seed-mean is descriptive
    by = defaultdict(lambda: defaultdict(dict))                      # key -> i -> seed -> row
    for f in sorted(glob.glob(str(src / "*.jsonl"))):
        for l in open(f):
            r = json.loads(l)
            assert r.get("metrics") == MAIN, (f, "rescore first")
            if r["seed"] in seeds:                                   # only the requested seeds (seeds 0-4 and 5-9 share runs/<list>_v2ms)
                by[r["key"]][r["i"]][r["seed"]] = r
    for key, d in sorted(by.items()):
        if im:                                # registered analysis14 estimator (ml_seed_rule 'imod'): the ML score of window i is instance i mod 5
            want = lambda i: {i % 5}          # noqa: E731
        else:
            want = (lambda i: set(seeds) - {sel_seed[i]}) if ho else (lambda i: set(seeds))
        if set(d) != wins or any(not want(i) <= set(d[i]) for i in d):
            print("incomplete", key, len(d), "windows")
            continue
        rows = []
        for i in sorted(d):
            ss = sorted(want(i))
            rs = [d[i][s] for s in ss]
            r0 = rs[0]
            rows.append({"i": i, "name": r0["name"], "stratum": r0["stratum"], "key": key, "v": 2, "metrics": MAIN, "seeds": ss,
                         "m": mean_dict([r["m"] for r in rs]), "m_mode": "onscreen_primary",
                         "alt": {md: mean_dict([{**r["m"], **r["alt"].get(md, {})} for r in rs]) for md in ("onscreen_tw", "last_download", "strict_in_time")},
                         "st": mean_dict([r["st"] for r in rs])})
        (dst / f"{key}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
        print("merged", key, len(rows), "windows x", len(seeds), "seeds")
    for f in glob.glob(str(dst / "dashjs_*.jsonl")) + glob.glob(str(dst / "released_*.jsonl")):
        Path(f).unlink()
    bola = glob.glob(str(HERE / "runs" / f"{lst}_v2bf" / "dashjs_bola*.jsonl")) if bf else glob.glob(str(base / "dashjs_bola*.jsonl"))
    if bf and not bola:
        raise SystemExit("--bola-fix: no runs/<list>_v2bf/dashjs_bola rows")
    for f in glob.glob(str(base / "dashjs_throughput*.jsonl")) + bola + glob.glob(str(base / "released_*.jsonl")):
        shutil.copy(f, dst / Path(f).name)
    print("comparators copied; BOLA from", "v2bf (fixed port)" if bf else "v2")


if __name__ == "__main__":
    main()
