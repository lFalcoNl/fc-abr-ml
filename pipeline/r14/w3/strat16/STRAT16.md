# strat16: scenario-tree MPC, adaptive horizon, learned terminal value (R14 W3, infrastructure, development data only)

Nothing in abr_v2, sim14, sim15, oracle15, search15 (srch15.py is sha-pinned by freeze configs) or any existing cand15 lever is edited.  Code: `srch16.py` (Srch16 = subclass of
`srch15.Srch`), `vf.py` (value-function features / MLP / target), `gen_vf.py` (data generator), `train_vf.py`, `test_strat16.py` (+ `test_strat16.out`), `bench_latency16.py` (+ `latency16.json`),
`models/vf_pilot_lam40.npz` (49 KB pilot model, metrics in `.json`).  Hooks in `cand15/candidate15.py` (levers, normalisation, freeze pins, 2 calls in `_decide_srch`, only when an
`s16_*` lever is on) and `cand15/run15.py` (key suffix only).  **No SEL screen was run**; the tests use 4 SEL slow windows of oracle15/lists/subB.json as smoke.

## Levers (all need `srch=1`; all off = srch15.Srch itself = bit-identical; present in the normalised dict only when on)
| lever | meaning |
|---|---|
| `s16_tree` "3-2", `s16_dt` 4 | branching regime tree (below); level j active from (j-1)*dt s, last level persists |
| `s16_alpha` a in (0,1] | objective over leaves: 1 = expectation, <1 CVaR_a (fractional atoms).  Tree without alpha = expectation.  No tree/alpha: `srch_risk` as before |
| `s16_ah` 1, `s16_ah_lo` 4, `s16_ah_hi` 10, `s16_ah_sp` 0 | H = clip(round(buf/2)+2 - round(sp*spread), lo, hi); spread = mean log(rate_P50/rate_P05) of the forecast |
| `s16_vf` path (rel. to pipeline/r14/w3), `s16_vf_w` 1 | learned terminal value; model lambda must equal `srch_lam` (else refused) |
Example: `{"srch":1,"srch_lam":40,"srch_H":6,"srch_beam":4,"srch_q":"P05_P20_P50","srch_risk":"cvar","rq":1,"s16_tree":"3-2","s16_ah":1,"s16_vf":"strat16/models/vf_pilot_lam40.npz"}`.
Freeze (`candidate15.py freeze NAME --levers-json ...`) additionally pins sha256 of `strat16/srch16.py`, `strat16/vf.py` and the model file.

## 1. Scenario tree
srch's scenarios are K parallel quantile curves (regime a for the whole horizon).  Tree: level j has n_j branches (n=3: all rows of the q_set; 2: lowest+median; 1: median); level j is active
from t=(j-1)*dt after the decision, the last persists.  A leaf (a_1..a_L) is a synthetic 1-s-tick trace with bw[t] = per-second bandwidth of row a_j's cumulative-capacity curve; probability =
product of quantile-bin masses (edges at tau midpoints, 0, 1: P05/P20/P50 -> .125/.225/.65; "3-2" gives 6 leaves).  Every leaf is searched by sim_b via srch's own `ScenEnv`/`rebuild_state`
(unchanged).  CAVEAT: the continuation in a leaf knows that leaf's future (as in srch), so only the FIRST rung is non-anticipative; a true non-anticipative tree (shared continuations per
node) would need a policy-space search and is not implemented.  Regimes of the levels are independent (no conditional-quantile model).

## 2. Adaptive horizon
Implemented as above; recorded per decision (`srch.last["H"]`).  Trace length is 256 s when tree or ah is on (H=10 rollouts cannot wrap).  Test: H in {4..9} occurs on the 4 windows.

## 3. Value function
* Data (`gen_vf.py`): behaviour policy srch H6 b4 cvar P05_P20_P50 + rq (lambda 40) in sim15 (cand15 screen options), exploration: at a decision with prob eps (episodes eps=0 and 0.25) draw
  the rung from softmax(J_comb/15).  Windows: `imit15/lists/train_windows.json` (train6 0-7999, 10000-29999, recordings of sel/conf/reserve_fresh excluded), group r0, first 150 slow + 150 normal.
  Stored per chunk of 10 windows (resumable, sharded `--shard K/N`): imit15 feature vectors (float16 = lossless, the features are float16-exact) of decisions k=1..49, per-session realised VMAF of the
  final rung and stall per segment (reward formed at training time, any lambda).  Pilot: 300 windows x 2 episodes = 600 sessions, 29,400 decisions, 3.5 MB, 9 min on 1 core (~0.9 s/session).
* Features (`vf.py`): subset of imit15/feat.py computable at a rollout leaf: STATE columns (buf, playing, k, in_ab, ab_rem, last one-hot, next-3 size/VMAF tables) rebuilt from the sim_b state, CTX columns
  (n_hist, rtt, slow, lvl, tput, dl, forecast table) from the ROOT decision.  Training pairs state(k) with context(k-lag), lag U{1..12} (the covariate shift of a leaf).  Test E checks that rebuilding
  the root's own state reproduces the real feature vector columns (max diff 2.3e-4, float16 rounding).
* Target: discounted (g=0.97) AVERAGE per-segment reward-to-go y_k, r_j = VMAF_j - lam*stall_j; terminal value = w * y_hat * rem_eff(k_end).  It is V^pi of the behaviour policy (Monte Carlo
  regression = one policy-evaluation step), NOT fitted value iteration / V*; with exploration it is slightly pessimistic.  Applied to the final beam nodes of each rollout (re-rank by J + terminal),
  all leaves of a decision in one numpy matrix product.  No terminal value when the rollout reaches the video end.
* Training (`train_vf.py`): MLP 2x64, AdamW, 30 epochs, 5-fold cross-fit BY RECORDING (268 recordings).  Out-of-fold (pilot, lambda 40):
  | | R^2 | Pearson | Spearman | within-k Spearman | within-k R^2 |
  |---|---|---|---|---|---|
  | MLP, lag 0 | 0.440 | 0.669 | 0.827 | 0.818 | 0.434 |
  | MLP, lag 8 (serving-like) | 0.429 | 0.660 | 0.822 | 0.811 | 0.423 |
  | ridge, lag 8 | 0.400 | 0.633 | 0.800 | 0.772 | 0.394 |
  per-k mean alone explains R^2 0.010.  So the pilot shows the pipeline works and V carries real signal, but the MLP beats ridge only modestly at 600 sessions; more data (the generator is sharded,
  ~0.9 s/session: 2240 train windows x 4 episodes ~ 2.2 h of one core) and a bootstrapped (TD / fitted-value-iteration) target are the obvious next steps.  Whether V improves the SCREEN is untested.
* Latency (`latency16.json`; 12 SEL slow windows, ~700 decisions per cell, 1 core, box shared with 2 other jobs; includes build_state + forecaster; budget p99 < 50 ms):
  | cell | p50 | p99 | max |
  |---|---|---|---|
  | srch H6 b1 +rq | 6.6 | 13.7 | 18.7 |
  | srch H6 b4 +rq | 12.7 | 30.4 | 137 |
  | tree 3-2 b1 | 11.5 | 22.6 | 84 |
  | tree 3-2 b4 | 22.0 | **69.0** | 121 |
  | ah 4-10 b1 / b4 | 5.6 / 11.1 | 13.8 / 32.9 | 17 / 98 |
  | tree 3-2 + ah b4 | 21.0 | **62.8** | 131 |
  | vf b4 | 17.0 | 31.7 | 131 |
  | vf + tree 3-2 + ah b4 | 47.5 | **169.4** | 208 |
  vf costs ~4 ms p50 (root features + one batched MLP).  Tree 3-2 at beam 4 and anything stacking tree + ah + vf at beam 4 exceed the 50 ms p99 budget on this box; tree with beam 1-2, or a 2-level "2-2"/"3-1" tree, fit.

## 4. Per-segment VMAF lookahead (confirmed, nothing added)
`RungValues.vsum` = sum over unplayed segments i >= playhead (lo) of `E.vmaf[i][final[i]]`, E.vmaf = `ladder14.VMAF[rung][i % len]` (real per-segment VMAF), including the rollout's own H segments
and replacements that land before playback.  J = that sum - lam*(stall+startup).  The VF target uses the same per-segment VMAF.

## Tests (`python3 -I test_strat16.py 4 [model.npz]`, ~30 s, all PASS, `test_strat16.out`)
A lever validation / explicit-off dicts normalise as plain srch / all 388 existing cells normalise with no s16 key.  B all off: 6/6 sessions bit-identical (rungs, request sequence, rebuffer, startup,
abandons, decision-log J and comb) for plain srch vs Srch16 forced vs explicit-off dict (wmean l40 b1 x4 windows, cvar l80 b4 x2).  C unit tests (bin probs, CVaR arithmetic, tree leaves/probabilities/
bandwidth composition, tree "3" = srch's 3 scenarios, adaptive H).  D tree / alpha / ah sessions deterministic and change decisions.  E root-state leaf features == real feature vector; w=1e-16 plumbing identical;
w=1 changes decisions; lambda mismatch refused.  Note: `score14` refuses to run since main 53b0c107 (pins vs MANIFEST), so session fields are compared directly; the older `search15/test_srch_tv.py`
fails at its score14 call for the same pre-existing reason (not caused by this change).

## Commands for runners
Environment as `cand15/RUNNER.md` (`LADDER14_BASE`, `R15_MAIN`, Python 3.13 numpy/scipy/torch CPU, `python3 -I`); the P.1203 scoring copy is the vendored `third_party/itu_p1203` of branch `claude/r14-w1`,
placed exactly as in RUNNER.md for scoring runs (decision-time code here does not need it).
```
cd pipeline/r14/w3/strat16
python3 -I test_strat16.py 4 strat16/models/vf_pilot_lam40.npz
# data (1 core per process; shards K/N; resumable; output OUTSIDE the repo)
python3 -I gen_vf.py --n 1126 --group r0 --out /home/user/vf15_data/full --eps 0,0.25,0.5 --shard K/N
python3 -I train_vf.py --data /home/user/vf15_data/full --out /home/user/vf15_data/full/vf_lam40.npz --lam 40 --epochs 40 --hidden 128
cp that .npz to strat16/models/ (small) and pass it as "s16_vf" (path relative to pipeline/r14/w3, or absolute)
python3 -I bench_latency16.py 25 strat16/models/<model>.npz
```
Screen cells: add the lever dicts above to a `variants15_*.json` like `cand15/make_l1_variants.py` does (run15.key_of appends `_s16t..d.._s16a.._s16ah.._s16vf..`).
Caveats: no SEL screening; the VF is trained on the srch-b4+rq behaviour distribution (policy-specific); lambda of the model must match the cell.
