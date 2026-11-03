# Fix candidate: an SSIM term in the planner's objective, bounded so linear QoE does not fall below TTP-MPC's

Task owner: R14 audit, section 4 candidate "an SSIM term in the planner's objective bounded so linear QoE does not fall
below TTP-MPC's (report the frontier)". Files (all new, all under `pipeline/r14/`): `ssimb_core.py` (the bounded planner,
window loader), `exp_ssim_bounded.py` (the experiment), `cand_specs/cand_ssimb_s8.json` (draft browser candidate for the
unbounded arm), `results_ssim_bounded/` (rows, frontier, selection, verdicts, the dry and pilot outputs). No locked file
was edited: after every run `python /home/user/fc-abr/pipeline/lock_r13.py check` printed `R13.lock OK` and
`git -C /home/user/fc-abr status --short` was empty (checked after the dry run and the pilot).

## 0. Verdict

**Status: implemented, wired, parity-checked and run on 5 (dry) and 20 (pilot) development windows; NOT accepted;
r11c stays the candidate until section 7's rule is met on the full development run. `viable: true`, with a small
expected effect and one named browser risk.** What the evidence says, and what it does not:

1. The *unbounded* SSIM term (R13's `rcabr13`) has two parts that behave differently (section 5.3). The **variation**
   weight `ssim_var_w` is harmful for the primary metrics: on the pilot windows it lowers mean SSIM and linear QoE
   together (weight 2: QoE -0.15, SSIM -0.16 dB; weight 4: QoE -1.27, SSIM -1.11 dB, `u_v4` in the pilot table) and only raises the secondary
   SSIM-QoE, which no weight lifts to Fugu's (18.57 on those windows; best arm 18.42 at QoE -0.8). The **level**
   weight `ssim_w` is the useful knob: mean SSIM +0.05 to +0.10 dB, because it acts as extra risk appetite (it adds value
   to higher rungs, so the planner takes more of them), and that is exactly where its cost shows up: weight 16 produces
   stalls (rebuffer 0.088 s on 20 windows where r11c has 0).
2. The **bound** (`delta`, a per-decision cap on the planned linear regret) removes most of that cost on the pilot:
   `b_s8_d2` (level weight 8, delta 2) gives mean SSIM +0.065 dB (90% CI lower +0.025), linear QoE +0.002, P.1203
   +0.027 (n.s.), zero stalls, on 20 hard windows x 2 seeds. This is **indicative only**: 20 windows chosen from the
   hardest 40% by capacity, selection and evaluation both tiny, no sealed data, no browser.
3. The prize is small and aimed at one test. The only primary test the term can improve is the **mean-SSIM
   non-inferiority against BBA** (ML 0.107 to 0.146 dB below BBA in the simulator against a 0.2 dB margin; P(pass) about
   0.80 in the browser: quoted from `audit_rp13risk.md:154-162`, not re-derived here). Using the audit's own numbers (implied sigma 0.050, derived in section 6),
   a gain of +0.02 dB that survives the browser moves P(pass) from 0.80 to 0.90 and +0.04 dB to 0.95. Nothing else in the
   primary list improves; stall tests are neutral at best.
4. The cost is not only compute. A changed planner is a new candidate: the evidence chain of r11c (RP10 48/48,
   confirm13 and test13 360/360 each) does not transfer, and it must be adopted together with the other accepted fixes in
   one R14 candidate and re-run through confirm14/test14/RP14 (leakage-6 candidate-hash chain).
5. The unresolved risk is in the browser, not in the simulator: more high-rung downloads at risk means more triggers fire,
   and false abandonment is what already costs the ML 0.063 P.1203 against BBA (rp13risk-1). Section 4.3 is the pilot
   that decides it; nothing here measured it.

## 1. Problem and finding ids

| id | how this fix touches it |
|---|---|
| rp13risk-4 | **Primary target.** The mean-SSIM NI test vs BBA has 0.05-0.09 dB headroom in the simulator and the browser lowers the ML's bitrate; the finding names this very fix ("the planner's SSIM-aware objective at the smallest weights"). The experiment measures the gain per unit of QoE spent, on the level and variation terms separately, which R13-ssimobj did not (`LEDGER.jsonl:386`: only (w,w) pairs, 40 windows, seed 0). |
| fairness-4 | The bound is stated against TTP-MPC, the only close linear-QoE competitor (r11c lead +0.0697, 90% CI [+0.0554, +0.0839] on RP9's week, re-derived from committed rows, section 3). TTP-MPC enters every score of this experiment as a comparator, and SSIM-QoE vs Fugu is reported as the objective conflict, not as a win. |
| statistics-4 | The only binding NI test is mean SSIM vs BBA; the experiment reports its margin and the observed difference per arm. |
| rp13risk-1 | Risk, not a fix: guard F3 (P.1203 may not fall) and the browser pilot (4.3) check that the term does not worsen the ML's P.1203 loss from false abandonments. |
| rp13risk-2, planner-5 | The sweep regenerates r11c, the pool and TTP-MPC rows with the SSIM metrics on development windows (`results_ssim_bounded/<split>/*.jsonl`), which the committed record lacks (`p13_runs/rp9` is absent from the checkout). |
| metrics-3 | Disclosure: the planner (and Fugu, and BBA's tie-break) optimise the same SSIM table that scores SSIM; the table is a stand-in not regenerable bit for bit. A gain in mean SSIM is a gain on that table. |
| planner-1 | Adds the planner-level ablation "r11c + SSIM term" next to the trigger/planner decomposition. |

## 2. What is there today (evidence)

* The planner maximises linear QoE: `abr_v2/src/abr/policy/rcabr9.py:239`
  `expected[:, r] = ((self._q[r] - mu * stall + value[ni, r]) * probs[None, :]).sum(axis=1)` (quality in Mb/s, `mu` the
  stall price, switch cost `:225` `switch = cfg.switch_weight * np.abs(self._q[None, :] - self._q[:, None])`).
* RC-ABR 13 already adds the SSIM terms, unbounded: `abr_v2/src/abr/policy/rcabr13.py:92-93`
  `util = self._q + self._ssim_w * s_now` and `switch = base_sw + self._ssim_var_w * np.abs(s_now[None, :] - s_prev[:, None])`;
  `specs13.build` builds it from `ssim_w`/`ssim_var_w` keys (`pipeline/specs13.py`, branch `any(k in spec for k in ("ssim_w", ...))`).
  It is not in `R13.lock` (`grep rcabr13 pipeline/R13.lock` is empty): a runtime module the lock chain misses (leakage-2).
* It was dropped in R13: `LEDGER.jsonl:386` "(w_s,w_v) = (0,0) ssim_qoe 18.70 QoE 13.50; (4,4) 18.76 / 13.47; (10,10) 18.93 /
  12.28; ... Fugu on the same windows 18.99 / 4.63, MPC 18.74 / 13.28. ... Not adopted." and `R13_DESIGN.md:122-125`.
* The scoring: `pipeline/claim13.py:28` `NI = {"startup_s": (0.10, 0.25), "bitrate_mbps": (0.02, 0.0), "ssim_db": (0.0, 0.2)}`;
  SSIM-QoE `pipeline/metrics13.py:35` `"ssim_qoe": (sum(q) - sum(var) - REBUF_COEFF * sum(rebuffer_s)) / n` (Fugu's objective,
  `REBUF_COEFF = 20`); the table `pipeline/p13/ssim_ladder.json`.
* Why the two weights differ (the table, `python` on `p13/ssim_ladder.json`, 49 played segments): mean SSIM per rung
  14.66, 15.80, 16.81, 18.32, 19.12, 20.46, 21.00, 21.51 dB; the step from rung 6 to 7 is +0.51 dB for +6 Mb/s (median
  segment +0.36 dB, max +1.83), so a level weight of 3.3 (best segment) to 16.7 (median segment) is what it takes for one
  dB to be worth the Mb/s of that step; below that the level term never reverses a top-rung choice, it only adds value to
  higher rungs. The variation term is in dB (scale 0-20) against Mb/s (0-16): weight 4 already dominates the bitrate
  change cost and equalises SSIM across segments by choosing *lower* rungs where the table saturates.
* The ML plays almost always on the top rungs (bitrate 14.27 of 16 Mb/s on RP9's week, section 3), so on most windows no
  arm can differ from r11c; differences live in the hardest ~40% by capacity (used for the pilot, 4.1).

## 3. Baseline re-derived: the linear-QoE budget (from rows already in the repository, no replay)

`python exp_ssim_bounded.py --baseline` (output in `results_ssim_bounded/baseline.json`; RP9's week, physics v5 fill 0.5,
3000 windows, ML = r11c 5-seed mean from `p11_runs/t15_rp9/rp9.jsonl`, comparators from `p10_runs/comps_f0.5/rp9_0_3000.jsonl`;
paired recording-clustered bootstrap, `common.clustered_bootstrap`, 2309 clusters):

```
[baseline] RP9's week, physics v5 fill 0.5, 3000 windows, ML = r11c 5-seed mean (QoE 13.6961)
  vs ttp_mpc          QoE lead +0.0697 [+0.0554, +0.0839] (90% CI)   rebuffer lead +0.0859 s   P.1203 lead +0.0039
  vs ttp_mpc6         QoE lead +0.0745 [+0.0606, +0.0886] (90% CI)   rebuffer lead +0.0649 s   P.1203 lead -0.0003
  vs mpc              QoE lead +0.3188 [+0.2964, +0.3416] (90% CI)   rebuffer lead +0.1103 s   P.1203 lead +0.0275
  vs robustmpc        QoE lead +0.9151 [+0.8677, +0.9615] (90% CI)   rebuffer lead +0.0179 s   P.1203 lead +0.0940
  vs bola             QoE lead +0.7592 [+0.7214, +0.7968] (90% CI)   rebuffer lead +0.0187 s   P.1203 lead +0.0597
  vs pensieve_puffer  QoE lead +0.4532 [+0.4166, +0.4919] (90% CI)   rebuffer lead +0.2568 s   P.1203 lead +0.0752
[baseline] linear-QoE budget for the SSIM term = 0.5 x 0.0697 = 0.0349
```

So the bound that matters is TTP-MPC (lead +0.070); the other comparators leave 0.3 to 0.9 of room. The budget used by
the selection rule is half the lead (0.035): enough to keep the TTP-MPC test (fairness-4) passing with a margin if the
browser lead shrinks the way it did for r10b (+0.013 in RP9). The stall leads over RobustMPC and BOLA are 0.018-0.019 s
of rebuffer time: that, not QoE, is the thin margin a risk-taking term can eat (guard F2).

## 4. The change

### 4.1 New modules (no locked file is edited)

* `ssimb_core.RCABR14S` (`pipeline/r14/ssimb_core.py`): an r11c policy (RC-ABR 10) switched in place to
  `RCABR14S(RCABR13)`, the pattern `rcabr13.upgrade` already uses, so the abandonment rule's reference to the policy
  (`pol._hist` only, `abandon10.py:31`) stays valid. Per decision it computes `lin` (`RCABR9._plan`, r11c's linear plan) and
  `comb` (`RCABR13._plan`, with the SSIM terms), takes r11c's own filters (chance constraint, stall classifier with its stall
  price, no-drain caps) from `RCABR10.scores`, and plays `argmax comb` over the allowed rungs whose `lin` is within `delta`
  of the best allowed `lin`. `delta = 0` is r11c; `delta = inf` is RC-ABR 13. Counters (`diag()`): decisions, decisions where
  the SSIM term changed the choice, decisions where the bound overruled the unbounded SSIM choice, planned regret.
  It is a bound on the *planner's model*, not on realised QoE: what it buys in realised QoE is the frontier measured below.
* `ssimb_core.build(spec)`: r11c seed spec + `spec["ssimb"] = {w_s, w_v, delta}` -> policy (r11c's own `r11.build`
  does the rest). `from_name("ssimb:<w_s>:<w_v>:<delta|inf>:ml_s<k>")` is the name a browser harness would resolve.
* `ssimb_core.fast_windows`: `puffer6.load` reads the compressed cache again for every element it indexes (loading 1000 trainsel
  windows through `r9.windows` had not finished after more than 2 minutes when I stopped it);
  this reads it once and is checked equal to `puffer6.load` in every run (`[loader] ... True`). It refuses any split that is
  not development data (`CACHES`: rp9, trainsel, dev6).
* `exp_ssim_bounded.py`: the stages of section 4.2.

### 4.2 How it plugs into the existing runners

* Simulator: every arm is played by `r13.play_one` (physics v5, fill 0.5, rule A1 for the pool, the ML's `learned11` for r11c
  arms), the same function `r13.py play` uses, so rows carry `metrics4 + session_ssim` and `claim13.sim_target` scores them
  unchanged. The ML arms are built by `ssimb_core.build` instead of `specs13.build` because `specs13.build` cannot carry
  `delta`; the comparators are built by `specs13.build` (pool) and `specs8.comparators()["ttp_mpc"]` (TTP-MPC, frozen since PREREG9).
* The unbounded arms need no code to reach the browser: `cand_specs/cand_ssimb_s8.json` ({"base": "r11c", "set": {"ssim_w": 8,
  "ssim_var_w": 0}}) copied to `pipeline/p13_specs/` makes `pilot13.py --ml2 ssimb_s8` play it (`cand13.specs` +
  `specs13.build`; checked: it builds `RCABR13`, `_ssim_w == 8.0`).
* The bounded arm needs a 4-line hook in the browser's `control.py` (the decider is a **separate process**,
  `harness.py:150`, so a monkeypatch from the launcher would not reach it): in `realplayer14/control.py` (the copy
  planner-3 specifies) make `_spec(name)` return `ssimb_core.from_name(name)` and `make_policy` call `ssimb_core.build` when the
  spec carries `ssimb`; then `--ml2 ssimb:8:0:2` plays `ssimb:8:0:2:ml_s<k>`. Not written here (it belongs to the realplayer14 task); not verified.

### 4.3 Evidence plan on development data

**Simulator, v5, `exp_ssim_bounded.py --full --go` (about 8.5 h on 4 workers, resumable by (arm, window); the command is printed by `--full`).**

| stage | data | what |
|---|---|---|
| baseline | RP9 rows in the repository | the QoE budget (section 3) |
| parity | 5-20 trainsel windows | `delta = 0` equals r11c and `delta = inf` equals `rcabr13` exactly (max abs diff over 12 metrics = 0) |
| sweep | **selection split: `trainsel`** (TRAIN-select, train6 positions 8000-8999, 1000 windows) x ML seeds 0,1 | r11c + 21 arms (level 1/2/4/8/16; variation 1/2/4; both 2/4/8/12; bounded both and bounded level: `GRID` in the script) + the pool + TTP-MPC; ~4.0 h |
| frontier / select | the sweep rows | the table and the pre-stated selection rule (below) |
| confirm | **evaluation split: `rp9`** (RP9's week, burned, 3000 windows, never used to select) x all 5 seeds | r11c and at most two selected arms + pool + TTP-MPC; ~4.4 h |
| score | the confirm rows | `claim13.sim_target` (mean + each seed, every comparator including TTP-MPC) and the acceptance rule |

`dev6` and `devcheck` (the brief's other development splits) are **not on this machine**: `datasets/puffer/` holds
`windows6_rp9`, `windows6_train6`, `windows6_rp10/rp13/s11` (forbidden) and the 2022 TRAIN windows, no `windows6_dev6.npz`, no
`devcheck`. The script runs `--sel-split dev6` once `puffer6.py build dev6` has been run on a machine with the 2022-02 data;
`devcheck` is not supported by `fast_windows`. This is a limit, stated: selection is on TRAIN-distribution windows (2022-01,
the data the TTP was trained on), evaluation on RP9's week.

**Selection rule (fixed in the script before any result).** An arm is feasible iff: F1 paired mean(arm - r11c) QoE >=
-budget and the one-sided 95% lower bound of (arm - TTP-MPC) QoE > 0; F2 for rebuffer time, stalled share and stall count the
one-sided 95% upper bound of mean(arm - r11c) is at most 25% of r11c's gap to the nearest pool comparator; F3 P.1203 mean
change >= -0.01. Among the feasible arms the two with the largest mean-SSIM gain (lower bound > 0) go on; none -> r11c stays.

**Browser pilot (where the real player is touched).** Needed because the fix changes which rungs are fetched, and the
trigger is calibrated on r11c's. After the sweep, for the selected arm A (bounded needs the hook of 4.2):
`cd /home/user/fc-abr/abr_v2 && python ../realplayer14/pilot14.py --windows
/home/user/fc-abr-r14/pipeline/r14/results_ssim_bounded/browser_windows.json --tag r14_ssimb --lanes 8 --ml r11c --ml2 <A> --slots bba,robustmpc,fugu`
(200 RP9-week windows: the 160 hardest by capacity + every 75th, from `exp_ssim_bounded.py --emit-browser-windows`; 5 slots, ~1000
sessions, about 8-9 h on one 8-lane machine at the rate planner-3 quotes; **not run**). Analysis fixed now: paired clustered
differences ml2 - ml for mean SSIM, bitrate, P.1203, rebuffer time, stalled share, abandons per session, and the shift of ml2-BBA
mean SSIM relative to the simulator's (`rp13risk_gap_v5.py` style). Parity first: 30 windows, decider vs `r13.play_one` give identical rungs for the ml2 arm.

## 5. Results so far (what was actually run today)

### 5.1 Parity and plumbing (real)

`delta = 0` (level and variation weight 12) reproduces r11c exactly, and `delta = inf` reproduces the repository's `rcabr13`
(through `specs13.build`): max |diff| = 0.00e+00 over 12 metrics x 5 windows, both tests; `fast_windows == puffer6.load`.

### 5.2 Dry run (5 development windows, reduced grid, seed 0; plumbing and timing only, no statistical meaning)

`cd /home/user/fc-abr/abr_v2 && python /home/user/fc-abr-r14/pipeline/r14/exp_ssim_bounded.py --dry` (1 min 57 s on 4 workers; full
output in `results_ssim_bounded/dry.out`, rows in `results_ssim_bounded/dry/`):

```
[windows] selection trainsel: 5 windows [17, 26, 99, 525, 737]...; evaluation rp9: 5
[loader] fast_windows == puffer6.load on window 17: True
[parity] d0 vs ctrl: max |diff| over 12 metrics x 5 windows = 0.00e+00  OK
[parity] dinf vs r13: max |diff| over 12 metrics x 5 windows = 0.00e+00  OK
[frontier trainsel] 5 windows, seeds [0]; linear QoE vs SSIM-QoE (Pareto: * = non-dominated in (QoE, SSIM-QoE), + in (QoE, SSIM dB))
  arm           ws  wv delta |      QoE     dQoE  vsTTP lo | SSIM-QoE  SSIM dB  var dB  P.1203  rebuf s  stalled | bind% chg%
  ctrl           0   0     - |   9.5826  +0.0000   -0.5020 |  18.3903  20.2343  1.8824  3.7654   0.0000   0.0000 |     -    -
  u_s4           4   0   inf |   9.5013  -0.0812   -0.4318 |  18.3705  20.3090  1.9788  3.7388   0.0000   0.0000 |     -    -+
  u_b4           4   4   inf |   9.5042  -0.0784   -0.3992 |  18.5202  20.2518  1.7678  3.7198   0.0000   0.0000 |     -    -  *
  u_b12         12  12   inf |   8.5552  -1.0273   -1.2918 |  18.6596  20.1506  1.5221  3.4017   0.0000   0.0000 |     -    -  *
  b_b12_d1      12  12   1.0 |   9.5842  +0.0016   -0.4841 |  18.4263  20.2628  1.8747  3.7719   0.0000   0.0000 |  15.3  5.5  *+
  b_s8_d2        8   0   2.0 |   9.5544  -0.0282   -0.3714 |  18.3965  20.2940  1.9370  3.7711   0.0000   0.0000 |   3.8  6.0+
  ref fugu             |   2.8781  -6.7044           |  18.5139  19.8470  1.1745  2.5128   0.4473   0.4000
  ref bba              |   7.0093  -2.5733           |  18.3420  20.3834  1.8060  3.5995   0.6673   0.2000
  ref mpc              |   8.5344  -1.0482           |  18.3951  20.1578  1.7994  3.8323   0.0000   0.0000
  ref robustmpc        |   7.5968  -1.9857           |  18.2913  19.9459  1.6891  3.7119   0.0000   0.0000
  ref bola             |   7.5626  -2.0200           |  18.1975  19.8479  1.6848  3.5142   0.0000   0.0000
  ref pensieve_puffer  |   8.2298  -1.3528           |  17.8295  19.8774  1.7929  3.4783   0.7142   0.2000
  ref ttp_mpc          |   9.3348  -0.2478           |  18.4718  20.2841  1.8501  3.7658   0.0000   0.0000
[select] QoE budget 0.1239 (half of r11c's lead +0.2478 over TTP-MPC); stall gaps to the nearest pool comparator: rebuffer_s +0.0000, stalled +0.0000, stall_count +0.0000
  u_s4         F1 1 F2 1 F3 0  dQoE -0.0812  vsTTP lo -0.4318  dSSIM dB +0.0747 (lo +0.0180)
  u_b4         F1 1 F2 1 F3 0  dQoE -0.0784  vsTTP lo -0.3992  dSSIM dB +0.0176 (lo +0.0018)
  u_b12        F1 0 F2 1 F3 0  dQoE -1.0273  vsTTP lo -1.2918  dSSIM dB -0.0837 (lo -0.1441)
  b_b12_d1     F1 1 F2 1 F3 1  dQoE +0.0016  vsTTP lo -0.4841  dSSIM dB +0.0285 (lo +0.0075)
  b_s8_d2      F1 1 F2 1 F3 1  dQoE -0.0282  vsTTP lo -0.3714  dSSIM dB +0.0597 (lo +0.0238)
[select] feasible ['b_s8_d2', 'b_b12_d1']; selected ['b_s8_d2', 'b_b12_d1'] -> select
[score rp9] r11c (ctrl) vs pool + TTP-MPC: 192 of 420 tests
[score rp9] b_s8_d2: 183 of 420 tests; lost vs r11c: [('mean', 'mpc', 'p1203'), ('mean', 'ttp_mpc', 'p1203'), ('s0', 'pensieve_puffer', 'ssim_db'), ('s0', 'ttp_mpc', 'qoe_lin'), ('s0', 'ttp_mpc', 'p12
[score rp9] b_b12_d1: 196 of 420 tests; lost vs r11c: [('s0', 'mpc', 'p1203'), ('s0', 'ttp_mpc', 'p1203')]; dz(SSIM NI vs BBA) +0.42; QoE vs TTP-MPC +0.9283 p 0.012 -> REJECT
[verdict] accepted: none; r11c stays the candidate

real	1m56.786s
user	2m38.193s
sys	0m24.275s
```

(The 5 windows are spread over the hardest 3-40% of `trainsel` (positions 17, 26, 99, 525, 737) and of `rp9` by mean capacity; the last lines show the confirm and
score path running on 5 windows, where "tests lost" is noise. The selection printed there is exercised on 5 windows only.)

### 5.3 Pilot (20 hard development windows, full grid, seeds 0,1; indicative only)

`python .../exp_ssim_bounded.py --pilot` (20 windows spread over the hardest 3-40% by capacity of `trainsel`, then 20 of `rp9`;
rows in `results_ssim_bounded/pilot20/`; output of the first run in `pilot20.out`, of the resumed run that added the `u_v4` arm in
`pilot20_rerun.out`, whose frontier is shown; the shared arms reproduce to the digit). Frontier on the selection windows
(QoE = linear QoE; `dQoE` against r11c; `vsTTP lo` the 90% lower bound of QoE minus TTP-MPC; `bind%` share of decisions where
the bound overruled the unbounded SSIM choice, `chg%` where the SSIM term changed r11c's choice; `*`/`+` Pareto in
(QoE, SSIM-QoE) / (QoE, SSIM dB)):

```
[frontier trainsel] 20 windows, seeds [0, 1]; linear QoE vs SSIM-QoE (Pareto: * = non-dominated in (QoE, SSIM-QoE), + in (QoE, SSIM dB))
  arm           ws  wv delta |      QoE     dQoE  vsTTP lo | SSIM-QoE  SSIM dB  var dB  P.1203  rebuf s  stalled | bind% chg%
  ctrl           0   0     - |  10.0217  +0.0000   -0.0618 |  18.2561  20.2713  2.0572  3.9190   0.0000   0.0000 |     -    -
  u_s1           1   0   inf |   9.9863  -0.0354   -0.0899 |  18.2720  20.3248  2.0956  3.9402   0.0000   0.0000 |     -    -
  u_s2           2   0   inf |   9.9921  -0.0296   -0.0956 |  18.2420  20.3243  2.1257  3.9298   0.0000   0.0000 |     -    -
  u_s4           4   0   inf |   9.9776  -0.0441   -0.1378 |  18.1959  20.3205  2.1689  3.9008   0.0000   0.0000 |     -    -
  u_s8           8   0   inf |  10.0237  +0.0020   -0.1014 |  18.2160  20.3508  2.1792  3.8777   0.0000   0.0000 |     -    -
  u_s16         16   0   inf |   9.8153  -0.2065   -0.3653 |  18.1414  20.3733  2.2416  3.7895   0.0884   0.0250 |     -    -
  u_v1           0   1   inf |  10.0222  +0.0005   -0.0841 |  18.3330  20.2639  1.9711  3.9241   0.0000   0.0000 |     -    -  *
  u_v2           0   2   inf |   9.8728  -0.1489   -0.2766 |  18.3167  20.1157  1.8364  3.8626   0.0000   0.0000 |     -    -
  u_v4           0   4   inf |   8.7536  -1.2681   -1.4775 |  17.7397  19.1661  1.4562  3.5191   0.0000   0.0000 |     -    -
  u_b2           2   2   inf |   9.9324  -0.0893   -0.1935 |  18.3170  20.2698  1.9935  3.9194   0.0000   0.0000 |     -    -
  u_b4           4   4   inf |   9.8479  -0.1738   -0.3072 |  18.3486  20.2855  1.9036  3.8702   0.1767   0.0500 |     -    -  *
  u_b8           8   8   inf |   9.2153  -0.8064   -0.9808 |  18.4167  20.1882  1.7348  3.7115   0.1767   0.0500 |     -    -  *
  u_b12         12  12   inf |   8.8794  -1.1423   -1.3141 |  18.4116  20.1397  1.6905  3.6360   0.1767   0.0500 |     -    -
  b_b12_d0.5    12  12   0.5 |   9.9767  -0.0450   -0.1425 |  18.2459  20.2687  2.0650  3.9262   0.0000   0.0000 |  18.7  3.1
  b_b12_d1      12  12   1.0 |   9.9572  -0.0645   -0.1640 |  18.2453  20.2661  2.0629  3.9136   0.0000   0.0000 |  17.0  6.0
  b_b12_d2      12  12   2.0 |   9.9233  -0.0984   -0.2208 |  18.2485  20.2595  2.0530  3.9402   0.0000   0.0000 |  15.1  8.4
  b_s8_d0.5      8   0   0.5 |   9.9797  -0.0420   -0.1258 |  18.2728  20.3009  2.0704  3.9412   0.0000   0.0000 |   7.8  2.9
  b_s8_d1        8   0   1.0 |   9.9831  -0.0386   -0.1166 |  18.2741  20.3166  2.0851  3.9406   0.0000   0.0000 |   6.0  4.9
  b_s8_d2        8   0   2.0 |  10.0235  +0.0018   -0.0875 |  18.2714  20.3364  2.1080  3.9463   0.0000   0.0000 |   4.1  6.6
  b_s8_d4        8   0   4.0 |  10.0425  +0.0208   -0.0898 |  18.2948  20.3662  2.1145  3.9257   0.0000   0.0000 |   2.4  7.7  *+
  b_s16_d1      16   0   1.0 |   9.9793  -0.0424   -0.1211 |  18.2835  20.3243  2.0833  3.9333   0.0000   0.0000 |  10.8  5.5
  b_s16_d2      16   0   2.0 |   9.9904  -0.0313   -0.1541 |  18.2346  20.3386  2.1110  3.9209   0.0884   0.0250 |   9.2  7.2
  b_s16_d4      16   0   4.0 |   9.9832  -0.0385   -0.1970 |  18.2179  20.3738  2.1272  3.8837   0.1767   0.0500 |   6.6  9.9+
  ref fugu             |   3.0105  -7.0112           |  18.5705  19.9231  1.1662  2.4545   0.5149   0.3000
  ref bba              |   7.2965  -2.7252           |  18.4399  20.4564  1.9392  3.7492   0.2863   0.1500
  ref mpc              |   9.4135  -0.6082           |  18.3234  20.2173  1.8699  3.8228   0.1523   0.1000
  ref robustmpc        |   8.0770  -1.9447           |  18.0173  19.6757  1.6930  3.7027   0.0000   0.0000
  ref bola             |   8.1186  -1.9031           |  18.1530  19.8570  1.7395  3.7108   0.0000   0.0000
  ref pensieve_puffer  |   9.1031  -0.9186           |  17.9233  20.0454  1.7947  3.5887   0.8918   0.2000
  ref ttp_mpc          |   9.9688  -0.0529           |  18.4346  20.3737  1.9467  3.9280   0.0788   0.1500
```

Reading, with the sample size in mind (20 windows, 2 seeds; the paired SE of the mean-SSIM difference is about 0.02 dB):

* **Level-only SSIM term raises mean SSIM** (+0.05 to +0.10 dB for weights 1-16) at QoE -0.03 to +0.00 up to weight 8; at 16 it
  costs 0.2 QoE and produces the pilot's only stall. It is a risk-appetite knob, which is why F2 exists.
* **The variation term is the SSIM-QoE term and it is not free**: `u_v1` is neutral, `u_v2` costs 0.15 QoE and 0.16 dB, `u_b8`
  gives the highest SSIM-QoE of the unbounded arms (18.42) at QoE -0.81 and SSIM -0.08 dB. SSIM-QoE vs Fugu (18.57 on these
  windows) and BBA (18.44) is not reached at any QoE that stays within the budget: the audit's "objective conflict" holds here too.
* **Bounding works as designed**: `b_s8_d4` (delta 4) +0.095 dB at QoE +0.021 and `b_s8_d2` +0.065 dB at +0.002 sit on the (QoE, SSIM dB)
  Pareto front; tightening delta moves toward r11c (`b_s8_d0.5`: +0.030 dB), loosening toward the unbounded arm (`b_s16_d4`
  re-creates the stall). The bound binds on 2-19% of decisions; the SSIM term changes the choice on 3-10%.
* **Secondary SSIM variation gets worse** with the level term (2.108 for `b_s8_d2` against 2.057 for r11c; lower is better):
  more rung changes follow from taking higher rungs. It is reported, not decisive (R13_DESIGN.md:115-127).
* The selection rule picks `b_s8_d2` (only arm passing F1-F3 with a SSIM lower bound > 0) on these 20 windows; the confirm path
  run on 20 hard `rp9` windows x 5 seeds gives for `b_s8_d2`: 227 of 420 tests, r11c 227 of 420, one per-seed P.1203 test vs MPC lost
  (seed 4), mean-SSIM z-gain vs BBA +1.85, QoE vs TTP-MPC +0.044 (p 0.29, which r11c itself would not pass on 20 windows) -> the script
  prints REJECT, correctly: no acceptance can be read from 20 windows. This is a smoke test of the scoring path, not evidence.

## 6. Expected effect on each primary test (direction and rough size, with the reasoning; not measured on full data)

Primary list (`claim13.py`): superiority on linear QoE, rebuffer time, rebuffer ratio, stall count, longest stall, stalled share,
P.1203; non-inferiority on startup, bitrate, mean SSIM; 10 tests x 6 comparators (+ TTP-MPC if registered, fairness-4).

| test | expected change for a bounded level arm (`b_s8_d2`-like) | reasoning |
|---|---|---|
| linear QoE vs MPC/RobustMPC/BOLA/Pensieve | none to -0.03 | margins +0.32 / +0.92 / +0.76 / +0.45 (section 3); the arm spends at most the budget 0.035 by selection |
| linear QoE vs TTP-MPC | +0.070 -> +0.035 .. +0.07 | the only close comparator; the bound is F1; weakest superiority margin in QoE |
| rebuffer time / ratio / count / longest / stalled vs RobustMPC, BOLA | 0 to slightly worse | a level term adds risk appetite (pilot: weight 16 stalls). The thin margins are 0.018-0.019 s of rebuffer time (section 3); F2 allows at most 25% of it (0.0045 s) |
| P.1203 vs BBA/Fugu | unknown, sign not established | pilot: +0.027 (n.s.) for `b_s8_d2`, -0.002 on the rp9 smoke; the browser channel (more abandons, rp13risk-1) is the risk (7) |
| startup (NI) | none | startup always plays the lowest rung (ML, TTP-MPC, MPC, RobustMPC and BOLA all show 0.3183 s on RP9's week in the committed rows) |
| bitrate (NI) | slightly up | higher rungs preferred |
| **mean SSIM vs BBA (NI, the weakest)** | **+0.03 .. +0.08 dB on hard windows; week-average smaller, not measured** | pilot +0.065 dB at 20 hard windows; windows with spare capacity are all top rung and cannot change. Audit's P(pass) 0.80 implies sigma 0.050 (`(0.2-0.1575)/z(0.803)`, my derivation from `audit_rp13risk.md:162`); with a surviving gain g: +0.02 dB -> 0.90, +0.04 -> 0.95, +0.06 -> 0.98 |
| SSIM-QoE (secondary) | +0.00 .. +0.04 (Fugu's not reachable) | pilot: `b_s8_d4` 18.29 vs r11c 18.26; Fugu 18.57, BBA 18.44 |
| SSIM variation (secondary) | slightly worse (+0.05 dB) | pilot, above |

## 7. Acceptance rule (audit brief section 4) as implemented in `accept`

On the evaluation split (`rp9`, 5 seeds, 7 comparators): (A1) no test r11c passes (mean unit or any seed) is failed by the arm;
(A2) QoE vs TTP-MPC passes; (A3) the weakest margins improve: the mean-SSIM NI margin vs BBA gains >= 0.5 se in z and none of
r11c's five weakest mean-unit tests (by z) loses more than 0.5 se. If no arm passes, r11c stays and the .md is updated with the
frontier and the reason. Dry and pilot runs are not evidence for acceptance (the script says REJECT at n = 5 and 20).

## 8. Risks

1. **Browser trigger coupling (largest).** More high-rung downloads under uncertainty -> more triggers fire; the trigger was tuned
   on r11c's decisions (threshold x1.5, `p11_specs/cand_r11c.json`) and r10b's browser abandonments were ~90% false alarms (the R11 finding; r11c cut false alarms 326 -> 258, `cand_r11c.json` "why", not to zero); the term can enlarge exactly the loss behind rp13risk-1 (P.1203 vs BBA, P(pass) 0.64). Mitigation: F3 in the simulator
   cannot see it; only 4.3's browser pilot can. Do not adopt without it.
2. **New candidate = new evidence chain** (leakage-6, section 0.4): every look must be rerun for the combined R14 candidate.
3. **Selection effects.** 21 arms on 1000 windows of TRAIN-distribution data; winner's curse is countered by the separate evaluation
   split (RP9's week), and by the freeze: delta and weights are fixed before the draw.
4. **Table dependence (metrics-3).** A gain in mean SSIM is a gain on a table the planner reads for future segments; Fugu and BBA read
   it too, but a real manifest would need per-segment SSIM (Puffer's does).
5. **Two DPs per decision**: 1.57 s vs 0.91 s per session (this machine, pilot timing), irrelevant against a 4 s segment.
6. **Small effect**: if the full run shows week-average gains below ~0.02 dB, the fix does not change P(pass) materially and should be dropped.
7. Statistical power of the pilot is nil for stalls (0 vs 0 on most arms); stall effects are decided by the full run only.

## 9. What is real and what is a stub

Real: `ssimb_core` (class, `upgrade`, `build`, `from_name`, `fast_windows`); every stage of `exp_ssim_bounded.py` including the
baseline from repository rows, parity, play, frontier, selection, scoring with `claim13.sim_target` and the acceptance rule; the dry (5
windows) and pilot (20 windows) runs. Not done: the full sweep and confirmation (about 8.5 h, detached command below); the browser hook
and pilot; `dev6`/`devcheck` (windows not on this machine); any SSIM-aware change to the trigger (the trigger is r11c's, unchanged);
no model was trained (no new weights). Nothing here read a sealed week or a forbidden file: windows come from `windows6_rp9.npz` and
`windows6_train6.npz` (positions 8000-8999) only, rows from `p11_runs/t15_rp9` and `p10_runs/comps_f0.5`.

## 10. Commands

```
# plumbing check (works now, ~2 min)
cd /home/user/fc-abr/abr_v2 && python /home/user/fc-abr-r14/pipeline/r14/exp_ssim_bounded.py --dry
# estimate + detached launch command
python /home/user/fc-abr-r14/pipeline/r14/exp_ssim_bounded.py --full
# the detached command that --full prints (resumable: run it again to continue):
cd /home/user/fc-abr/abr_v2 && nohup setsid python /home/user/fc-abr-r14/pipeline/r14/exp_ssim_bounded.py --full --go --workers 4 --n-sel 1000 --n-eval 3000 > /home/user/fc-abr-r14/pipeline/r14/results_ssim_bounded/full.log 2>&1 &
```
Runtime: 4.0 h selection + 4.5 h confirmation (about 8.5 h total on 4 workers). Rows: `results_ssim_bounded/full/<split>/<arm>.jsonl`; outputs `frontier_trainsel.{json,csv}`, `selection.json`,
`verdict.json`; the log `results_ssim_bounded/full.log`.
