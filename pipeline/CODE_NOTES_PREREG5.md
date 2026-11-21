# PREREG5 code: what is clean, and the clean-ups deferred because the files are locked

The scoring, statistics and controller code of PREREG5 is hash-locked (`pipeline/PREREG5.lock`, checked by
`python pipeline/lock5.py check`, which every gate run calls). Editing any locked file, even a docstring,
breaks the lock, and with it the proof that the sealed results were produced by the registered code. So this
pass did not edit them. The clean-code pass did three things instead:

1. **A clean public entry point, `pipeline/rcabr5_model.py`.**
   - `load_controller(seed)` returns the frozen controller, with its checkpoint sha256-verified.
   - `load_comparator(name)` returns a comparator at its frozen settings.
   - `play(policy, trace)` simulates one session and returns its metrics.
   - It adds no logic: it calls the locked builders.
   - `pipeline/test_rcabr5_model.py` checks that it reproduces the committed dev-select rows to 1e-9 for two ML
     seeds and all three comparators, and that it refuses a tampered checkpoint.
2. **Reproduction and reporting.** `pipeline/REPRODUCE_PREREG5.md` covers the environment, hashes, commands and
   expected outputs. `pipeline/report5.py` builds the result tables from committed outputs only.
3. **This list of clean-ups,** to apply after publication. Each must ship as a documented re-lock
   (`python pipeline/lock5.py write "<reason>"`, which logs the old and new hashes in `LEDGER5.jsonl`). After it,
   the committed rows must be reproduced (for example `pytest pipeline/test_rcabr5_model.py`) to show nothing
   changed numerically.

## Deferred clean-ups (locked files; no change to any result)

| file | issue | fix |
|---|---|---|
| `abr_v2/src/abr/policy/rcabr.py` | The module docstring calls it "RC-ABR 5 ... of PREREG4" and lists online risk control as step 2. In the frozen candidate, `eta = 1e-9`, so the risk level stays at `Z0 = 5` (the 10% quantile) for the whole session. | Rename in the docstring to "RC-ABR". Say that c2r runs with constant risk (eta ~ 0) and that the online update is an ablated option. |
| `abr_v2/src/abr/policy/rcabr.py` | `terminal_w`, `event_w` and `clean_z` are 0, 0 and inf in c2r. They were removed by the ablation and are kept only for it. | Move them behind an `ablation` sub-config, or document them as inactive in c2r. |
| `abr_v2/src/abr/policy/rcabr5.py` | The docstring speaks of "loop iteration 3" and tuning z0. In PREREG5, `z0` is fixed at 5. | Say that RCABR5 = RCABR with `z0` exposed. Fold it into `RCABRConfig.z0` once PREREG4's lock is no longer needed. |
| `pipeline/ml5.py` | The module docstring describes only the exploratory TRAIN sweep (loop iteration 3). The module is also the confirmatory runner (`tune_comparators`, `score`, `run`, `verify_candidate5`). | Split it into `ml5_sweep.py` (exploratory: `sweep`, `forecast`, `cluster_t`, `components`) and `ml5.py` (confirmatory), with a correct docstring. |
| `pipeline/ml5.py` | There are repeated local `from common import REPO` imports, and `main()` hard-codes `candidates4/c2.json` for the sweep. | Import once. Pass the candidate path as an argument. |
| `pipeline/gate5.py`, `pipeline/claim5.py` | These are clean. The only issue is that `claim5` names its interval `ci95` while `p` is one-sided. | Document in the docstring that `ci95` is the two-sided 95% percentile interval and `p` the one-sided bootstrap p. |
| `abr_v2/pyproject.toml` (not locked) | It pins `torch==2.2.2`, but PREREG5's dev-confirm-5 and test-5 ran on torch 2.14.1. The committed dev-select rows reproduce exactly under 2.14.1 (`test_rcabr5_model.py`). | Pin 2.14.1, or document both. Left unchanged here so as not to alter the declared environment of earlier looks. |

## Where the ML code lives

| layer | file |
|---|---|
| forecaster model and training | `abr_v2/src/abr/training/capacity.py`, `abr_v2/src/abr/training/rcabr_train.py`, `pipeline/ml4.py forecast` |
| controller | `abr_v2/src/abr/policy/rcabr.py`, `rcabr5.py` |
| public entry point | `pipeline/rcabr5_model.py` |
| comparators | `abr_v2/src/abr/policy/ttp_mpc.py`, `classics.py`, `pensieve.py`, `pipeline/startup_fairness.py` |
| evaluation | `abr_v2/src/abr/eval/simulator.py`, `abandon.py`, `pipeline/p4.py`, `pipeline/claim5.py`, `pipeline/gate5.py` |
