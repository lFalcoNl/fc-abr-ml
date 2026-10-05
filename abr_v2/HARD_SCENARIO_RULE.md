# Hard-scenario rule: can a new ML controller beat every baseline significantly where it is hardest?

Binding from the commit that adds it together with `evidence/hard/lock.json` (the frozen controllers and
the sha256 of every file they load). The confirmation seeds are scored once, after that commit, and every
number is reported whatever it says.

## The hard set (fixed before any work)

The regime study (`evidence/v12/regime_study_report.md`, 8ea113a) already labels five of the ten synthetic
environment types as volatile / fading: **fourg_commute, starlink, wifi_roaming, lte_congested,
cellular_tunnel**. In them every controller scores near zero while the clairvoyant ceiling leaves 1 to 3
QoE of room (`evidence/v13/dev_ceiling.json`), and the previous ML tied or lost to Pensieve in all five.
That is the hard set; the five stable or moderate types are out of scope here.

* Development: seeds 300..339 (40 per type, 200 sessions). Open data per V13_PHASE_DECLARATION.md; all
  design, tuning and checkpoint selection, for the ML and for the baselines alike, happens here.
* Confirmation: seeds 400..439 (40 per type, 200 sessions), reserved by V13_PHASE_DECLARATION.md and used
  for nothing before this rule's commit. Scored once by `scripts_hard_report.py confirm`, which refuses to
  run twice or on files that do not match the committed digests.
* Training: synthetic TRAIN seeds 7/42/123/999 and their jittered variants only, for every learned
  controller (`build_training_suite`, hard types). Val 5/19/31/53 and eval 8..91 are not used.

## The ML controller: `lookahead_ml` (abr/policy/lookahead.py)

A learned-model planner over a learned policy:
* Channel model, learned from TRAINING traces: an analog ensemble. Every decision point of the hard-type
  training traces (variants 0..299 of the train seeds, 6000 traces, 3 behaviour policies, 864k
  situations) is stored with its causal features (goodput history relative to the link level, the
  level, its spread, the RTT now and at the previous decision) and the bandwidth and RTT that actually
  followed. At play time the k = 96 nearest situations are the sampled futures.
* Planner: every first rung is rolled out for 6 segments on each future with the simulator's exact
  player physics, the later segments chosen by the base policy's own greedy decisions inside that
  future; the rung with the best mean value (linear QoE, mu 16, plus 0.25 per second of buffer left) is
  played (the rollout algorithm: a policy-improvement step over the base policy).
* Base policy: the RTT-input Pensieve below (`pensieve_rtt`), the same checkpoint that is a baseline, so
  the comparison isolates what the learned model and the planning add.

Development history (all on seeds 300..339, reported in evidence/hard/DEVELOPMENT.md): rule-based
continuations only reached 0.58; a regression-learned value network (training/qplan.py) 0.38; planning
over the RTT-input Pensieve 0.736; one round of expert iteration (distilling the planner into the
network, scripts_expert_iteration.py) gave a better network (0.703) but no better planner (0.727), so
it is not used.

## Baselines (all on the same simulator and sessions)

| name | what |
|---|---|
| ewma, bola (11 s), robustmpc, fcabr_safe | the repo's classical roster (cli._roster) |
| pensieve_all | Pensieve A2C, canonical recipe (20,000 annealed + 10,000 floor-entropy updates), trained on all ten types (variants 0..7) |
| pensieve_hard | same recipe, trained on the hard types (variants 0..39), best of seeds 1 and 2 on development |
| pensieve_rtt | same recipe and data as pensieve_hard plus the two RTT inputs the ML's channel model uses (the matched-information control), best of seeds 1 and 2 on development |

Every learned baseline's checkpoint is its best development score, and every run passed the repo's
plateau gate (best of the last 15% of the run within 0.05 of the best before it). Comyco is not run
here: it scored -7 to -12 in every hard type in the regime study.

`lookahead_rules_only` (the planner with rate-rule continuations and no network) is reported as an
ablation, not as a baseline.

## Metrics

Primary: faithful linear QoE, mu = 16, startup priced (abr.eval.metrics.faithful_qoe), per session.
Secondary (abr/eval/extra_metrics.py, all reported): QoE at mu 4.3 and 50, log QoE, HD QoE, ITU-T P.1203
mode 0 O46 (itu-p1203 reference implementation), bitrate, bandwidth utilization, HD share, rebuffer
seconds, stall events, share of sessions with a stall, rebuffer ratio, startup delay, switches,
smoothness penalty; and the clairvoyant ceiling (beam 64) for context.

## Test and win definition

`scripts_hard_report.py confirm evidence/hard/lock.json evidence/hard/confirm.json`. For each baseline,
lookahead_ml minus baseline per session, paired t-test, pooled over the 200 sessions and per type (36
tests), Benjamini-Hochberg over all 36; Wilcoxon signed-rank reported as a check.

**Win:** lookahead_ml significantly better (adjusted p < 0.05, positive mean difference) than EVERY
baseline on the pooled hard set. Per-type verdicts are reported for every type, wins, ties and losses.
Secondary metrics are descriptive (Wilcoxon vs the strongest baseline, BH over metrics).

## Frozen files

`evidence/hard/lock.json` names every controller file with its sha256. The three Pensieve checkpoints are
committed in `evidence/hard/models/`. The channel bank (100 MB) is not committed; it is rebuilt
deterministically from the training seeds by the command in the lock, and the confirmation run refuses
to start unless its digest matches.
