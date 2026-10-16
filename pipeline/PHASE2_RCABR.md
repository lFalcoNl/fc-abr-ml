# PREREG4 Phase 2: the rebuilt controller (RC-ABR 5) and its ablation rule

Written 2026-10-16, before any RC-ABR 5 forecaster was trained and before any Phase 2 score existed.
Code: `abr_v2/src/abr/policy/rcabr.py`, `abr_v2/src/abr/training/rcabr_train.py`, `pipeline/ml4.py`.

## What replaces what

**Old controller:** `SessionRiskMPC ← PlanCellRiskMPC ← CellRiskMPC ← RiskControlledMPC`.
- 65 settings in four inherited config layers, many added after specific dev failures.
- It kept its own segment counter to index real sizes.
- Real sizes were an information advantage over the baselines (audit sections 1, 2.5).

**RC-ABR 5:** one class, composed of three parts, reading only the physics v4 `State`:
1. **Forecaster.** A quantile MLP: causal goodputs → quantiles of future capacity.
   - Trained on Puffer TRAIN only, with validation on held-out whole windows (audit P1.2).
   - One net per seed, 5 seeds.
   - One DAgger round: the round-1 controller (seed 0) is added as a behaviour.
2. **Online risk level.** z moves by eta × (alpha − stalled), with "stalled" computed from observations only.
3. **Chance-constrained MPC.**
   - Objective: expected linear QoE over the forecast quantile scenarios, with mu 16, the metric's own weight.
   - Constraint: no stall on the level-z curve.
   - Download times use the manifest's real sizes of the planned segments, which every size-aware baseline now also gets, and the last completed RTT.

**Candidate settings (6):** alpha, eta, horizon, terminal_w, event_w, clean_z.

**Fixed, not tuned:** mu = 16, MAX_STEP = 2, Z0 = 5 (the 10% quantile), the scenario weights.

## Data (all Puffer TRAIN, PREREG4 section 1)

| slice | hash positions | use |
|---|---|---|
| BANK | 0 to 5999 | forecaster situations |
| TUNE | 6000 to 6799 | setting optimisation |
| ABLATE | 6800 to 7999 | the ablation (disjoint from BANK and TUNE) |

Behaviours for the bank:
- the dev-select-tuned MPC, BOLA, BBA-0 and TTP-MPC;
- uniformly random;
- then RC-ABR 5 itself (DAgger).

## Objective (TRAIN only)

**Comparators:** the near-best set N chosen on dev-select by the PREREG4 rule, from the physics v4 baseline run `p4_runs/p0`.

**Score:** for every B in N and every claim component, compute:

> t = (mean good-direction difference − boundary) / (bootstrap standard error)

- **Claim components:** QoE non-inferiority (margin 2%), the 5 stall superiorities, startup non-inferiority.
- **Bootstrap:** recording-clustered.
- **Cap:** t is capped at 3.

**Objective = the minimum of these t values.** This is the weakest link of the intersection-union claim, so improving it improves the claim and nothing else.

**Optimiser:** cross-entropy method over the 6 settings on TUNE.

## Ablation rule (fixed now)

1. Score the tuned settings and each variant on ABLATE. In each variant, one setting is reverted to its neutral value:
   - eta → 1e-9 (no risk control);
   - horizon → 5;
   - terminal_w → 0;
   - event_w → 0;
   - clean_z → off.
2. **A setting earns its place if reverting it lowers the objective by at least 0.5** (half a standard error of the weakest component).
3. A setting that does not earn its place goes to its neutral value in the candidate.
4. alpha is the risk-control target and stays.
5. Every variant's full component table is committed in `p4_runs/ablate/<tag>/ablation.json`.

## Candidate selection and the dev gate

Exactly as PREREG4 section 7:
1. **Candidates** are built on TRAIN only.
2. **Selection** is on dev-select: among the candidates that pass section 6 there, take the largest QoE difference vs B*. Ties go to fewer settings.
3. **Gate:** one look on dev-confirm, logged first.
4. **If no candidate passes on dev-select,** nothing goes to dev-confirm and nothing to test.

## Amendment P2-1 (2026-10-16, before any dev-select ML score)

**Problem.** With T_CAP = 3, nearly every setting reached the cap on every claim component against TTP-MPC on TUNE. Both the CEM run t1 and the ablation a1 were flat, so neither could select or ablate:
- every a1 variant scored +3.000;
- the "weakest" component reported was QoE only because of tie-breaking.

**Diagnostic.** One uncapped computation of the start settings on ABLATE (TRAIN):
- the weakest component is longest stall, t = 7.3;
- QoE: 12.53 vs TTP-MPC 12.42;
- rebuffer: 0.38 vs 0.71 s;
- sessions stalled: 11.3% vs 17.3%.

**Change.** The objective is the weakest **uncapped** t. Everything else is unchanged: TUNE and ABLATE slices, start point, CEM seed and budget, and the keep rule (reverting must lower the objective by ≥ 0.5). Re-run as t2 (CEM) and a2 (ablation). t1 and a1 stay committed as the flat runs.
