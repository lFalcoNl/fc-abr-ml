# Reviewer Response Skeleton — anticipated objections and prepared answers

Every answer below is mined from the canonical paper's OWN disclosures
(`scopus/final_versions/Makohon_ABR_Scopus-style_FINAL_20260617.docx`) and the
2026-07-02/03 publication audit (`_work/publication_audit_2026-07-02.md`). Section
numbers refer to the canonical twins. Use each block as the seed of a point-by-point
response; keep the tone factual, cite the paper's section first, then the repository
evidence if pressed.

---

## (a) "Single testbed, synthetic traces — external validity is limited"

**Prepared response.** We state this scope explicitly in §9(i) and do not claim beyond it.
Three points bound the concern:

1. The testbed is *browser-in-the-loop*, not a simulator: a real HLS.js player, real
   browser, and real TCP transport stack execute every session (§5.5, Figure 3), and
   §5.6 ("Measurement validity") enumerates the real-client mechanisms the closed loop
   deliberately embeds (congestion control, request timing, caching, player eviction,
   browser scheduling). The controller is the only independent variable.
2. Traces are deterministic and seeded precisely so the comparison is paired and
   reproducible (§5.8); the headline is computed on **held-out seeds disjoint from the
   seeds that generated training data**, so it measures generalisation, not memorisation
   (§5.8, second paragraph).
3. The ten scenarios were designed to span easy/medium/hard regimes across heterogeneous
   last-mile families (Wi-Fi, LTE/5G, DSL, satellite, stadium contention; Table 1), and
   the win pattern is consistent across all of them (§6.5) — the statistical signature of
   a mechanism, not tuning to one condition.

We agree that a larger corpus of live captures is the natural next step and say so in
§9(i) ("broadening to a larger corpus of live captures is the natural next step").

**If pressed:** offer a revision adding live-capture traces as an extension experiment,
or reframe as explicitly stated future work. Do NOT claim the current suite is real-world
capture — it is not, and the paper never says it is.

**Cite:** §9(i); §5.5–5.6; §5.8; Table 1.

---

## (b) "Why this QoE metric? The result may be metric-dependent"

**Prepared response.** The metric is not ours and is applied uniformly:

1. We adopt the *cited, literature-standard linear QoE* of Yin et al. [2] (SIGCOMM 2015),
   also used by Mao et al. / Pensieve [3] and aligned with ITU-T P.1203 [7] — §4.3, Eq. 7.
   One committed deterministic scorer applies it identically to all four controllers
   (§5.8), so no controller is advantaged by the objective.
2. The rebuffering weight follows Yin's own principle, μ = R_max (the top ladder rate).
3. Crucially, the paper *discloses its own sensitivity analysis* (§6.5, §9(ii)): at the
   alternative Pensieve weight μ = 4.3, the per-scenario win count is 6 of 10, while the
   aggregate QoE advantage against all three baselines **remains significant**
   (BH-FDR p ≤ 0.021). The 10-of-10 claim is explicitly scoped to the primary weight.
4. The headline that does not depend on any QoE weighting at all is rebuffering:
   −97.6% stall time and −92.3% stall events (§6.2, Table 3) hold under both weights.

**If pressed:** the per-scenario numbers at μ = 4.3 can be added as an appendix table —
they are recomputable from the committed evidence with the same scorer
(`scripts/score_linear_qoe.py`, which supports the sensitivity weight).

**Cite:** §4.3 (Eq. 7); §5.8; §6.5 (final sentences); §9(ii).

---

## (c) "Percentages like +185% look inflated — the baselines score near zero there"

**Prepared response.** Agreed, and the paper says so itself before the reviewer can:

1. §6 intro / §6.1 tier paragraph: "Where the best classical baseline itself scores below
   1 Mb/s on the linear metric (the Wi-Fi roam, DSL-crosstalk and satellite-obstruction
   traps), the percentage is inflated by the small denominator; there the absolute QoE
   differences (+0.8 to +1.2 Mb/s) and the rebuffering comparison are the meaningful
   quantities."
2. §6.5 repeats it in the range sentence: "every percentage above +100% occurs where the
   best classical score is below 1 Mb/s, so the absolute differences of +0.8 to +1.2 Mb/s
   are the more meaningful figure there."
3. The aggregate claims never rest on those percentages: mean/median improvement ~+70%,
   the paired Wilcoxon tests are on raw per-session QoE values (mean paired differences
   +1.98 / +1.25 / +1.19 vs EWMA / RobustMPC / BOLA+tel), and the tier means (E+4 / M+71 /
   H+102) are reported alongside.

This disclosure was added specifically after an internal adversarial audit (2026-07-03
addendum) so that absolute deltas always accompany large percentages.

**Cite:** §6 intro (tier paragraph before §6.1); §6.5; Table 2 (absolute per-scenario values).

---

## (d) "fake_recovery is a tie, not a win — you claim 10/10"

**Prepared response.** The paper prints this scenario as **+0%** in Table 2 and devotes
§8.1 to it as the suite's hardest adversarial case:

1. We report the margin "plainly as the smallest in the suite" (§8.1): 2.31 vs BOLA's
   2.30 (EWMA 0.76, RobustMPC 1.49) — a four-seed mean, and the text says exactly that:
   "leads even here **on the four-seed mean**, holding zero rebuffering against BOLA's
   1.75 s."
2. The scenario is *designed* to be the one trace where a buffer-based controller is
   structurally immune to the trap (it ignores throughput entirely), so near-parity with
   BOLA is the expected physics; the mechanism analysis explains why the learned policy
   still matches it while EWMA and RobustMPC collapse (0.76 / 1.49).
3. The 10/10 claim is a statement about the sign of the four-seed mean under the declared
   primary metric, with the near-tie disclosed in the abstract-level framing ("the suite's
   hardest adversarial case is won by the narrowest margin and explained rather than
   hidden", §1) and in §9(iv).

**If pressed:** offer to relabel the scenario a "statistical tie" in Table 2 and restate
the headline as "9 wins + 1 tie, 0 losses" — the aggregate significance (§6.5) and the
rebuffering headline are untouched by this relabeling.

**Cite:** §8.1 (exact values 2.31 vs 2.30; zero rebuffering vs 1.75 s); Table 2 (+0% row);
§1 (scope sentence); §9(iv).

---

## (e) "Why no comparison against Pensieve or other learned ABR?"

**Verified against the docx:** Pensieve IS cited — [3] H. Mao, R. Netravali, M. Alizadeh,
"Neural adaptive video streaming with Pensieve," SIGCOMM 2017 — as co-source of the QoE
metric (Table 2 caption: "linear QoE (Eqs. 7–8, Yin/Pensieve [2], [3])"; §4.3; §9; §10).
The related learned-ABR literature is also engaged: Puffer/"learning in situ" [4],
Oboe [5], HotDASH [9]. So the response must NOT say "Pensieve is not referenced" —
it is referenced as metric provenance, but not run as a baseline.

**Prepared response.**

1. The baselines are the three controller families actually running in production players
   — rate-based (EWMA), buffer-based (BOLA, with a telemetry-augmented variant for
   fairness), and model-predictive (RobustMPC) — each "the canonical representative of a
   major ABR family" (§2). The paper's claim is learned-vs-production, and §2 argues the
   bar is demanding precisely because each classic is near-optimal in its home regime.
2. A faithful Pensieve comparison would require porting its chunk-level simulator policy
   into our browser-in-the-loop, wall-clock, 4K-ladder testbed and retraining it on our
   trace distribution — otherwise the comparison measures porting fidelity, not policy
   quality. We scored the *metric* Pensieve uses (μ = 4.3 sensitivity, §6.5) precisely to
   keep our results commensurable with the learned-ABR literature.
3. BOLA+tel already grants a baseline "a fair share of the information available to the
   learned policy" (§2), addressing the information-advantage concern a learned baseline
   would probe.
4. Learned-vs-learned comparison is future work and we are explicit that the contribution
   is the precursor input + calibrated stall-risk head + causal in-browser deployment —
   ingredients absent from Pensieve's design as published.

**If pressed:** offer a revision with a Pensieve-style policy trained on our traces as an
additional baseline, clearly labeled as a reimplementation.

**Cite:** §2 (baseline rationale + BOLA+tel fairness); §4.3 and Table 2 caption (metric
provenance [2],[3]); §6.5 (μ = 4.3 sensitivity); references [3], [4], [5], [9].

---

## (f) "Can the results actually be reproduced?"

**Prepared response.** Reproducibility is a designed property of the study (§5.8), not an
afterthought:

1. **Isolated evaluation:** every number is produced inside a container image built from
   the committed source tree; no host mounts can change an outcome; traces are regenerated
   in-container from fixed seeds; the trained model is used exactly as serialised (§5.8).
2. **Pinned artifacts:** the deployed model is pinned by version hash
   (968f1aa80453458e) with a sha256 manifest covering the model, its normalization and
   feature schema, and the exact runtime policy files (`paper_artifacts/MANIFEST.sha256`).
3. **Committed evidence:** all 160 per-session result JSONs of the headline run are
   preserved with a forensic provenance record (`backend/heldout_isolated/` +
   `PROVENANCE.md`), and a committed score snapshot (`scopus/heldout_scores.json`) must be
   — and is — reproduced byte-identically by the committed deterministic scorer
   (`scripts/score_linear_qoe.py`).
4. **Documented procedure:** `REPRODUCE.md` gives the third-party path (rebuild the
   isolated image from the pinned tree, or load the preserved image), and §5.8 states the
   held-out-seed discipline (evaluation seeds disjoint from training-data seeds).

**If pressed:** the full evidence set + pinned artifacts can be deposited on Zenodo/OSF
with a DOI at acceptance (see submission_checklist.md), and reviewer access can be
granted earlier via an anonymized archive if the venue supports it.

**Cite:** §5.8 (both paragraphs); §5.6 (run-to-run variation bound). Repo:
`paper_artifacts/README.md`, `backend/heldout_isolated/PROVENANCE.md`, `REPRODUCE.md`,
`scopus/heldout_scores.json`.

---

## (g) "Inconsistencies: stall-event count '1.2', and which AUC is it?"

**Prepared response.** Both points were caught and resolved by an internal adversarial
audit before submission (2026-07-02, all fixes committed):

1. **AUC provenance:** an earlier draft cited AUC 0.9995, which belonged to a predecessor
   model; the manuscript now states **0.9989** (three occurrences, §3 and §7.1),
   which is the measured AUC of the exact shipped model (version 968f1aa80453458e). The
   correction is documented in the audit log.
2. **Stall-event rounding:** Table 3 prints the ML stall-event mean as **1.2**; the exact
   value is 1.25 and the scorer's display rounding (round-half-to-even) yields 1.2. We
   keep the printed value consistent with the committed deterministic scorer output
   rather than hand-editing tables; the derived −92.3% event reduction is computed from
   exact values (92.35% before rounding) and was itself corrected from a pre-rounded
   92.7% during the audit.
3. Same discipline elsewhere: ratios are printed at scorer precision (11.2× / 56.9× from
   exact 11.23 / 56.85), and §7.5 bitrates were corrected to the exact 4.40 / 4.32 Mbps.

*Known cosmetic residue (have the answer ready, do not volunteer):* Figure 14 carries a
"+77%" label where the exact value is 76.2% — a chart-label rounding, documented in the
audit; offer to regenerate the figure in revision if a reviewer notices.

**Cite:** §3 / §7.1 (AUC 0.9989); Table 3; §6.5 (92.3%, 11.2×/56.9×); audit record
`_work/publication_audit_2026-07-02.md` (fix table, rows "AUC", "92.7%", "11.3x/57.0x").

---

## General posture for the response letter

- Lead every answer with the paper's own disclosure (section + quote), then the evidence.
- Never claim "wins everywhere": the defensible aggregate claim is (i) significant QoE
  advantage vs every baseline at the declared primary weight, (ii) metric-independent
  rebuffering collapse (−97.6% / −92.3%), (iii) disclosed sensitivity boundary (6/10 at
  μ = 4.3 with aggregate significance intact). This is the audit-approved defense line.
- Concessions that cost nothing if demanded: relabel fake_recovery a tie; add a μ = 4.3
  per-scenario appendix; regenerate Fig 14 with the exact label.
