---
name: heldout-suite-for-paper
description: Defensible held-out real-trace suite (untuned recordings) for the Scopus paper headline numbers.
metadata: 
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
---

The Scopus paper's headline MUST come from a held-out eval, because advancedPolicy.js was forensically tuned on the 10 real_suite traces (FIX-13..25 reference them by name) — see [[audit-found-fundamental-flaws]]. "Fresh seeds 8/29/47/61" is INVALID: real_suite traces are deterministic (fixed real bw log; jitter/latency synthesized by formula), so seeds don't vary them.

**Held-out suite built 2026-06-13** via `scripts/build_heldout_suite.py` → `backend/experiments/traces/heldout_suite/` (9 traces, manifest with provenance + `held_out_basis`):
- 2 easy: report_car_0001, report_bus_0002 (Belgium 4G ~30 Mbps) — **recording-disjoint** from tuned set (strong).
- 2 medium: bus_report.2010-09-29_0852CEST offsets 810/900 (Norway 3G ~3.2-3.7 Mbps) — **window-disjoint** (same recording as some tuned traces but non-overlapping 120s windows). Weakest tier; disclose in paper. The real 3G dataset has NO medium-capacity recording outside the tuned set — an honest data limitation, not a choice.
- 5 hard: tram_report.2010-11-23_1541CET, metro_report.2010-09-13_1046CEST (x3 offsets), metro_report.2010-09-13_1003CEST (Norway 3G 0.7-1.5 Mbps) — **recording-disjoint** (strong).

Built from the 86 archived raw windows in `backend/experiments/traces/real/_archive_unused/` (same public Norway-HSDPA + Belgium-4G datasets), excluding any recording/window used by the tuned suite. Run via `MAX_ROUNDS=3 bash /tmp/heldout_eval.sh` (4 algos × 9 traces × 3 rounds → heldout_results_SAFE/HELDOUT_*). Freeze policy+model before running. See [[easy-tier-is-instability-not-underutilization]], [[scopus-publishing-goal]].
