#!/usr/bin/env python3
"""retrain14: retrain r11c's four networks (forecaster, TTP, stall classifier, abandonment trigger) for the ladder14 media.

    python pipeline/r14/w3/retrain/retrain14.py bank   <net> [--shard K/N] [--stage S] [--tag T] [--variant V]
    python pipeline/r14/w3/retrain/retrain14.py merge  <net> [--stage S] [--tag T] [--allow-partial]
    python pipeline/r14/w3/retrain/retrain14.py train  <net> --variant V --seed S [--round R] [--tag T]
    python pipeline/r14/w3/retrain/retrain14.py eval   <net> --variant V [--tag T]
    python pipeline/r14/w3/retrain/retrain14.py verify --variant V      # load the trained nets in the policy's own classes
    python pipeline/r14/w3/retrain/retrain14.py status | variants [--write]
    net in {forecaster, ttp, stall, abandon}.   Add --toy (anywhere) for a 50-window-part smoke test under out/toy/.

NOTHING existing is edited. The driver imports the existing generators/trainers (forecast8, ttp8_train, stallnet10,
abandonnet9, capacity6, fugu_train), calls ladder14.install() before any policy is built, and rebinds by monkeypatching:
the window source (puffer6.CACHE; puffer6.load additionally refuses positions 8000..9999 = TRAIN-select), every output
directory / bank / trigger / spec path (to retrain/out/<variant>/...), and the training losses/data for variants V2..V5.
A guard wraps np.save/np.savez/np.savez_compressed/torch.save so that a write outside retrain/out/ raises (it is
inherited by forked workers). Works from any clone: the repo root is found from this file's location.

Layout (all under pipeline/r14/w3/retrain/out/, or out/toy/ with --toy):
  V1/bank/forecaster_{r1,dag,eval}/part_*.npz, V1/bank/ttp/{train,val}_part_*.npz, V1/bank/stall/part_*.npz
  V1/bank/forecaster_{r1,dag,eval}.npz (merged), V1/ttp/ttp8_parity14_examples{0,1}/ (merged) + V1/ttp/ttp8_parity14_s{5..9}.npz
  <V>/models/rc8_g8c14r1_s*.pt, rc8_g8c14_s*.pt   (forecaster round 1 / final)
  <V>/stall/stall10_s*.pt   <V>/abandon/abandon9{b,c}_s*.pt (+ abandonbank9{b,c}/ parts, written by the V that banked)
  <V>/specs/*.json   <V>/eval_*.json   <V>/*.done.json (per-net training records)
Banks are generated once (variant V1 by default, the plan's section 4) and every variant trains from V1's banks; TTP is
variant-independent (V1's nets are used by all variants).
"""
from __future__ import annotations

import argparse
import builtins
import contextlib
import hashlib
import io
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]                                 # repo root: pipeline/r14/w3/retrain/retrain14.py
os.environ.setdefault("LADDER14_BASE", str(ROOT))      # ladder14.paths() / BASE default to a machine that may not exist
os.environ.setdefault("LADDER14_MAIN", str(ROOT))
OUT_BASE = HERE / "out"
VARIANTS_PATH = HERE / "variants14.json"
WINDOWS_DIR = Path(os.environ.get("RETRAIN_WINDOWS", str(ROOT / "datasets" / "puffer")))
CYCLE = ROOT / "pipeline" / "p8_cycles" / "g8c.json"
NETS = ("forecaster", "ttp", "stall", "abandon")

# window sets (train6 hash-order positions; 8000..9999 = TRAIN-select, never used) -- PLAN_RETRAIN.md sections 1 and 5
P16 = [[0, 8000], [10000, 18000]]
POS = {"forecaster:r1": P16, "forecaster:dag": [[0, 8000]], "forecaster:eval": [[20000, 20500]],
       "ttp:train": [[0, 8000]], "ttp:val": [[10000, 11000]], "stall": P16,
       "abandon:b": [[0, 8000]], "abandon:c": [[10000, 18000]]}
N_TTP_SET0 = 5                                         # `train ttp --seed S` trains the set index 5 + S (ttp8_parity_s5..s9)

TOY = False
PART = 250


def log(msg: str) -> None:
    print(f"[retrain14 {time.strftime('%H:%M:%S')}] {msg}", flush=True)


# ------------------------------------------------------------------------------------------------ paths


def out_root() -> Path:
    return OUT_BASE / ("toy" if TOY else "")


def vdir(v: str) -> Path:
    return out_root() / v


def bank_dir() -> Path:
    return vdir("V1") / "bank"


# ------------------------------------------------------------------------------------------------ variants


def _vsha(d: dict[str, Any]) -> str:
    body = {k: v for k, v in d.items() if k != "sha256"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


HARD = {"median_kbps_lt": 12000.0, "repeat": 3}
TAUS_LOW = [{"tau_max": 0.1, "w": 2.0}]
TAUS_MID = [{"tau_min": 0.3, "tau_max": 0.7, "w": 2.0}]
VARIANT_DEFS: dict[str, dict[str, Any]] = {
    "V1": {"desc": "base: exact g8c / parity / stall10 / abandon9c recipes on train6 + ladder14", "hard": None,
           "fc_tau_weights": [], "stall_pos_weight": 1.0},
    "V2": {"desc": "hard-weighted: windows with median capacity < 12 Mb/s repeated 3x in forecaster, stall and trigger "
                   "training (before the 4M cap); TTP unchanged", "hard": HARD, "fc_tau_weights": [],
           "stall_pos_weight": 1.0},
    "V3": {"desc": "stall-protect: forecaster pinball weight 2 on taus <= 0.1, stall BCE pos_weight 4",
           "hard": None, "fc_tau_weights": TAUS_LOW, "stall_pos_weight": 4.0},
    "V4": {"desc": "VMAF-leaning: forecaster pinball weight 2 on taus 0.3..0.7, nothing on the stall net",
           "hard": None, "fc_tau_weights": TAUS_MID, "stall_pos_weight": 1.0},
    "V5": {"desc": "combined: V2 data + V3 weights", "hard": HARD, "fc_tau_weights": TAUS_LOW, "stall_pos_weight": 4.0},
}


def write_variants() -> None:
    doc: dict[str, Any] = {"note": "sha256 = sha256 of the canonical JSON of the variant without its sha256 field; "
                                   "retrain14.py refuses a variant whose sha256 does not match.",
                           "windows": {"file": "windows6_train6.npz", "sha256": None, "kept": None},
                           "variants": {}}
    old = json.loads(VARIANTS_PATH.read_text()) if VARIANTS_PATH.exists() else {}
    doc["windows"].update(old.get("windows", {}))
    for k, d in VARIANT_DEFS.items():
        doc["variants"][k] = {**d, "sha256": _vsha(d)}
    VARIANTS_PATH.write_text(json.dumps(doc, indent=1) + "\n")


def variant(v: str) -> dict[str, Any]:
    doc = json.loads(VARIANTS_PATH.read_text())
    if v not in doc["variants"]:
        raise SystemExit(f"unknown variant {v}")
    d = doc["variants"][v]
    if _vsha(d) != d["sha256"]:
        raise SystemExit(f"variant {v}: sha256 mismatch (definition edited after the file was written)")
    return d  # type: ignore[no-any-return]


# ------------------------------------------------------------------------------------------------ setup


_SETUP: dict[str, Any] = {}


def _guard() -> None:
    import numpy as np
    import torch
    root = OUT_BASE.resolve()

    def check(p: Any) -> None:
        if isinstance(p, (str, os.PathLike)):
            try:
                Path(p).resolve().relative_to(root)
            except ValueError:
                raise RuntimeError(f"retrain14 guard: refusing to write {p} (outside {root})") from None

    for name in ("save", "savez", "savez_compressed"):
        f = getattr(np, name)

        def w(file: Any, *a: Any, _f: Any = f, **k: Any) -> Any:
            check(file)
            return _f(file, *a, **k)
        setattr(np, name, w)
    ts = torch.save

    def tsave(obj: Any, f: Any, *a: Any, **k: Any) -> Any:
        check(f)
        return ts(obj, f, *a, **k)
    torch.save = tsave


def _check_windows() -> None:
    f = WINDOWS_DIR / "windows6_train6.npz"
    if not f.exists():
        raise SystemExit(f"{f} missing: build it (puffer6.py build train6) or fetch the r14-w3-data branch (RUNNER.md)")
    want = json.loads(VARIANTS_PATH.read_text())["windows"].get("sha256")
    if want and not os.environ.get("RETRAIN_SKIP_SHA"):
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        if h != want:
            raise SystemExit(f"{f}: sha256 {h} != variants14.json {want}")


def setup(need_windows: bool = True) -> None:
    """ladder14.install() first, then every rebinding. Idempotent."""
    if _SETUP:
        return
    import multiprocessing
    multiprocessing.set_start_method("fork", force=True)
    sys.dont_write_bytecode = True
    for p in (ROOT / "pipeline", ROOT / "abr_v2" / "src", ROOT / "analysis_nistall", ROOT / "pipeline" / "r14" / "w3" / "ladder14"):
        if str(p) not in sys.path:
            sys.path.insert(0, str(p))
    import ladder14
    ladder14.install()
    from abr.config import Config
    lad = Config().ladder
    assert lad.n_rungs == 8 and lad.segment_duration_s == 2.0, "ladder14 not installed"
    _guard()
    if need_windows:
        _check_windows()
    import puffer6
    puffer6.CACHE = WINDOWS_DIR
    orig_load = puffer6.load

    def load(split: str, positions: Any = None) -> Any:
        if positions is not None and any(8000 <= int(p) < 10000 for p in positions):
            raise SystemExit("retrain14: positions 8000..9999 are TRAIN-select and may not be read")
        return orig_load(split, positions)
    puffer6.load = load
    _SETUP["ok"] = True
    log(f"ladder14 installed ({lad.n_rungs} rungs, {lad.segment_duration_s}s), windows {WINDOWS_DIR}, out {out_root()}"
        f"{' [toy]' if TOY else ''}")


def hard_groups() -> Any:
    """bool array over train6 positions: median capacity below the V2 threshold."""
    import numpy as np
    if "hard" not in _SETUP:
        z = np.load(WINDOWS_DIR / "windows6_train6.npz")
        _SETUP["hard"] = np.median(z["cap"], axis=1) < HARD["median_kbps_lt"]
    return _SETUP["hard"]


def dup_hard(arrs: dict[str, Any], group_key: str, repeat: int) -> dict[str, Any]:
    """Repeat the rows of hard windows `repeat` times in total (original included), before any row cap."""
    import numpy as np
    sel = hard_groups()[np.asarray(arrs[group_key], dtype=np.int64)]
    return {k: np.concatenate([v] + [v[sel]] * (repeat - 1)) for k, v in arrs.items()}


# ------------------------------------------------------------------------------------------------ parts / shards


def ranges_parts(ranges: list[list[int]]) -> list[tuple[int, int]]:
    return [(lo, min(lo + PART, hi)) for lo0, hi in ranges for lo in range(lo0, hi, PART)]


def shard_of(parts: list[Any], spec: str | None, max_parts: int | None) -> list[Any]:
    if max_parts:
        parts = parts[:max_parts]
    if not spec:
        return parts
    k, n = (int(x) for x in spec.split("/"))
    if not (n >= 1 and 0 <= k < n):
        raise SystemExit("--shard K/N needs 0 <= K < N")
    return [p for i, p in enumerate(parts) if i % n == k]


def atomic_savez(path: Path, **arrs: Any) -> None:
    import numpy as np
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.stem + ".tmp.npz")
    np.savez(tmp, **arrs)
    tmp.rename(path)


def run_parts(todo: list[tuple[Path, Any]], fn: Any, workers: int) -> int:
    """Run fn(job) for each (path, job) whose path does not exist yet; one process unless --workers > 1."""
    todo = [(p, j) for p, j in todo if not p.exists()]
    if not todo:
        return 0
    t0 = time.time()
    if workers <= 1:
        for p, j in todo:
            t = time.time()
            fn(j)
            log(f"{p.parent.name}/{p.name} done in {time.time() - t:.0f}s")
    else:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(workers) as ex:
            for (p, _), _r in zip(todo, ex.map(fn, [j for _, j in todo]), strict=True):
                log(f"{p.parent.name}/{p.name} done")
    log(f"{len(todo)} parts in {time.time() - t0:.0f}s")
    return len(todo)


# ------------------------------------------------------------------------------------------------ forecaster


def _fc_conf() -> dict[str, Any]:
    return json.loads(CYCLE.read_text())  # type: ignore[no-any-return]


def _fc_part(job: tuple[str, int, int, float, Path]) -> None:
    import numpy as np
    import forecast8
    stage, lo, hi, keep, path = job
    conf = _fc_conf()
    if stage == "dag":
        net = vdir("V1") / "models" / "rc8_g8c14r1_s0.pt"
        if not net.exists():
            raise SystemExit(f"{net} missing: train forecaster round 1 seed 0 under V1 first (it is the DAgger policy)")
        beh: dict[str, Any] = {"dagger": {"kind": "ml6", "net_path": str(net), **conf["dagger"]["settings"]}}
    else:
        beh = conf["behaviours"]
    r = forecast8._bank_part((list(range(lo, hi)), beh, conf.get("features", "f6")))
    n = len(r["x"])
    if keep < 1.0:
        idx = np.sort(np.random.default_rng(lo).choice(n, size=int(n * keep), replace=False))
        r = {k: v[idx] for k, v in r.items()}
    atomic_savez(path, x=r["x"].astype(np.float32), fut=r["fut"].astype(np.float16), group=r["group"].astype(np.int32))


def bank_forecaster(a: argparse.Namespace) -> None:
    stage = a.stage or "r1"
    keep = a.keep if a.keep is not None else (0.5 if stage == "r1" else 1.0)
    d = bank_dir() / f"forecaster_{stage}"
    parts = shard_of(ranges_parts(POS[f"forecaster:{stage}"]), a.shard, a.max_parts)
    run_parts([(d / f"part_{lo:05d}.npz", (stage, lo, hi, keep, d / f"part_{lo:05d}.npz")) for lo, hi in parts],
              _fc_part, a.workers)


def merge_forecaster(a: argparse.Namespace) -> None:
    import numpy as np
    stage = a.stage or "r1"
    d = bank_dir() / f"forecaster_{stage}"
    names = [d / f"part_{lo:05d}.npz" for lo, _ in shard_of(ranges_parts(POS[f"forecaster:{stage}"]), None, a.max_parts)]
    have = [p for p in names if p.exists()]
    if len(have) != len(names) and not a.allow_partial:
        raise SystemExit(f"{len(have)} of {len(names)} parts of forecaster_{stage}; run the missing shards or --allow-partial")
    zs = [np.load(p) for p in have]
    atomic_savez(bank_dir() / f"forecaster_{stage}.npz", x=np.concatenate([z["x"] for z in zs]),
                 fut=np.concatenate([z["fut"] for z in zs]).astype(np.float32),
                 group=np.concatenate([z["group"] for z in zs]).astype(np.int64))
    log(f"forecaster_{stage}.npz merged from {len(have)} parts")


def _tau_weights(spec: list[dict[str, float]]) -> Any:
    import numpy as np
    from abr.policy.rcabr6 import TAUS6
    w = np.ones(len(TAUS6))
    for s in spec:
        w[(TAUS6 >= s.get("tau_min", -1.0) - 1e-9) & (TAUS6 <= s.get("tau_max", 2.0) + 1e-9)] = s["w"]
    return w


def train_forecaster(a: argparse.Namespace) -> None:
    import numpy as np
    import forecast8
    from abr.training import capacity6
    v = variant(a.variant)
    rnd = a.round or 2
    tag = "g8c14r1" if rnd == 1 else "g8c14"
    mdir = vdir(a.variant) / "models"
    mdir.mkdir(parents=True, exist_ok=True)
    out = mdir / f"rc8_{tag}_s{a.seed}.pt"
    if out.exists():
        log(f"{out.name} exists, skipping")
        return
    forecast8.MODELS = mdir
    conf = _fc_conf()
    if a.epochs:
        conf["epochs"] = a.epochs
    banks = [bank_dir() / "forecaster_r1.npz"] + ([bank_dir() / "forecaster_dag.npz"] if rnd == 2 else [])
    for b in banks:
        if not b.exists():
            raise SystemExit(f"{b} missing: run bank + merge for it (under V1)")
    if v["hard"]:
        wb = []
        for b in banks:
            p = vdir(a.variant) / "bank" / f"{b.stem}.hard{v['hard']['repeat']}.npz"
            if not p.exists():
                z = np.load(b)
                atomic_savez(p, **dup_hard({k: z[k] for k in ("x", "fut", "group")}, "group", v["hard"]["repeat"]))
            wb.append(p)
        banks = wb
    if v["fc_tau_weights"]:
        import torch
        w = torch.as_tensor(_tau_weights(v["fc_tau_weights"]), dtype=torch.float32)
        w = (w / w.mean())[None, :, None]
        taus = torch.as_tensor(capacity6.TAUS6, dtype=torch.float32)[None, :, None]

        def pinball(pred: Any, y: Any) -> Any:
            e = y[:, None, :] - pred.view(-1, len(capacity6.TAUS6), y.shape[1])
            return torch.mean(w * torch.maximum(taus * e, (taus - 1) * e))
        capacity6.pinball = pinball                    # capacity6.train resolves pinball from its module globals
    t0 = time.time()
    rec = forecast8._train_seed((a.seed, tag, conf, [str(b) for b in banks]))
    rec["seconds"] = round(time.time() - t0)
    rec["variant"] = a.variant
    (mdir / f"rc8_{tag}_s{a.seed}.done.json").write_text(json.dumps(rec, indent=1))
    log(f"forecaster {tag} s{a.seed} [{a.variant}] done in {rec['seconds']}s, val pinball {rec['val_pinball']:.4f}")


def eval_forecaster(a: argparse.Namespace) -> None:
    import numpy as np
    import torch
    from abr.training import capacity6
    from abr.policy.rcabr6 import TAUS6
    z = bank_dir() / "forecaster_eval.npz"
    if not z.exists():
        raise SystemExit("forecaster_eval.npz missing: bank --stage eval, merge --stage eval (V1)")
    d = np.load(z)
    x, fut = d["x"], d["fut"]
    res: dict[str, Any] = {}
    cands = [(f"new_s{k}", vdir(a.variant) / "models" / f"rc8_g8c14_s{k}.pt") for k in range(5)]
    cands += [(f"old_r11c_s{k}", ROOT / "pipeline" / "p8_models" / f"rc8_g8c_s{k}.pt") for k in range(5)]
    for name, p in cands:
        if not p.exists():
            continue
        net, _ = capacity6.load(str(p))
        y = torch.as_tensor(capacity6.log_mean_capacity(fut, net.grid))
        tot, below = 0.0, np.zeros((len(TAUS6), len(net.grid)))
        with torch.no_grad():
            for i in range(0, len(x), 200000):
                pr = net(torch.as_tensor(x[i:i + 200000]))
                yy = y[i:i + 200000]
                tot += float(capacity6.pinball(pr, yy)) * len(yy) * 1.0
                q = torch.sort(pr.view(-1, len(TAUS6), len(net.grid)), dim=1).values
                below += (yy[:, None, :] < q).float().sum(0).numpy()
        below /= len(x)
        res[name] = {"pinball": tot / len(x), "coverage_tau0.1": float(below[3].mean()), "coverage_tau0.5": float(below[7].mean()),
                     "coverage_tau0.9": float(below[11].mean())}
        log(f"{name}: pinball {res[name]['pinball']:.4f} cover@.1/.5/.9 {res[name]['coverage_tau0.1']:.3f}/"
            f"{res[name]['coverage_tau0.5']:.3f}/{res[name]['coverage_tau0.9']:.3f}")
    res["_n_rows"] = int(len(x))
    (vdir(a.variant) / "eval_forecaster.json").write_text(json.dumps(res, indent=1))


# ------------------------------------------------------------------------------------------------ TTP


def _ttp_setup(v: str) -> Any:
    import ttp8_train
    ttp8_train.RECIPES["parity14"] = ([tuple(r) for r in POS["ttp:train"]], [tuple(r) for r in POS["ttp:val"]])
    ttp8_train.OUT = vdir("V1") / "ttp"
    ttp8_train.OUT.mkdir(parents=True, exist_ok=True)
    cap = os.environ.get("RETRAIN_MAX_EPOCHS")
    if cap or TOY:
        import fugu_train
        n_cap = int(cap or 1)

        def rng(*args: int) -> Any:
            return builtins.range(min(args[0], n_cap)) if len(args) == 1 and args[0] == 40 else builtins.range(*args)
        fugu_train.range = rng                          # train_step's `for ep in range(40)` only; a smoke/timing aid
    return ttp8_train


def _ttp_part(job: tuple[str, int, int, Path]) -> None:
    import numpy as np
    import ttp8_train
    _role, lo, hi, path = job
    r = ttp8_train._gen((list(range(lo, hi)), True))
    atomic_savez(path, **{k: np.asarray(r[k]) for k in ("x", "y", "t", "step")})


def bank_ttp(a: argparse.Namespace) -> None:
    _ttp_setup(a.variant)
    d = bank_dir() / "ttp"
    for role in ([a.stage] if a.stage else ["train", "val"]):
        parts = shard_of(ranges_parts(POS[f"ttp:{role}"]), a.shard, a.max_parts)
        run_parts([(d / f"{role}_part_{lo:05d}.npz", (role, lo, hi, d / f"{role}_part_{lo:05d}.npz")) for lo, hi in parts],
                  _ttp_part, a.workers)


def merge_ttp(a: argparse.Namespace) -> None:
    import numpy as np
    t = _ttp_setup(a.variant)
    for part, role in ((0, "train"), (1, "val")):
        names = [bank_dir() / "ttp" / f"{role}_part_{lo:05d}.npz" for lo, _ in shard_of(ranges_parts(POS[f"ttp:{role}"]), None, a.max_parts)]
        have = [p for p in names if p.exists()]
        if len(have) != len(names) and not a.allow_partial:
            raise SystemExit(f"{len(have)} of {len(names)} ttp {role} parts; run the missing shards or --allow-partial")
        d = t.OUT / f"ttp8_parity14_examples{part}"
        d.mkdir(parents=True, exist_ok=True)
        lens = [len(np.load(p)["y"]) for p in have]
        for k in ("x", "y", "t", "step"):
            first = np.load(have[0])[k]
            mm = np.lib.format.open_memmap(d / f"{k}.npy", mode="w+", dtype=first.dtype,
                                           shape=(sum(lens),) + first.shape[1:])
            o = 0
            for p, n in zip(have, lens, strict=True):
                mm[o:o + n] = np.load(p)[k]
                o += n
            mm.flush()
            del mm
        (d / "done").write_text("")
        log(f"ttp examples{part} ({role}): {sum(lens)} rows from {len(have)} parts")


def train_ttp(a: argparse.Namespace) -> None:
    if a.variant != "V1":
        raise SystemExit("TTP is variant-independent (plan section 4: V2..V5 leave it unchanged): train it under V1")
    t = _ttp_setup(a.variant)
    k = N_TTP_SET0 + a.seed
    out = t.OUT / f"ttp8_parity14_s{k}.npz"
    if out.exists():
        log(f"{out.name} exists, skipping")
        return
    for part in (0, 1):
        if not (t.OUT / f"ttp8_parity14_examples{part}" / "done").exists():       # generate (resumable) and merge
            ns = argparse.Namespace(**{**vars(a), "stage": None, "shard": None, "allow_partial": False})
            bank_ttp(ns)
            merge_ttp(ns)
            break
    t0 = time.time()
    sys.argv = ["ttp8_train", "parity14", "--sets", str(k), "--train-workers", "1"]
    t.main()
    log(f"ttp set {k} trained in {time.time() - t0:.0f}s (training only if examples existed)")


def eval_ttp(a: argparse.Namespace) -> None:
    import numpy as np
    from abr.policy.ttp_mpc import load_ttp
    t = _ttp_setup(a.variant)
    va = t.examples("parity14", 1, 1)
    res: dict[str, Any] = {}
    sets = [(f"new_s{N_TTP_SET0 + s}", t.OUT / f"ttp8_parity14_s{N_TTP_SET0 + s}.npz") for s in range(5)]
    sets += [(f"old_r11c_s{5 + s}", ROOT / "pipeline" / "p8_models" / f"ttp8_parity_s{5 + s}.npz") for s in range(5)]
    for name, p in sets:
        if not p.exists():
            continue
        nets = load_ttp(str(p))
        ces = []
        for i, net in enumerate(nets, start=1):
            idx = np.flatnonzero(va["step"] == i)
            pr = net.probs(np.asarray(va["x"][idx]))
            ces.append(float(-np.log(np.maximum(pr[np.arange(len(idx)), np.asarray(va["y"][idx])], 1e-9)).mean()))
        res[name] = {"val_ce_mean": float(np.mean(ces)), "val_ce_step1": ces[0], "val_ce_step8": ces[-1]}
        log(f"{name}: val CE mean {res[name]['val_ce_mean']:.4f} (step1 {ces[0]:.4f}, step{len(ces)} {ces[-1]:.4f})")
    (vdir(a.variant) / "eval_ttp.json").write_text(json.dumps(res, indent=1))


# ------------------------------------------------------------------------------------------------ stall


def _stall_setup(v: str, bank_from_v1: bool = True) -> Any:
    import stallnet10
    stallnet10.MODELS = vdir(v) / "stall"
    stallnet10.BANK = bank_dir() / "stall" if bank_from_v1 else stallnet10.MODELS / "stallbank10"
    stallnet10.RANGES = tuple(range(lo, hi) for lo, hi in POS["stall"])
    stallnet10.PART = PART
    trig = os.environ.get("RETRAIN_STALL_TRIGGER")
    if trig:
        stallnet10.TRIGGER = Path(trig)
    return stallnet10


def _stall_part(lo: int) -> str:
    import stallnet10
    return stallnet10._bank(lo)  # type: ignore[no-any-return]


def bank_stall(a: argparse.Namespace) -> None:
    s = _stall_setup("V1")
    s.BANK.mkdir(parents=True, exist_ok=True)
    parts = shard_of(ranges_parts(POS["stall"]), a.shard, a.max_parts)
    run_parts([(s.BANK / f"part_{lo:05d}.npz", lo) for lo, _ in parts], _stall_part, a.workers)


def merge_stall(a: argparse.Namespace) -> None:
    s = _stall_setup("V1")
    names = [s.BANK / f"part_{lo:05d}.npz" for lo, _ in shard_of(ranges_parts(POS["stall"]), None, a.max_parts)]
    have = sum(p.exists() for p in names)
    log(f"stall bank: {have} of {len(names)} parts present (train reads the parts directly; nothing to merge)")
    if have != len(names) and not a.allow_partial:
        raise SystemExit("incomplete")


def train_stall(a: argparse.Namespace) -> None:
    import numpy as np
    import torch
    v = variant(a.variant)
    s = _stall_setup(a.variant)
    out = s.MODELS / f"stall10_s{a.seed}.pt"
    if out.exists():
        log(f"{out.name} exists, skipping")
        return
    if a.max_parts:
        names = {f"part_{lo:05d}.npz" for lo, _ in ranges_parts(POS["stall"])[:a.max_parts]}
        orig_glob = Path.glob

        def glob(self: Path, pat: str) -> Any:
            return [p for p in orig_glob(self, pat) if p.name in names] if self == s.BANK else orig_glob(self, pat)
        Path.glob = glob                              # type: ignore[method-assign]
    if v["hard"]:
        base = s.load_bank

        def load_bank() -> Any:
            return dup_hard(base(), "group", v["hard"]["repeat"])
        s.load_bank = load_bank
    if v["stall_pos_weight"] != 1.0:
        F = torch.nn.functional
        bce = F.binary_cross_entropy_with_logits
        pw = torch.tensor(float(v["stall_pos_weight"]))
        F.binary_cross_entropy_with_logits = lambda inp, tgt, *aa, **kk: bce(inp, tgt, *aa, pos_weight=pw, **kk)
    s.MODELS.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    sys.argv = ["stallnet10", "train", "--seeds", str(a.seed), "--epochs", str(a.epochs or (1 if TOY else 8)), "--threads", "1"]
    s.main()
    (s.MODELS / f"stall10_s{a.seed}.done.json").write_text(json.dumps({"variant": a.variant, "seconds": round(time.time() - t0),
                                                                        "sha256": hashlib.sha256(out.read_bytes()).hexdigest()}))
    log(f"stall seed {a.seed} [{a.variant}] trained in {time.time() - t0:.0f}s")


def eval_stall(a: argparse.Namespace) -> None:
    import numpy as np
    import stallnet9
    from stallnet8 import auc
    from abr.policy.stallnet import StallNet
    s = _stall_setup(a.variant)
    b = s.load_bank()
    val = stallnet9.held_out(b["group"])
    x, yv = stallnet9.rows(b["shared"][val], b["size"][val]), b["y"][val].reshape(-1)
    m = np.tile(np.arange(stallnet9.N_RUNGS), int(val.sum())) > 0
    res: dict[str, Any] = {"decisions": int(val.sum()), "base_rate_rungs_gt0": float(yv[m].mean())}
    cands = [(f"new_s{k}", s.MODELS / f"stall10_s{k}.pt") for k in range(5)]
    cands += [(f"old_r11c_s{k}", ROOT / "pipeline" / "p10_models" / f"stall10_s{k}.pt") for k in range(5)]
    for name, p in cands:
        if p.exists():
            pr = StallNet(str(p)).prob(x)
            res[name] = {"auc": auc(pr[m], yv[m]), "mean_pred": float(pr[m].mean())}
            log(f"{name}: held-out AUC {res[name]['auc']:.4f} mean predicted {res[name]['mean_pred']:.4f}")
    (vdir(a.variant) / "eval_stall.json").write_text(json.dumps(res, indent=1))


# ------------------------------------------------------------------------------------------------ abandon


def _nets(v: str, k: int) -> dict[str, str]:
    """Absolute paths of variant v's seed-k forecaster / TTP / stall nets (toy: fall back to seed 0 when missing)."""
    def pick(p: Path, p0: Path) -> str:
        return str(p if p.exists() or not TOY else p0)
    return {"net_path": pick(vdir(v) / "models" / f"rc8_g8c14_s{k}.pt", vdir(v) / "models" / "rc8_g8c14_s0.pt"),
            "ttp_net": pick(vdir("V1") / "ttp" / f"ttp8_parity14_s{N_TTP_SET0 + k}.npz",
                            vdir("V1") / "ttp" / f"ttp8_parity14_s{N_TTP_SET0}.npz"),
            "stall_net": pick(vdir(v) / "stall" / f"stall10_s{k}.pt", vdir(v) / "stall" / "stall10_s0.pt")}


def make_specs(v: str) -> tuple[Path, Path]:
    """fb14_p0.json (tag b planner) and cand14c.json (tag c on-policy candidate), from the original specs with the new nets."""
    sd = vdir(v) / "specs"
    sd.mkdir(parents=True, exist_ok=True)
    p8 = ROOT / "pipeline" / "p8_specs"
    r10b = json.loads((ROOT / "pipeline" / "p10_specs" / "cand_r10b.json").read_text())
    fb = json.loads((p8 / "fb_p0.json").read_text())
    c = json.loads((p8 / "cand_r9c.json").read_text())
    for k in range(5):
        n = _nets(v, k)
        fb["seeds"][k].update({"net_path": n["net_path"], "ttp_net": n["ttp_net"]})        # stall nets unused (price 0)
        c["seeds"][k].update(n)
        c["seeds"][k]["stall_price"] = r10b["seeds"][k]["stall_price"]                     # plan 1.4.5: r10b's prices as stand-in
    (sd / "fb14_p0.json").write_text(json.dumps(fb, indent=1))
    (sd / "cand14c.json").write_text(json.dumps(c, indent=1))
    return sd / "fb14_p0.json", sd / "cand14c.json"


def _ab_setup(v: str) -> Any:
    import abandonnet9
    import r9
    fb, c = make_specs(v)
    amod = vdir(v) / "abandon"
    amod.mkdir(parents=True, exist_ok=True)
    abandonnet9.MODELS = amod
    abandonnet9.PART = PART
    abandonnet9.PLANNER = fb
    abandonnet9.ON_POLICY = {"c": (c, ("learned", (0.2, 5, 0)), "b")}
    if not getattr(r9.build, "_retrain14", False):
        orig = r9.build

        def build(spec: dict[str, Any]) -> Any:
            n = spec.get("abandon_net")
            if n and n.startswith("pipeline/p9_models/"):
                spec = {**spec, "abandon_net": str(amod / Path(n).name)}
            return orig(spec)
        build._retrain14 = True                      # type: ignore[attr-defined]
        r9.build = build
    return abandonnet9


def _ab_part(job: tuple[int, int, str]) -> str:
    import abandonnet9
    return abandonnet9._bank(job)  # type: ignore[no-any-return]


def bank_abandon(a: argparse.Namespace) -> None:
    if not a.tag:
        raise SystemExit("abandon needs --tag b|c")
    ab = _ab_setup(a.variant)
    d = ab.MODELS / f"abandonbank9{a.tag}"
    d.mkdir(parents=True, exist_ok=True)
    parts = shard_of(ranges_parts(POS[f"abandon:{a.tag}"]), a.shard, a.max_parts)
    run_parts([(d / f"part_{lo:05d}.npz", (lo, hi, a.tag)) for lo, hi in parts], _ab_part, a.workers)


def merge_abandon(a: argparse.Namespace) -> None:
    ab = _ab_setup(a.variant)
    d = ab.MODELS / f"abandonbank9{a.tag}"
    names = [d / f"part_{lo:05d}.npz" for lo, _ in shard_of(ranges_parts(POS[f"abandon:{a.tag}"]), None, a.max_parts)]
    have = sum(p.exists() for p in names)
    log(f"abandon bank {a.tag}: {have} of {len(names)} parts present (train reads the parts directly)")
    if have != len(names) and not a.allow_partial:
        raise SystemExit("incomplete")


def train_abandon(a: argparse.Namespace) -> None:
    v = variant(a.variant)
    if not a.tag:
        raise SystemExit("abandon needs --tag b|c")
    ab = _ab_setup(a.variant)
    out = ab.MODELS / f"abandon9{a.tag}_s{a.seed}.pt"
    if out.exists():
        log(f"{out.name} exists, skipping")
        return
    src = vdir("V1") / "abandon" / f"abandonbank9{a.tag}"          # banks are V1's; a variant trains from them
    orig = ab.load_bank
    max_parts = a.max_parts

    def load_bank(tag: str = "") -> Any:
        import numpy as np
        parts = sorted(src.glob("part_*.npz"))[:max_parts or None]
        if not parts:
            raise SystemExit(f"no bank parts in {src}")
        zs = [np.load(p) for p in parts]
        b = {k: np.concatenate([z[k] for z in zs]) for k in ("x", "stall_cont", "stall_low", "group", "dl")}
        return dup_hard(b, "group", v["hard"]["repeat"]) if v["hard"] else b
    ab.load_bank = load_bank
    t0 = time.time()
    sys.argv = ["abandonnet9", "train", "--tag", a.tag, "--seeds", str(a.seed), "--epochs", str(a.epochs or (1 if TOY else 8)),
                "--threads", "1"]
    ab.main()
    ab.load_bank = orig
    log(f"abandon{a.tag} seed {a.seed} [{a.variant}] trained in {time.time() - t0:.0f}s")


def eval_abandon(a: argparse.Namespace) -> None:
    ab = _ab_setup(a.variant)
    src = vdir("V1") / "abandon" / f"abandonbank9{a.tag}"
    import numpy as np

    def load_bank(tag: str = "") -> Any:
        zs = [np.load(p) for p in sorted(src.glob("part_*.npz"))]
        return {k: np.concatenate([z[k] for z in zs]) for k in ("x", "stall_cont", "stall_low", "group", "dl")}
    ab.load_bank = load_bank
    buf = io.StringIO()
    sys.argv = ["abandonnet9", "eval", "--tag", a.tag]
    with contextlib.redirect_stdout(buf):
        ab.main()
    (vdir(a.variant) / f"eval_abandon_{a.tag}.txt").write_text(buf.getvalue())
    print(buf.getvalue())


# ------------------------------------------------------------------------------------------------ verify / status


def verify(a: argparse.Namespace) -> None:
    """Load the variant's nets in the classes the policy uses and play one train6 window under ladder14."""
    import numpy as np
    import puffer6
    import r9
    from p4 import sim_config
    from abr.config import Config
    from abr.eval.simulator import simulate
    from abr.policy.stallnet import StallNet
    from abr.policy.ttp_mpc import load_ttp
    from abr.training.capacity6 import load as load_rc
    n = _nets(a.variant, 0)
    net, meta = load_rc(n["net_path"])
    ttp = load_ttp(n["ttp_net"])
    st = StallNet(n["stall_net"])
    log(f"rc: d_in {net.d_in} hidden {net.hidden} grid {len(net.grid)}; ttp: {len(ttp)} steps; stall net loaded "
        f"(prob on zeros {st.prob(np.zeros((1, 32)))[0]:.3f})")
    ab = vdir(a.variant) / "abandon" / "abandon9c_s0.pt"
    if not ab.exists():
        ab = vdir(a.variant) / "abandon" / "abandon9b_s0.pt"
    spec = json.loads((ROOT / "pipeline" / "p10_specs" / "cand_r10b.json").read_text())
    seed0 = {**{k: v for k, v in spec.items() if k != "seeds"}, **spec["seeds"][0], **n}
    if ab.exists():
        seed0.update({"abandon": ["learned", [0.24, 5, 0]], "abandon_net": str(ab)})
        StallNet(str(ab))
    pol = r9.build(seed0)
    tr = puffer6.load("train6", [0])[0]
    s = simulate(pol, tr, Config().ladder, sim_config(True))
    log(f"played window 0 with {type(pol).__name__}: {len(s.rungs)} segments, rebuffer {float(np.sum(s.rebuffer_s)):.2f}s, "
        f"mean rung {float(np.mean(s.rungs)):.2f}")


def status(a: argparse.Namespace) -> None:
    for root in sorted(p for p in out_root().glob("*") if p.is_dir() and p.name != "toy"):
        files = [p for p in root.rglob("*") if p.is_file()]
        parts = {}
        for p in files:
            if "part_" in p.name and ".tmp" not in p.name:
                parts[str(p.parent.relative_to(root))] = parts.get(str(p.parent.relative_to(root)), 0) + 1
        nets = sorted(p.name for p in files if p.suffix in (".pt", ".npz") and "part_" not in p.name and "bank" not in str(p.parent)
                      and "examples" not in str(p.parent))
        print(root.name, "parts:", parts, "| nets:", nets)


# ------------------------------------------------------------------------------------------------ main


def main() -> None:
    global TOY, PART
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--toy", action="store_true", help="50-window parts, 1 epoch, outputs under out/toy/")
    common.add_argument("--variant", default="V1")
    common.add_argument("--workers", type=int, default=1, help="processes for bank parts (default 1: a single core)")
    common.add_argument("--shard", default=None, help="K/N: parts with index %% N == K")
    common.add_argument("--stage", default=None, help="forecaster: r1|dag|eval; ttp: train|val")
    common.add_argument("--tag", default=None, help="abandon: b|c")
    common.add_argument("--max-parts", type=int, default=None)
    common.add_argument("--keep", type=float, default=None, help="forecaster bank: row fraction kept (default 0.5 for r1)")
    common.add_argument("--allow-partial", action="store_true")
    common.add_argument("--seed", type=int, default=0)
    common.add_argument("--round", type=int, default=None, help="forecaster: 1 (round-1 nets) or 2 (final, default)")
    common.add_argument("--epochs", type=int, default=None)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("bank", "merge", "train", "eval"):
        sub.add_parser(c, parents=[common]).add_argument("net", choices=NETS)
    for c in ("verify", "status"):
        sub.add_parser(c, parents=[common])
    sub.add_parser("variants", parents=[common]).add_argument("--write", action="store_true")
    toy = "--toy" in sys.argv                       # accepted before or after the subcommand
    a = ap.parse_args([x for x in sys.argv[1:] if x != "--toy"])
    TOY = toy or a.toy
    if TOY:
        PART = 50
    if a.cmd == "variants":
        if a.write:
            write_variants()
        for k in VARIANT_DEFS:
            print(k, variant(k)["sha256"])
        return
    if a.cmd == "status":
        status(a)
        return
    variant(a.variant)
    setup()
    if a.cmd == "verify":
        verify(a)
        return
    table = {"bank": {"forecaster": bank_forecaster, "ttp": bank_ttp, "stall": bank_stall, "abandon": bank_abandon},
             "merge": {"forecaster": merge_forecaster, "ttp": merge_ttp, "stall": merge_stall, "abandon": merge_abandon},
             "train": {"forecaster": train_forecaster, "ttp": train_ttp, "stall": train_stall, "abandon": train_abandon},
             "eval": {"forecaster": eval_forecaster, "ttp": eval_ttp, "stall": eval_stall, "abandon": eval_abandon}}
    table[a.cmd][a.net](a)


if __name__ == "__main__":
    main()
