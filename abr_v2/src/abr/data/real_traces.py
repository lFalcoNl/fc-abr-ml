"""Real measured network traces from two public research datasets.

Datasets, both standard in the adaptive-streaming literature and both used here
under their research terms:

* **Norway / Telenor 3G-HSDPA** (``datasets/real_traces/mobile_3g_fade/``).
  Riiser, Vigmostad, Griwodz and Halvorsen, "Commute Path Bandwidth Traces from
  3G Networks: Analysis and Applications", ACM MMSys 2013, pp. 114-118,
  doi:10.1145/2483977.2483991. Logs recorded on scheduled bus, tram, metro,
  train, ferry and car routes around Oslo, 2010-2011.
* **Belgium 4G/LTE** (``datasets/real_traces/mobile_4g_lte/logs_all.zip``).
  van der Hooft, Petrangeli, Wauters, Huysegems, Bostoen and De Turck,
  "HTTP/2-Based Adaptive Streaming of HEVC Video Over 4G/LTE Networks",
  IEEE Communications Letters 20(11), 2016, pp. 2177-2180,
  doi:10.1109/LCOMM.2016.2601087. Logs recorded around Ghent on foot, bicycle,
  bus, tram, train and car, 2015-2016.

Both files use the same six-column layout, whitespace separated::

    <unix timestamp ms> <elapsed ms> <latitude> <longitude> <bytes received> <interval ms>

so the goodput of one sample is ``bytes * 8 / interval_ms`` kbit/s.

**What these traces do not contain, and what that means.** They record
bandwidth only. There is no round-trip time, queueing delay, jitter, loss or
cross-traffic measurement in either dataset. Those four channels are therefore
NOT available on this substrate and are filled with a constant, technology-
appropriate RTT and neutral values for the rest. They are not synthesised from
the bandwidth series: deriving a queueing signal from the same series the model
is trying to predict would manufacture exactly the precursor that the synthetic
generator provides by construction, and would make a real-trace evaluation
worthless as an independent check.

The consequence is deliberate and should be stated wherever these results are:
on real traces the controller operates with throughput and buffer dynamics
alone, and whatever advantage its cross-layer features buy in the synthetic
substrate is absent here by construction.
"""

from __future__ import annotations

import zipfile
from dataclasses import dataclass
from pathlib import Path

from abr.data.traces import Trace, TraceSample

# Technology-typical baseline latency, used as a constant because neither
# dataset measures RTT. Picked from the access technology, not tuned.
_RTT_MS = {"norway_3g": 100.0, "belgium_4g": 45.0}

# Minimum usable goodput; samples below this are kept but floored so the
# simulator's download model stays finite.
_MIN_KBPS = 50.0


@dataclass(frozen=True)
class RealTraceSet:
    """One public dataset: where it lives, how to cite it, how to read it."""

    key: str
    title: str
    citation: str
    doi: str
    root: str
    archive: str | None = None


DATASETS: tuple[RealTraceSet, ...] = (
    RealTraceSet(
        key="norway_3g",
        title="Norway/Telenor 3G-HSDPA commute traces",
        citation=("H. Riiser, P. Vigmostad, C. Griwodz, P. Halvorsen, "
                  "Commute Path Bandwidth Traces from 3G Networks: Analysis and Applications, "
                  "Proc. ACM MMSys, 2013, pp. 114-118"),
        doi="10.1145/2483977.2483991",
        root="datasets/real_traces/mobile_3g_fade",
    ),
    RealTraceSet(
        key="belgium_4g",
        title="Belgium 4G/LTE mobility traces",
        citation=("J. van der Hooft, S. Petrangeli, T. Wauters, R. Huysegems, "
                  "P. R. Bostoen, F. De Turck, HTTP/2-Based Adaptive Streaming of HEVC Video "
                  "Over 4G/LTE Networks, IEEE Communications Letters 20(11), 2016, pp. 2177-2180"),
        doi="10.1109/LCOMM.2016.2601087",
        root="datasets/real_traces/mobile_4g_lte",
        archive="logs_all.zip",
    ),
)


def _parse(text: str, rtt_ms: float) -> list[TraceSample]:
    """Turn one log file into per-second samples of measured goodput."""
    out: list[TraceSample] = []
    for line in text.splitlines():
        parts = line.split()
        if len(parts) < 6:
            continue
        try:
            payload_bytes, interval_ms = float(parts[4]), float(parts[5])
        except ValueError:
            continue
        if interval_ms <= 0.0:
            continue
        kbps = max(_MIN_KBPS, payload_bytes * 8.0 / interval_ms)
        out.append(TraceSample(
            bandwidth_kbps=kbps,
            rtt_ms=rtt_ms,
            # Not measured by either dataset. Left neutral rather than invented.
            queue_delay_ms=0.0,
            jitter_ms=0.0,
            packet_loss=0.0,
            cross_traffic=0.0,
        ))
    return out


def _resample_to_1s(samples: list[TraceSample], interval_ms: float = 1000.0) -> list[TraceSample]:
    """The simulator ticks once per second; both datasets already sample near 1 Hz."""
    _ = interval_ms
    return samples


def load_dataset(dataset: RealTraceSet, repo_root: Path, min_samples: int = 120) -> list[Trace]:
    """Read every log in one dataset into :class:`Trace` objects.

    ``min_samples`` drops logs too short to run a full session, so no episode is
    padded or looped; every reported session is a real recorded stretch.
    """
    root = repo_root / dataset.root
    rtt = _RTT_MS[dataset.key]
    traces: list[Trace] = []

    if dataset.archive:
        with zipfile.ZipFile(root / dataset.archive) as z:
            for name in sorted(n for n in z.namelist() if n.endswith(".log")):
                samples = _parse(z.read(name).decode("utf-8", "ignore"), rtt)
                if len(samples) >= min_samples:
                    stem = Path(name).stem
                    traces.append(Trace(name=f"{dataset.key}/{stem}", seed=0,
                                        samples=tuple(_resample_to_1s(samples))))
    else:
        for path in sorted(root.rglob("*.log")):
            samples = _parse(path.read_text(encoding="utf-8", errors="ignore"), rtt)
            if len(samples) >= min_samples:
                rel = path.relative_to(root).with_suffix("")
                traces.append(Trace(name=f"{dataset.key}/{rel.as_posix()}", seed=0,
                                    samples=tuple(_resample_to_1s(samples))))
    return traces


def load_all(repo_root: Path, min_samples: int = 120) -> list[Trace]:
    """Every usable trace from every configured dataset, in a stable order."""
    out: list[Trace] = []
    for ds in DATASETS:
        out.extend(load_dataset(ds, repo_root, min_samples))
    return out


def split_by_recording(traces: list[Trace], n_eval: int, seed: int = 20261002) -> tuple[list[Trace], list[Trace]]:
    """Disjoint train/eval split at the level of whole recordings.

    Splitting inside a recording would put adjacent seconds of the same drive on
    both sides, so the split is by file. The order is a fixed shuffle, recorded
    by ``seed``, and each dataset is split separately so both appear on both
    sides in proportion.
    """
    import hashlib
    import random

    train: list[Trace] = []
    evalset: list[Trace] = []
    for ds in DATASETS:
        group = sorted((t for t in traces if t.name.startswith(f"{ds.key}/")), key=lambda t: t.name)
        # builtin hash() is salted by PYTHONHASHSEED, so it would reshuffle the split between
        # processes and silently change which recordings are held out. Use a stable digest, as
        # data/traces.py does for the same reason.
        key = int.from_bytes(hashlib.blake2b(ds.key.encode("utf-8"), digest_size=4).digest(), "big")
        rng = random.Random(seed ^ key)
        rng.shuffle(group)
        k = max(1, round(n_eval * len(group) / max(1, len(traces))))
        evalset.extend(group[:k])
        train.extend(group[k:])
    return train, evalset


def windows(traces: list[Trace], window_s: int = 240, stride_s: int | None = None) -> list[Trace]:
    """Cut each recording into non-overlapping windows of ``window_s`` seconds.

    The recordings are long (Norway around 18 minutes, Belgium around 8), so one
    episode per file would waste most of the data and give too few episodes for
    paired statistics. Windows are non-overlapping by default, so no second of
    recorded channel appears in two episodes, and each window keeps the name of
    its parent recording plus its index, which makes the train/eval split by
    recording still hold at the window level.
    """
    stride = stride_s or window_s
    out: list[Trace] = []
    for t in traces:
        n = len(t.samples)
        for k, start in enumerate(range(0, n - window_s + 1, stride)):
            out.append(Trace(name=f"{t.name}#{k}", seed=k,
                             samples=t.samples[start:start + window_s]))
    return out


def eval_suite(repo_root: Path, window_s: int = 240) -> list[Trace]:
    """The held-out real-trace evaluation suite: eval recordings, cut into windows.

    The split is by recording, so no window of a training recording can appear
    here, and every window is a contiguous stretch of a real measurement.
    """
    train, held = split_by_recording(load_all(repo_root), n_eval=20)
    _ = train
    return windows(held, window_s)


def train_suite(repo_root: Path, window_s: int = 240) -> list[Trace]:
    """Training windows, from recordings disjoint from the evaluation ones."""
    train, _held = split_by_recording(load_all(repo_root), n_eval=20)
    return windows(train, window_s)


def train_val_suites(repo_root: Path, window_s: int = 240, n_val_recordings: int = 8,
                     seed: int = 20261002) -> tuple[list[Trace], list[Trace]]:
    """Split the TRAINING recordings again, into training and validation windows.

    Decision hyperparameters (the veto, the smoothness cap, delta, the conformal
    residual window) are selected on a validation suite. That suite was synthetic
    only, and the synthetic generator never drops below the lowest rung, while the
    Norway recordings spend 8.3 percent of their time there. A knob whose whole
    purpose is to cope with that regime therefore could not be selected: the
    residual-window sweep returned its default because validation could not see
    the problem it was added to fix.

    This carves a real validation set out of the TRAINING recordings, never the
    evaluation ones, so the held-out split is untouched and validation finally
    contains the regime the deployment contains.
    """
    import hashlib
    import random

    train_recordings, _held = split_by_recording(load_all(repo_root), n_eval=20)
    by_ds: dict[str, list[Trace]] = {}
    for t in train_recordings:
        by_ds.setdefault(t.name.split("/")[0], []).append(t)

    train: list[Trace] = []
    val: list[Trace] = []
    for key, group in sorted(by_ds.items()):
        group = sorted(group, key=lambda t: t.name)
        digest = int.from_bytes(hashlib.blake2b(key.encode("utf-8"), digest_size=4).digest(), "big")
        random.Random(seed ^ digest).shuffle(group)
        k = max(1, round(n_val_recordings * len(group) / max(1, len(train_recordings))))
        val.extend(group[:k])
        train.extend(group[k:])
    return windows(train, window_s), windows(val, window_s)
