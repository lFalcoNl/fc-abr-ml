"""R18 candidate A: refit the R15 forecaster's level-bin PIT calibration on burned real-browser R15 sessions.

Mirrors pipeline/r14/w3/recal15/{rq.py,fit_bins.py} (claude/r14-w3) exactly; only the data source and the target change:

* data    : the ``ml`` arm (R15, policy ``ml_s{i % 5}``) of the calib300 browser logs (``calib_rp13_K`` / ``calib_rp9_K``,
            K = 0..21, branches claude/r14-w1-calib-K); seed ``i % 5`` selects ``models/forecaster_r150_s{seed}.npz``;
* History : the frozen ML sees, at decision k, the ``last`` download of every decision made so far (arms.js ``st.done[k-1]``:
            the FIRST completion of each segment index, replacement downloads skipped), converted by the decider to
            ``Download(size_kbit = bytes*8/1000, time_s = fetch_s, rtt_ms = ttfb_s*1000)``; rebuilt here from
            ``extra.requests`` (index, bytes, start, first_byte, end) and ``extra.decisions`` (k);
* table   : raw (uncalibrated) quantile table of the seed's network on that History, sorted over taus (as rq.collect);
* target  : see :func:`realised` (browser-realised goodput over the next ``grid_s[j]`` seconds);
* PIT     : ``rq.pit`` of ``z = log(max(R, 1) / level)`` in the raw table; ``h_j(tau)`` = empirical tau-quantile of the PITs
            of column j (``np.quantile``, here ``nanquantile`` because a horizon is dropped where it passes the session end);
* bins    : terciles (1/3, 2/3 quantiles) of the forecaster level over the decisions used.

    python3 -I fit_browser_calibration.py DATA_DIR OUT.json [--parity N]

Single process, no pools. The data directory holds only the 44 calib300 log files (see the README for their sha256).
"""
from __future__ import annotations

import argparse
import glob
import gzip
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "r14" / "fcabr"))

from fcabr.config import PACKAGE  # noqa: E402
from fcabr.forecaster import TAUS, QuantileNet, quantile_curve, session_features  # noqa: E402
from fcabr.state import Download, History  # noqa: E402

GRID = np.array([1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48], dtype=float)
U_MIN, U_MAX = 1e-4, 1.0 - 1e-4
TRANSFER_FLOOR = 0.5
_FINE = np.unique(
    np.concatenate(
        [np.geomspace(U_MIN, 0.01, 24), TAUS, 1.0 - np.geomspace(U_MIN, 0.01, 24), np.linspace(0.01, 0.99, 197)]
    )
)


def pit(table: np.ndarray, z: np.ndarray) -> np.ndarray:
    """rq.pit verbatim: PIT of z (C,) in the sorted forecast table (15, C); ties to the middle of the tie."""
    v = quantile_curve(table, np.broadcast_to(_FINE[:, None], (len(_FINE), table.shape[1])))
    v = np.maximum.accumulate(v, axis=0)
    out = np.empty(table.shape[1])
    for j in range(table.shape[1]):
        lo, hi = np.searchsorted(v[:, j], z[j], "left"), np.searchsorted(v[:, j], z[j], "right")
        if hi > lo:
            out[j] = 0.5 * (_FINE[lo] + _FINE[hi - 1])
        else:
            out[j] = (
                U_MIN
                if hi == 0
                else (U_MAX if lo >= len(_FINE) else np.interp(z[j], v[lo - 1 : lo + 1, j], _FINE[lo - 1 : lo + 1]))
            )
    return out


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---- sessions -------------------------------------------------------------------------------------------------
def load_sessions(data_dir: Path) -> tuple[list[dict], list[dict]]:
    """ml-arm sessions of every calib log file; (sessions, per-file inventory)."""
    sessions, inv = [], []
    for f in sorted(glob.glob(str(data_dir / "calib_rp*_*.logs.jsonl.gz"))):
        p = Path(f)
        week = p.name.split("_")[1]
        n = 0
        for line in gzip.open(p, "rt"):
            row = json.loads(line)
            ml = row["logs"].get("ml")
            if ml is None:
                continue
            ex = ml["extra"]
            if ex["abandons"]:
                raise ValueError(f"{p.name} window {row['i']}: ml abandonment present (History reconstruction assumes none)")
            sessions.append({"week": week, "i": int(row["i"]), "seed": int(row["i"]) % 5, "requests": ex["requests"],
                             "decisions": ex["decisions"], "events": ml["events"], "file": p.name})
            n += 1
        inv.append({"file": p.name, "sha256": sha256_file(p), "ml_windows": n})
    return sessions, inv


def first_completions(requests: list[dict]) -> list[dict]:
    """arms.js ``st.done``: the first completion of every segment index, in completion order."""
    seen, done = set(), []
    for r in requests:
        if r["index"] not in seen:
            seen.add(r["index"])
            done.append(r)
    return done


def download(r: dict) -> tuple[float, float, float]:
    """(size_kbit, time_s, rtt_ms) the decider hands to the controller for a ``done`` record (arms.js ``last``)."""
    fetch_s = (r["end"] - r["start"]) / 1000  # fetch_s: end - firstStart (= start: no abandonment, checked)
    ttfb_s = (r["first_byte"] - r["start"]) / 1000
    return r["bytes"] * 8 / 1000.0, fetch_s, ((ttfb_s * 1000.0) / 1000.0) * 1000.0  # control.Download -> BrowserSession


def decision_histories(s: dict) -> list[tuple[int, History]]:
    """[(k, History the controller holds when it decides k)] for every decision k >= 1 of the session."""
    done = first_completions(s["requests"])
    out, h = [], History()
    for d in s["decisions"]:
        k = int(d["k"])
        if k < 1:
            continue
        if k > len(done):
            raise ValueError(f"{s['file']} window {s['i']}: decision {k} but {len(done)} completed segments")
        size, dl, rtt = download(done[k - 1])
        h.add(Download(size, dl, rtt, size / ((done[k - 1]["end"] - done[k - 1]["start"]) / 1000)))
        hh = History(list(h.sizes_kbit), list(h.times_s), list(h.rtts_ms), list(h.goodputs_kbps))
        out.append((k, hh))
    return out


def transfer_s(r: dict) -> float:
    """Transfer time of a request exactly as fcabr.forecaster.transfer_goodputs: max(dl - ttfb, 0.5 dl, 1 ms)."""
    dl = (r["end"] - r["start"]) / 1000
    rtt = (r["first_byte"] - r["start"]) / 1000
    return max(dl - rtt, TRANSFER_FLOOR * dl, 1e-3)


def realised(s: dict, k: int, done: list[dict]) -> np.ndarray:
    """Browser-realised goodput (kbit/s) over the next GRID[j] seconds after decision k, per horizon j (NaN: dropped).

    t0 = start of the first request that begins at or after the end of segment k-1's download (the request the decision
    triggers; the planner's own origin is the decision plus the wait down to the buffer target).
    R_j = sum(size_kbit) / sum(transfer_s) over every request (replacements included) with start in [t0, t0 + GRID[j]),
    transfer_s as the features' goodput (end - first_byte, floored at half the download time).
    Horizon j is dropped (NaN) if t0 + GRID[j] passes the end of the last logged request of the session."""
    reqs = s["requests"]
    t_dec = done[k - 1]["end"]
    nxt = [r["start"] for r in reqs if r["start"] >= t_dec]
    out = np.full(len(GRID), np.nan)
    if not nxt:
        return out
    t0 = min(nxt)
    t_last = max(r["end"] for r in reqs)
    for j, g in enumerate(GRID):
        if t0 + g * 1000.0 > t_last:
            continue
        inw = [r for r in reqs if t0 <= r["start"] < t0 + g * 1000.0]
        if inw:
            out[j] = sum(r["bytes"] * 8 / 1000.0 for r in inw) / sum(transfer_s(r) for r in inw)
    return out


def collect(sessions: list[dict], limit: int | None = None) -> dict:
    nets: dict[int, QuantileNet] = {}
    tab, lvl, R, meta = [], [], [], []
    for s in sessions[:limit]:
        net = nets.get(s["seed"])
        if net is None:
            net = nets[s["seed"]] = QuantileNet(PACKAGE / "models" / f"forecaster_r150_s{s['seed']}.npz")
            if not np.array_equal(net.grid_s, GRID):
                raise ValueError("grid mismatch")
        done = first_completions(s["requests"])
        for k, h in decision_histories(s):
            r = realised(s, k, done)
            if np.isnan(r).all():
                continue
            x, level = session_features(h)
            tab.append(np.sort(net(x).astype(float), axis=0))
            lvl.append(level)
            R.append(r)
            meta.append((s["week"], s["i"], k))
    return {"table": np.asarray(tab), "lvl": np.asarray(lvl), "R": np.asarray(R), "meta": meta}


def fit(d: dict) -> dict:
    lvl, R, tab = d["lvl"], d["R"], d["table"]
    z = np.log(np.maximum(R, 1.0) / lvl[:, None])  # NaN stays NaN
    p = np.full(z.shape, np.nan)
    for n in range(len(p)):
        ok = ~np.isnan(z[n])
        zz = np.where(ok, z[n], 0.0)
        pp = pit(tab[n], zz)
        p[n, ok] = pp[ok]
    th = [float(v) for v in np.quantile(lvl, [1 / 3, 2 / 3])]
    b = np.searchsorted(th, lvl, side="right")
    h = {f"b{i}": np.nanquantile(p[b == i], TAUS, axis=0) for i in range(3)}
    return {"p": p, "bins": th, "bin_of": b, "h": h}


def parity(sessions: list[dict], n: int) -> None:
    """Replay the frozen R15 controller on the reconstructed Observations of n sessions and compare its rung with the
    logged one (a check of the History reconstruction and the seed rule; ``playing`` is approximated by the first
    ``playing`` event vs the request end)."""
    import torch
    from fcabr.config import CONFIGS
    from fcabr.controller import Controller
    from fcabr.state import Observation

    torch.set_num_threads(1)
    base = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
    tot = ok = 0
    for s in sessions[:n]:
        ctl = Controller.build(s["seed"], CONFIGS / f"{base}.json")
        done = first_completions(s["requests"])
        t_play = next((e["t"] for e in s["events"] if e["type"] == "playing"), math.inf)
        for d in s["decisions"]:
            k = int(d["k"])
            if k < 1:
                continue
            r = done[k - 1]
            size, dl, rtt = download(r)
            last = Download(size, dl, rtt, size / ((r["end"] - r["start"]) / 1000))
            rung = ctl.decide(Observation(k, float(d["buffer_s"]), r["t_end"] >= t_play, int(r["rung"]), last))
            tot += 1
            ok += int(rung == d["rung"])
    print(f"parity: {ok}/{tot} decisions reproduce the logged rung in {min(n, len(sessions))} sessions")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("data_dir")
    ap.add_argument("out")
    ap.add_argument("--limit", type=int, default=None, help="first N sessions only (smoke test)")
    ap.add_argument("--parity", type=int, default=0, help="replay the frozen controller on N sessions and compare rungs")
    a = ap.parse_args()
    sessions, inv = load_sessions(Path(a.data_dir))
    if a.parity:
        parity(sessions, a.parity)
    d = collect(sessions, a.limit)
    f = fit(d)
    nv = np.sum(~np.isnan(d["R"]), axis=0)
    n_dec = len(d["lvl"])
    doc = {
        "what": "R18 candidate A: R15 level-bin PIT maps h[b<i>] (15 taus x 12 horizon columns) refitted on burned real-browser "
        "R15 sessions (calib300 ml arm); target = browser-realised goodput over the next grid_s[j] seconds (sum of kbit / sum of "
        "transfer time of the requests started in [t0, t0 + grid_s[j]), t0 = start of the request the decision triggers); same "
        "PIT / map math as recal15/rq.py and fit_bins.py; see pipeline/r18/candA/README.md",
        "taus": TAUS.tolist(),
        "grid_s": GRID.tolist(),
        "x": 1.0,
        "bins": f["bins"],
        "bin_rule": "terciles of lvl over the calibration decisions x x",
        "n_decisions": {f"b{i}": int((f["bin_of"] == i).sum()) for i in range(3)},
        "n_valid_per_horizon": [int(v) for v in nv],
        "n_windows": len({(m[0], m[1]) for m in d["meta"]}),
        "cal_list": "realdash14/lists/calib300_rp13.json + calib300_rp9.json (ml arm, seed = i % 5)",
        "source_sha256": [{"file": i["file"], "sha256": i["sha256"]} for i in inv],
        "anchor": "R15 frozen ML arm in the browser (calib300)",
        "forecaster_tag": "r150",
        "h": {k: np.round(v, 6).tolist() for k, v in f["h"].items()},
    }
    Path(a.out).write_text(json.dumps(doc, indent=1) + "\n")
    print("windows", doc["n_windows"], "decisions", n_dec, "bins", [round(t) for t in f["bins"]], doc["n_decisions"])
    print("valid per horizon", doc["n_valid_per_horizon"])


if __name__ == "__main__":
    main()
