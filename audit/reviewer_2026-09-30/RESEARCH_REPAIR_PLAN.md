# Repair plan, in the order the work has to happen

Ordered by dependency, not by severity: each stage's output is an input to the
next. Items marked EDITORIAL change text only and can proceed in parallel.

## Stage 0, before anything is submitted (hours)

**0.1 Rebuild the Ukrainian DOCX (B-03).** Move the plain-text equation
stand-in above the `REPLACES_PREV` marker at `paper_ua_lpnu.md` lines 70, 76
and 120, or invert the builder's deletion rule. Then add a source-to-DOCX
paragraph diff to the build so a missing paragraph fails the build.
*Closure:* zero source paragraphs absent from the DOCX. Nothing downstream
depends on this, and the current file must not be sent in its present state:
it defines no symbol and states the probability bound without its hypothesis.

**0.2 Resolve the submission order.** The cover letter tells the editors the
English manuscript comes first and the Ukrainian will cite it. The instruction
for this audit says the Ukrainian goes first. Pick one and make the letter,
`UA_EN_VERSION_NOTES.md` section 3.2 and the Ukrainian article agree.
*Closure:* one order, stated identically in all three.

## Stage 1, claims that must be narrowed or re-derived (days, no retraining)

**1.1 Theorem 1 (B-01).** Two routes. The cheap one is to restate the theorem
as a per-segment bound, delete "horizon-wide" from the abstract, the
contribution list, the corollary and the SLO-dial framing, and report the
measured coverage as the one-step quantity it is. The expensive one is 2.1
below. Until one is done, the paper's headline theoretical contribution does
not follow from its implementation.

**1.2 RobustMPC (B-02).** Either implement the planner or rename the baseline.
Renaming is honest and cheap but weakens the comparison, because the roster
then contains no model-predictive controller at all and the nearest classical
relative of FC-ABR is absent. Implementing it is the better science and forces
Stage 2.3.

**1.3 Narrow the safe-set description (H-01).** State that rung 0 is admitted
unconditionally as a fallback and is outside the lemma. Re-explain the
residual browser stalls by the mechanism that actually produced them: run the
per-chunk log and classify each stall as startup-phase, LCB-premise failure,
or genuine certified-rung violation. The present explanation names a mechanism
that cannot occur.

**1.4 State the size model (H-02).** Replace "real per-segment sizes" with the
nominal constant-bitrate model that both the certificate and the simulator
implement, and state what that costs under VBR.

**1.5 Reconcile the veto (H-03).** Decide which contract produced the headline
table, make the evidence folder match it, and replace "zero hand gates" with
the deployed threshold.

**1.6 Report the clustered analysis (H-04).** Add the scenario-level test
beside the session-level one and state the RobustMPC result at the weaker of
the two. This strengthens the paper: five of six comparisons survive
clustering, and saying so pre-empts the obvious reviewer objection.

**1.7 EDITORIAL.** Strengthen the precursor limitation (H-05); say the
telemetry channels are functions of queue delay in this substrate (M-03); say
the certificate is inactive during startup (M-02); say the ten scenarios are
one generator (M-01); fix the smoothness denominator footnote (L-01); close
supervisor comments 18 and 19 in the Ukrainian article.

## Stage 2, experiments that have to be re-run

**2.1 Retrain the quantile head on the horizon minimum (B-01, if the expensive
route).** Change the predictor target from `next_tp_kbps` to the realised
minimum over the next H segments, retrain, re-export, re-run the held-out
roster. This changes every number in Tables 2 to 6. It is the only way to keep
the horizon-wide budget as a theorem. Ask before starting: this is a full
retrain and a full campaign.

**2.2 Regenerate the two unreproducible analyses (H-06).** Write and commit the
scripts that produce `calibration_v22.json` and `oracle_regret_v22.json`, then
re-run them against the frozen sessions and confirm the published values. If
they do not reproduce, the affected sections come out until they do.

**2.3 Re-run the roster with a correct RobustMPC (B-02).** Required if 1.2 is
resolved by implementing rather than renaming. Tables 2 to 6, all RobustMPC
comparisons, the per-scenario matrix and the oracle captured-gap column all
change.

**2.4 Trace families with imperfect precursors (H-05).** Add fades with no
precursor and queue ramps with no fade, re-measure the advantage over
throughput-only baselines. This is the single experiment that would convert
the mechanism claim from "true in a favourable substrate" to "true".

**2.5 Recorded operator traces (M-01).** Already named as future work. Until
then every generalisation claim is scoped to one generator.

## Stage 3, optional and already scoped as future work

**3.1** The v2.2 browser campaign (M-04). The directory holds a smoke run and
the Python/JS cross-check only, which matches what the paper claims.

## What does not need repair

The headline table, its paired statistics and the rebuffering result are
sound: recomputed here from the raw session records with an independently
written QoE function, agreeing to 1e-6 on all seven controllers and on every
reported p-value. The realizability map has a committed producer and discloses
its two failures. The figure-provenance claim holds.
