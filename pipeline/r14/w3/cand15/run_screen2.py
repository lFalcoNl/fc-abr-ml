"""Screen runner with run manifests and inline scoring (PIPELINE_SPEED A7 + A10, coordinator 20:17Z): a thin adapter over the same screen code as run_screen.py
(v2 rows, ML instance = window i mod 5), with
  * settings from the command line, not the environment: --plan-k / --fc-dir / --rq-map go to sim15/settings15.CFG; a behaviour-changing R15_* variable in the
    environment refuses the run (fcabr.pipeline.manifest.refuse_stray_env; data-location variables R15_MAIN / R15_SELNPZ / R15_TRAIN6(_SHA) are allowed, their
    files are pinned by sha256 in the identity);
  * one manifest per output file (fcabr.pipeline.manifest.open_run / close_run): identity = list, variant levers, settings, sha256 of every input file (window
    list, forecaster nets, rq map, window npz files) and of every source file the session code loaded (taken after one warm-up session per variant, nothing written);
    resume skips only rows that carry the same run_key (done_keys);
  * rows scored inline (fcabr.pipeline.scoring.InlineScorer: main metrics -> V4 primary -> switch/rung-mix split, the same functions and checks as
    rescore_main -> rescore_v4 -> add_split), so a row is final when it is written.
  python3 -I run_screen2.py --list lists/d300.json --variants variants15_x.json --out d300_s1f100k76 [--shard K/N] [--plan-k 76] [--fc-dir DIR --rq-map FILE]
Rows: runs/m/<out>/<variant>.sKofN.jsonl (+ .manifest.json).  Needs the fcabr package (claude/r14-w6) on FCABR_PATH (default /home/user/fc-abr-w6/pipeline/r14/fcabr)."""
import argparse
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path.insert(0, os.environ.get("FCABR_PATH", "/home/user/fc-abr-w6/pipeline/r14/fcabr"))
from fcabr.pipeline import manifest as MF  # noqa: E402

ALLOWED = set(MF.ALLOWED_ENV) | {"R15_TRAIN6", "R15_TRAIN6_SHA"}


def loaded_sources() -> list[str]:
    """Source files of every loaded module under /home/user (this stack, the fable and main checkouts), excluding fcabr itself (pinned by its own commit)."""
    out = set()
    for m in list(sys.modules.values()):
        f = getattr(m, "__file__", None)
        if f and f.endswith(".py") and f.startswith("/home/user/") and "/fcabr/" not in f:
            out.add(str(Path(f).resolve()))
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", required=True)
    ap.add_argument("--variants", required=True, help="a variants15*.json file")
    ap.add_argument("--out", required=True, help="rows directory name under runs/m/")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--plan-k", type=int, default=None)
    ap.add_argument("--fc-dir", default=None)
    ap.add_argument("--rq-map", default=None)
    ap.add_argument("--bola-fix", action="store_true", help="audit-1 V1 BOLA port fix (sim15 Opts bola_fix), as the gate's dashjs_bola comparator rows (run_screen --bola-fix)")
    ap.add_argument("--fidelity", default=None, help="R16 browser-fidelity profile json (screen.set_fidelity); default none = unchanged")
    ap.add_argument("--heldout", action="store_true", help="held-out-instance re-check: per window the 4 ML instances other than i mod 5 (rows carry 'seed')")
    a = ap.parse_args()
    MF.refuse_stray_env(allowed=ALLOWED)
    sys.path.insert(0, str(W3 / "sim15"))
    import settings15
    cfg = {k: v for k, v in (("R15_PLAN_K", a.plan_k), ("R15_FC_DIR", a.fc_dir), ("R15_RQ_MAP", a.rq_map)) if v is not None}
    settings15.CFG.update({k: str(v) for k, v in cfg.items()})
    sys.path.insert(0, str(HERE))
    import screen as S
    import run15 as R
    S.set_list(a.list)
    k, n = map(int, a.shard.split("/"))
    vdef = json.loads(Path(a.variants).read_text())["variants"]
    vs = {v["name"]: v.get("levers", {}) for v in vdef}
    comps = {v["name"] for v in vdef if v.get("comparator")}      # comparator arms (screen.COMPARATORS, e.g. dashjs_bola): played by sim15.session, not an ML cell
    assert all(c in S.COMPARATORS for c in comps), comps
    S.VARIANTS.update({k_: lv for k_, lv in vs.items() if k_ not in comps})
    if a.bola_fix:                                                  # as run_screen.py --bola-fix (comparator rows only)
        import dataclasses
        R.SCREEN_OPTS_V2 = dataclasses.replace(R.SCREEN_OPTS_V2, bola_fix=True)
        cfg["bola_fix"] = True
    if a.fidelity:
        S.set_fidelity(a.fidelity)
        cfg["fidelity"] = str(Path(a.fidelity).resolve())
    R.init()
    mk = S.loader()
    wins = [w for w in json.loads(S.LIST.read_text())["windows"] if w["i"] % n == k]
    inputs = [str(S.LIST), str(Path(a.variants).resolve())]
    if a.fc_dir:
        inputs += [str(p) for p in sorted(Path(a.fc_dir).glob("rc8_lc_s*.pt"))]
    if a.rq_map:
        inputs.append(a.rq_map)
    if a.fidelity:
        inputs.append(str(Path(a.fidelity).resolve()))
    import puffer4
    sets = {w["set"] for w in json.loads(S.LIST.read_text())["windows"]}
    if os.environ.get("R15_SELNPZ"):                                # runner mode: the windows come from this npz only (sha-checked against lists/<list>_windows.sha256)
        inputs.append(os.environ["R15_SELNPZ"])
    else:
        inputs += [str(puffer4.CACHE / f"windows6_{s}.npz") for s in sorted(sets - {"train6"})]
    if "train6" in sets and not os.environ.get("R15_SELNPZ"):     # runner mode: train6 windows are inside the sha-checked npz above
        inputs.append(os.environ.get("R15_TRAIN6") or str(Path(os.environ.get("R15_MAIN", "/home/user/fc-abr")) / "datasets" / "puffer" / "windows6_train6.npz"))
    from fcabr.pipeline.scoring import InlineScorer
    sc = InlineScorer(W3)
    rows_dir = HERE / "runs" / "m" / a.out
    rows_dir.mkdir(parents=True, exist_ok=True)
    tr0 = mk(wins[0]["set"], wins[0]["pos"]) if wins else None
    outs = {}
    for name, lv in vs.items():
        S.play_one_v2(tr0, name, wins[0]["i"] % 5)                    # warm-up: loads every module this variant's session uses (row discarded)
        ident = MF.identity("screen", "", inputs, code=loaded_sources(), seeds="heldout(not i%5)" if a.heldout else "imod", shard=(k, n),
                            params={"variant": name, "levers": lv, "list": S.LIST_NAME, "v2": True, "settings": cfg, "scoring": "fcabr InlineScorer (A10)"})
        f = rows_dir / f"{name}{'.ho' if a.heldout else ''}.s{k}of{n}.jsonl"
        m = MF.open_run(f, ident)
        outs[name] = (f, m["run_key"], MF.done_keys(f, m["run_key"], key_fields=("i", "seed") if a.heldout else ("i",)))
    for w in wins:
        seeds = [sd for sd in range(5) if sd != w["i"] % 5] if a.heldout else [w["i"] % 5]
        need = [(x, sd) for x in vs for sd in seeds if ((w["i"], sd) if a.heldout else (w["i"],)) not in outs[x][2]]
        if not need:
            continue
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"], (tr.name, w["name"])
        t0 = time.perf_counter()
        for x, sd in need:
            t1 = time.perf_counter()
            m, alt, st = S.play_one_v2(tr, x, sd)
            row = {"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": x, "v": 2, "m": m, "alt": alt, "st": st,
                   "secs": round(time.perf_counter() - t1, 3)}
            if a.heldout:
                row["seed"] = sd
            row = sc.finalize(row)
            row["run_key"] = outs[x][1]
            with outs[x][0].open("a") as fh:
                fh.write(json.dumps(row) + "\n")
        print(time.strftime("%H:%M:%S"), "window", w["i"], f"{time.perf_counter() - t0:.1f}s", flush=True)
    for x in vs:
        MF.close_run(outs[x][0])
    sc.close()
    print("DONE", a.shard, flush=True)


if __name__ == "__main__":
    main()
