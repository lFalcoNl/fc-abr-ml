#!/usr/bin/env python3
"""Extract the committed R19 inputs used by the figures into paper_uk/figures/data/.

Every input is read from a pinned git commit with `git show <commit>:<path>`; nothing is recomputed
from sealed or protected data, and no confirmatory analysis is re-run. Output files:

* r19_verdict.json, gate_ml.json, CONF19_SIM.json, gate_r19n.json, gate_r15.json
  byte-identical copies of the R19 result files (claude/r19-results d95e2a76).
* sim_per_window.csv.gz
  per-window simulator metrics of the 6 simulator arms (R19 simulator CONF rows, branch r19-sim ba313d26).
  Used only for the descriptive CDFs (Fig. 8).
* timelines.json
  three browser sessions per arm (R19 browser rows of slice 0, claude/r19-0 d2f77902) and the matching
  capacity traces (pipeline/r19/draw/draw19_windows.npz at d95e2a76), chosen by the trace-only rule
  stated in `select_windows` (decided before any session of slice 0 was plotted).

Run from the repository root: python3 paper_uk/figures/scripts/extract_data.py
"""

from __future__ import annotations

import csv
import gzip
import hashlib
import io
import json
import re
import subprocess
import zlib
from pathlib import Path

import numpy as np

RESULTS = "d95e2a76"  # claude/r19-results
SIMROWS = "ba313d26"  # r19-sim (R19 simulator CONF rows, all 6 arms)
SLICE0 = "d2f77902"  # claude/r19-0 (browser rows + logs of slice 0)

FORBIDDEN = re.compile(
    r"reserve_fresh|holdout500|holdout14b|stageB500|stageB14|windows4_test|stagedata|results/stage|runs/stage"
)
OUT = Path(__file__).resolve().parents[1] / "data"


def show(commit: str, path: str) -> bytes:
    if FORBIDDEN.search(path):
        raise SystemExit(f"refusing sealed/protected path {path}")
    return subprocess.run(["git", "show", f"{commit}:{path}"], check=True, capture_output=True).stdout


COPIES = {
    "r19_verdict.json": "pipeline/r19/results/browser/r19_verdict.json",
    "gate_ml.json": "pipeline/r19/results/browser/gate_ml.json",
    "CONF19_SIM.json": "pipeline/r19/results/sim/CONF19_SIM.json",
    "gate_r19n.json": "pipeline/r19/results/sim/gate_r19n/gate.json",
    "gate_r15.json": "pipeline/r19/results/sim/gate_r15/gate.json",
}

SIM_DIR = "pipeline/r14/w3/cand15/runs/m/conf_r19_none_j0"
SIM_ARMS = {
    "r19n": "r19n",
    "r15": "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch",
    "dashjs_throughput": "dashjs_throughput",
    "dashjs_bola": "dashjs_bola",
    "robustmpc": "released_robustmpc",
    "fugu": "released_fugu",
}
SIM_METRICS = [
    "yin_qoe_bitrate",
    "stall_duration_s",
    "stall_count",
    "vmaf_p5",
    "vmaf_mean",
    "switch_count",
    "startup_time_s",
]


def copy_results() -> dict[str, str]:
    shas = {}
    for name, path in COPIES.items():
        b = show(RESULTS, path)
        (OUT / name).write_bytes(b)
        shas[name] = hashlib.sha256(b).hexdigest()
    return shas


def sim_rows() -> str:
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["i", "stratum", "arm", *SIM_METRICS])
    for arm, stem in SIM_ARMS.items():
        n = 0
        for s in range(4):
            for line in show(SIMROWS, f"{SIM_DIR}/{stem}.s{s}of4.jsonl").decode().splitlines():
                r = json.loads(line)
                w.writerow([r["i"], r["stratum"], arm, *[r["m"][m] for m in SIM_METRICS]])
                n += 1
        assert n == 6000, (arm, n)
    data = buf.getvalue().encode()
    gz = gzip.compress(data, mtime=0)
    (OUT / "sim_per_window.csv.gz").write_bytes(gz)
    return hashlib.sha256(gz).hexdigest()


def recover_logs(blob: bytes) -> dict[int, dict]:
    """The slice-0 log file is a concatenation of gzip members, one of which is damaged (DECISIONS
    2026-11-07/09: logs truncated by the 2-hour job cap; those windows were re-played on r19H).
    Every member that decompresses is read; damaged ones are skipped."""
    out: dict[int, dict] = {}
    starts = [m.start() for m in re.finditer(b"\x1f\x8b\x08", blob)]
    for p in starts:
        d = zlib.decompressobj(31)
        try:
            text = d.decompress(blob[p:])
        except zlib.error:
            # read the member up to the damaged block
            d = zlib.decompressobj(31)
            text = b""
            for k in range(p, len(blob), 4096):
                try:
                    text += d.decompress(blob[k : k + 4096])
                except zlib.error:
                    break
        for line in text.decode(errors="ignore").splitlines():
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            out.setdefault(int(rec["i"]), rec["logs"])
    return out


def select_windows(ids: list[int], strata: dict[int, str], cap: np.ndarray) -> dict[str, int]:
    """Trace-only selection rule (no outcome of any arm is used):
    - 'slow' / 'normal': among recovered slice-0 windows of that stratum, the window whose mean capacity
      over the first 120 s is the median (lower median for an even count);
    - 'drop': among all recovered slice-0 windows, the window with the largest ratio between the mean
      capacity of the 20 s before and the 20 s after some second t (20 <= t <= 100)."""
    chosen: dict[str, int] = {}
    for st in ("slow", "normal"):
        cand = sorted((float(cap[i, :120].mean()), i) for i in ids if strata[i] == st)
        chosen[st] = cand[(len(cand) - 1) // 2][1]
    best = (-1.0, -1)
    for i in ids:
        c = cap[i]
        for t in range(20, 101):
            ratio = c[t - 20 : t].mean() / max(c[t : t + 20].mean(), 1.0)
            if ratio > best[0]:
                best = (ratio, i)
    chosen["drop"] = best[1]
    return chosen


def timelines() -> dict:
    draw = json.loads(show(RESULTS, "pipeline/r19/draw/draw19.json"))
    strata = {int(w["i"]): w["stratum"] for w in draw["windows"]}
    z = np.load(io.BytesIO(show(RESULTS, "pipeline/r19/draw/draw19_windows.npz")))
    cap = z["cap"]
    logs = recover_logs(show(SLICE0, "realdash14/runs/r19/r19_0.jsonl.logs.jsonl.gz"))
    ids = sorted(i for i, lg in logs.items() if all(a in lg for a in ("ml", "fugu", "dashjs_bola", "robustmpc")))
    chosen = select_windows(ids, strata, cap)
    sessions = {}
    for label, i in chosen.items():
        arms = {}
        for arm in ("ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"):
            lg = logs[i].get(arm)
            if lg is None:
                continue
            arms[arm] = {"events": lg["events"]}
        sessions[label] = {
            "i": i,
            "stratum": strata[i],
            "cap_kbps": [round(float(x), 3) for x in cap[i]],
            "arms": arms,
        }
    return {
        "rule": select_windows.__doc__,
        "n_recovered_slice0": len(ids),
        "recovered_ids": ids,
        "chosen": chosen,
        "sessions": sessions,
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    prov = {"results_commit": RESULTS, "simrows_commit": SIMROWS, "slice0_commit": SLICE0}
    prov["copies_sha256"] = copy_results()
    prov["sim_per_window_sha256"] = sim_rows()
    tl = timelines()
    (OUT / "timelines.json").write_text(json.dumps(tl))
    prov["timelines_chosen"] = tl["chosen"]
    prov["timelines_n_recovered"] = tl["n_recovered_slice0"]
    (OUT / "PROVENANCE.json").write_text(json.dumps(prov, indent=1))
    print(json.dumps(prov, indent=1))


if __name__ == "__main__":
    main()
