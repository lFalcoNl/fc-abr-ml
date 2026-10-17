# Independent review of the PREREG4 result (2026-10-17, written on the PREREG3 branch after merging the latest push)

Scope: read-only checks of `FINAL_RESULT.md`. No test data was read beyond the committed sealed-test rows; no look was taken.

## 1. What reproduces

* `python pipeline/lock4.py check` prints `PREREG4.lock OK`; the TEST_LOOKS chain is complete (dev-confirm logged, result,
  test logged before the test day download, result).
* `pipeline/verify_prereg4_claim.py` recomputes the sealed-test claim from the committed rows with the PREREG-locked
  bootstrap (not the PREREG4 gate code): all 21 components (QoE, 5 stall metrics, startup, against TTP-MPC, Pensieve-Puffer
  and MPC) are significant at the bootstrap floor (p 0.0001), and the means match the published table.

## 2. What the QoE advantage is made of

QoE linear is mean quality, minus 16 x (rebuffer + startup) / 49 segments, minus smoothness. On the sealed test
(decomposition of the committed rows):

| ML minus | QoE | quality | rebuffer saved | startup saved | smoothness saved | QoE without the startup term |
|---|---|---|---|---|---|---|
| TTP-MPC | +0.158 | -0.372 | +0.017 | +0.361 | +0.152 | -0.203 |
| MPC | +0.232 | -0.202 | +0.046 | +0.246 | +0.141 | -0.014 |
| Pensieve-Puffer | +0.354 | +0.140 | +0.106 | +0.036 | +0.073 | +0.319 |

The ML plays the lowest rung until playback starts (`startup_lowest`, as BOLA and Pensieve do); MPC and TTP-MPC do not,
so they pay 1.1 to 1.5 s of startup against the ML's 0.38 s.

## 3. The same startup rule for the comparators (dev-select, 1,500 windows, confirmatory physics; `startup_fairness.py`)

`StartupLowest(inner)`: the lowest rung while the player has not started playback, otherwise the unchanged controller.
Tuned settings as in the committed `tune_ab`. ML = c2, mean of 5 seeds. Startup is identical (0.4657 s) for the ML and the
wrapped comparators.

| comparator | QoE linear: ML minus it (90% interval) | rebuffer s | stalled share | other stall metrics |
|---|---|---|---|---|
| MPC | +0.351 [0.313, 0.390] | +0.204 | +0.113 | all significant |
| **MPC + startup rule** | **+0.177 [0.155, 0.200]** | +0.232 | +0.122 | all significant |
| TTP-MPC | +0.230 [0.193, 0.268] | +0.076 | +0.035 | all significant |
| **TTP-MPC + startup rule** | **-0.053 [-0.069, -0.035] (ML lower, p 1.0)** | +0.088 | +0.038 | all significant |

So, with equal startup handling:
* the ML is significantly BETTER on all five stall metrics against both comparators (rebuffer -0.09 s, stalled sessions
  -3.8 points against TTP-MPC);
* QoE: ahead of MPC (+0.177), but BEHIND the TTP-MPC (Fugu approximation) by 0.053;
* startup is tied by construction.

## 4. What this means for the claim

* `FINAL_RESULT.md` headline "QoE non-inferior, and in fact higher" and "startup faster" against TTP-MPC and MPC is true
  as tested, and is a consequence of a startup rule the comparators were not given. It is not evidence of better
  quality/stall decisions.
* The claim that survives the equal-startup check is the stall one: significantly fewer stalls of every kind than
  TTP-MPC, MPC and Pensieve, with QoE ahead of MPC and Pensieve and within 0.05 (below) of TTP-MPC on dev-select.
  The note on the sealed test: a QoE non-inferiority margin (about 0.25) would still hold against the equipped TTP-MPC if dev-select carries over.
  That is an inference from dev-select, not a test result.
* Caveats of this check: dev-select is the selection set (c2 and the baselines' grids were chosen on it); the wrapped
  comparators were not re-tuned with the rule; MPC and TTP-MPC were evaluated at their tuned horizon. The check was
  not made on dev-confirm (its looks are limited) or on the sealed test (not to be read again).
* Suggested wording for the paper: say that every controller with a startup rule of the lowest rung until playback starts
  is compared; or report both the equal-startup and the as-shipped rows; do not describe the QoE lead over MPC and
  TTP-MPC as a quality advantage.
