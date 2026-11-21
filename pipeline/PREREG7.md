# Pre-registration 7: replication of the frozen RC-ABR 6 (h1) with a strict-dominance claim, on never-used days

Written 2026-10-19 after PREREG6 closed. It is binding from the commit that writes `PREREG7.lock`, before the
single test7 look is logged.

## 0. Why this replication, and what is disclosed

- **PREREG6 registered a tiered claim** and passed it on dev-confirm-6 (2022-11) and the sealed test-6 (2023-01).
  Against TTP-MPC (the Fugu approximation), QoE and stall durations were registered only as non-inferior. On
  dev-select-6 they were positive but not significant.
- **After PREREG6 closed, the strict claim was computed on the two looks' committed rows.** This is a post-hoc
  analysis, disclosed here.
  - Strict dominance over TTP-MPC, MPC and Pensieve-Puffer held on both looks, for the 5-seed mean and every seed.
  - Against TTP-MPC6, strict dominance held on test-6. On dev-confirm-6 the stall-duration metrics missed for the
    mean and three seeds.
- **The strict claim is therefore a hypothesis generated from those looks.** A PREREG6 test cannot confirm it.
  This pre-registration tests it once on days no study has used.

## 1. Candidate and comparators: unchanged

- **Candidate:** `candidates6/h1.json` (sha256 d6d5cb10...), its checkpoints and the code are locked through
  `PREREG6.lock`, which `PREREG7.lock` includes.
- **Comparators:** TTP-MPC, TTP-MPC6, MPC and Pensieve-Puffer at the settings frozen on dev-select-6
  (`p6_runs/comparators6.json`).
- **Nothing is re-tuned, retrained or re-selected.**

## 2. Data

test7 is Puffer 2023-03-01 to 07, the first 3000 windows in hash order. It uses PREREG4's trace rule, windowing
and physics (v4, abandonment rule A1), built by `puffer6.build`. The week was chosen by file size only: every day
non-empty. 2023-05 has a near-empty day and 2023-07 a missing one. No study has read these days.

## 3. Claim (`claim7.py`), for the 5-seed mean and each of the 5 seeds alone

**Primary** (decides PASS):

| comparator | QoE | five stall metrics | startup |
|---|---|---|---|
| TTP-MPC (Fugu approximation) | superior | superior | non-inferior |
| MPC | superior | superior | non-inferior |
| Pensieve-Puffer | superior | superior | non-inferior |
| TTP-MPC6 (data-parity predictor) | superior | stall count and stalled share superior; rebuffer time, rebuffer ratio and longest stall non-inferior (PREREG6 margins) | non-inferior |

**Secondary** (registered and reported, not part of PASS): strict dominance over TTP-MPC6.

**Statistics:** as PREREG6.
- One-sided recording-clustered paired bootstrap, 10,000 resamples, alpha 0.05.
- Intersection-union over every comparator, test and unit.
- Bootstrap seed 9500. The confirm seed 9501 must also pass.

## 4. Procedure

1. `PREREG7.lock` is written and pushed.
2. The look is logged in `TEST_LOOKS.jsonl` and pushed.
3. `gate7.py run test7 h1` runs once.
4. The result is reported whatever it says. A fail is not rescued.

## 5. What a pass would mean, and what it would not

- **A pass means:** in trace-driven simulation of Puffer fixed-broadband web video, the frozen controller has
  higher linear QoE and fewer and shorter stalls than a simulator-faithful Fugu approximation, MPC and a retrained
  Pensieve, for each of 5 training seeds. It would also beat the data-parity Fugu approximation on QoE and stall
  frequency.
- **It does not establish behaviour in a real player.** That is a separate step, after an audit of the browser
  player code.
