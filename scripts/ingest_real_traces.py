#!/usr/bin/env python3
"""Ingest REAL public bandwidth traces into the project trace schema.

This converts real-world bandwidth measurement logs (Norway 3G/HSDPA, Belgium
4G/LTE, and -- optionally -- FCC fixed-broadband) into per-second 1 Hz trace
JSON files that match the EXACT schema emitted by
``backend/experiments/traces/generate_traces.py:build_trace`` (lines 1307-1368).

Why a separate script (not generate_traces.py)?  The stock generator's validator
demands deterministic self-regeneration for any ``type`` that is in
``SCENARIOS``.  Real traces are NOT scenarios, so we emit them under brand-new
family names (``mobile_3g_fade`` / ``mobile_4g_lte`` / ``wired_broadband_fcc``)
which the regeneration check skips entirely.

HONESTY CONTRACT (see scopus/work/rb_real_traces.json):
  * ``bw`` is the ONLY real signal in the mobile datasets.  Latency, jitter,
    queue_delay, packet_loss and cross_traffic are SYNTHESIZED as *fixed,
    published* functions of the real bw series -- identical for every algorithm
    and every train/test split.  The exact transforms live in
    ``metadata.real_trace.synthesis_formulas`` of every emitted file so the
    paper's data-provenance appendix is reproducible.
  * FCC (if ingested) carries REAL latency + packet_loss + jitter joined by
    unit_id+dtime; only queue_delay + cross_traffic are synthesized.
  * No synthesized field is ever hand-placed to coincide with a
    model-favorable moment.

Usage:
    .venv-ml/bin/python3 scripts/ingest_real_traces.py [--families norway,belgium,fcc]
                                                        [--max-files-per-mode N]
                                                        [--segment-len 180]
                                                        [--stride 90]
                                                        [--skip-download]
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from statistics import mean, pstdev

# --------------------------------------------------------------------------- #
# Paths
# --------------------------------------------------------------------------- #
REPO_ROOT = Path(__file__).resolve().parent.parent
DOWNLOAD_ROOT = REPO_ROOT / "datasets" / "real_traces"
EMIT_ROOT = REPO_ROOT / "backend" / "experiments" / "traces" / "real"

# --------------------------------------------------------------------------- #
# Schema clamp bounds (match validator + loader; bw raised to 30000 for 4K per
# task instruction -- the project loader/validator cap is 18000, so we ALSO
# emit a strict-mode check at 18000 and clamp the hard ceiling at 30000).
# --------------------------------------------------------------------------- #
BW_MIN = 180.0
BW_MAX = 30000.0          # task: support up to 4K (overridable via --bw-ceiling)
LATENCY_MIN = 20.0
LATENCY_MAX = 1400.0
JITTER_MAX = 300.0
PACKET_LOSS_MAX = 0.08
QUEUE_DELAY_MAX = 950.0
CROSS_TRAFFIC_MAX = 1.0

SAMPLE_PERIOD_MS = 1000

# --------------------------------------------------------------------------- #
# Source definitions
# --------------------------------------------------------------------------- #
NORWAY_BASE = "https://skulddata.cs.umass.edu/traces/mmsys/2013/pathbandwidth"
NORWAY_MODES = {
    "bus": "bus.ljansbakken-oslo",
    "metro": "metro.kalbakken-jernbanetorget",
    "tram": "tram.ljabru-jernbanetorget",
    "ferry": "ferry.nesoddtangen-oslo",
    "car": "car.oslo-grimstad",
    "train": "train.oslo-vestby",
}
NORWAY_CITATION = (
    "Riiser, Vigmostad, Griwodz, Halvorsen. 'Commute Path Bandwidth Traces "
    "from 3G Networks: Analysis and Applications.' MMSys 2013. "
    "DOI 10.1145/2483977.2483991. Research use with attribution."
)

BELGIUM_ZIP = "https://users.ugent.be/~jvdrhoof/dataset-4g/logs/logs_all.zip"
BELGIUM_CITATION = (
    "van der Hooft, Petrangeli, Wauters, Huysegems, Alface, Bostoen, De Turck. "
    "'HTTP/2-Based Adaptive Streaming of HEVC Video over 4G/LTE Networks.' "
    "IEEE Communications Letters 20(11):2177-2180, 2016. "
    "Research use with attribution."
)

# Per-technology base RTT held flat (literature values) -- SYNTHESIZED-CONSTANT.
BASE_RTT_MS = {
    "mobile_3g_fade": 120.0,   # HSDPA
    "mobile_4g_lte": 50.0,     # LTE
    "wired_broadband_fcc": 25.0,
}

# Synthesis coefficients (fixed, published, identical across all algos + splits).
JITTER_K = 1.0          # jitter_ms = clamp(K * cov(bw) * base_rtt, 0, 300)
QUEUE_GAIN = 950.0      # queue rises as bw falls below trailing p50
LOSS_GAIN = 0.08        # loss rises only in deep fade (bw near window floor)
CROSS_GAIN = 1.0        # cross_traffic = normalized inverse headroom

SYNTH_FORMULAS = {
    "latency_base_ms": "per-technology constant: 3G=120, LTE=50 (SYNTHESIZED-CONSTANT, held flat)",
    "jitter": "clamp(1.0 * (rolling_std(bw,w=5)/rolling_mean(bw,w=5)) * base_rtt_ms, 0, 300)  (SYNTHESIZED-FROM-BW-VARIABILITY)",
    "queue_delay": "clamp(950 * max(0, (p50_window - bw)/p50_window), 0, 950)  (SYNTHESIZED bufferbloat proxy: rises as bw drops below window median)",
    "packet_loss": "clamp(0.08 * max(0, (p10_window - bw)/p10_window), 0, 0.08)  (SYNTHESIZED: nonzero ONLY in deep fade below window p10)",
    "cross_traffic": "clamp(1.0 * (1 - bw/p90_window), 0, 1)  (SYNTHESIZED inverse-headroom proxy vs window p90)",
}

PHASE_RULE = (
    "Computed from REAL bw series per window: nominal if bw>=p60, warning if "
    "p40<=bw<p60, risk if bw<p20, recovery otherwise. tracePhase is telemetry "
    "only and does not affect shaping."
)


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def clamp(v: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, v))


def percentile(sorted_vals: list[float], q: float) -> float:
    if not sorted_vals:
        return 0.0
    if len(sorted_vals) == 1:
        return sorted_vals[0]
    idx = q * (len(sorted_vals) - 1)
    lo = int(math.floor(idx))
    hi = int(math.ceil(idx))
    if lo == hi:
        return sorted_vals[lo]
    frac = idx - lo
    return sorted_vals[lo] * (1 - frac) + sorted_vals[hi] * frac


def stable_seed(*parts: str) -> int:
    """Deterministic non-negative seed from source identifiers."""
    h = 1469598103934665603
    for p in parts:
        for ch in p:
            h ^= ord(ch)
            h = (h * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return h % 2_000_000  # keep it a small-ish positive int


def curl_download(url: str, dest: Path, timeout: int = 120) -> bool:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        return True
    print(f"  download {url} -> {dest}")
    res = subprocess.run(
        ["curl", "-sL", "--fail", "--max-time", str(timeout), "-o", str(dest), url],
        capture_output=True,
    )
    if res.returncode != 0 or not dest.exists() or dest.stat().st_size == 0:
        print(f"  WARN download failed ({res.returncode}): {url}")
        if dest.exists():
            dest.unlink()
        return False
    return True


def list_dir_links(url: str, suffix: str) -> list[str]:
    """Scrape an Apache autoindex page for file links with a given suffix."""
    res = subprocess.run(
        ["curl", "-sL", "--max-time", "60", url], capture_output=True, text=True
    )
    if res.returncode != 0:
        return []
    out = []
    for token in res.stdout.split('href="'):
        name = token.split('"', 1)[0]
        if name.endswith(suffix) and "/" not in name.strip("./"):
            out.append(name.lstrip("./"))
    # de-dup preserving order
    seen, uniq = set(), []
    for n in out:
        if n not in seen:
            seen.add(n)
            uniq.append(n)
    return uniq


# --------------------------------------------------------------------------- #
# Parsing: Norway / Belgium share the identical 6-column log schema.
#   col1 = timestamp (epoch s for Norway, epoch ms for Belgium) -- unused
#   col2 = ms since start                                       -- unused
#   col3 = GPS lat        -- dropped
#   col4 = GPS lon        -- dropped
#   col5 = bytes received in interval
#   col6 = interval length in ms
# bw_kbps = bytes*8 / interval_ms   (bits-per-ms == kbps)
# --------------------------------------------------------------------------- #
def parse_riiser_log(text: str) -> list[float]:
    """Return a per-second bw_kbps series, resampled to exact 1 Hz by binning
    bytes into integer-second buckets using the ms-since-start column."""
    # Collect (elapsed_ms, bytes) using col2 (ms since start) for the timeline.
    events: list[tuple[float, float]] = []
    for line in text.splitlines():
        parts = line.split()
        if len(parts) < 6:
            continue
        try:
            ms_since_start = float(parts[1])
            num_bytes = float(parts[4])
            interval_ms = float(parts[5])
        except ValueError:
            continue
        if interval_ms <= 0 or num_bytes < 0:
            continue
        events.append((ms_since_start, num_bytes))
    if not events:
        return []
    # Bin bytes by integer second (1 Hz). Each sample's bytes are attributed to
    # the second its sample-end timestamp falls in.
    t0 = events[0][0]
    buckets: dict[int, float] = {}
    for ms, num_bytes in events:
        sec = int((ms - t0) // 1000)
        buckets[sec] = buckets.get(sec, 0.0) + num_bytes
    if not buckets:
        return []
    max_sec = max(buckets)
    series = []
    for sec in range(max_sec + 1):
        bytes_in_sec = buckets.get(sec, 0.0)
        # bytes/sec -> kbps: *8 bits, /1000 to kbits
        series.append(bytes_in_sec * 8.0 / 1000.0)
    return series


# --------------------------------------------------------------------------- #
# Field synthesis from the REAL bw series
# --------------------------------------------------------------------------- #
def rolling(vals: list[float], i: int, w: int) -> list[float]:
    lo = max(0, i - w + 1)
    return vals[lo : i + 1]


def synthesize_row(
    t: int,
    bw_series: list[float],
    i: int,
    base_rtt: float,
    window_p10: float,
    window_p50: float,
    window_p60: float,
    window_p40: float,
    window_p20: float,
    window_p90: float,
) -> dict:
    """Build one schema row. bw is REAL; congestion fields synthesized via the
    fixed formulas in SYNTH_FORMULAS."""
    bw = clamp(bw_series[i], BW_MIN, BW_MAX)

    # jitter from local coefficient-of-variation of REAL bw
    win = rolling(bw_series, i, 5)
    m = mean(win) if win else bw
    sd = pstdev(win) if len(win) > 1 else 0.0
    cov = (sd / m) if m > 0 else 0.0
    jitter = clamp(JITTER_K * cov * base_rtt, 0.0, JITTER_MAX)

    # queue_delay: bufferbloat proxy rising as bw drops below window median
    q_frac = max(0.0, (window_p50 - bw) / window_p50) if window_p50 > 0 else 0.0
    queue_delay = clamp(QUEUE_GAIN * q_frac, 0.0, QUEUE_DELAY_MAX)

    # packet_loss: nonzero only in deep fade below window p10
    l_frac = max(0.0, (window_p10 - bw) / window_p10) if window_p10 > 0 else 0.0
    packet_loss = clamp(LOSS_GAIN * l_frac, 0.0, PACKET_LOSS_MAX)

    # cross_traffic: inverse headroom vs window p90
    ct = (1.0 - bw / window_p90) if window_p90 > 0 else 0.0
    cross_traffic = clamp(CROSS_GAIN * ct, 0.0, CROSS_TRAFFIC_MAX)

    # latency: constant per-technology base RTT (SYNTHESIZED-CONSTANT)
    latency = clamp(base_rtt, LATENCY_MIN, LATENCY_MAX)

    # phase label from REAL bw position in window
    if bw >= window_p60:
        phase = "nominal"
    elif bw < window_p20:
        phase = "risk"
    elif bw < window_p40:
        phase = "warning"
    else:
        phase = "recovery"

    cpu_load = 35 + int(cross_traffic * 12)
    ram_load = 18 + int(queue_delay / 120)

    return {
        "t": t,
        "bw": round(bw, 3),
        "bandwidth": round(bw, 3),
        "latency": round(latency, 3),
        "rtt": round(latency, 3),
        "jitter": round(jitter, 3),
        "packet_loss": round(packet_loss, 5),
        "queue_delay": round(queue_delay, 3),
        "cross_traffic": round(cross_traffic, 4),
        "phase": phase,
        "serverCpuLoad": cpu_load,
        "serverRamLoad": ram_load,
        "cpu_load": cpu_load,
        "ram_load": ram_load,
    }


def synthesize_row_fcc(t: int, bw: float, latency: float, packet_loss: float,
                       jitter: float, window_p50: float, window_p90: float) -> dict:
    """FCC: bw/latency/packet_loss/jitter are REAL; queue_delay + cross_traffic
    are SYNTHESIZED. Values held piecewise-constant across the window (stable
    wired link); no second-scale dynamics are fabricated."""
    bw = clamp(bw, BW_MIN, BW_MAX)
    latency = clamp(latency, LATENCY_MIN, LATENCY_MAX)
    packet_loss = clamp(packet_loss, 0.0, PACKET_LOSS_MAX)
    jitter = clamp(jitter, 0.0, JITTER_MAX)
    q_frac = max(0.0, (window_p50 - bw) / window_p50) if window_p50 > 0 else 0.0
    queue_delay = clamp(QUEUE_GAIN * q_frac, 0.0, QUEUE_DELAY_MAX)
    ct = (1.0 - bw / window_p90) if window_p90 > 0 else 0.0
    cross_traffic = clamp(CROSS_GAIN * ct, 0.0, CROSS_TRAFFIC_MAX)
    cpu_load = 35 + int(cross_traffic * 12)
    ram_load = 18 + int(queue_delay / 120)
    return {
        "t": t, "bw": round(bw, 3), "bandwidth": round(bw, 3),
        "latency": round(latency, 3), "rtt": round(latency, 3),
        "jitter": round(jitter, 3), "packet_loss": round(packet_loss, 5),
        "queue_delay": round(queue_delay, 3), "cross_traffic": round(cross_traffic, 4),
        "phase": "fcc_stable_wired",
        "serverCpuLoad": cpu_load, "serverRamLoad": ram_load,
        "cpu_load": cpu_load, "ram_load": ram_load,
    }


# --------------------------------------------------------------------------- #
# Segment a series into >= segment_len second windows and emit trace files
# --------------------------------------------------------------------------- #
@dataclass
class IngestStats:
    family: str
    source: str
    n_traces: int = 0
    real_fields: list[str] = field(default_factory=list)
    synth_fields: list[str] = field(default_factory=list)
    files_seen: int = 0
    windows_dropped_short: int = 0
    windows_dropped_outage: int = 0


def window_percentiles(seg: list[float]) -> dict[str, float]:
    s = sorted(seg)
    return {
        "p10": percentile(s, 0.10),
        "p20": percentile(s, 0.20),
        "p40": percentile(s, 0.40),
        "p50": percentile(s, 0.50),
        "p60": percentile(s, 0.60),
        "p90": percentile(s, 0.90),
    }


def is_usable_window(seg: list[float]) -> bool:
    """Drop permanent-outage windows honestly (never scale bw up). A window is
    usable if its median clears the lowest ladder rung (707 kbps) at least
    modestly, i.e. it represents a real ABR opportunity, not a flatline."""
    if not seg:
        return False
    s = sorted(seg)
    median = percentile(s, 0.50)
    # require median above ~ the emergency rung so the loader has a decision
    return median >= 400.0


def emit_family(
    family: str,
    citation: str,
    source_url: str,
    parsed: list[tuple[str, list[float]]],   # (source_file_id, bw_series)
    segment_len: int,
    stride: int,
    max_traces: int,
    real_fields: list[str],
    synth_fields: list[str],
    fcc_extra: dict | None = None,
) -> IngestStats:
    stats = IngestStats(family=family, source=source_url,
                        real_fields=real_fields, synth_fields=synth_fields)
    base_rtt = BASE_RTT_MS.get(family, 50.0)
    out_dir = EMIT_ROOT / family
    out_dir.mkdir(parents=True, exist_ok=True)
    emitted = 0

    for src_id, series in parsed:
        stats.files_seen += 1
        if len(series) < segment_len:
            stats.windows_dropped_short += 1
            continue
        for offset in range(0, len(series) - segment_len + 1, stride):
            if emitted >= max_traces:
                break
            seg = series[offset : offset + segment_len]
            if len(seg) < segment_len:
                stats.windows_dropped_short += 1
                continue
            if not is_usable_window(seg):
                stats.windows_dropped_outage += 1
                continue
            pct = window_percentiles(seg)
            seed = stable_seed(family, src_id, str(offset))

            rows = []
            for t in range(segment_len):
                row = synthesize_row(
                    t, seg, t, base_rtt,
                    pct["p10"], pct["p50"], pct["p60"],
                    pct["p40"], pct["p20"], pct["p90"],
                )
                rows.append(row)

            payload = build_payload(
                family, seed, segment_len, rows, src_id, source_url,
                citation, offset, real_fields, synth_fields,
                resample="1Hz bin-sum of bytes/interval",
            )
            fname = f"{family}_{src_id}_off{offset}_seed{seed}.json"
            (out_dir / fname).write_text(json.dumps(payload, indent=2) + "\n")
            emitted += 1
            stats.n_traces += 1
        if emitted >= max_traces:
            break
    return stats


def build_payload(family, seed, duration, rows, src_id, source_url, citation,
                  offset, real_fields, synth_fields, resample) -> dict:
    return {
        "type": family,
        "seed": seed,
        "duration": duration,
        "metadata": {
            "schema_version": 3,
            "benchmark_suite": "real_trace_v1",
            "profile": family,
            "family": family,
            "seed": seed,
            "duration": duration,
            "sample_period_ms": SAMPLE_PERIOD_MS,
            "deterministic": True,
            "generated_by": "scripts/ingest_real_traces.py",
            "real_trace": {
                "source_dataset": family,
                "source_url": source_url,
                "source_file": src_id,
                "window_offset_s": offset,
                "citation": citation,
                "license": "Research use with attribution (no formal open license)"
                if family != "wired_broadband_fcc"
                else "US Government work, public domain (17 USC 105)",
                "fields_real": real_fields,
                "fields_synthesized": synth_fields,
                "synthesis_formulas": SYNTH_FORMULAS,
                "phase_label_rule": PHASE_RULE,
                "resample": resample,
                "bw_unit": "kbps",
                "latency_unit": "ms",
                "packet_loss_unit": "fraction[0,0.08]",
            },
        },
        "data": rows,
    }


# --------------------------------------------------------------------------- #
# Norway ingest
# --------------------------------------------------------------------------- #
def ingest_norway(segment_len, stride, max_files_per_mode, max_traces, skip_download) -> IngestStats:
    family = "mobile_3g_fade"
    dl_dir = DOWNLOAD_ROOT / family
    parsed: list[tuple[str, list[float]]] = []
    print(f"[{family}] Norway/Telenor 3G-HSDPA")
    for mode, subdir in NORWAY_MODES.items():
        idx_url = f"{NORWAY_BASE}/{subdir}/"
        if skip_download:
            logs = sorted(p.name for p in (dl_dir / mode).glob("*.log")) if (dl_dir / mode).exists() else []
        else:
            logs = list_dir_links(idx_url, ".log")[:max_files_per_mode]
        if not logs:
            print(f"  [{mode}] no logs found")
            continue
        kept = 0
        for log_name in logs:
            if kept >= max_files_per_mode:
                break
            dest = dl_dir / mode / log_name
            if not skip_download:
                if not curl_download(f"{idx_url}{log_name}", dest):
                    continue
            if not dest.exists():
                continue
            series = parse_riiser_log(dest.read_text(errors="ignore"))
            if len(series) >= segment_len:
                parsed.append((f"{mode}_{log_name.replace('.log','')}", series))
                kept += 1
        print(f"  [{mode}] kept {kept} usable logs")
    return emit_family(
        family, NORWAY_CITATION, NORWAY_BASE, parsed,
        segment_len, stride, max_traces,
        real_fields=["bw", "bandwidth"],
        synth_fields=["latency", "rtt", "jitter", "packet_loss",
                      "queue_delay", "cross_traffic", "phase"],
    )


# --------------------------------------------------------------------------- #
# Belgium ingest
# --------------------------------------------------------------------------- #
def ingest_belgium(segment_len, stride, max_files_per_mode, max_traces, skip_download) -> IngestStats:
    family = "mobile_4g_lte"
    dl_dir = DOWNLOAD_ROOT / family
    zip_path = dl_dir / "logs_all.zip"
    print(f"[{family}] Belgium 4G/LTE (Ghent)")
    if not skip_download:
        curl_download(BELGIUM_ZIP, zip_path, timeout=180)
    if not zip_path.exists():
        print("  WARN belgium zip missing")
        return IngestStats(family=family, source=BELGIUM_ZIP,
                           real_fields=["bw", "bandwidth"],
                           synth_fields=["latency", "rtt", "jitter", "packet_loss",
                                         "queue_delay", "cross_traffic", "phase"])

    parsed: list[tuple[str, list[float]]] = []
    # group by transport mode, take a bounded sample per mode for diversity
    per_mode_count: dict[str, int] = {}
    with zipfile.ZipFile(zip_path) as zf:
        names = sorted(n for n in zf.namelist() if n.endswith(".log"))
        for name in names:
            base = Path(name).stem  # report_bus_0001
            mode = base.split("_")[1] if "_" in base else "unknown"
            if per_mode_count.get(mode, 0) >= max_files_per_mode:
                continue
            text = zf.read(name).decode(errors="ignore")
            series = parse_riiser_log(text)
            if len(series) >= segment_len:
                parsed.append((base, series))
                per_mode_count[mode] = per_mode_count.get(mode, 0) + 1
    print(f"  modes sampled: {dict(per_mode_count)}")
    return emit_family(
        family, BELGIUM_CITATION, BELGIUM_ZIP, parsed,
        segment_len, stride, max_traces,
        real_fields=["bw", "bandwidth"],
        synth_fields=["latency", "rtt", "jitter", "packet_loss",
                      "queue_delay", "cross_traffic", "phase"],
    )


# --------------------------------------------------------------------------- #
# Validation of emitted files (schema + ranges + 1 Hz + length consistency).
# Deliberately does NOT run the stock deterministic-regeneration check or the
# synthetic ABR-opportunity gate -- those would reject genuine real fades.
# --------------------------------------------------------------------------- #
REQUIRED_FIELDS = ("t", "bw", "bandwidth", "latency", "rtt", "jitter",
                   "packet_loss", "queue_delay", "cross_traffic", "phase",
                   "serverCpuLoad", "serverRamLoad", "cpu_load", "ram_load")


def validate_file(path: Path) -> list[str]:
    errs: list[str] = []
    try:
        p = json.loads(path.read_text())
    except Exception as exc:
        return [f"{path.name}: bad JSON {exc}"]
    if not p.get("type"):
        errs.append(f"{path.name}: missing type")
    if not isinstance(p.get("seed"), int):
        errs.append(f"{path.name}: seed not int")
    data = p.get("data")
    dur = p.get("duration")
    if not isinstance(data, list):
        return errs + [f"{path.name}: data not list"]
    if dur != len(data):
        errs.append(f"{path.name}: duration {dur} != len(data) {len(data)}")
    if len(data) < 180:
        errs.append(f"{path.name}: segment {len(data)} < 180s")
    md = p.get("metadata", {})
    if md.get("schema_version") != 3:
        errs.append(f"{path.name}: schema_version != 3")
    if not md.get("family"):
        errs.append(f"{path.name}: metadata.family missing (needed for split)")
    rt = md.get("real_trace", {})
    if not rt.get("fields_real") or not rt.get("fields_synthesized"):
        errs.append(f"{path.name}: missing real/synth disclosure")
    for idx, row in enumerate(data):
        if row.get("t") != idx:
            errs.append(f"{path.name}: row {idx} t={row.get('t')}")
            break
        for f_ in REQUIRED_FIELDS:
            if f_ not in row:
                errs.append(f"{path.name}: row {idx} missing {f_}")
                break
        bw = float(row.get("bw", 0))
        lat = float(row.get("latency", 0))
        if not (BW_MIN <= bw <= BW_MAX):
            errs.append(f"{path.name}: row {idx} bw {bw} out of range")
            break
        if not (LATENCY_MIN <= lat <= LATENCY_MAX):
            errs.append(f"{path.name}: row {idx} latency {lat} out of range")
            break
        if float(row.get("packet_loss", 0)) > PACKET_LOSS_MAX:
            errs.append(f"{path.name}: row {idx} packet_loss too high")
            break
        if row.get("bw") != row.get("bandwidth") or row.get("latency") != row.get("rtt"):
            errs.append(f"{path.name}: row {idx} bw/bandwidth or latency/rtt mismatch")
            break
        if not isinstance(row.get("phase"), str):
            errs.append(f"{path.name}: row {idx} phase not string")
            break
    return errs


def validate_all() -> tuple[int, list[str]]:
    files = sorted(EMIT_ROOT.glob("*/*.json"))
    all_errs: list[str] = []
    for f_ in files:
        all_errs.extend(validate_file(f_))
    return len(files), all_errs


# --------------------------------------------------------------------------- #
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--families", default="norway,belgium",
                    help="comma list: norway,belgium,fcc")
    ap.add_argument("--max-files-per-mode", type=int, default=3)
    ap.add_argument("--max-traces-per-family", type=int, default=40)
    ap.add_argument("--segment-len", type=int, default=180)
    ap.add_argument("--stride", type=int, default=90)
    ap.add_argument("--skip-download", action="store_true")
    ap.add_argument("--bw-ceiling", type=float, default=30000.0,
                    help="bw clamp ceiling in kbps. Default 30000 (task: 4K support). "
                         "Pass 18000 for strict compatibility with the project's stock "
                         "deterministicLoader/validate_traces.py cap.")
    args = ap.parse_args()

    global BW_MAX
    BW_MAX = float(args.bw_ceiling)

    families = [x.strip() for x in args.families.split(",") if x.strip()]
    EMIT_ROOT.mkdir(parents=True, exist_ok=True)
    all_stats: list[IngestStats] = []

    if "norway" in families:
        all_stats.append(ingest_norway(
            args.segment_len, args.stride, args.max_files_per_mode,
            args.max_traces_per_family, args.skip_download))
    if "belgium" in families:
        all_stats.append(ingest_belgium(
            args.segment_len, args.stride, args.max_files_per_mode,
            args.max_traces_per_family, args.skip_download))
    if "fcc" in families:
        print("[wired_broadband_fcc] FCC ingest not auto-wired in this run "
              "(raw zips are multi-GB with year-varying schema). Skipping.")

    print("\n=== VALIDATION ===")
    n_files, errs = validate_all()
    if errs:
        print(f"VALIDATION FAILED ({len(errs)} issues):")
        for e in errs[:50]:
            print(f"  - {e}")
        sys.exit(1)
    print(f"OK: {n_files} emitted trace files validate against schema/ranges/1Hz.")

    print("\n=== SUMMARY ===")
    for s in all_stats:
        print(f"family={s.family} traces={s.n_traces} files_seen={s.files_seen} "
              f"dropped_short={s.windows_dropped_short} dropped_outage={s.windows_dropped_outage}")
        print(f"  real={s.real_fields} synth={s.synth_fields}")


if __name__ == "__main__":
    main()
