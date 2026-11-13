#!/usr/bin/env python3
"""R20 browser smoke / pilot player (plan 5.2 / 5.3). Plays the jobs of one slice file through the unchanged dash.js harness (harness14) and
writes one JSON row per job (window id, replay index): resumable, rows pushed to the worker's own branch WITHOUT force (append-only commits).

    cd abr_v2 && python ../realdash14/play20.py --jobs SLICE.json --windows-npz PREFIX --tag r20p_S --outdir DIR [--push-branch claude/r20p-S] [--lanes 4] [--play-s 100]

Differences from play14.py (which stays as it is for R19):
- jobs come from a slice file {"jobs": [{"w", "rep", "order", ...}]} (pipeline/r20/pilot/draw_r20p.py); one job = one window x one replay, every arm of the
  job plays it once in the job's own order, back to back on one lane; the resume key is (w, rep);
- arm slots: "ml" = svc:ml_s<w%5> (RD14_FCABR_CONFIG, R19n); "r20b" = svc:ml_r20b_s<w%5> (RD14_ML_CONFIGS["r20b"], the R20b overlay r20b_5); the native
  dash.js arms and robustmpc/fugu keep play14's names. Session ids carry the replay index (w<w>r<rep>-<slot>);
- NOT blind (development data): rows keep the harness summary; every ML slot row carries its tree_sha256 and a compact per-decision log read from the
  lane decider's own call log (RD14_CHECKLOG), one row per /decide call with the call's inputs as sent and the reply (DEC_COLS: k, buffer_s, playing,
  rung, r20_a, decide_ms, and the `last` download: rung, bytes, fetch_s, final_s, ttfb_s; r20_a = blend factor a of the R20 buffer-aware weights, None
  when the rule is not in force, "absent" for R19n), plus the number of /progress calls. The inputs allow an exact offline counterfactual replay;
- every row records kit_sha (the tree the player runs: HEAD at start), slice kind and number, window, replay index, arm order;
- RowSync pushes a NEW commit whose parent is the branch tip (and the kit commit), so every push is a fast-forward (no -f, no history rewrite).
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import multiprocessing as mp
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "realplayer13"))
sys.path.insert(0, str(REPO / "third_party" / "itu_p1203"))
sys.path.insert(0, str(REPO / "pipeline"))
sys.path.insert(0, str(REPO / "abr_v2" / "src"))

from play14 import env_identity, prepare_host  # noqa: E402  (unchanged helpers)

ML_SLOTS = ("ml", "r20b")
BLIND = os.environ.get("RD14_BLIND") == "1"      # R20 confirmatory run: rows and the play log carry no outcome summary (scoring happens centrally)


def ml_slots() -> set[str]:
    """ML slots of this run: "ml" (RD14_FCABR_CONFIG) + every label of RD14_ML_CONFIGS (pilot: r20b; R20 kit: r20, r15)."""
    return {"ml", *json.loads(os.environ.get("RD14_ML_CONFIGS", "{}"))} | set(ML_SLOTS)
COMP_SLOTS = ("pensieve",)                                 # R20: Pensieve arm (svc:pensieve, decider14.PensieveSession); played only when a slice names it
DEC_COLS = ["k", "buffer_s", "playing", "rung", "r20_a", "decide_ms", "last_rung", "last_bytes", "last_fetch_s", "last_final_s", "last_ttfb_s"]   # one row per /decide call (the call exactly as sent + the reply)
REMOTE = os.environ.get("R20P_REMOTE", "origin")          # the remote rows are pushed to (workers: origin = the canonical repo)


def env_hardware() -> dict:
    """Worker hardware record (prereg V3 section 12: report provenance `env_hardware`): CPU model, cores, RAM, OS and kernel, Python, image digest."""
    import platform
    import numpy
    try:
        import numba
        nb = numba.__version__
    except ImportError:
        nb = None
    cpu = next((x.split(":", 1)[1].strip() for x in open("/proc/cpuinfo") if x.startswith("model name")), platform.processor())
    mem = next((int(x.split()[1]) // 1024 for x in open("/proc/meminfo") if x.startswith("MemTotal")), None)
    osr = dict(x.rstrip("\n").split("=", 1) for x in open("/etc/os-release") if "=" in x) if Path("/etc/os-release").exists() else {}
    img = next((os.environ[k] for k in ("CCR_IMAGE_DIGEST", "IMAGE_DIGEST", "CONTAINER_IMAGE_DIGEST", "CLAUDE_CODE_IMAGE") if os.environ.get(k)), None)
    return {"cpu_model": cpu, "cores": os.cpu_count(), "ram_mb": mem, "os": osr.get("PRETTY_NAME", "").strip('"'), "kernel": platform.release(),
            "python": platform.python_version(), "image_digest": img or "unavailable (no image digest exposed in the container environment)",
            "machine": platform.machine(), "numpy": numpy.__version__, "numba": nb}


def sh(*cmd: str, env: dict | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, env=env)


def arm_name(slot: str, w: int) -> str:
    if slot.startswith("dashjs_"):
        return slot
    if slot == "ml":
        return f"svc:ml_s{w % 5}"
    if slot == "r20b" or slot.startswith("ml_") or slot in json.loads(os.environ.get("RD14_ML_CONFIGS", "{}")):
        label = slot[3:] if slot.startswith("ml_") else slot
        return f"svc:ml_{label}_s{w % 5}"
    return f"svc:{slot}"                                     # robustmpc, fugu, pensieve (decision service)


class RowSync:
    """Rows (and logs) restored from, and pushed to, the worker's own branch. Each push is a commit on top of the branch tip (fast-forward only):
    tree = kit tree (HEAD) + the row files; parents = branch tip (if any) and HEAD (if HEAD is not already in the tip's history)."""

    def __init__(self, branch: str, out: Path, every: int = 2) -> None:
        self.branch, self.every, self.n = branch, every, 0
        self.files = [out, Path(str(out) + ".logs.jsonl.gz")]
        self.tip = None
        if sh("git", "fetch", "-q", REMOTE, f"refs/heads/{branch}").returncode == 0:
            self.tip = sh("git", "rev-parse", "FETCH_HEAD").stdout.strip()
            for f in self.files:
                rel = str(f.resolve().relative_to(REPO))
                if sh("git", "cat-file", "-e", f"{self.tip}:{rel}").returncode == 0 and not f.exists():
                    f.parent.mkdir(parents=True, exist_ok=True)
                    f.write_bytes(subprocess.run(["git", "show", f"{self.tip}:{rel}"], cwd=REPO, capture_output=True, check=True).stdout)
                    print(f"restored {rel} from origin/{branch} ({self.tip[:12]})", flush=True)

    def tick(self, last: bool = False) -> None:
        self.n += 1
        if not last and self.n % self.every:
            return
        rels = [str(f.resolve().relative_to(REPO)) for f in self.files if f.exists()]
        if not rels:
            return
        with tempfile.TemporaryDirectory() as td:
            env = {**os.environ, "GIT_INDEX_FILE": str(Path(td) / "index")}
            if sh("git", "read-tree", "HEAD", env=env).returncode:
                print("row commit failed (git read-tree); rows stay local", flush=True)
                return
            if sh("git", "add", "-f", *rels, env=env).returncode and sh("git", "add", "-f", "--sparse", *rels, env=env).returncode:
                print("row commit failed (git add); rows stay local", flush=True)
                return
            tree = sh("git", "write-tree", env=env).stdout.strip()
        head = sh("git", "rev-parse", "HEAD").stdout.strip()
        for attempt in range(5):
            parents: list[str] = []
            if self.tip:
                parents += ["-p", self.tip]
            if not self.tip or sh("git", "merge-base", "--is-ancestor", head, self.tip).returncode != 0:
                parents += ["-p", head]
            c = sh("git", "commit-tree", tree, *parents, "-m", f"R20 rows {self.branch} ({self.n} jobs this run)")
            if c.returncode:
                print(f"row commit failed: {c.stderr[-300:]}", flush=True)
                return
            commit = c.stdout.strip()
            if sh("git", "push", "-q", REMOTE, f"{commit}:refs/heads/{self.branch}").returncode == 0:
                self.tip = commit
                return
            if sh("git", "fetch", "-q", REMOTE, f"refs/heads/{self.branch}").returncode == 0:      # someone moved the tip: build on it (rows file = ours, a superset)
                self.tip = sh("git", "rev-parse", "FETCH_HEAD").stdout.strip()
            time.sleep(2 ** (attempt + 1))
        print("row push failed (rows stay local)", flush=True)


def _declog(path: Path, offset: int, sid: str) -> tuple[list[list[Any]], int, int]:
    """New /decide records of session `sid` in the lane decider's call log since `offset` -> (rows, n_progress, new offset)."""
    out: list[list[Any]] = []
    n_prog = 0
    if not path.exists():
        return out, n_prog, offset
    with open(path) as fh:
        fh.seek(offset)
        for line in fh:
            if not line.endswith("\n"):
                break
            offset += len(line.encode())
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("sid") != sid:
                continue
            if r.get("path") == "/decide":
                x = r.get("last") or {}
                out.append([r.get("k"), r.get("buffer_s"), r.get("playing"), r.get("rung"), r.get("r20_a", "absent"), round(1000 * float(r.get("dt") or 0.0), 2),
                            x.get("rung"), x.get("bytes"), x.get("fetch_s"), x.get("final_s"), x.get("ttfb_s")])
            elif r.get("path") == "/progress":
                n_prog += 1
    return out, n_prog, offset


def _lane(n: int, jobs: Any, results: Any, logdir: str) -> None:
    os.environ["RD14_CHECKLOG"] = logdir                      # the lane decider (a child of this process) logs every call (decider14.py)
    import harness14 as h
    import torch
    torch.set_num_threads(1)
    decider = h.Decider14(n)
    logf = Path(logdir) / f"decisions_{decider.proc.pid}.jsonl"
    off = 0
    try:
        while (job := jobs.get()) is not None:
            w, rep = job["w"], job["rep"]
            out: dict[str, Any] = {"i": w, "rep": rep, "name": job["name"], "lane": n, "order": job["order"], "arms": {}, "logs": {}}
            for slot in job["order"]:
                res = None
                sid = f"w{w}r{rep}-{slot}"
                dec, n_prog = [], 0
                for attempt in range(3):
                    try:
                        res = h.run_session(decider, sid, arm_name(slot, w), job["bw"], job["rtt"], job["n_segments"], job.get("play_s", 0.0))
                        dec, n_prog, off = _declog(logf, off, sid)          # this attempt's calls only (a retried attempt's calls are dropped)
                        break
                    except RuntimeError as e:
                        dec, n_prog, off = _declog(logf, off, sid)
                        msg = str(e)
                        harness_err = any(x in msg for x in ("produced no result", "late start", "did not start", "Address already in use", "init.mp4 is not available"))
                        print(f"session {sid} attempt {attempt}: {msg[:300]}", flush=True)
                        if not harness_err or attempt == 2:
                            out["arms"][slot] = {"arm": arm_name(slot, w), "error": msg[:2000], "attempts": attempt + 1, "harness_error": harness_err}
                            break
                if res is None:
                    if slot in out["arms"]:
                        out["arms"][slot]["dec"] = dec
                    continue
                ev = res["events"]
                first = next((e["rung"] for e in ev if e["type"] == "segment_loaded" and e["index"] == 0), None)
                a = {"arm": res["arm"], "summary": h.summary(res), "cpu_busy": res["cpu_busy"], "dropped": res.get("dropped"), "first_rung": first,
                     "attempts": attempt + 1}
                if res.get("harness_warmup") is not None:
                    a["warmup"] = res["harness_warmup"]                 # R20 harness warm-up timings (RD14_WARMUP=1)
                if slot not in ML_SLOTS and not slot.startswith("ml_") and slot not in ml_slots() and arm_name(slot, w).startswith("svc:"):
                    a.update(dec=dec, n_progress=n_prog, dec_cols=DEC_COLS)      # R20: per-decision log of the released / pensieve arms too
                if slot in COMP_SLOTS:                                       # R20 Pensieve: weights hash + the same per-decision log as the ML slots
                    pm = ((res.get("extra") or {}).get("meta") or {}).get("candidate") or {}
                    a.update(weights_sha256=pm.get("weights_sha256"), warmup_ms=pm.get("warmup_ms"), dec=dec, n_progress=n_prog, dec_cols=DEC_COLS)
                if slot in ML_SLOTS or slot.startswith("ml_") or slot in ml_slots():
                    cand = ((res.get("extra") or {}).get("meta") or {}).get("candidate") or {}
                    a.update(tree_sha256=cand.get("tree_sha256"), config=cand.get("config"), seed=cand.get("seed"), dec=dec, n_progress=n_prog,
                             dec_cols=DEC_COLS)
                out["arms"][slot] = a
                out["logs"][slot] = {k: res[k] for k in ("events", "extra", "server", "link", "played_s")}
            results.put(out)
    finally:
        decider.close()


def play(jobs_in: list[dict], wins: dict[int, Any], n_lanes: int, out: Path, push_branch: str, play_s: float, meta: dict) -> tuple[int, int]:
    import harness14 as h
    prepare_host()
    sync = RowSync(push_branch, out) if push_branch else None
    done: set[tuple[int, int]] = set()
    if out.exists():
        raw = out.read_bytes()
        good, keep = [], 0
        for line in raw.splitlines(keepends=True):               # review R11: a row line torn by a kill mid-write is dropped (and cut from the file),
            try:                                                  # so a rerun resumes instead of failing on json.loads for ever
                if line.strip():
                    good.append(json.loads(line))
                keep += len(line)
            except ValueError:
                break
        if keep < len(raw):
            out.write_bytes(raw[:keep] if raw[:keep].endswith(b"\n") or not raw[:keep] else raw[:keep] + b"\n")
            print(f"torn row line dropped from {out.name} ({len(raw) - keep} bytes); the job is played again", flush=True)
        done = {(r["i"], r["rep"]) for r in good}
    todo = [j for j in jobs_in if (j["w"], j["rep"]) not in done]
    print(f"R20P_JOBS total {len(jobs_in)} done {len(jobs_in) - len(todo)} todo {len(todo)}", flush=True)
    if not todo:
        return 0, 0
    h.stage()
    env = env_identity(h.chrome14())
    server = h.SegmentServer()
    logdir = tempfile.mkdtemp(prefix="r20p_declog_")
    ctx = mp.get_context("spawn")
    jq, results = ctx.Queue(), ctx.Queue()
    for j in todo:
        wn = wins[j["w"]]
        jq.put({"w": j["w"], "rep": j["rep"], "name": wn.name, "order": list(j["order"]), "n_segments": None, "play_s": play_s,
                "bw": [x.bandwidth_kbps for x in wn.samples], "rtt": [x.rtt_ms for x in wn.samples]})
    lanes = [ctx.Process(target=_lane, args=(n, jq, results, logdir)) for n in range(n_lanes)]
    for _ in lanes:
        jq.put(None)
    for p in lanes:
        p.start()
    out.parent.mkdir(parents=True, exist_ok=True)
    n_err = 0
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
            rec = json.dumps({"i": r["i"], "rep": r["rep"], "logs": r.pop("logs")})
            lg.write(rec + "\n")
            lg.flush()
            r.update(env=env, row_sha256=hashlib.sha256(rec.encode()).hexdigest(), **meta)
            if BLIND:
                for a_ in r["arms"].values():
                    a_.pop("summary", None)
            fh.write(json.dumps(r) + "\n")
            fh.flush()
            errs = [s for s, a in r["arms"].items() if "error" in a]
            n_err += bool(errs)
            if BLIND:                                                            # no outcome text in the rows or the play log
                for a_ in r["arms"].values():
                    a_.pop("summary", None)
                print(f"job w{r['i']} rep {r['rep']} lane {r['lane']}: " + " | ".join(f"{s}: {'FAILED ' + a['error'][:80] if 'error' in a else 'ok'}" for s, a in r["arms"].items()), flush=True)
            else:
                print(f"job w{r['i']} rep {r['rep']} lane {r['lane']}: " + " | ".join(f"{s}: {a.get('summary', 'FAILED ' + a.get('error', '')[:80])}" for s, a in r["arms"].items()), flush=True)
            if sync:
                sync.tick()
    for p in lanes:
        p.join()
    server.close()
    if sync:
        sync.tick(last=True)
    return len(todo), n_err


def main() -> None:
    import sealed_guard
    sealed_guard.assert_absent()
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", required=True, help="slice file of pipeline/r20/pilot/draw_r20p.py (pilot/slices/S.json or smoke/slices/S.json)")
    ap.add_argument("--windows-npz", required=True, help="prefix of the converted R19 tier (r19_tier_convert.py): PREFIX.npz / PREFIX.json")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--lanes", type=int, default=4)
    ap.add_argument("--play-s", type=float, default=100.0)
    ap.add_argument("--push-branch", default="")
    ap.add_argument("--limit", type=int, default=0, help="play only the first N jobs of the slice (local tests)")
    ap.add_argument("--outdir", default=str(HERE / "runs" / "r20p"))
    ap.add_argument("--allowed-slots", default=",".join(ML_SLOTS + COMP_SLOTS), help="comma list of the arm slots a job may name (pilot default ml,r20b; R20 kit: the identity table's arms)")
    a = ap.parse_args()
    sl = json.loads(Path(a.jobs).read_text())
    jobs = sl["jobs"][: a.limit] if a.limit else sl["jobs"]
    allowed = set(a.allowed_slots.split(","))
    for j in jobs:
        if not set(j["order"]) <= allowed or len(set(j["order"])) != len(j["order"]):
            raise SystemExit(f"job {j}: arms must be distinct and in {sorted(allowed)}")
    import selwin
    ids = sorted({int(j["w"]) for j in jobs})
    wins = dict(zip(ids, selwin.load_selected(Path(a.windows_npz), ids)))
    kit = sh("git", "rev-parse", "HEAD").stdout.strip()
    meta = {"kit_sha": kit, "slice_kind": sl.get("kind"), "slice": sl.get("slice"), "slice_sha256": hashlib.sha256(Path(a.jobs).read_bytes()).hexdigest(),
            "play_s": a.play_s, "ml_configs": {"ml": os.environ.get("RD14_FCABR_CONFIG"), **json.loads(os.environ.get("RD14_ML_CONFIGS", "{}"))}}
    if os.environ.get("R20_CANDIDATE_OVERLAY"):                       # R20 kit: report provenance fields of the prereg (candidate_overlay, env_hardware), every row
        meta.update(candidate_overlay=json.loads(os.environ["R20_CANDIDATE_OVERLAY"]), env_hardware=env_hardware(), warmup_on=os.environ.get("RD14_WARMUP") == "1")
    t0 = time.time()
    try:
        n, n_err = play(jobs, wins, a.lanes, Path(a.outdir) / f"{a.tag}.jsonl", a.push_branch, a.play_s, meta)
    except RuntimeError as e:
        print(f"lane failure: {e}", flush=True)
        os._exit(3)
    print(f"R20P_PLAYED {n} jobs this run, {n_err} with an arm error, {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
