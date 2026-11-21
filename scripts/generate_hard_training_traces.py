#!/usr/bin/env python3
"""Audit C FIX-C: build DISJOINT hard-regime *training* traces.

The held-out hard suite (backend/experiments/traces/real_suite/*_hard.json) is
sourced from 5 quarantined logs (bus_report 2010-09-28_1407 / 2010-09-29_0852 /
2010-09-29_1622, metro_report 2010-09-13_1003 / 2010-09-14_1038). The model has
NEVER trained on the held-out hard regime (long bridgeable near-floor windows on
a 320 kbps effective floor), so retraining on the same teacher dirs cannot fix
the losing hard traces.

This script installs >=8 hard-regime TRAINING traces into
backend/experiments/traces/generated/ so the next teacher-gen run includes them:

  1. REAL-LIFT: take the few DISJOINT low-band 3G archive windows
     (metro_report 2010-09-13_1046, tram_report 2010-11-23_1541 -- NOT held-out),
     apply the SAME 320 kbps effective-floor lift used by the held-out suite
     (bw' = max(bw, 320)), and RE-SYNTHESIZE the congestion fields from the lifted
     bw with the identical fixed formulas in scripts/ingest_real_traces.py so the
     trace stays internally consistent.

  2. SYNTHETIC: deep bridgeable near-floor windows (15-40 s, floored at 320) on a
     3-rung-capable link (nominal ~2000-2300 kbps lead-in/recovery, like the
     held-out structure). Bw is deterministic per seed; congestion fields use the
     same ingest synthesis. These fill the gap when disjoint archive supply is
     thin (<6 deep-window real traces).

Every emitted trace records its source log; the script asserts none match the 5
held-out logs (disjointness proof). It does NOT run teacher-gen or training.
"""

import json
import math
import os
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

# Reuse the EXACT field-synthesis + percentile helpers from the ingest pipeline
# so lifted/synthetic congestion fields are produced identically.
import ingest_real_traces as ing  # noqa: E402

ARCHIVE = ROOT / "backend" / "experiments" / "traces" / "real" / "_archive_unused"
GENERATED = ROOT / "backend" / "experiments" / "traces" / "generated"

EFFECTIVE_FLOOR_KBPS = 320.0  # held-out parity: bw' = max(bw, 320)
BASE_RTT_3G = ing.BASE_RTT_MS["mobile_3g_fade"]  # 120.0
DURATION = 120  # samples (== seconds; teacher reads samples[:120])

# The 5 held-out source logs (substring match, CEST/CET-agnostic). Anything that
# matches these is QUARANTINED and must never appear in a training trace.
HELD_OUT_LOGS = [
    "bus_report.2010-09-28_1407",
    "bus_report.2010-09-29_0852",
    "bus_report.2010-09-29_1622",
    "metro_report.2010-09-13_1003",
    "metro_report.2010-09-14_1038",
]

# DISJOINT real archive windows (verified low-band hard: median <2.5 Mbps, deep
# near-floor windows). Source logs are NOT in HELD_OUT_LOGS.
REAL_LIFT_SOURCES = [
    # (output_profile, archive_filename, source_file_id)
    (
        "norway_hsdpa_metro1046_lowband_train_hard",
        "mobile_3g_fade_metro_report.2010-09-13_1046CEST_off0_seed1571920.json",
        "metro_report.2010-09-13_1046CEST",
    ),
    (
        "norway_hsdpa_metro1046_fade_train_hard",
        "mobile_3g_fade_metro_report.2010-09-13_1046CEST_off90_seed1093137.json",
        "metro_report.2010-09-13_1046CEST",
    ),
    (
        "norway_hsdpa_metro1046_deepfade_train_hard",
        "mobile_3g_fade_metro_report.2010-09-13_1046CEST_off180_seed1169667.json",
        "metro_report.2010-09-13_1046CEST",
    ),
    (
        "norway_hsdpa_tram1541_lowband_train_hard",
        "mobile_3g_fade_tram_report.2010-11-23_1541CET_off90_seed1338889.json",
        "tram_report.2010-11-23_1541CET",
    ),
]


def is_held_out(source_file: str) -> bool:
    sf = source_file.lower()
    return any(h.lower() in sf for h in HELD_OUT_LOGS)


def lifted_bw_series(raw_bw):
    """Apply the 320 kbps effective-floor lift, then re-clamp to schema bounds."""
    return [ing.clamp(max(b, EFFECTIVE_FLOOR_KBPS), ing.BW_MIN, ing.BW_MAX) for b in raw_bw]


def build_trace_from_bw(bw_series, profile, source_file, window_offset_s, seed,
                        synth_note):
    """Build a schema-v3 trace doc from a (already-lifted) bw series using the
    ingest field-synthesis formulas."""
    seg = bw_series
    wp = ing.window_percentiles(seg)
    rows = []
    for i in range(len(seg)):
        rows.append(
            ing.synthesize_row(
                t=i,
                bw_series=seg,
                i=i,
                base_rtt=BASE_RTT_3G,
                window_p10=wp["p10"],
                window_p50=wp["p50"],
                window_p60=wp["p60"],
                window_p40=wp["p40"],
                window_p20=wp["p20"],
                window_p90=wp["p90"],
            )
        )
    real_trace = {
        "source_dataset": "mobile_3g_fade",
        "source_url": ing.NORWAY_BASE,
        "source_file": source_file,
        "window_offset_s": window_offset_s,
        "citation": ing.NORWAY_CITATION,
        "license": "Research use with attribution (no formal open license)",
        "fields_real": ["bw", "bandwidth"],
        "fields_synthesized": [
            "latency", "rtt", "jitter", "packet_loss",
            "queue_delay", "cross_traffic", "phase",
        ],
        "synthesis_formulas": ing.SYNTH_FORMULAS,
        "effective_floor_kbps": EFFECTIVE_FLOOR_KBPS,
        "floor_lift_note": (
            "bw' = max(bw, 320): held-out-parity effective-floor lift so deep "
            "near-floor windows are bridgeable rather than death-stalls. "
            + synth_note
        ),
    }
    return {
        "type": profile,
        "seed": seed,
        "duration": DURATION,
        "metadata": {
            "schema_version": 3,
            "benchmark_suite": "real_trace_v1",
            "profile": profile,
            "family": "mobile_3g_fade",
            "seed": seed,
            "duration": DURATION,
            "sample_period_ms": ing.SAMPLE_PERIOD_MS,
            "deterministic": True,
            "generated_by": "scripts/generate_hard_training_traces.py",
            "training_only": True,
            "hard_regime_training": True,
            "disjoint_from_held_out": True,
            "real_trace": real_trace,
        },
        "data": rows,
    }


def write_trace(doc):
    profile = doc["metadata"]["profile"]
    seed = doc["seed"]
    out_dir = GENERATED / profile
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{profile}_seed{seed}.json"
    with open(out, "w") as f:
        json.dump(doc, f, indent=2)
    return out


def load_archive_bw(filename):
    path = ARCHIVE / filename
    with open(path) as f:
        d = json.load(f)
    data = d.get("data") or d.get("samples") or []
    return [float(s.get("bw")) for s in data if s.get("bw") is not None]


# --------------------------------------------------------------------------- #
# Synthetic hard-regime bw generators (3-rung-capable link, deep floored windows)
# --------------------------------------------------------------------------- #
def synth_deep_window_bw(seed, nominal_kbps, windows):
    """Deterministic bw series: a 3-rung-capable nominal link (so the 1500 kbps
    RUNG_MODERATE is reachable in the clear stretches) punctuated by deep
    near-floor windows floored at 320 (bridgeable). `windows` is a list of
    (start_s, length_s) deep dips."""
    rng = random.Random(seed)
    bw = []
    deep = set()
    for start, length in windows:
        for k in range(start, start + length):
            deep.add(k)
    for t in range(DURATION):
        if t in deep:
            # Deep near-floor: hover just at/above the 320 effective floor.
            base = EFFECTIVE_FLOOR_KBPS + rng.uniform(0.0, 90.0)
        else:
            # Nominal 3-rung-capable stretch with realistic jitter.
            base = nominal_kbps + rng.uniform(-260.0, 320.0)
        bw.append(ing.clamp(base, ing.BW_MIN, ing.BW_MAX))
    return bw


SYNTH_SPECS = [
    # (profile, source_id, nominal_kbps, [(start, len), ...])
    # Each has a nominal lead-in (so the teacher can prebuffer) before deep,
    # bridgeable near-floor windows of 15-40 s. Source ids are SYNTHETIC and
    # carry no real-log provenance (cannot collide with held-out logs).
    ("synthetic_deep_bridge_a_train_hard", "SYNTHETIC_deep_bridge_a",
     2050.0, [(22, 24), (74, 18)]),
    ("synthetic_deep_bridge_b_train_hard", "SYNTHETIC_deep_bridge_b",
     2250.0, [(30, 34)]),
    ("synthetic_deep_bridge_c_train_hard", "SYNTHETIC_deep_bridge_c",
     1950.0, [(18, 15), (52, 15), (88, 16)]),
    ("synthetic_deep_bridge_d_train_hard", "SYNTHETIC_deep_bridge_d",
     2150.0, [(28, 40)]),
    ("synthetic_deep_bridge_e_train_hard", "SYNTHETIC_deep_bridge_e",
     2000.0, [(20, 20), (60, 28)]),
]


def main():
    written = []
    provenance = []  # (profile, source_file, kind)

    # 1) REAL-LIFT disjoint archive windows --------------------------------- #
    for profile, filename, source_file in REAL_LIFT_SOURCES:
        assert not is_held_out(source_file), (
            f"LEAKAGE: {source_file} matches a held-out log"
        )
        raw = load_archive_bw(filename)
        if not raw:
            print(f"  WARN: no bw in {filename}, skipping", file=sys.stderr)
            continue
        lifted = lifted_bw_series(raw)
        # carry through whatever offset the archive window encoded (best-effort)
        offset = 0
        for tok in filename.split("_"):
            if tok.startswith("off") and tok[3:].split(".")[0].isdigit():
                offset = int(tok[3:].split(".")[0])
        seed = ing.stable_seed(profile, source_file) or 1
        doc = build_trace_from_bw(
            lifted, profile, source_file, offset, seed,
            "Congestion fields RE-SYNTHESIZED from the LIFTED bw (consistent).",
        )
        out = write_trace(doc)
        written.append(out)
        provenance.append((profile, source_file, "real-lift"))

    # 2) SYNTHETIC deep-bridge training traces ------------------------------ #
    for profile, source_id, nominal, windows in SYNTH_SPECS:
        seed = ing.stable_seed(profile, source_id) or 1
        bw = synth_deep_window_bw(seed, nominal, windows)
        doc = build_trace_from_bw(
            bw, profile, source_id, 0, seed,
            "SYNTHETIC bw (no real-log provenance); deep windows floored at 320.",
        )
        # mark provenance explicitly synthetic in metadata
        doc["metadata"]["real_trace"]["source_dataset"] = "synthetic_hard_regime"
        doc["metadata"]["real_trace"]["fields_real"] = []
        doc["metadata"]["real_trace"]["fields_synthesized"].insert(0, "bw")
        out = write_trace(doc)
        written.append(out)
        provenance.append((profile, source_id, "synthetic"))

    # 3) Disjointness proof ------------------------------------------------- #
    print(f"Wrote {len(written)} hard-regime TRAINING traces to {GENERATED}\n")
    print("Provenance (source log must be DISJOINT from the 5 held-out logs):")
    leaked = []
    for profile, source_file, kind in provenance:
        held = is_held_out(source_file)
        if held:
            leaked.append((profile, source_file))
        flag = "LEAK!" if held else "ok-disjoint"
        print(f"  [{kind:10s}] {profile:48s} src={source_file:34s} {flag}")
    assert not leaked, f"LEAKAGE DETECTED: {leaked}"
    print(f"\nHeld-out logs (quarantined): {HELD_OUT_LOGS}")
    print(f"DISJOINTNESS OK: 0/{len(provenance)} training traces use a held-out log.")
    print(f"Total hard-regime training traces: {len(written)} (target >=8: "
          f"{'PASS' if len(written) >= 8 else 'FAIL'})")


if __name__ == "__main__":
    main()
