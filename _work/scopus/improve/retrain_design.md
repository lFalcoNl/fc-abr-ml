# Ф8 step 3 — RETRAIN DESIGN: teach the learned model to spend abundant/benign capacity without breaking cliff anticipation

Date: 2026-07-21. Scope: Scopus track, Ф8 escalation step 3. **DESIGN ONLY — nothing in this
document was executed.** No training was run, no Docker was touched, the running policy eval was
not disturbed. Every knob, line reference and file path below was read off the current tree.

Goal (verbatim from the task): make the proposed controller's **learned model** less conservative
on abundant-capacity and benign-medium conditions so `advanced_full` **decisively beats the trained
Pensieve on aggregate QoE (μ=R_max)**, while **preserving its capacity-cliff anticipation and
near-zero rebuffering**.

---

## 0. The gap this retrain must close (8-seed held-out campaign, complete)

Source: `_work/scopus/campaign/scores_8seed.json` (committed scorer, μ=R_max=16, seeds
{8,29,47,61,13,37,71,91}, 8 per cell).

| trace | tier | advanced_full | (stall s) | Pensieve | (stall s) | Δ% | AF win? |
|---|---|---:|---:|---:|---:|---:|:--:|
| office_wifi_easy | easy | **10.000** | 0.00 | 15.667 | 2.50 | −36.2 | ✗ |
| stable_wifi_easy | easy | **10.000** | 0.00 | 15.963 | 0.00 | −37.4 | ✗ |
| home_evening_mild_congestion | medium | **6.547** | 0.00 | 7.986 | 11.74 | −18.0 | ✗ |
| fake_recovery_mobile | medium | 2.376 | 0.12 | 3.156 | 3.76 | −24.7 | ✗ (Pensieve gamble) |
| stadium_congestion_collapse | hard | 4.058 | 0.00 | 6.258 | 8.00 | −35.2 | ✗ (Pensieve gamble) |
| dsl_crosstalk_retrain | hard | 1.893 | 0.12 | 0.335 | 16.18 | **+96.4** | ✓ cliff |
| lte_5g_handover | medium | 2.151 | 0.25 | −0.003 | 21.62 | **+53.5** | ✓ cliff |
| starlink_obstruction_cluster | hard | 1.785 | 1.12 | −0.234 | 22.00 | **+40.0** | ✓ cliff |
| train_tunnel_fades | hard | 2.733 | 0.10 | 1.880 | 13.94 | **+7.9** | ✓ cliff |
| wifi_roam_congested_ap | medium | 1.767 | 1.35 | 0.815 | 18.31 | **+65.8** | ✓ cliff |
| **AGGREGATE (mean)** | | **4.331** | 0.31/trace | **5.182** | 11.81/trace | **−0.851** | 5/10 |

Read: the entire aggregate deficit is **quality left on the table on links that carry more** —
both easy traces (−5.7 / −6.0 abs) and the benign-medium `home_evening` (−1.4). The three other
losses (`fake_recovery`, `stadium`, and to a degree `home_evening`) are **gambles Pensieve bought
with 4–12 s of stall** and must NOT be chased. `advanced_full` already wins every
telemetry-visible cliff and rebuffers ~40× less (0.31 vs 11.81 s/trace). The retrain must lift the
abundant/benign quality **without touching** the cliff column or the stall column.

**Target arithmetic (why this is winnable).** Recovering the two easy traces to Pensieve's
demonstrated ~15.8 (both proven 0-stall-reachable — Pensieve holds the top rung and the ablation's
un-gated model hits 15.7–15.8) adds `(15.8−10.0)×2 / 10 = +1.16` to the aggregate → **5.49 > 5.182**
on easy alone. Adding a safe `home_evening` lift toward the DP ceiling (~8, no stall) adds
`~+0.15` → **~5.63, a decisive +0.45 margin**, with Pensieve's stall disadvantage intact.

---

## 1. Root cause, in the training pipeline (not just the runtime policy)

Two independent facts localise the deficit to the **labels** and to **one runtime gate**:

- **Ф4 ablation** (`_work/scopus/ablation/ablation_findings.md`): the *un-gated* model already
  drives 15.74 / 15.84 Mb/s on the two easy traces at ≤0.9 s stall. **The model already wants the
  top rung on abundant links.** The gap at the `advanced_full` level is created by the
  hand-specified up-move hysteresis, not by the model wanting too little.
- **Diagnosis** (`_work/scopus/improve/diagnosis.md` §2.2): the binding runtime gate is
  `cleanDecisiveClimb` clause (B) `(recentCliff || decision < top)` in `advancedPolicy.js` — the
  top-rung fast-climb is allowed *only* when recovering from a real cliff, so on a cliff-free easy
  link the controller is pinned one rung below top (10000) for the whole session.

But the escalation to a **retrain** (rather than the policy-only fix the diagnosis already
specifies) is justified by the ablation's own headline: the un-gated model that spends quality on
easy **also over-commits and stalls 26–57 s on the cliffs**. You cannot simply trust the current
model more. **The retrain's real job is to widen the margin the runtime gate keys off** — produce a
model whose *learned stall-risk head decisively certifies 0 risk on abundant-steady and benign-
medium ticks while still flagging the cliff precursors** — so a single model-gated release
(`stall_risk_head < 0.05`) can let quality through on the former and never on the latter. This is
exactly the "model-driven anticipation subsumes the hand gates" future-work item the ablation
named as the central open problem.

On the **label side**, the paper model (`968f1aa8…`) was trained with the *greedy retrospective
labeler* blended 80/20 with the heuristic oracle (`USE_ROBUST*_TEACHER=0`, `USE_OPTIMAL_TEACHER=0`
— the code defaults; confirmed against `dataset_builder.py:527–569` and
`ml/train_models.py` defaults matching `model_metadata.json.training_config`: temp 2.10, supervised
2.55, action_value 4.60, epochs 70). On a link whose capacity ≈ the top rung (office_wifi median
15.96 Mb/s vs the 16000 rung), the existing abundant-link rescue `clean_high_cap_tick`
(`dataset_builder.py:475`) **cannot fire for the top rung**: it requires
`measured_tp ≥ 1.3×argmax_bitrate = 20800` (line 505), which 15.96 never clears, so the
`+1-rung-per-decision` dwell clamp (`apply_label_dwell`, line 375) and the lowest-tied tie-break
(`choose_action_label`, line 2381) **re-bury the stored label at ~10000**. That is the label-side
twin of the runtime cap.

So the retrain attacks both: (A) make the labels physics-optimal (top sustainable rung on
0-stall-feasible abundant/benign ticks, early down-step on cliff precursors), and (B) stop the
downstream shaping from re-burying the marginal-capacity top rung.

---

## 2. The retrain — concrete, minimal, code-grounded

Everything below is expressed as **existing environment-variable knobs** plus **one small,
additive edit** to a single dataset-builder function. No architecture change, no new heads, no loss
re-weighting of the safety heads.

### 2.1 Label change: switch the label source to the precursor-aware DP oracle (`USE_ROBUST3_TEACHER=1`)

**What changes.** Replace the greedy retrospective+heuristic labeler with the **sticky-context,
precursor-aware RobustMPC-oracle DP teacher** already implemented at
`ml/optimal_teacher_robust3.py`, routed at `dataset_builder.py:3578` when `USE_ROBUST3_TEACHER=1`.
It relabels **every** one of the 840 teacher-trajectory episodes (21 teachers × 10 profiles × 4
train seeds) with the identical per-tick schema (`optimal_bitrate / action_scores / stall_risk /
counterfactual_qoe`), so the whole downstream blend / switch-cost / dwell / normalisation pipeline
is untouched.

**Why it produces exactly the two behaviours the task asks for.** The DP maximises, per segment,

```
reward(a | prev, buffer, usable) = q(a) − mu·stall(a) − lam·|q(a) − q(prev)|      (Mb/s units)
```

by exact backward DP over (buffer, prev-rung), forward-simulated on the *realised* trace with the
deployed buffer cap `MAX_BUF=15 s` (`optimal_teacher.py:92`). Consequences:

- **Abundant-steady (office/stable_wifi) → top sustainable rung, 0 added stall.** On stable_wifi
  (17.0–17.5 Mb/s > the 16000 rung) the top rung downloads in 3.7 s < the 4 s segment, `stall=0`,
  so `q=16` dominates and the DP labels **16000**. On office_wifi (15.8–16.4) the top rung still
  simulates `stall=0` from the 15 s buffer (drains ≈0.05 s/segment, never empties), so the DP again
  labels **16000**. This is the "**top sustainable rung on abundant-steady, 0 added stall**"
  requirement, delivered by physics, not a heuristic.
- **Benign-medium (home_evening) → the safe high rung.** `home_evening` has only shallow dips the
  buffer absorbs, no deep precursor drop, so robust3's precursor gate and sticky context both stay
  off and it rides the plain-optimal DP (with a mild 0.93 buffer haircut). The exact-DP report
  (`_work/feasibility/exact_dp_report.json`) puts its 0-stall optimum at **9.65 Mb/s** — far above
  `advanced_full`'s current 6.55 — so the labels pull it up toward ~8–9 at ~0 stall.
- **Cliff precursors → early down-step preserved.** robust3 feeds the DP a **lookahead-min (worst
  case over the next `ROBUST_K=3` ticks) usable bandwidth, gated to where the coming deep drop has a
  causal precursor** (rtt/loss/queue elevated in-horizon), plus a **sticky** re-arm once any deep
  drop (throughput < 0.5×median) has been seen. On Starlink / train_tunnel / dsl / lte / wifi_roam
  the worst-case-over-K collapses well below the good-window peak, so the DP **banks buffer and
  steps the label down *before* the fade** — the exact anticipation mechanism validated in project
  memory (`robustmpc-lookahead-teacher`: K3 fixes Starlink at 0 stall). On the silent
  `fake_recovery` trap the sticky context banks buffer for the no-precursor second collapse.

**mu stays at the reference `TEACHER_MU=16.0` — do NOT lower it, and do NOT let the module default
stand.** `mu` is the single global quality↔safety knob (`dataset_builder.py:571–582`). *Footgun:*
`optimal_teacher_robust3.optimal_labels` defaults to `mu=200.0` (`ml/optimal_teacher_robust3.py:251`)
— ~12× the reference — which collapses every label to low rungs and would silently ruin the retrain;
`dataset_builder.py:3593` passes `mu=TEACHER_MU`, so exporting `TEACHER_MU=16.0` (done in
`retrain/retrain_env.sh`) is what pins it correctly. Lowering mu *below* 16 would ride higher
**everywhere**,
including the cliffs, and re-introduce the Pensieve over-commit failure mode. Keeping mu=16 is what
guarantees the DP only rewards the top rung where `stall=0`: the instant a rung adds any stall over
the (robust, precursor-aware) horizon, `mu·stall` drives its score below the safe rung. **Over-
commitment is never rewarded, by construction of the objective — not by a tuned threshold.**

**Anti-farming / no-stall guarantee (mechanical, checked before training by Gate A).**
`scripts/iter2_full_chain.sh` STEP 1 runs Gate A on the rebuilt `abr_dataset.npz` and refuses to
train unless all hold (thresholds are the committed ones):
- `GateA.2` up≥2-rung jumps among label changes `< 0.05` — labels climb *stepwise*, never leap
  (proves the abundant-link lift is a disciplined climb, not oscillation).
- `GateA.3` labels above teacher argmax `< 0.05` — no farming a rung the teacher itself did not
  certify safe.
- `GateA.4` rung-7 stall-risk at (tp≥12 Mb/s, buffer≥6 s) `< 0.05` — the top rung is never labelled
  risky on genuinely abundant states (and never labelled safe where it isn't).
- `GateA.5` per-rung score means on high-capacity states have `rung7 ≥ rung3` — the abundant lift
  is present in the labels.
- `GateA.1` label switch rate `≤ 17 / 120 s` — no churn.

### 2.2 Downstream fix: certify the *marginal-capacity* top rung (the office_wifi case)

**Problem.** The DP now labels 16000 on office_wifi, but the existing `clean_high_cap_tick`
(1.3× multiplier) still can't *protect* that label from the `+1/decision` dwell clamp and the
lowest-tied tie-break, because office_wifi's throughput (15.96) never reaches `1.3×16000`. Without
protection the stored label slides back to ~10000, exactly as it did for the paper model.

**Fix (one additive edit — stub in `retrain/clean_high_cap_top_rung.py.stub`).** Add a **top-rung
steady-link branch** to `clean_high_cap_tick` that relaxes the multiplier to **1.0×** for the top
rung **only when the link is provably steady and the DP itself certifies 0 stall**:

- `measured_tp ≥ CLEAN_HIGH_CAP_TOP_TP_MULT(=1.0) × argmax_bitrate` **and**
- `teacher_stall_risk[teacher_argmax] ≤ CLEAN_HIGH_CAP_TOP_STALL_EPS(=0.0)` — the DP's own
  physics certification that this exact rung adds no stall over the robust horizon (the vector
  `retro_stall_risk` is already in scope at the call site, `dataset_builder.py:3922`), **and**
- `throughput_cv_long ≤ CLEAN_HIGH_CAP_TOP_MAX_TP_CV_LONG(=0.08)` — the **volatility
  discriminator**: a steady office/stable link has near-zero long-horizon CV; an fcc-style spiky
  peak or a swinging Starlink/stadium link does not, so it can never qualify. This is the label-side
  twin of the diagnosis's runtime `abundantSteadyTop` volatility gate, **and**
- `recent_min_throughput ≥ argmax_bitrate` (sustained, not a 1-tick burst) **and**
- `buffer ≥ CLEAN_HIGH_CAP_MIN_BUFFER_S(=10 s)` (unchanged) **and** `future_drop == 0` (unchanged).

The existing 1.3× path is retained for non-top rungs. On any marginal, spiky, congested,
shallow-buffer, or fade-adjacent tick at least one clause fails and **all conservative shaping is
retained** — so the branch cannot fire on medium/hard traces (their long-CV is high and/or the DP
stall-risk is >0). It only ever un-buries a top-rung label the DP has already certified 0-stall on
a steady link.

### 2.3 Reward / loss: no safety-head change; sharpen the *commitment*, keep the veto intact

The task's "reward" term **is** the DP objective in §2.1 — captured quality is rewarded only on
0-stall-feasible rungs. No change to the loss *coefficients* is required or advisable, with one
exception discussed below. Concretely:

- **The stall-risk head training is kept byte-identical.** `STALL_RISK_COEF=2.50`,
  `STALL_RISK_POS_WEIGHT=3.0`, the `weighted_bce` against the graded, feasibility-hard-zeroed
  `stall_risk` labels (`train_models.py:974–979`). robust3 emits `stall_risk` in the identical
  schema, so the head — the AUC-0.99 veto the whole safety story rests on — trains exactly as
  before, just on cleaner DP-derived risk. **The veto is preserved.**
- **The action-value head is kept at `ACTION_VALUE_COEF=4.60`** (`train_models.py:205`,
  `smooth_l1(action_values, action_scores/100)`), so the model's per-rung value estimate tracks the
  DP's normalised counterfactual QoE — high for the safe top rung, low for over-commit rungs.
- **Recommended commitment sharpening (the antidote to the recurring oscillation failure).** The
  project's one repeatable easy-tier failure is *oscillation to the floor* (`easy-tier-is-
  instability-not-underutilization`). The stability set proven to stop it
  (`iter2_full_chain.sh:83–86`) sharpens the imitation target so the policy **commits to a rung**
  instead of spreading probability mass (spread = oscillation):
  - `ACTION_SCORE_TEMP=1.10` (from 2.10): sharper softmax target.
  - `SUPERVISED_ACTOR_COEF=3.60` (from 2.55): prioritise fitting the (now-correct) labels.
  - `ENTROPY_START=0.018`, `ENTROPY_END=0.004` (from 0.045 / 0.012): cut the entropy floor that
    *is* the oscillation.
  Because the labels are now DP-safe, a sharp commitment to them is a sharp commitment to *the top
  rung on abundant-steady and the safe rung on cliffs* — which is precisely the desired behaviour
  and the opposite of oscillation. `PPO_ACTOR_COEF=0.12` unchanged.

  *Attribution note:* this changes two things at once (labels + sharpening). The gate below is
  per-scenario, so a regression is still localisable; if strict attribution is wanted, run the
  label-only arm first (paper hyperparameters, `USE_ROBUST3_TEACHER=1`) and add the sharpening only
  if the label-only arm oscillates on easy.

### 2.4 The eval-stack pairing needed to *realise* the win at the controller level

**Stated plainly:** retraining the model is necessary but, on the **frozen** `advancedPolicy.js`,
not sufficient — `cleanDecisiveClimb` clause (B) will still cap easy at 10000 no matter how
confidently the model wants 16000. The retrain's deliverable is a model whose **learned stall-risk
head decisively reads 0 on abundant-steady/benign-medium and >0 on cliff precursors**; to convert
that into an `advanced_full` win the Ф8 eval image must carry the **model-gated `abundantSteadyTop`
release** from `diagnosis.md` §6 — a top-rung release fired **only** when the *learned* head
certifies `stall_risk < 0.05` **and** the same low short-horizon volatility holds. That release is
model-driven (it keys off the retrained head, not a hand-tuned capacity constant), which is the
whole point of the escalation and the ablation's named future-work. The gate (§3) requires the
release to **never** fire on medium/hard (structurally excluded by the volatility + head gates),
verified by 0 new stalls there.

This keeps the honesty ledger straight: **the retrain widens the learned margin; the model-gated
release consumes it.** Neither alone is claimed to beat Pensieve.

---

## 3. Anti-memorization protocol and the accept/reject gate

### 3.1 Seed discipline (already structurally enforced)

- **Train only on {7, 42, 123, 999}.** Verified on disk: `backend/teacher_results/` contains
  exactly these four seeds (210 files each = 840), **zero** eval-seed files. The dataset builder
  asserts train/eval seed disjointness and `ml` trace-loading throws on eval-seed names (Ф1
  REPORT.md). No code change needed to enforce this; the rebuild inherits it.
- **Gate only on {8, 29, 47, 61, 13, 37, 71, 91}** — never seen in training, generated fresh
  in-container by the pinned campaign image.

### 3.2 The exact accept/reject gate (μ=R_max, 8 held-out seeds × 10 scenarios)

Run the retrained ONNX through the **pinned Ф2/Ф3 campaign image** (`adaptivemlstreaming-pensieve-
runner`, `FROM` the frozen publication image) by swapping **only** `advanced_lstm.onnx` (+ the
model-gated release patch, §2.4) and re-running the `advanced_full` arm on all 8 seeds; score with
the committed `_work/scopus/campaign/analyze_campaign.py`. Pensieve's numbers are fixed from the
existing run. **ACCEPT iff ALL FIVE hold:**

- **G1 — decisive aggregate win.** mean QoE(`advanced_full`_retrained) over 8 seeds × 10 scenarios
  **> 5.182** (Pensieve's aggregate) with a real margin (target ≥ 5.45, i.e. ≥ +0.25), **and** the
  paired Wilcoxon `advanced_full`_retrained − Pensieve at μ=R_max is **positive with p < 0.05**.
- **G2 — rebuffering preserved.** aggregate `total_stall_duration_s` **≤ current 3.08 s** (mean
  ≤ 0.31 s/trace) **and** Pensieve's ~40× stall disadvantage intact (AF aggregate stall < Pensieve
  aggregate / 10). **Hard sub-check:** **0 new easy-tier stall** — `total_stall_duration_s ≤ 0.5 s`
  on **all 8 seeds × both easy traces** (a single new easy stall = the release/label is too loose).
- **G3 — all five cliff wins preserved.** `advanced_full`_retrained still beats Pensieve at μ=R_max
  on **each** of {dsl_crosstalk_retrain, lte_5g_handover, starlink_obstruction_cluster,
  train_tunnel_fades, wifi_roam_congested_ap}, with Pensieve still stalling / going negative there,
  and AF's cliff stall not materially above today's (≤ +0.5 s/trace vs the table in §0).
- **G4 — the gain is the intended one.** office_wifi_easy and stable_wifi_easy each rise from 10.00
  toward ~15–16 at 0 stall (this is the mechanism); home_evening rises toward its ~8–9 DP ceiling at
  0 stall. If the aggregate rose but easy did not, quality leaked somewhere unintended → reject.
- **G5 — no medium/hard release firing.** stadium and fake_recovery stalls and
  `percent_time_buffer_below_3s` stay at today's levels (the release must be structurally excluded
  there). A regression here signals a coding error in the volatility/head gate, not a tuning gap.

If any fails → **reject the retrain** and fall back to §5's honest stopping point.

### 3.3 Memorization red-flags (the project's recurring failure — watch explicitly)

- **Train-fit up, held-out flat.** `policy_rank_acc` / `value_rank_acc` climb (e.g. > 0.92, vs the
  paper's 0.909 / 0.819) **while G1 fails on held-out** → the model memorised train-seed phase
  alignment; no transfer. This is the exact pattern behind
  `multiseed-plus10-runtime-fix-ceiling` and must trigger a reject, not a threshold nudge.
- **Easy-tier oscillation signature.** held-out easy-trace level-switch count jumps from ~1 to >8
  per session → the sharpening failed and the model is thrashing 16000↔lower (the 2026-06-13
  failure). Watch mean switches/session on the two easy traces.
- **New easy-tier stall** (G2 sub-check) → over-commit re-introduced by the CLEAN_HIGH_CAP
  relaxation or the entropy cut.
- **Any cliff flips win→loss or AF cliff-stall rises** (G3) → low-effective-mu behaviour leaked past
  the precursor gate; robust3/mu is mislabelling a cliff as benign.

---

## 4. Compute plan (Mac-native, 6 CPU cores, no GPU) — runs ONLY after the eval frees the CPU

Native training per the standing directive (Docker for eval only). The chain sets
`TRAIN_DEVICE=cpu` + `TORCH/OMP/MKL_NUM_THREADS=6`. Dataset today: **938 952 samples**, states
(N, 10, 54), 8 694 episodes, `abr_dataset.npz` ≈ 2.1 GB.

| stage | command | knobs | wall-clock (this box) |
|---|---|---|---|
| 0. **CPU-free precondition** | `pgrep -f 'run_campaign|researchRunner|dataset_builder|train_models'` must be empty; `docker ps` idle | — | instant |
| 0b. **dry-run label check** (read-only, safe) | `retrain/dryrun_inspect_labels.py` | prints DP labels on easy/home_evening/cliff teacher files; asserts top-rung@easy, ~8–9@home_evening, early-downstep@cliffs | < 30 s |
| 1. **dataset rebuild** | `python ml/dataset_builder.py` | `USE_ROBUST3_TEACHER=1 TEACHER_MU=16.0 ROBUST_K=3 CLEAN_HIGH_CAP=1` + the §2.2 top-rung env | ~20–40 min (840 DP-labelled files + 2 GB npz write) |
| 1b. **Gate A** | `iter2_full_chain.sh` STEP 1 | the 5 label-sanity checks (§2.1) | < 1 min |
| 2. **train** | `python ml/train_models.py` | `MINIBATCH=1024 PPO_UPDATES=2 EPOCHS=60 PATIENCE=18` + §2.3 sharpening; `torch.compile(backend="aot_eager")` (`train_models.py:1374`) | **~112 s/epoch upper bound** (memory `training-speed-optimization`); paper run logged 31.8 s/epoch on this dataset. 60 epochs ⇒ **~32–112 min**; PATIENCE=18 typically early-stops near epoch 55–66 |
| 3. **ONNX export + parity** | in-trainer + validators | `torch.compile` is unwrapped via `_orig_mod` before `torch.onnx.export` (`train_models.py:2063`); then `node scripts/validate_frontend_model_contract.js` + `node scripts/test_feature_parity.mjs` | < 5 min |

**Total wall-clock envelope: ~1–2.5 h**, single idle window. Re-export **without** retraining is
`EPOCHS=0` (`train_models.py:1407`) if only the ONNX needs regenerating.

**Concurrency rule (hard):** the DP dataset rebuild and the 60-epoch train together saturate all 6
cores for the full window. They MUST NOT run while the policy eval holds the CPU — starting them now
would corrupt the in-flight browser-timed eval. The stub `retrain/retrain_env.sh` refuses to start
unless the precondition in row 0 is clean and `CONFIRM=1` is set.

---

## 5. Honest risk section

**How this can fail, and how the gate catches each:**

1. **Re-introduced oscillation / stalls on abundant-steady.** The 2026-06-13 precedent: an easy-tier
   quality push made the model oscillate 200↔16000 to the floor. *Why this attempt is different:* the
   labels are DP-**safe** (0-stall-certified) and the sharpening makes the policy *commit* rather
   than spread; two independent controllers (Pensieve, the un-gated ablation model) already hold the
   top rung stably at ~0 stall on these exact traces. *Caught by:* G2 easy-stall sub-check + the
   oscillation red-flag (switch count) — a single new easy stall or a switch-count jump rejects.
2. **No transfer to held-out (memorization).** Train rank-acc rises, held-out aggregate does not
   clear 5.182. This is the project's most repeated failure. *Caught by:* G1 is measured **only** on
   the 8 unseen seeds; the train-fit-up/held-out-flat red-flag forces a reject rather than a nudge.
3. **Cliff anticipation damaged.** If robust3/mu mislabels a cliff precursor as benign, or the
   release fires on a swinging link, a cliff win flips or a cliff/stadium stall rises. *Caught by:*
   G3 (all 5 cliffs must stay wins) + G5 (no medium/hard release firing). The volatility gate
   (`tp_cv_long ≤ 0.08`) and the DP stall-risk certification are specifically the discriminators
   that keep the release off swinging/marginal links.
4. **office_wifi is genuinely marginal.** Its median capacity (15.96) is a hair *below* the 16000
   rung, so holding top thins the buffer; a coincident dip could stall. *Mitigation:* the release
   keeps the runtime `genuineCongestion` re-clamp and reserve cap active (unlike the ablated arm),
   and fires only from a deep buffer on a low-volatility link; worst case it settles at a
   16000↔10000 sawtooth (still ≫ the flat 10000 today). *Caught by:* G2/G4.

**The honest stopping point.** `fake_recovery` and `stadium` are **not** targets — the diagnosis and
memory (`stadium-fix-mutual-exclusion`) show Pensieve only "wins" them by stalling 4–8 s, and the DP
ceilings there are at/below `advanced_full`'s current 0-stall values; chasing them re-introduces
stalls. If, after this retrain, `advanced_full` **cannot** clear Pensieve's 5.182 on the held-out
gate **without** new stalls, then **the DP-ceiling result is the correct, publishable conclusion**:
in the same testbed the proposed controller is rebuffering-optimal and wins every telemetry-visible
cliff, while the trained Pensieve buys higher benign-link quality with rebuffering the metric
(μ=R_max) and any real user would reject — a metric-honest, stall-optimal trade, reported as such.
Do **not** lower mu, loosen the release, or weight μ toward 4.3 to manufacture a win; every one of
those was already shown (ablation §7) to prefer a 29-s-stall policy no user would tolerate.

---

## 6. Execution checklist (ready to run when the CPU is free — nothing here has been run)

1. `bash retrain/retrain_env.sh` with **no** args → prints the plan and the precondition check, exits
   without doing anything (dry description).
2. Apply the §2.2 edit from `retrain/clean_high_cap_top_rung.py.stub` to `ml/dataset_builder.py`
   (function `clean_high_cap_tick` + its one call site at line 3933 + the new env knobs).
3. `CONFIRM=1 bash retrain/retrain_env.sh` → precondition guard, then dataset rebuild (`USE_ROBUST3_
   TEACHER=1` …), Gate A, train (60 epochs, sharpening), ONNX export, parity validators.
4. `bash retrain/gate_heldout.sh` → swap the new ONNX + the model-gated release into the pinned
   campaign image, run the 8 held-out seeds, apply gates G1–G5, print ACCEPT/REJECT.
5. On ACCEPT: this becomes the Ф8 result. On REJECT: fall back to §5's honest DP-ceiling conclusion.

### Stub index (`_work/scopus/improve/retrain/`)
- `retrain_env.sh` — dataset-rebuild + train recipe, CPU-free precondition guard, `CONFIRM=1` gate.
- `clean_high_cap_top_rung.py.stub` — drop-in refined `clean_high_cap_tick` + new env knobs + the
  one-line call-site change.
- `dryrun_inspect_labels.py` — read-only DP-label inspection to run FIRST (verifies the label
  premise before committing to the rebuild).
- `gate_heldout.sh` — held-out accept/reject gate driver (G1–G5).
