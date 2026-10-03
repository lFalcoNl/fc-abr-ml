---
name: v8-heldout-verdict-corrected-metric
description: Oct 3 2026 held-out verdict under the corrected (startup-priced) QoE: v8 ties on both substrates, no significant win; the old v6 headline was partly a startup-metric artifact
metadata:
  type: project
---

**Metric correction (Oct 3, commit fbcd8c1).** Our linear QoE matched Pensieve's released reward
but left the STARTUP wait unpriced; Pensieve's env (empty initial buffer) charges it as
rebuffering. The controller exploited the omission (7.5 s start vs BOLA 0.45 s). Under the
corrected metric v6 fell 1st -> 4th on synthetic. STARTUP_PRICED is now the default everywhere;
ABR_LEGACY_STARTUP_BLIND=1 reproduces old numbers. Independent checker: abr_v2/verify_qoe.py.

**Held-out verdict (commit f1b3ea1), corrected metric, retrained baselines:**
- v8 (DAgger + startup-pricing teacher H=10 + model takes the first decision) synthetic: 1st at
  4.054 vs BOLA 3.784, +7.1%, p_adj 0.095, NOT significant.
- v8 real: 2nd at 5.697 vs Pensieve 6.278, -9.3%, p_adj 0.78, tie. One episode (Norway
  metro#1, -21.12) carries -0.49 of the -0.58 mean.
- Retrained Pensieve rebuffers far less than us (real 73.9 s vs 164.3 s).
- v7 (no cold-start fix): significant LOSSES on both substrates.
- Pre-registered question (significant win on real held-out?): NO.

Neither substrate meets the 10% target ([[win-10pct-before-publishing]]). Next levers: the
deep-fade rebuffering gap vs the retrained Pensieve; diagnose on VALIDATION only. Browser
campaign still needs a clean re-run (7 sim-to-player mismatches fixed, not re-run).

**v9/v10 (Oct 3, commits 7477670, 89d010b).** v9: safety-layer knob sweep on validation
found a monotone stall/QoE trade-off; v8's knobs were optimal, nothing adopted. Fade
predictability (train+val recordings, grouped CV): collapses from >= 2 Mb/s are NOT causally
predictable beyond the throughput level (AUC 0.58-0.63 < level alone 0.72), so precursor
mining and clairvoyant-teacher banking cannot transfer. v10 = A2C fine-tune of the decision head
(trunk frozen): held-out synthetic 4.151 (+9.7% vs BOLA, p 0.059, n.s.), rebuffering -28%; real
5.659 vs Pensieve 6.278 (-9.9%, p 0.77, tie), real rebuffering unchanged (160 vs Pensieve 74 s).
Stall head miscalibrated on held-out (ECE 0.23, AUC 0.66). Still no significant real win.
