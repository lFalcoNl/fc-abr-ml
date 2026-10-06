"""The ten real-trace scenarios of the real-scenario study (REAL_STUDY_PROMPT.md, section 1).

A scenario is (dataset, mobility mode), read from the recording's path, never from its bandwidth. Each
candidate scenario gets a difficulty index computed from bandwidth alone, before any controller runs. The
index is the mean rank of three numbers:

* the outage share (seconds below 300 kbit/s);
* the coefficient of variation of the 1 s goodput;
* minus the median goodput.

Candidates need at least ``MIN_RECORDINGS`` recordings and ``MIN_WINDOWS`` windows. The 2 easiest are
"easy", the 5 hardest "hard", and the 3 whose ranks are nearest the middle of the remaining ones
"medium".

Every scenario is split by RECORDING into train, validation and test (60/20/20, at least 2 test and 1
validation recordings), with a blake2b-seeded shuffle that does not depend on which other scenarios
exist. No recording is on two sides; this is asserted by name and by bandwidth-content digest.
"""

from __future__ import annotations

import hashlib
import random
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

from abr.data.real_traces import load_all, load_extra, recording_digest, recording_of, windows
from abr.data.traces import Trace

SPLIT_SEED = 20261006
MIN_RECORDINGS = 4
MIN_WINDOWS = 6
WINDOW_S = 240
N_EASY, N_MEDIUM, N_HARD = 2, 3, 5
_MODES = ("bicycle", "bus", "car", "foot", "train", "tram", "metro", "ferry")

DESCRIPTIONS = {
    "norway_3g:bus": "Oslo commuter bus, 3G HSDPA",
    "norway_3g:metro": "Oslo metro, 3G HSDPA, tunnels and station handovers",
    "norway_3g:tram": "Oslo tram, 3G HSDPA",
    "norway_3g:ferry": "Oslofjord ferry, 3G HSDPA, open water far from masts",
    "norway_3g:car": "car on Norwegian highways and roads, 3G HSDPA",
    "norway_3g:train": "regional train south of Oslo, 3G HSDPA",
    "belgium_4g:foot": "pedestrian in Ghent, 4G LTE",
    "belgium_4g:bicycle": "cyclist in Ghent, 4G LTE",
    "belgium_4g:bus": "bus in Ghent, 4G LTE",
    "belgium_4g:tram": "tram in Ghent, 4G LTE",
    "belgium_4g:train": "train around Ghent, 4G LTE",
    "belgium_4g:car": "car around Ghent, 4G LTE",
    "ireland_5g:driving": "driving in Cork, commercial 5G (NSA)",
    "ireland_5g:static": "static user in Cork, commercial 5G (NSA)",
}


def scenario_of(name: str) -> str | None:
    """(dataset:mode) of a recording name from the loaders, or None when the path names no mode."""
    ds, _, rest = name.partition("/")
    rest_l = rest.lower()
    if ds in ("norway_3g", "norway_3g_full"):
        head = rest_l.split("/")[0].split(".")[0]
        return f"norway_3g:{head}" if head in _MODES else None
    if ds == "belgium_4g":
        for m in _MODES:
            if re.search(rf"(^|[^a-z]){m}([^a-z]|$)", rest_l):
                return f"belgium_4g:{m}"
        return None
    if ds == "ireland_5g":
        head = rest_l.split("/")[0]
        return f"ireland_5g:{head}" if head in ("driving", "static") else None
    return None


@dataclass
class Scenario:
    """One scenario with its recordings and the bandwidth-only difficulty numbers."""

    key: str
    recordings: list[Trace]
    outage: float = 0.0
    cov: float = 0.0
    median_kbps: float = 0.0
    index: float = 0.0
    level: str = ""

    @property
    def n_windows(self) -> int:
        """Non-overlapping 240 s windows over all recordings."""
        return len(windows(self.recordings, WINDOW_S))


def all_recordings(repo_root: Path) -> list[Trace]:
    """Every recording of the three datasets once (the expansion loader already drops duplicates).

    The 5G loader cuts recordings into pieces at idle gaps; pieces of one recording stay together
    because every split below is by ``recording_of``.
    """
    return load_all(repo_root) + load_extra(repo_root)


def candidates(recs: list[Trace]) -> list[Scenario]:
    """Group recordings into candidate scenarios and compute the difficulty numbers."""
    groups: dict[str, list[Trace]] = {}
    for t in recs:
        key = scenario_of(t.name)
        if key is not None:
            groups.setdefault(key, []).append(t)
    out = []
    for key, ts in sorted(groups.items()):
        bw = np.concatenate([np.asarray([s.bandwidth_kbps for s in t.samples]) for t in ts])
        sc = Scenario(key, ts, outage=float(np.mean(bw < 300.0)), cov=float(np.std(bw) / max(np.mean(bw), 1e-9)),
                      median_kbps=float(np.median(bw)))
        out.append(sc)
    return out


def _ranks(v: list[float]) -> list[float]:
    order = np.argsort(np.argsort(np.asarray(v)))
    return [float(x) for x in order]


def select(cands: list[Scenario]) -> list[Scenario]:
    """Eligible candidates ranked by difficulty; returns the 10 chosen, easiest first, with levels."""
    elig = [c for c in cands if len({recording_of(t.name) for t in c.recordings}) >= MIN_RECORDINGS
            and c.n_windows >= MIN_WINDOWS]
    if len(elig) < N_EASY + N_MEDIUM + N_HARD:
        raise RuntimeError(f"only {len(elig)} eligible scenarios")
    r1 = _ranks([c.outage for c in elig])
    r2 = _ranks([c.cov for c in elig])
    r3 = _ranks([-c.median_kbps for c in elig])
    for c, a, b, d in zip(elig, r1, r2, r3, strict=True):
        c.index = (a + b + d) / 3.0
    elig.sort(key=lambda c: (c.index, c.key))
    easy, hard = elig[:N_EASY], elig[-N_HARD:]
    rest = elig[N_EASY:-N_HARD]
    mid = (len(rest) - 1) / 2.0
    medium = sorted(sorted(range(len(rest)), key=lambda i: (abs(i - mid), i))[:N_MEDIUM])
    for c in easy:
        c.level = "easy"
    for c in hard:
        c.level = "hard"
    chosen_mid = [rest[i] for i in medium]
    for c in chosen_mid:
        c.level = "medium"
    return easy + chosen_mid + hard


def split(sc: Scenario) -> dict[str, list[Trace]]:
    """Train / validation / test recordings of one scenario (by recording)."""
    parents = sorted({recording_of(t.name) for t in sc.recordings})
    digest = int.from_bytes(hashlib.blake2b(sc.key.encode(), digest_size=4).digest(), "big")
    random.Random(SPLIT_SEED ^ digest).shuffle(parents)
    n = len(parents)
    n_test = max(2, round(0.2 * n))
    n_val = max(1, round(0.2 * n))
    test_p, val_p = set(parents[:n_test]), set(parents[n_test:n_test + n_val])
    out: dict[str, list[Trace]] = {"train": [], "val": [], "test": []}
    for t in sc.recordings:
        p = recording_of(t.name)
        out["test" if p in test_p else "val" if p in val_p else "train"].append(t)
    names = {k: {recording_of(t.name) for t in v} for k, v in out.items()}
    digs = {k: {recording_digest(t) for t in v} for k, v in out.items()}
    for a, b in (("train", "val"), ("train", "test"), ("val", "test")):
        if names[a] & names[b] or digs[a] & digs[b]:
            raise RuntimeError(f"{sc.key}: recording on both {a} and {b}")
    return out


def build(repo_root: Path) -> tuple[list[Scenario], dict[str, dict[str, list[Trace]]]]:
    """The 10 scenarios and their splits."""
    chosen = select(candidates(all_recordings(repo_root)))
    return chosen, {c.key: split(c) for c in chosen}


def manifest(chosen: list[Scenario], splits: dict[str, dict[str, list[Trace]]]) -> dict[str, Any]:
    """JSON-ready record of the scenarios, the difficulty numbers and the split with content digests."""
    return {
        "split_seed": SPLIT_SEED, "window_s": WINDOW_S,
        "scenarios": [{
            "key": c.key, "level": c.level, "description": DESCRIPTIONS.get(c.key, ""),
            "outage_share": c.outage, "cov": c.cov, "median_kbps": c.median_kbps, "index": c.index,
            "recordings": len({recording_of(t.name) for t in c.recordings}), "windows": c.n_windows,
            "split": {k: sorted({f"{recording_of(t.name)}|{recording_digest(t)[:16]}" for t in v})
                      for k, v in splits[c.key].items()},
            "windows_by_split": {k: len(windows(v, WINDOW_S)) for k, v in splits[c.key].items()},
        } for c in chosen]}
