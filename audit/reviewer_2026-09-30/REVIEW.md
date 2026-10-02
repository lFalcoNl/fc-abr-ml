# Independent review: FC-ABR, manuscripts and implementation

Reviewer brief: adversarial journal review plus a systems audit. Reviewed
HEAD `45dd360`, branch `rebuild/v2`, no git remote configured. Nothing in the
repository was modified: this directory and two read-only diagnostic scripts
are the only additions. No training was run.

I did not take any previous audit's PASS marks as evidence. Where I could
recompute a number I recomputed it; where I could not, I say so.

## Verdict

**Not ready to submit in its present form.** Three findings are blocking, and
one of them would be visible to a reader of the Ukrainian article in the first
thirty seconds. None of the three is a data problem: the measured results are
sound and reproduce exactly. All three are mismatches between what the papers
claim and what the code does, plus one build defect.

The underlying work is better than the manuscripts currently represent. The
headline numbers are real, the statistics are correct at the level they are
computed, the evidence discipline is unusually good for a thesis project, and
the sim-to-real section is more honest than most published work in this area.
What is wrong is the framing of the theory and the identity of one baseline.

## What I verified by recomputation

- **The complete-roster table reproduces exactly.** I wrote the linear QoE
  function from the paper's own definition rather than importing the project's,
  and recomputed all seven controllers from the raw per-session rung and
  rebuffering series. Every value agrees to 1e-6 (`diag_stats_recheck.py`).
- **The paired statistics reproduce exactly.** Pairing on (scenario, seed)
  rather than list order, every mean difference and every p-value matches the
  published Table 3, including the worst adjusted p of 4.25e-04.
- **`report_final_v22.json` has credible provenance**: its schema is exactly the
  payload `abr/cli.py` writes at `eval`, so it is a renamed pipeline output.
- **The figure-provenance claim holds.** Ten of eleven figures regenerate
  byte-identically from committed generators; the eleventh is a raw capture
  whose twelve visible interface strings all exist in `frontend/public`.

These are genuine strengths and I want them stated before the criticism.

## The three blocking findings

### B-01. Theorem 1's premise is not what the code trains

The paper derives its horizon-wide stall-probability budget from this step
(Sec 3.5): *"Because the LCB is trained and CQR-calibrated on the minimum
goodput over the next H segments, a single coverage event protects the whole
horizon."*

The code trains it on the next segment. `training/dataset.py:86` sets the three
quantile targets (dims 4, 5, 6, which become q10/q20/q30 and hence the LCB) all
to `label.next_tp_kbps`, and `TeacherLabel.next_tp_kbps` is documented in
`training/teacher.py:40` as *"true throughput of the next segment"*. The
comment at `dataset.py:35-36` says so outright: *"Dims 4..6 share the
next-throughput label with dim 0."*

A (1-delta) lower quantile of the next segment's throughput does not bound the
minimum over H segments. The premise the lemma needs is
`g_n >= bw_lcb for all n < H`; what the bound controls is `g_0 >= bw_lcb`.
Under rough independence the horizon premise fails with probability close to
`1 - (1 - delta)^H`, which at delta = 0.2 and H = 5 is about 0.67, not 0.2.

Consistently with this, the reported coverage field is named
`lcb_raw_head_coverage` (0.836 against a 0.80 target), a one-step quantity. The
repository does contain a horizon-minimum coverage computation
(`_work/fcabr/evaluate_precursor.py:120-127`, "realised min over the next H
chunks") but that value is not what the paper reports.

Theorem 1, the SLO-dial corollary and the abstract's "horizon-wide
stall-probability budget" do not follow from the implementation. This is the
paper's central theoretical contribution.

### B-02. RobustMPC does no planning

`policy/classics.py:98-110` in full: take the harmonic mean of the throughput
history, multiply by 0.9, return the highest rung whose bitrate is under that.
There is no horizon loop, no enumeration of rung sequences, no QoE objective,
and `state.buffer_s` is never read. By comparison, `EWMAPolicy` and
`BOLAPolicy` each reference the buffer eight times.

The paper calls this *"the closest classical relative of FC-ABR"* and says it
*"selects a single rung by optimizing QoE under a point throughput discount"*
(Sec 2.1). Yin et al.'s RobustMPC maximises QoE over bitrate sequences across a
five-segment horizon using a buffer model. This implements none of that, and is
the only controller in the roster that ignores the buffer entirely.

So the +0.908 margin is over a discounted rate-based heuristic wearing the name
of a planner, and the roster contains no model-predictive controller at all.
A reviewer familiar with the MPC literature will open this file first.

### B-03. The Ukrainian DOCX is missing three paragraphs, including Theorem 1

The builder deletes the paragraph *before* an `OMML ... REPLACES_PREV` marker,
intending to remove a plain-text stand-in. The English source places the
stand-in before the marker, so this works. The Ukrainian source places it
after, so the builder deletes the prose instead
(`build_ua_lpnu.py:93-97`; source lines 68, 74, 118).

What is absent from the shipped file:

1. The sentence defining `size(r,n)`, `seg`, `b_max`, `b0`, `bw_lcb` and
   `rtt_ub`. **No symbol in the article is defined anywhere else.** The section
   opens directly on a formula.
2. The recursion's lead-in sentence.
3. The words **"Теорема 1. За припущення обмінюваності..."** The theorem's
   number, its name, and its **exchangeability hypothesis** are gone, leaving
   the probability bound stated unconditionally.

Each surviving equation also renders twice, once as OMML and once as the
plain-text stand-in that was supposed to be deleted.

This directly fails supervisor comment 9 (*"усі позначення, використані у
формулах, мають бути пояснені, СТОСУЄТЬСЯ УСІХ ФОРМУЛ"*), in the article that
is to be submitted first.

## Findings that narrow the claims

**H-01. The certified set can never be empty.** Both
`policy/safety.py:80` and `fcabrV22Policy.js:65` initialise it to `[0]` and
never remove rung 0; both docstrings say so. `safety.py:47-48` goes further and
returns a certified stall of 0.0 for rung 0 even when the LCB is zero, which is
provably false. Yet the paper describes an *"empty-set test (the certificate
withdraws to the lowest rung)"* and explains residual browser stalls with
*"every residual stall occurred after the certified set had already emptied ...
and never on a certified rung"* (Sec 4.9). The set cannot empty, so a stall must
have happened while on a certified rung. The real explanation is almost
certainly startup-phase rebuffering, which the violation metric excludes by
construction (`evaluate_precursor.py:106-108` skips `k == 0`).

**H-02. The size model is nominal CBR, not real chunk sizes.** `segment_size_kbit
= bitrate * duration` in the certificate, the simulator and the browser, with no
dependence on the segment index. The papers say *"real per-segment sizes
size(r, n)"* and *"the real chunk sizes"*. Certificate and simulator are
mutually consistent, so the lemma is sound inside the simulator; it is the
transfer to a real VBR player that the assumption does not survive, and the
papers deny making it. Supervisor comment 21 named segment size explicitly.

**H-03. The veto is 0.95, and the two contracts disagree.** The deployed
artifact has `stall_veto_threshold = 0.95, max_up = 4`; the frozen evidence
folder that the number-to-file map points at has `0.22` and `max_up = 3`. The
paper says the veto *"selected itself off"* and that the deployed rule has
*"zero hand gates"*, and Sec 4.7 argues the system is insulated from the
miscalibrated risk head because nothing consumes it. 0.95 is near-off, not off.
The calibration file shows 210 decisions in the 0.9-1.0 bin at mean predicted
risk 0.9306 against an observed frequency of 0.0905, so decisions do reach that
region. Whether any exceeded 0.95 **cannot be checked**: no per-decision risk is
recorded in the shipped evidence.

**H-04. The significance claim is sensitive to the analysis unit.** The eight
seeds within a scenario are re-randomisations of one parameter setting, so the
scenario is arguably the independent unit. Re-running at that level (n = 10):

| baseline | session p | scenario p | scenarios won |
|---|---|---|---|
| Pensieve | 1.8e-05 | 0.0020 | 10/10 |
| BOLA | 1.1e-14 | 0.0020 | 10/10 |
| Comyco-style | 1.7e-11 | 0.0078 | 8/10 |
| certificate-only | 3.3e-07 | 0.0078 | 8/10 |
| EWMA | 1.3e-08 | 0.0195 | 7/10 |
| **RobustMPC** | 4.3e-04 | **0.0547** | **6/10** |

Five of six survive. Against the strongest classical baseline the result does
not, before any multiple-comparison correction. The claim "significantly best
against all six" holds only under the session-level reading.

**H-05. Every fade has a perfect precursor.** In `data/traces.py:70-84` a fade
is scheduled two to four ticks ahead and the queue delay ramps deterministically
during exactly that window. A ramp occurs if and only if a fade follows: no
unannounced fades, no false precursors. The mechanism claim, that cross-layer
telemetry anticipates fades a throughput-only bound cannot, is therefore
measured in the most favourable possible world. The papers do disclose this, but
as "an upper bound", which understates a noise-free one-to-one signal.

**H-06. Two of five headline analyses are not reproducible.** No script in the
repository writes `calibration_v22.json` or `oracle_regret_v22.json`, and no
Brier, ECE or reliability code exists anywhere in `abr_v2`. The oracle file's
schema matches no pipeline output. This is not evidence of fabrication, and I
make no such claim; it is evidence that Sec 4.5 and Sec 4.7 cannot be
regenerated from the artefact the paper offers for that purpose, while the
supplementary README states that every headline number traces to a frozen file.

## Smaller findings

**M-01.** All ten "scenarios" are parameter triples of a single AR(1)-plus-fade
generator (`data/scenarios.py:30-47`). `load_trace` exists but nothing in the
evaluation path calls it. The effective number of independent network models is
one.

**M-02.** The certificate is inactive during startup: with `playing=False` the
recursion never drains, so every rung is certified and the safe set is the full
ladder. The paper says the certificate *"guarantees the fill is stall-free"*; it
is the metric's definition that guarantees it. The realizability map's two
failures are startup-gate failures, i.e. in exactly the unprotected phase.

**M-03.** RTT, jitter, loss and cross-traffic are all deterministic functions of
queue delay in the synthetic substrate. The "32 cross-layer features" carry
fewer independent signals than the count suggests.

**M-04.** `_work/fcabr/browser_v22/` holds a smoke run and the Python/JS
cross-check only. This matches the paper's own scoping and is recorded so the
scope is not widened later.

**L-01.** The smoothness term sums n-1 differences and divides by n. Consistent
across controllers, so comparisons are unaffected; a definitional footnote.

## What remains trustworthy

- The complete-roster result and its paired statistics, at the session level,
  independently recomputed here.
- The rebuffering result, which is the largest and most robust margin.
- The ablation against the certificate with greedy selection (+1.442).
- The Pensieve and BOLA implementations, which look faithful.
- The realizability map, which has a committed producer and discloses failures.
- The figure provenance and the no-AI claim.
- The seed discipline: pools are disjoint by construction and enforced in
  configuration, and I found no evidence of evaluation seeds leaking into
  training or selection.

## What I could not determine

- Whether the veto fired in the deployed runs (no per-decision risk recorded).
- How `calibration_v22.json` and `oracle_regret_v22.json` were produced.
- Whether the Pensieve and Comyco baselines received genuinely comparable
  tuning effort; the protocol is described and looks fair, but tuning effort is
  not recoverable from the artefacts.
