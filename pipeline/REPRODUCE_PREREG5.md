# Reproducing PREREG5 (RC-ABR 5 "c2r" against TTP-MPC, MPC and Pensieve-Puffer)

This file explains how to re-run every PREREG5 number from the committed code and models. The protocol is
`pipeline/PREREG5.md`. The results are in `pipeline/p4_runs/p5/` and `pipeline/TEST_LOOKS.jsonl`.

## 1. Environment

| item | value used |
|---|---|
| OS / CPU | Linux x86_64, 4 CPU cores, no GPU (CPU inference only) |
| Python | 3.11 |
| torch | 2.14.1, from default PyPI (`pip install torch==2.14.1`; the PyTorch CPU index was blocked by the proxy). `abr_v2/pyproject.toml` still pins 2.2.2, which was the PREREG4-era version. |
| numpy / scipy / pandas | numpy 1.26.4 (`<2` as pinned); scipy and pandas from PyPI |
| ITU-T P.1203 | `itu-p1203` at git commit `124b07dc4ffdcb11ea45f995476ddcf92e4dc28a` (`pip install --no-deps`) |
| abr package | `cd abr_v2 && pip install -e ".[dev]"`, then reinstall torch 2.14.1 over its 2.2.2 pin |
| network | `https://storage.googleapis.com/puffer-data-release` (public Puffer bucket), used only by the window builders |

```bash
cd abr_v2 && pip install -e ".[dev]"
pip uninstall -y torch triton $(pip list 2>/dev/null | awk '/^nvidia-/{print $1}')   # avoid mixed CUDA libs
pip install torch==2.14.1
pip install --no-deps "itu-p1203 @ git+https://github.com/itu-p1203/itu-p1203.git@124b07dc4ffdcb11ea45f995476ddcf92e4dc28a"
```

Worker processes default to 4 (`WORKERS` environment variable), each running with `torch.set_num_threads(1)`.

## 2. Integrity check (run first; must print OK)

```bash
python pipeline/lock5.py check          # "PREREG5.lock OK"
```

| file | sha256 |
|---|---|
| `pipeline/PREREG5.lock` | `47af1145838bbb7d0ccd2e4303d0409d4527e34231f21edb659358f182669a6a` |
| `pipeline/candidates5/c2r.json` (frozen candidate) | `ee7ca7476ecf22f6dc68fbe7d7bef57ff73bf3c58aade54f4f9b3e34b0268f7f` |
| `pipeline/p4_runs/p5/comparators.json` (frozen comparator settings) | `c0f45e796f69b1fb9d91f1ea7a966cf066a60082d7d822aeea8f300b90ee889d` |
| `pipeline/p4_models/rc5_f1_s0.pt` .. `s4.pt` (ML forecasters) | listed in `c2r.json`, checked by `ml5.verify_candidate5` at every run |
| `pipeline/p4_models/ttp4_s0.npz` (TTP-MPC predictor) | `a185e08ec45c0a673a257b53ed3dc179205d5a8db7d61dc7759e03a79f80c8f9` |
| `pipeline/p4_models/pensieve_puffer_s42.pt` (Pensieve-Puffer, selected by `pensieve_puffer.json`) | `f869ae70b9b2d1d852c118f7cd1bb1bcb21801c423e906f6a05adcd3418fb4c8` |

## 3. What runs where

| piece | file |
|---|---|
| ML controller | `abr_v2/src/abr/policy/rcabr.py` (quantile forecaster + chance-constrained MPC), `rcabr5.py` (RCABR with the stall-safety quantile index `z0` as a setting; `z0 = 5` reproduces RCABR exactly, `tests/unit/test_rcabr5.py`) |
| forecaster | `abr_v2/src/abr/training/capacity.py` (MLP, 15 quantiles, pinball loss), trained by `pipeline/ml4.py forecast` on TRAIN only |
| comparators | `abr_v2/src/abr/policy/ttp_mpc.py` (TTP-MPC, Fugu approximation), `classics.py` (MPC), `pensieve.py`; `pipeline/startup_fairness.StartupLowest` (lowest rung until playback starts) wraps TTP-MPC and MPC |
| simulator and metrics | `abr_v2/src/abr/eval/simulator.py` (physics v4), `abandon.py` (rule A1), `pipeline/p4.py metrics4` |
| windows | `pipeline/puffer4.py` (train, dev-select), `pipeline/puffer5.py` (dev-confirm-5, test-5; only `gate5.py` calls it) |
| statistics | `pipeline/claim5.py` (tiered claim; recording-clustered paired bootstrap from `pipeline/common.py`, 10,000 resamples) |
| runners | `pipeline/ml5.py` (`tune_comparators`, `score`), `pipeline/gate5.py` (`log` and `run` for the two sealed looks) |
| tables | `pipeline/report5.py` (reads only the committed outputs `result.json` and `rows.jsonl`) |

## 4. Commands, in protocol order

Every command runs from `abr_v2/`.

```bash
# PREREG5 section 5 step 2: tune TTP-MPC and MPC (with the startup rule) on dev-select, then freeze
python ../pipeline/ml5.py tune_comparators            # -> pipeline/p4_runs/p5/comparators.json

# step 3: score the frozen candidate on dev-select (bootstrap seeds 7000 / 7001)
python ../pipeline/ml5.py score c2r                   # -> pipeline/p4_runs/p5/dev_select_c2r/

# step 4: dev-confirm-5, one look (bootstrap seeds 5000 / 5001)
python ../pipeline/gate5.py log dev-confirm5 c2r      # then commit and push pipeline/TEST_LOOKS.jsonl
python ../pipeline/gate5.py run dev-confirm5 c2r      # -> pipeline/p4_runs/p5/dev-confirm5_c2r/

# step 5: test-5, the single sealed run (bootstrap seeds 6000 / 6001)
python ../pipeline/gate5.py log test5 c2r             # then commit and push pipeline/TEST_LOOKS.jsonl
python ../pipeline/gate5.py run test5 c2r             # -> pipeline/p4_runs/p5/test5_c2r/

# tables from the outputs
python ../pipeline/report5.py test5 c2r
```

`gate5.py run` refuses to run if any of these is true:
- the lock does not match;
- no unused look for this candidate is logged in the committed `TEST_LOOKS.jsonl`;
- (for test5 only) there is no dev-confirm-5 PASS, or a PREREG5 test result already exists.

The sealed looks are spent, so re-running them only reproduces the committed rows. To check the numbers without
the gate, recompute the claim from the committed rows:

```bash
cd abr_v2 && python -c "
import json, sys; sys.path.insert(0, '../pipeline')
from claim5 import claim5
rows = [json.loads(x)['row'] for x in open('../pipeline/p4_runs/p5/test5_c2r/rows.jsonl')]
mode = json.load(open('../pipeline/candidates5/c2r.json'))['qoe_mode']
print({s: claim5(rows, ['ttp_mpc', 'mpc', 'pensieve_puffer'], mode, seed=s)['PASS'] for s in (6000, 6001)})"
```

## 5. Expected outputs

| look | windows / recordings | result (`TEST_LOOKS.jsonl`) |
|---|---|---|
| dev-select (2022-03-01..07, positions 0..1499) | 1500 | PASS, confirm seed PASS |
| dev-confirm-5 (2022-04-01..07) | 1500 / 1201 | PASS, PASS_mean_only, confirm_PASS (2026-10-17T22:36Z) |
| test-5 (2022-09-01..07) | 3000 / 2242 | PASS (all 126 tests: 6 units x 3 comparators x 7), PASS_mean_only, confirm_PASS (2026-10-18T00:09Z) |

Runtime on 4 cores: building the September windows takes about 10 minutes, and scoring 3000 windows x 8 policies
takes about 1 hour.

Key test-5 numbers (5-seed mean minus comparator, good direction; tables in `pipeline/p4_runs/p5/test5_c2r/TABLES.md`):
QoE -0.063 vs TTP-MPC (non-inferior, bound -0.265), +0.149 vs MPC, +0.264 vs Pensieve-Puffer; stalled-session share
2.5% for the ML against 5.2%, 9.3% and 7.0%.

## 6. Unit tests

```bash
cd abr_v2 && python -m pytest tests/unit -q
python -m pytest ../pipeline/test_claim5.py ../pipeline/test_gate5.py -q
```
