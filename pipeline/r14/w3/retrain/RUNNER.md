# RUNNER: retraining r11c's four networks for ladder14 (single-core runner sessions)

Development only. Driver: `pipeline/r14/w3/retrain/retrain14.py` (plan: `PLAN_RETRAIN.md`; variants: `variants14.json`).
Everything below is copy-paste. `K` = your runner number, `N` = number of runners sharing a stage. Use ONE core per runner.
Never run it in a clone that has other people's uncommitted work: the driver only writes under `pipeline/r14/w3/retrain/out/`
(a guard raises on any other write), but it reads pipeline/*.

## 1. Set up (about 150 MB, a sparse clone; a full clone of the repo is 4.2 GB and not needed)

```bash
git clone --filter=blob:none --no-checkout --branch claude/r14-w3 https://github.com/lFalcoNl/fc-abr-ml.git fc-abr-ml
cd fc-abr-ml
git sparse-checkout set --no-cone '/abr_v2/src/' '/analysis_nistall/' '/pipeline/*' '!/pipeline/*_runs/' '!/pipeline/r14/' \
    '/pipeline/r14/w3/ladder14/' '/pipeline/r14/w3/retrain/'
git checkout claude/r14-w3
git checkout -b r14-w3-runner-K                       # your own branch; you push only here
git config user.name >/dev/null || git config user.name "r14-w3-runner-K"; git config user.email >/dev/null || git config user.email "noreply@anthropic.com"

python3 -m pip install torch scipy numpy
python3 -m pip install "git+https://github.com/itu-p1203/itu-p1203.git@124b07dc4ffdcb11ea45f995476ddcf92e4dc28a"   # QoE evaluation only; retrain14.py does not import it

# the TRAIN windows (43.4 MB, data-only branch r14-w3-data, sha256 checked by the driver)
mkdir -p datasets/puffer && git fetch --depth 1 origin r14-w3-data \
  && git show FETCH_HEAD:windows6_train6.npz > datasets/puffer/windows6_train6.npz \
  && git show FETCH_HEAD:windows6_train6.json > datasets/puffer/windows6_train6.json \
  && git show FETCH_HEAD:SHA256SUMS > /tmp/SHA256SUMS \
  && (cd datasets/puffer && sha256sum -c /tmp/SHA256SUMS)   # npz 491a57ff...4499, json e8c3d306...89a1
# Fallback if the branch is unreachable: rebuild it (about 45 min, 5 GB RAM, public Puffer bucket, same bytes expected):
#   (cd abr_v2 && nohup setsid nice -n 19 python3 ../pipeline/puffer6.py build train6 > /tmp/build_train6.log 2>&1 &)

cd pipeline/r14/w3/retrain
python3 retrain14.py variants                          # prints V1..V5 sha256 (must match variants14.json)
python3 retrain14.py --toy bank forecaster --max-parts 1   # smoke test, 50 windows, ~1 min, writes out/toy/ only
```
Memory: bank shards < 1 GB; forecaster training ~3 GB; stall training ~8 GB (V2/V5: ~10 GB); TTP training ~3 GB.

## 2. Running a stage (resumable, detached)

Every `bank` command writes one `part_<first-window>.npz` per 250 windows (`.tmp.npz` then rename) and SKIPS finished parts. If
the session dies, run the identical command again. Shard K of N takes parts with index % N == K.

```bash
cd pipeline/r14/w3/retrain && mkdir -p logs
nohup setsid nice -n 19 python3 retrain14.py bank forecaster --stage r1 --shard K/N > logs/bank_fc_r1_K.log 2>&1 &
tail -f logs/bank_fc_r1_K.log          # one line per finished part, "N parts in S s" at the end; python3 retrain14.py status
```
Training commands are skipped if their output net exists (no resume inside a seed: 20-40 min each).

| stage | command (all from `pipeline/r14/w3/retrain`, prefix `nohup setsid nice -n 19 ... &`) | parts / unit |
|---|---|---|
| F1 forecaster bank, round 1 | `retrain14.py bank forecaster --stage r1 --shard K/N` | 64 parts (P16 = 0..7999 + 10000..17999), ~1.0 s/window, keeps 50% of rows |
| F1 merge (one machine) | `retrain14.py merge forecaster --stage r1` | needs all 64 parts: `forecaster_r1.npz` (~1 GB) |
| F2 round-1 nets (V1) | `retrain14.py train forecaster --variant V1 --seed S --round 1` (S=0..4) | 20 min/seed; seed 0 is the DAgger policy |
| F3 DAgger bank (needs F2 seed 0) | `retrain14.py bank forecaster --stage dag --shard K/N` | 32 parts (0..7999), ~1.7 s/window |
| F3 merge | `retrain14.py merge forecaster --stage dag` | |
| F4 final nets | `retrain14.py train forecaster --variant V1 --seed S` (round 2 default) | `out/V1/models/rc8_g8c14_s{S}.pt` |
| F5 held-out bank for eval | `retrain14.py bank forecaster --stage eval` then `merge forecaster --stage eval` | 2 parts (20000..20499), optional |
| T TTP set S | `retrain14.py train ttp --variant V1 --seed S` (S=0..4 writes `ttp8_parity14_s{5+S}.npz`) | first call banks 9,000 windows (36 parts, 0.56 s/window) and merges; resumable. Examples are the same for every set: bank once (`bank ttp --shard K/N`, each part ~70 MB) and share, or train all 5 sets on one runner |
| S1 stall bank | `retrain14.py bank stall --shard K/N` | 64 parts, ~1.6 s/window, first-pass trigger = old abandon9c_s0 |
| S2 stall nets | `retrain14.py train stall --variant V1 --seed S` | needs all 64 parts in `out/V1/bank/stall/`; ~15 min/seed |
| A1 trigger bank b (needs F4 + T) | `retrain14.py bank abandon --variant V1 --tag b --shard K/N` | 32 parts (0..7999), ~1.6 s/window |
| A2 | `retrain14.py train abandon --variant V1 --tag b --seed S` | seconds |
| A3 trigger bank c (needs S2 + A2) | `retrain14.py bank abandon --variant V1 --tag c --shard K/N` | 32 parts (10000..17999), ~1.7 s/window |
| A4 | `retrain14.py train abandon --variant V1 --tag c --seed S`, then `eval abandon --tag c` | threshold table is T1's to calibrate |
| variants | `retrain14.py train forecaster --variant V2 --seed S` (also V3, V4, V5), `train stall --variant V2..V5 --seed S`, `train abandon --variant V2 --tag b|c --seed S` | TTP is shared: V1's. Banks are V1's. V4: forecaster only. V3: forecaster + stall; V2, V5 also the trigger |
| evals | `eval forecaster|ttp|stall --variant V`, `verify --variant V` | `verify` loads the nets in the policy's own classes and plays window 0 |

Dependency order: F1 -> F2 -> F3 -> F4; T and S1 are independent of them; S2 after S1; A1 after F4 and all five TTP sets (its planner
fb14_p0 has stall price 0 and still loads the OLD stall9 nets, so it does not wait for S2); A3 after A2 and S2. The abandon banks
need all five V1 forecaster, TTP and stall nets present in `out/V1/` on the runner (spec files under `out/V1/specs/` are written by
the driver itself; fetch the nets with `pull_outputs.sh`).

## 3. Committing outputs to your own branch (and getting other runners' outputs)

```bash
cd fc-abr-ml && git status --short | head                       # out/ is git-ignored on purpose
pipeline/r14/w3/retrain/push_outputs.sh                         # commits new files under out/ in batches <= 70 MB, pushes r14-w3-runner-K
pipeline/r14/w3/retrain/pull_outputs.sh 1 2 3                   # copies runners 1,2,3's out/ files into this clone (not committed)
```
`push_outputs.sh` skips `.tmp.` files, `out/toy`, TTP example arrays and any file > 90 MB (the merged `forecaster_*.npz` banks are
rebuilt locally with `merge`). Part sizes per 250 windows: forecaster r1 ~15 MB, dag ~6 MB, stall ~16 MB, TTP ~72 MB, abandon < 1 MB;
nets 0.1-0.5 MB. Total to move: forecaster ~1.2 GB, stall ~1 GB (TTP only if examples are shared). Never push to claude/r14-w3 or
r14-w3-data from a runner.

## 4. Measured costs (one core, 50 windows from position 0, `nice -n 19` while 3 other cores were busy)

Bank cost per window and rows per window (train6 positions 0..49; the slow-link tail later in the hash order may cost more):
forecaster r1 1.00 s (495 rows kept x 0.5), DAgger 1.7 s (99 rows), TTP 0.56 s (2,292 examples), stall 1.6 s (388 decisions = 3,104 rows),
abandon b 1.64 s (14 rows), abandon c 1.66 s (7 rows). Training: forecaster 18.3 s per epoch per 1M rows; TTP 2.8 s per epoch per 1M
examples per step (<= 40 epochs, early stop after 3 bad epochs); stall/abandon MLP 2.5 s per epoch per 1M rows (batch 4096).
V1 one-core estimate (CPU-h): forecaster 11.4 (banks 8.2, 10 trainings 3.2), TTP 2.9 on 9,000 windows (gen 1.4, 5 sets 0.75-3.0),
stall 8.5 (bank 7.1, 5 seeds 1.4), abandon 7.4 (banks 7.3), total about 30 plus the price/threshold recalibration (~3, not measured).
