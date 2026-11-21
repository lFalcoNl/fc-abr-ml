---
name: v6-locked-horizon-premise-gap
description: Oct2 v6 LOCKED as deployment candidate; real traces tied with Pensieve, synthetic significant over all six; the certificate's horizon budget measured and found unhonoured at the shipped operating point
metadata:
  type: project
---

v6 is the locked deployment candidate (Oct 2, 2026). Evidence tracked at
`abr_v2/evidence/v6/` because `abr_v2/artifacts/` is gitignored; put primary
evidence in `evidence/`, never `artifacts/`.

**Result.** Synthetic n=80: first at 4.566, significant over ALL SIX baselines
(nearest Pensieve +0.554, p_adj 0.0003). Real n=43: 6.608 vs Pensieve 6.719, and
that -0.111 is NOT supported (CI [-0.90,+0.54], p_adj 0.321, median +0.227,
29/43 episodes won, rank-biserial +0.220 our way). Significant over RobustMPC
+0.929 and BOLA +0.868. The defensible word for real traces is **tied with
Pensieve**, not second. Real went 5.904 (v4) to 6.608 with every baseline
bit-identical across v4/v5/v6.

**What fixed it:** validation carrying real traces carved from the TRAINING
recordings. Split is three-way: 90 train / 16 val / 43 eval windows from 25/5/18
disjoint recordings. v5's knob sweeps all returned defaults because a
synthetic-only validation suite never drops below the lowest rung, where Norway
spends 8.3% of its time.

**The open scientific gap (biggest remaining risk).** The safety lemma's premise
spans all H=5 segments; the deployed bound is calibrated PER STEP. Measured:
per-step coverage 0.781/0.812 against 0.80 (correct), but the H-step premise
holds only **0.508** where delta=0.20 implies 0.80. Bonferroni correction
(delta/H) raises it to 0.706 and no further, costing 1.008 validation QoE; the
budget is honoured only from delta_H=0.30 down. So guarantee strength and QoE are
in direct tension. Implemented as `PolicyConfig.horizon_budget`, default OFF and
bit-identical when off. Full measurement and what the papers may claim:
`abr_v2/HORIZON_PREMISE.md`. Probe: `scripts_probe_horizon.py`.

**Mean deficit is one episode:** norway_3g/metro#1 at -12.24 (was -41.45 in v4),
46.7% of its samples below the lowest rung vs 3.3% in the adjacent window of the
same recording. Excluding it the real mean is +0.178. It is reported, not removed.

**Clairvoyant reference does NOT establish a physics floor:** it rebuffers 0.1 s
total across all 21 Norway episodes, stalling in one. So Norway stalling is a cost
of causality, not of the channel. Both papers previously claimed otherwise and
were corrected.

See [[supervisor-round2-fixes]], [[v2-rebuild-model-earns-its-place]].

**Real-player campaign (Oct 2, scored, commit 5638ff3).** Full 7-controller roster in
Chromium/HLS.js, 56 runs, 8 paired episodes, conditions REPLAYED from the recordings.
FC-ABR 5th of 7 (3.369); top five within 0.37; **no paired difference significant** under
Wilcoxon+BH-FDR (n=8, min attainable p 0.0078). Regime split: Norway 3rd and beats its
ablation +2.251; Belgium 5th and trails ablation by 1.480 (ablation pins top rung). vs
Pensieve -0.114 browser vs -0.111 trace level: a tie on both. LSTM inference 29 ms mean /
205 ms p95 vs <=14 ms for all others. Evidence `abr_v2/evidence/v6/browser_results.json` +
`browser_raw_v6.tar.gz` (rescoring reproduces exactly). Do NOT claim a browser win.

**Integrity sweep findings (same day):** the synthetic tables had been v2.1 numbers while the
real section was v6 (one paper, two models; BOLA strawmanned at -12.617 vs v6 3.914), all now
v6; the regret claim dropped from "60-98% captured, 2.5-3.0x" to "19-72%, 1.2-1.3x" because the
fixed ceiling rose 5.179 -> 6.877. `_work/scopus/audit_numbers.py` now traces numbers to
evidence. Hand-off at `HANDOFF.md`. UA paper is at 11.985/12 estimated pages: confirm in Word.
