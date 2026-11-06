#!/usr/bin/env python3
"""Play trace windows through the dash.js harness; one JSON row per window, resumable (modeled on realplayer13/play.py).

    cd abr_v2 && python ../realdash14/play14.py --week rp9|rp13 --windows step15|<json file> --tag NAME [--lanes 8]
                  [--arms dashjs_throughput,dashjs_bola,robustmpc,fugu,ml] [--slice k/N]

A job is one window: every arm plays it once, in a per-window order drawn from a fixed seed (``order_seed``), on one lane
(so the arms of a window share a lane and run back to back). Rows go to ``<out>.jsonl`` (arms' event-log summaries) and the
full event logs (the format of pipeline/r14/metrics/EVENT_LOG_FORMAT.md) plus the harness extras to ``<out>.logs.jsonl.gz``.
The ML slot plays seed ``window_index mod 5`` of the candidate (``RP13_ML``, default r11c), as in RP13.
"""
from __future__ import annotations

import argparse
import hashlib
import gzip
import json
import multiprocessing as mp
import os
import random
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "realplayer13"))
sys.path.insert(0, str(REPO / "third_party" / "itu_p1203"))        # vendored P.1203 (p4.py, imported by the window loaders, needs it)
sys.path.insert(0, str(REPO / "pipeline"))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))

def sh(*cmd: str, check: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, check=check)


def prepare_host() -> None:
    """Idempotent host preparation (a container restart resets it): IP forwarding for mahimahi; free :8800 of THIS repo's own leftover
    segment servers (command line checked, nothing else is touched)."""
    sh("sysctl", "-w", "net.ipv4.ip_forward=1")
    sh("sysctl", "-w", "net.ipv4.tcp_congestion_control=bbr")
    cc = Path("/proc/sys/net/ipv4/tcp_congestion_control").read_text().strip()
    if cc != "bbr":
        raise SystemExit(f"tcp_congestion_control is {cc!r}, not bbr: refusing to play")
    out = sh("ss", "-ltnp").stdout
    import re
    for line in out.splitlines():
        if ":8800 " in line:
            m = re.search(r"pid=(\d+)", line)
            if m:
                pid = int(m.group(1))
                try:
                    cmd = Path(f"/proc/{pid}/cmdline").read_bytes().replace(b"\0", b" ").decode()
                except OSError:
                    continue
                if "server14.py" in cmd or "realplayer13/server.py" in cmd:
                    os.kill(pid, 15)
                    time.sleep(1)
                else:
                    raise SystemExit(f"port 8800 is held by an unrelated process (pid {pid}): {cmd[:120]}")


class RowSync:
    """Durability across container restarts: rows (and logs) are restored from, and pushed to, the worker's own branch (nothing else)."""

    def __init__(self, branch: str, out: Path, every: int = 4) -> None:
        self.branch, self.every, self.n = branch, every, 0
        self.files = [out, Path(str(out) + ".logs.jsonl.gz")]
        if sh("git", "fetch", "-q", "origin", branch).returncode == 0:
            for f in self.files:
                rel = str(f.resolve().relative_to(REPO))
                if sh("git", "cat-file", "-e", f"FETCH_HEAD:{rel}").returncode == 0 and not f.exists():
                    f.parent.mkdir(parents=True, exist_ok=True)
                    f.write_bytes(sh_bytes("git", "show", f"FETCH_HEAD:{rel}"))
                    print(f"restored {rel} from origin/{branch}", flush=True)

    def tick(self, last: bool = False) -> None:
        self.n += 1
        if not last and self.n % self.every:
            return
        rels = [str(f.resolve().relative_to(REPO)) for f in self.files if f.exists()]
        sh("git", "checkout", "-q", "-B", self.branch)
        sh("git", "add", "-f", *rels)
        sh("git", "commit", "-q", "-m", f"pilot rows {self.branch} ({self.n} windows)")
        for attempt in range(4):
            if sh("git", "push", "-q", "-f", "origin", f"HEAD:refs/heads/{self.branch}").returncode == 0:
                return
            time.sleep(2 ** (attempt + 1))
        print("row push failed (rows stay local)", flush=True)


def sh_bytes(*cmd: str) -> bytes:
    return subprocess.run(cmd, cwd=REPO, capture_output=True, check=True).stdout


BLIND = os.environ.get("RD14_BLIND") == "1"       # official/final run: rows and play log carry no outcome summary (scoring happens centrally from the hashed logs)
DEFAULT_ARMS = ("dashjs_throughput", "dashjs_bola", "robustmpc", "fugu", "ml")


def arm_name(slot: str, i: int) -> str:
    """The harness arm string of a slot: native dash.js arms as they are, decision-service arms behind ``svc:``."""
    if slot.startswith("dashjs_"):
        return slot
    if slot == "ml":
        return f"svc:ml_s{i % 5}"
    if slot.startswith("ml_"):                                     # R17: one ML config per slot (ml_f1, ml_f2); config from RD14_ML_CONFIGS
        return f"svc:{slot}_s{i % 5}"
    return f"svc:{slot}"


def env_identity(chrome: Any) -> dict[str, Any]:
    """R17 G12: Chrome version + binary sha256 and torch version/build, logged in every row (the report asserts a single value per run)."""
    import torch
    cp = Path(str(chrome))
    return {"chrome_version": subprocess.run([str(cp), "--version"], capture_output=True, text=True).stdout.strip(), "chrome_sha256": hashlib.sha256(cp.read_bytes()).hexdigest(),
            "torch_version": torch.__version__, "torch_git": getattr(torch.version, "git_version", None), "torch_build_sha": hashlib.sha256(torch.__config__.show().encode()).hexdigest()[:16]}


def _lane(n: int, jobs: Any, results: Any) -> None:
    import harness14 as h
    import torch
    torch.set_num_threads(1)
    decider = h.Decider14(n)
    try:
        while (job := jobs.get()) is not None:
            out: dict[str, Any] = {"i": job["i"], "name": job["name"], "lane": n, "order": job["order"], "arms": {}, "logs": {}}
            for slot in job["order"]:
                res = None
                for attempt in range(3):                       # harness errors (no result, late start, lane start-up) are retried with a fresh Chromium;
                    try:                                       # an arm-caused failure is recorded, never retried silently
                        res = h.run_session(decider, f"w{job['i']}-{slot}", arm_name(slot, job["i"]), job["bw"], job["rtt"],
                                            job["n_segments"], job.get("play_s", 0.0))
                        break
                    except RuntimeError as e:
                        msg = str(e)
                        harness_err = any(x in msg for x in ("produced no result", "late start", "did not start", "Address already in use", "init.mp4 is not available"))   # init segment: infrastructure, before any ABR decision
                        print(f"session w{job['i']}-{slot} attempt {attempt}: {msg[:300]}", flush=True)
                        if not harness_err or attempt == 2:
                            out["arms"][slot] = {"arm": arm_name(slot, job["i"]), "error": msg[:2000], "attempts": attempt + 1}
                            break
                if res is None:
                    continue
                ev = res["events"]
                first = next((e["rung"] for e in ev if e["type"] == "segment_loaded" and e["index"] == 0), None)   # rung of the first download of segment 0
                out["arms"][slot] = {"arm": res["arm"], "summary": h.summary(res), "cpu_busy": res["cpu_busy"], "dropped": res.get("dropped"), "first_rung": first}
                if slot == "ml" or slot.startswith("ml_"):                 # frozen-tree hash of the ML arm in every row (gate14 refuses rows without it)
                    out["arms"][slot]["tree_sha256"] = (((res.get("extra") or {}).get("meta") or {}).get("candidate") or {}).get("tree_sha256")
                out["logs"][slot] = {k: res[k] for k in ("events", "extra", "server", "link", "played_s")}
            fr = {slot: a.get("first_rung") for slot, a in out["arms"].items() if "first_rung" in a}
            out["first_rung"] = fr
            if len(set(fr.values())) > 1:                                        # all arms must start at dash.js's default rung: flag, never hide
                out["first_rung_mismatch"] = True
                print(f"FIRST RUNG MISMATCH window {job['i']}: {fr}", flush=True)
            results.put(out)
    finally:
        decider.close()


def hash_order(arms: tuple[str, ...] | list[str], wid: int, prefix: str = "17:", suffix: str = "") -> list[str]:
    """Seeded permutation of the sorted arms, seed = sha256(prefix + str(window id) + suffix) (R18 screen: suffix \":<rep>\"; default suffix reproduces the R17 string)."""
    order = sorted(arms)
    random.Random(int(hashlib.sha256(f"{prefix}{wid}{suffix}".encode()).hexdigest(), 16)).shuffle(order)
    return order


def play(wins: list[Any], idx: list[int], arms: tuple[str, ...], n_lanes: int, out: Path, order_seed: int = 14, order_hash17: int | None = None, order_hash_prefix: str = "17:", order_hash_suffix: str = "",
         n_segments: int | None = None, slice_: tuple[int, int] | None = None, push_branch: str = "", play_s: float = 0.0,
         arm_orders: dict[int, list[str]] | None = None) -> None:
    import harness14 as h
    prepare_host()
    sync = RowSync(push_branch, out) if push_branch else None
    done: set[int] = set()
    if out.exists():
        done = {json.loads(x)["i"] for x in out.read_text().splitlines() if x.strip()}
    todo = [j for j in range(len(wins)) if idx[j] not in done and (slice_ is None or j % slice_[1] == slice_[0])]
    if not todo:
        return
    h.stage()
    env = env_identity(h.chrome14())
    server = h.SegmentServer()
    ctx = mp.get_context("spawn")
    jobs, results = ctx.Queue(), ctx.Queue()
    for j in todo:
        w = wins[j]
        order = list(arms)
        random.Random(order_seed * 1_000_003 + idx[j]).shuffle(order)
        if order_hash17 is not None:                             # R17 G7: a seeded permutation of the sorted arms, seed = sha256("17:" + window_id), window_id = list id + week offset
            order = hash_order(arms, idx[j] + order_hash17, order_hash_prefix, order_hash_suffix)
        if arm_orders and idx[j] in arm_orders:                  # per-machine arm_order from the freeze (mKK.json) wins over the seeded shuffle
            order = list(arm_orders[idx[j]])
            extra = [x for x in arms if x not in order]               # arms beyond the frozen order (descriptive dashjs_dynamic): inserted at seeded positions,
            if sorted(order + extra) != sorted(arms):                 # the frozen relative order of the other arms is untouched
                raise SystemExit(f"arm order of window {idx[j]} is not a permutation of the arms: {order}")
            rng = random.Random(order_seed * 7_000_001 + idx[j])
            for x in extra:
                order.insert(rng.randint(0, len(order)), x)
        jobs.put({"i": idx[j], "name": w.name, "order": order, "n_segments": n_segments, "play_s": play_s,
                  "bw": [x.bandwidth_kbps for x in w.samples], "rtt": [x.rtt_ms for x in w.samples]})
    lanes = [ctx.Process(target=_lane, args=(n, jobs, results)) for n in range(n_lanes)]
    for _ in lanes:
        jobs.put(None)
    for p in lanes:
        p.start()
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("a") as fh, gzip.open(str(out) + ".logs.jsonl.gz", "at") as lg:
        import queue
        for _ in todo:
            while True:
                try:
                    r = results.get(timeout=30)
                    break
                except queue.Empty:
                    dead = [p for p in lanes if p.exitcode not in (None, 0)]
                    if dead:
                        raise RuntimeError(f"a lane process exited with {dead[0].exitcode}") from None
            rec = json.dumps({"i": r["i"], "logs": r.pop("logs")})
            lg.write(rec + "\n")
            lg.flush()
            r["env"] = env
            r["row_sha256"] = hashlib.sha256(rec.encode()).hexdigest()           # integrity hash of the window's event logs (merge_score re-checks it)
            if BLIND:                                                            # official run: no outcome text in the rows or the play log
                for a_ in r["arms"].values():
                    a_.pop("summary", None)
            fh.write(json.dumps(r) + "\n")
            fh.flush()
            if BLIND:
                print(f"window {r['i']} lane {r['lane']}: " + " | ".join(f"{s}: {'FAILED ' + a['error'][:80] if 'error' in a else 'ok'}" for s, a in r["arms"].items()), flush=True)
            else:
                print(f"window {r['i']} lane {r['lane']}: " + " | ".join(f"{s}: {a.get('summary', 'FAILED ' + a.get('error', '')[:80])}" for s, a in r["arms"].items()), flush=True)
            if sync:
                sync.tick()
    for p in lanes:
        p.join()
    server.close()
    if sync:
        sync.tick(last=True)


def load_windows(week: str, idx: list[int]) -> list[Any]:
    import puffer6
    if os.environ.get("RD17_DATA"):                                   # R17: large window files are written outside the repo by materialize_r17.sh
        puffer6.CACHE = Path(os.environ["RD17_DATA"])
    if week == "rp9":
        import gate_rp9 as g
        puffer6.FIRST_DAY["rp9"], puffer6.KEEP6["rp9"] = g.first_day(), g.WINDOWS      # burned since R11-start
    elif week == "rp13":
        import datetime as dt
        puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000   # burned (LEDGER burn event)
    elif week == "dev4":                                            # R16 screen only: burned puffer4 dev split (datasets/puffer/windows4_dev.npz), same npz fields as windows6
        import numpy as np
        from abr.data.traces import Trace, TraceSample
        import hashlib
        npz = puffer6.CACHE / "windows4_dev.npz"
        if hashlib.sha256(npz.read_bytes()).hexdigest() != "ec18663fe224ebd0ecb51e9dba29c811421b7a933f4002510dd7ae9303934f75":
            raise SystemExit("windows4_dev.npz sha256 differs from the pinned file (realdash14/lists/screen_primary_w4dev.json)")
        z = np.load(npz)
        return [Trace(name=str(z["names"][i]), seed=0, samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0, packet_loss=0.0, cross_traffic=0.0)
                                                                      for b, r in zip(z["cap"][i], z["rtt"][i]))) for i in idx]
    else:
        raise SystemExit("--week must be rp9, rp13 or dev4 (development data only)")
    puffer6.SEALED_OK = True
    return puffer6.load(week, idx)


def indices(spec: str, n_max: int) -> list[int]:
    if spec.startswith("step"):
        return list(range(0, n_max, int(spec[4:])))
    return [int(x) for x in json.loads(Path(spec).read_text())]


def main() -> None:
    import sealed_guard
    sealed_guard.assert_absent()                               # R17: stage data/results/runs must not exist in a worker tree
    ap = argparse.ArgumentParser()
    ap.add_argument("--week", required=True, help="rp9 / rp13 (development weeks) or the drawn week's label when --windows-npz is given")
    ap.add_argument("--windows", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--lanes", type=int, default=8)
    ap.add_argument("--windows-npz", default="", help="prefix of sel14_<week>.npz/.json (selwin.py): the selected windows of the drawn week, indexed by list id (hash-verified)")
    ap.add_argument("--no-fast-switch", action="store_true", help="replicate mode: dash.js fastSwitchEnabled=false for all arms (descriptive, outside the Holm family)")
    ap.add_argument("--arms", default=",".join(DEFAULT_ARMS))
    ap.add_argument("--slice", default="")
    ap.add_argument("--order-hash17", action="store_true", help="R17 G7: per-window arm order = seeded permutation with seed sha256(\"17:\" + window id)")
    ap.add_argument("--order-hash-prefix", default="17:", help="prefix of the sha256 seed string of --order-hash17 (R17 \"17:\", R18 \"18:\")")
    ap.add_argument("--order-hash-suffix", default="", help="suffix of the --order-hash17 seed string (R18 screen \":<rep>\"); default \"\" = unchanged")
    ap.add_argument("--id-offset", type=int, default=0, help="week offset added to the list id for --order-hash17 (rp13 0, rp9 100000, dev4 200000)")
    ap.add_argument("--order-seed", type=int, default=14, help="seed of the per-window random arm order (R17: 17 + replay); every arm of a window plays in ONE invocation on one lane (interleaved)")
    ap.add_argument("--play-s", type=float, default=0.0, help="end every session when the media time reaches this many seconds (K=50: 100)")
    ap.add_argument("--push-branch", default="", help="restore rows from / push rows to this branch every 4 windows (durable across container restarts)")
    ap.add_argument("--arm-order-file", default="", help='JSON {"<window index>": [arm slots in play order]}; windows not listed use the seeded shuffle')
    ap.add_argument("--outdir", default=str(HERE / "runs"))
    a = ap.parse_args()
    if a.no_fast_switch:
        os.environ["RD14_FASTSWITCH"] = "0"
    idx = indices(a.windows, 10**6 if a.windows_npz else (3000 if a.week == "rp9" else 6000))
    if a.windows_npz:                                              # drawn week: windows come from the hashed selected-window file, by list id
        import selwin
        wins = selwin.load_selected(Path(a.windows_npz), idx)
    else:
        wins = load_windows(a.week, idx)
    sl = tuple(int(x) for x in a.slice.split("/")) if a.slice else None
    t0 = time.time()
    try:
        play(wins, idx, tuple(a.arms.split(",")), a.lanes, Path(a.outdir) / f"{a.tag}.jsonl", slice_=sl, push_branch=a.push_branch, play_s=a.play_s, order_seed=a.order_seed, order_hash17=(a.id_offset if a.order_hash17 else None), order_hash_prefix=a.order_hash_prefix, order_hash_suffix=a.order_hash_suffix,
             arm_orders={int(k): v for k, v in json.loads(Path(a.arm_order_file).read_text()).items()} if a.arm_order_file else None)  # type: ignore[arg-type]
    except RuntimeError as e:
        print(f"lane failure: {e}", flush=True)
        os._exit(3)
    print(f"{len(wins)} windows, {time.time() - t0:.0f} s this run", flush=True)


if __name__ == "__main__":
    main()
