"""R14 W3 dev-holdout gate look: PLAY side (prepared, not run). One look on the 1500 holdout14b windows of the 2024-05 dev week.

  python3 -I run_gate14.py check   --cand NAME                     verify list + npz sha256s (refuse on mismatch), pins, frozen files; loads NO window
  python3 -I run_gate14.py play    --cand NAME --shard K/N         resumable rows results/<cand>/rows/<arm>.shardK.jsonl (one process)
  python3 -I run_gate14.py launch  --cand NAME [--procs 3]         check, then start N detached play processes (setsid, nice 19, logs/)
  python3 -I run_gate14.py gzip    --cand NAME                     merge shards -> results/<cand>/<arm>.jsonl.gz (idempotent)
  python3 -I run_gate14.py status  --cand NAME
  --standin: dev-train stand-ins instead (first --n 6 even rp9 positions of round1/devtrain_sample.json 'all'); never touches the dev week
             files; rows -> results_standin/<cand>/. The list/npz sha256 checks are skipped in this mode (the npz is not even opened).

Candidate NAME = sim14/frozen/NAME_variant.json + sim14/frozen/r14_shared_NAME.json, built by candidate14.build; ML unit = seed (list index k) % 5.
Row i = index k in holdout14b.json (0..1499), "pos" = position in windows6_dev14x.npz. Sim14 settings as rounds 8-13 (K=50, start after 1 segment,
no first-download model, dashjs14 arms, W2 metrics pinned by origin/main's manifest; refuses if the pins do not verify).
"""
from __future__ import annotations

import argparse
import datetime as dt
import gzip
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace

os.environ["SIM14_DASHJS"] = "dashjs14"
HERE = Path(__file__).resolve().parent
W3 = HERE.parent
FROZEN = W3 / "sim14" / "frozen"
LIST = W3 / "devweek14" / "lists" / "holdout14b.json"
NPZ = Path("/home/user/fc-abr/datasets/puffer/windows6_dev14x.npz")
SHA_LIST = "4896d0dbae41ee2ea37a2371ac5f454ebcf9e9ae91de91b960f5073a32eae68a"      # LEDGER main a15245e5
SHA_NPZ = "f0257feab24f65aa3e340b2231d76a0245bff225e7878f9b7570d6a11e4d27a3"
KEEP = 40000
ARMS = ["ml", "dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu", "released_bba", "released_mpc"]
sys.path.insert(0, str(W3 / "round8"))
sys.path.insert(0, str(W3 / "sim14"))


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def require_sha(p: Path, want: str, what: str) -> str:
    got = sha256_file(p)
    if got != want:
        raise SystemExit(f"REFUSING: {what} sha256 {got} != LEDGER {want} ({p})")
    return got


def outdir(a) -> Path:
    return HERE / ("results_standin" if a.standin else "results") / a.cand


def cells(a) -> list[dict]:
    """[{i, pos, name, slow}]"""
    if a.standin:
        smp = json.loads((W3 / "round1/devtrain_sample.json").read_text())
        ps = [p for s, p in smp["all"] if s == "rp9" and p % 2 == 0][: a.n]
        assert len(ps) == a.n and all(p % 2 == 0 for p in ps)
        return [{"i": k, "pos": p, "name": None, "slow": bool(k % 2)} for k, p in enumerate(ps)]
    L = json.loads(LIST.read_text())
    assert len(L["positions"]) == len(L["names"]) == len(L["slow"]) == 1500
    return [{"i": k, "pos": p, "name": n, "slow": bool(s)} for k, (p, n, s) in enumerate(zip(L["positions"], L["names"], L["slow"]))]


def check(a) -> dict:
    info = {"cand": a.cand, "standin": a.standin}
    for f in (FROZEN / f"{a.cand}_variant.json", FROZEN / f"r14_shared_{a.cand}.json"):
        if not f.exists():
            raise SystemExit(f"REFUSING: frozen file missing: {f}")
        info[f.name] = sha256_file(f)
    if not a.standin:
        info["holdout14b_sha256"] = require_sha(LIST, SHA_LIST, "holdout14b.json")
        info["npz_sha256"] = require_sha(NPZ, SHA_NPZ, "windows6_dev14x.npz")
        assert len(cells(a)) == 1500 and max(c["pos"] for c in cells(a)) < KEEP
    import score14
    score14.verify()                                           # refuses on any mismatch with origin/main's manifest (fetches main)
    info["metrics_pins"] = {"source": score14._SRC.get("source"), "vs_git": score14.verify_against_git()}
    if not all(info["metrics_pins"]["vs_git"].values()):
        raise SystemExit(f"REFUSING: metrics pins differ from origin/main: {info['metrics_pins']}")
    return info


class Loader:
    def __init__(self, standin: bool):
        self.standin = standin
        import sim14
        sim14.init()
        self.sim14 = sim14
        if standin:
            return
        import numpy as np
        import puffer6
        puffer6.FIRST_DAY["dev14x"], puffer6.KEEP6["dev14x"] = dt.date(2024, 5, 1), KEEP
        puffer6.SEALED_OK = True
        from puffer4 import CACHE
        assert Path(CACHE) / "windows6_dev14x.npz" == NPZ, (CACHE, NPZ)
        z = np.load(NPZ)
        self.cache = {k: z[k] for k in ("names", "cap", "rtt")}      # read once (puffer6.load re-reads the npz arrays per window otherwise)
        self.p6 = puffer6
        puffer6.np = SimpleNamespace(load=lambda p: self.cache)       # puffer6.load only uses np.load

    def window(self, c):
        if self.standin:
            return self.sim14._D["C"].window("rp9", c["pos"])
        w = self.p6.load("dev14x", [c["pos"]])[0]
        assert w.name == c["name"], (w.name, c["name"])
        return w


def install(cand: str):
    import run8
    import sim14
    import candidate14 as CAND
    run8.install_ml()
    built = {}

    def ml_candidate(seed):
        if seed not in built:
            built[seed] = CAND.build(f"ml_s{seed}", FROZEN / f"{cand}_variant.json", FROZEN / f"r14_shared_{cand}.json")
        return built[seed]
    sim14.ml_candidate = ml_candidate                              # run8's policy_for -> sim14.policy_for("ml") -> this


def play_row(sim14, arm: str, c: dict, w) -> dict:
    n0 = sim14.STATS["not_playing"]
    seed = c["i"] % 5
    t0 = time.perf_counter()
    m = sim14.score14.score14(sim14.session("ml", w, seed) if arm == "ml" else sim14.session(arm, w), sim14.K)
    r = {"arm": arm, "i": c["i"], "pos": c["pos"], "name": w.name, "slow": c["slow"], "m": m}
    if arm == "ml":
        r["seed"] = seed
    r["not_playing_decisions"] = sim14.STATS["not_playing"] - n0
    r["secs"] = round(time.perf_counter() - t0, 3)
    return r


def rows_of(d: Path, arm: str) -> dict[int, dict]:
    out = {}
    g = d / f"{arm}.jsonl.gz"
    if g.exists():
        with gzip.open(g, "rt") as f:
            for l in f:
                if l.strip():
                    r = json.loads(l); out[r["i"]] = r
    for f in sorted((d / "rows").glob(f"{arm}.shard*.jsonl")):
        for l in f.read_text().splitlines():
            if l.strip():
                r = json.loads(l); out[r["i"]] = r
    return out


def play(a):
    k, n = map(int, a.shard.split("/"))
    d = outdir(a); (d / "rows").mkdir(parents=True, exist_ok=True)
    info = check(a)
    (d / f"check.shard{k}.json").write_text(json.dumps(info, indent=1, sort_keys=True))
    ld = Loader(a.standin)
    install(a.cand)
    sim14 = ld.sim14
    todo = [c for c in cells(a) if c["i"] % n == k]
    done = {arm: set(rows_of(d, arm)) for arm in ARMS}
    files = {arm: d / "rows" / f"{arm}.shard{k}.jsonl" for arm in ARMS}
    for c in todo:
        need = [arm for arm in ARMS if c["i"] not in done[arm]]
        if not need:
            continue
        w = ld.window(c)
        for arm in need:
            r = play_row(sim14, arm, c, w)
            with files[arm].open("a") as f:
                f.write(json.dumps(r) + "\n")
        print(time.strftime("%H:%M:%S"), "done", c["i"], f"stats {sim14.STATS}", flush=True)
    print("SHARD DONE", k, flush=True)


def gz(a):
    d = outdir(a)
    for arm in ARMS:
        rows = rows_of(d, arm)
        if not rows:
            continue
        with gzip.open(d / f"{arm}.jsonl.gz", "wt") as g:
            for i in sorted(rows):
                g.write(json.dumps(rows[i]) + "\n")
        for f in (d / "rows").glob(f"{arm}.shard*.jsonl"):
            f.unlink()


def status(a):
    d = outdir(a); tot = len(cells(a))
    for arm in ARMS:
        print(f"{arm:20s} {len(rows_of(d, arm))}/{tot}")


def launch(a):
    info = check(a)
    d = outdir(a); (d / "logs").mkdir(parents=True, exist_ok=True)
    print(json.dumps(info, indent=1))
    for k in range(a.procs):
        cmd = ["nice", "-n", "19", sys.executable, "-I", str(HERE / "run_gate14.py"), "play", "--cand", a.cand, "--shard", f"{k}/{a.procs}"]
        if a.standin:
            cmd += ["--standin", "--n", str(a.n)]
        with open(d / "logs" / f"play{k}.log", "ab") as lg:
            p = subprocess.Popen(cmd, stdout=lg, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True, cwd=str(HERE))
        print("started shard", k, "pid", p.pid)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["check", "play", "launch", "gzip", "status"])
    ap.add_argument("--cand", required=True)
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--procs", type=int, default=3)
    ap.add_argument("--standin", action="store_true")
    ap.add_argument("--n", type=int, default=6)
    a = ap.parse_args()
    if a.procs > 3:
        raise SystemExit("at most 3 processes")
    if a.cmd == "check":
        print(json.dumps(check(a), indent=1))
    else:
        {"play": play, "launch": launch, "gzip": gz, "status": status}[a.cmd](a)


if __name__ == "__main__":
    main()
