# Fix candidate: comparator hardening (Fugu with its SSIM objective AND Fugu-linear; TTP-MPC; "comparator + ML trigger" arms)

Task owner: R14 audit, section 4 candidate "comparator hardening: Fugu with its real SSIM objective AND a Fugu-linear variant as a
disclosed extra arm". Files (all new, all under `pipeline/r14/`): `comparator14.py` (model code), `exp_comparator_hardening.py`
(experiment), `test_comparator14.py` (7 tests, pass), `results_comparator_hardening/` (rows, `dry.out`, `pilot.out`,
`full_estimate.out`). No locked file was edited: after every run `python /home/user/fc-abr/pipeline/lock_r13.py check` printed
`R13.lock OK` and `git -C /home/user/fc-abr status --short` was empty (checked again after the pilot).

## 0. Verdict

**Status: implemented, parity-tested, run on 5 (dry) and 20 (pilot) development windows and on the 3000-window RP9-week rows that
are already in the repository. Viable as a protocol fix: yes. Accepted as an improvement of the ML: no, and it cannot be one**, because
this fix changes the comparators, not the candidate: it can only make the registered claim harder or more honest, never easier.
`viable: true` therefore means "implementable, and recommended for PREREG_R14 as a design change", not "improves a margin".
What the evidence says:

1. **The close linear-QoE competitor is TTP-MPC, not Fugu-linear.** Re-derived from the committed RP9-week rows (3000 windows, v5,
   section 3): ML minus TTP-MPC is QoE +0.0697, rebuffer time +0.086 s, stalled share +0.035, all p 0.0001, but **P.1203 +0.0039,
   p 0.062**: against TTP-MPC the ML ties on P.1203 in the simulator. Registering TTP-MPC as a *primary* comparator with the current
   10-test list therefore adds a test the ML is expected to miss or pass by luck (rough P(pass) 0.4-0.6 in the simulator by a normal
   approximation, lower with any browser shift). This is the single most important number of this document. RP10 (browser, r11c)
   passed against TTP-MPC on the old test list (QoE +0.068, `PARTB8_REPORT.md:1064`), but that list had no P.1203 test.
2. **Fugu-linear is not a threat, it is a second strawman of a different kind.** Fugu's planner on the linear QoE with Fugu's own TTP
   plays the top rungs, the TTP under-predicts their transmission time by 25-30% (section 5.3, consistent with the audit's probe), and it stalls: on 20 hard
   windows rebuffer 3.03 s vs 0.00 s for the ML, 4.9 abandonments per session, QoE 11.67 vs 13.36. A per-size-bin bias correction
   (`fugulin_bc`) does little for the stalls (pilot 3.03 s -> 2.96 s, abandonments 4.9 -> 1.85 per session; 4.41 s -> 2.43 s in the 5-window dry run). It belongs in the paper as the *objective-conflict* control
   (Fugu loses linear QoE because it optimises SSIM, and when it is given the linear objective it loses because its predictor is
   miscalibrated for this ladder), not as evidence that the pool got harder.
3. **Giving each comparator the ML's trigger removes most of the stall gap and leaves a planner lead that is small against TTP-MPC.**
   Pilot (20 hard windows, 2 trigger seeds, indicative): ML minus TTP-MPC+trigger QoE +0.086 (p 0.08), P.1203 +0.062 (p 0.009); ML
   minus RobustMPC+trigger QoE +1.52. This is the asymmetry of fairness-5 in numbers; it is consistent with PREREG9's ablation
   (not a reproduction: different candidate, physics, pool and metrics), and the full run measures it on 2500 windows.
4. **Send-time BBA/BOLA (fairness-6) makes BBA weaker, not stronger**: BBA on the 11 s send-time buffer never reaches its 12 s upper
   reservoir (QoE 8.76 vs 11.03, bitrate 9.3 vs 13.0 Mb/s in the pilot) and does not relieve the ML's weakest test (P.1203: ML +0.019,
   p 0.08 vs +0.005, p 0.35 against decision-time BBA). **Recommendation: keep the decision-time BBA as the primary comparator** (it is the
   stricter one for linear QoE, bitrate and mean SSIM) and report the send-time BBA as the Puffer-faithful disclosed arm. A comparator
   change that makes the pool easier must never replace the harder arm.
5. **Stall-conservative settings (fairness-1) are the new weakest tests.** Not re-measured on r11c yet (the full run does it); the
   audit's dev6/v4 numbers (stall count p 0.15, stalled share p 0.17 vs RobustMPC h8) are quoted, not re-derived here. In the 20-window
   pilot RobustMPC h8 has zero stalls like every other low-stall comparator, so no stall test can be resolved on 20 windows.

Recommendation for PREREG_R14 (section 9 has the text): register TTP-MPC (frozen since PREREG9) and Fugu-linear as comparators; register
each planning comparator at two frozen settings (QoE-max and the stall-conservative one) and require the ML to beat both or state
Pareto dominance; state the P.1203 test against TTP-MPC as what the data support (a tie), decided now, from development data, before R14's
draw; register "comparator + ML trigger" and "ML planner + A1" as descriptive secondary arms; add "as they run in dash.js's player"
to the title.

## 1. Problem and finding ids

| id | how this fix touches it | status |
|---|---|---|
| fairness-4 | TTP-MPC as an `ttpmpc_a1` arm and Fugu-linear (`fugulin`, `fugulin_mu32`, `fugulin_bc`) in the same run, scored with claim13's 10 tests; the TTP-MPC margin table (section 3) | addressed (simulator); browser plan in section 4.3 |
| fairness-5 | `pool_trig_<c>_s<k>`, `ttpmpc_trig_s<k>`, `fugulin_trig_s<k>`, `robustmpc_h8_trig_s<k>` (each comparator given r11c seed k's learned11 trigger), `planner_a1_s<k>` (ML planner + A1); `build14`/`from_name("trig14:<c>:s<k>")` is the name a `MeasuredSession`/`control.py` variant resolves | addressed (simulator); the browser variant is specified, not written |
| fairness-1 | `mpc_h8` (mpc8 h8 mu24 lowest), `robustmpc_h8` (robustmpc8 h8 mu16 own), `bola_bt12` next to the frozen settings; "ML must beat both" is rule R3 | addressed for r11c on RP9's week; `tune14.py` (the grid replay that justifies the picks by a stated rule) is NOT written |
| fairness-3 | `fugu_bc`/`fugulin_bc`: the disclosed per-size-bin bias-corrected Fugu arm, fitted on RP9 positions 0-499 and scored on 500-2999, with the probe's ratio table as rule R4 | partly: the bias-corrected arm only; no retrained TTP, no browser fit |
| fairness-6 | `bba_send`, `bola_send` (`SendBuffer` wrapper) as disclosed arms; decision recorded in section 0 point 4 | addressed (simulator); browser pilot specified |
| fairness-10 | `fugu_own` (startup "own") next to `pool_fugu` ("lowest") on the full eval slice (2500 windows, not 30-60) | addressed in the full run |
| fairness-2 (dash.js rule), fairness-7, fairness-8, fairness-9 | not touched: the dash.js abandonment rule is a different module; every arm here runs rule A1 (comparators) as today, so all comparator numbers here inherit fairness-2 | not addressed |
| planner-1 | the same arms give the planner/trigger decomposition for r11c, v5, the new pool (`planner_a1` vs `ttpmpc_trig` vs `full_ml`); `planner_ablation.py` is the more complete tool for it and this experiment reuses its builders | partly, overlaps task 6 |
| rp13risk-2 | the run regenerates rows for r11c, the pool and TTP-MPC on development windows with the SSIM and P.1203 metrics, which the committed record lacks | partly |
| statistics-4 | the score prints the NI tests next to the superiority tests per comparator | partly |

## 2. What is there today (evidence)

* The pool: `pipeline/specs13.py:21` `POOL = ("fugu", "bba", *KEEP8)` with `KEEP8 = ("mpc", "robustmpc", "bola", "pensieve_puffer")`
  (`:20`); TTP-MPC is dropped on purpose: `R13_DESIGN.md:14` "**TTP-MPC and TTP-MPC6 leave the pool**: they were stand-ins for Fugu".
* Fugu's objective is hard-wired: `abr_v2/src/abr/policy/fugu13.py:44-45` `REBUFFER_COEFF = 20.0`, `SSIM_DIFF_COEFF = 1.0`, used in the DP at
  `:257` `cont = np.einsum("gs,bsg->bg", prob[i], v[nxt] - REBUFFER_COEFF * real_reb[:, :, None])`, `:261` and `:265`; the quality term is the
  SSIM table (`FuguPolicy.__init__`, `ssim_db_table`). The linear QoE the study scores is `pipeline/metrics3.py:16-21`
  `_qoe(q, rebuf, startup, mu)`: `sum(q)/n - (mu*sum(rebuf) + mu*startup)/n - smooth`, `mu = 16` (`metrics3.py:35`), `smooth = sum|dq|/n`.
  So "Fugu-linear" is the same DP with quality = nominal Mb/s, rebuffer price 16, switching price 1: exactly the per-chunk terms of the metric.
* BBA decides on the decision-time buffer: `fugu13.py:287` `buf = min(max(state.buffer_s, 0.0), cap)` with `cap = MAX_BUFFER_S = 15`; the planners
  are corrected to `min(buffer, cap - segment)` at `fugu13.py:234` `if self.a1_start and REAL_TIME_PLAYBACK and state.playing`.
* Comparator settings were chosen by pooled linear QoE: `pipeline/tune8.py:76-81` `pooled = {k: float(np.mean([r["m"][k]["qoe_lin"] ...`,
  `best = max(..., key=lambda k: pooled[k])`; the frozen values `p8_runs/comparators8.json` are mpc h3 mu32 lowest, robustmpc h3 mu16 lowest,
  bola bt6 lowest, TTP-MPC h5 mu16 lowest (re-read in this session). The grid is `tune8.py:grid()`: horizons 3/5/8, mu 16/24/32, startup lowest/own, BOLA
  targets 6-15 s.
* The browser resolves comparators by name: `realplayer13/control.py:42` `COMPARATORS = ("fugu", "bba", "mpc", "robustmpc", "bola", "pensieve_puffer")`,
  `:58` `_spec(name)`, `:68-71` `make_policy` -> `specs13.build(_spec(name))`; Fugu's TCP_INFO is bound through `specs13.needs_tcp` (an `isinstance(...,
  FuguPolicy)` test), which a subclass satisfies. The comparators play rule A1 in the page; only specs with an `abandon` key get the ML's rule
  (`control.py:make_abandon`).
* The only trigger ablation is PREREG9's (see the brief, section 2, and finding planner-1); no trigger arm exists for v5, r11c, Fugu or BBA.

## 3. Baseline re-derived: the margins the ML has over the old pool today

`/tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/comparator/margins_rp9.py` (run from `abr_v2`; ML = r11c 5-seed mean,
`p11_runs/t15_rp9/rp9.jsonl`; comparators `p10_runs/comps_f0.5/rp9_0_3000.jsonl`; RP9's week, physics v5 fill 0.5, 3000 windows, 2309 recording
clusters; `common.clustered_bootstrap`, one-sided, 10,000 resamples, seed 13050; positive favours the ML; p is the one-sided bootstrap p):

```
                 QoE                 rebuffer s          stall count         stalled share        P.1203              bitrate Mb/s
ttp_mpc          +0.0697 p0.0001     +0.0859 p0.0001     +0.0477 p0.0001     +0.0353 p0.0001     +0.0039 p0.0623     -0.0073 (NI, 2% margin = 0.27)
ttp_mpc6         +0.0745 p0.0001     +0.0649 p0.0001     +0.0257 p0.0001     +0.0199 p0.0001     -0.0003 p0.5490     +0.0063
mpc              +0.3188 p0.0001     +0.1103 p0.0001     +0.1007 p0.0001     +0.0516 p0.0001     +0.0275 p0.0001     +0.2567
robustmpc        +0.9151 p0.0001     +0.0179 p0.0002     +0.0107 p0.0001     +0.0103 p0.0001     +0.0940 p0.0001     +0.9622
bola             +0.7592 p0.0001     +0.0187 p0.0001     +0.0071 p0.0001     +0.0059 p0.0001     +0.0597 p0.0001     +0.7878
pensieve_puffer  +0.4532 p0.0001     +0.2568 p0.0001     +0.2551 p0.0001     +0.0476 p0.0001     +0.0752 p0.0001     +0.2605
```

(ML means: QoE 13.696, rebuffer 0.0233 s, stalled 0.74%; TTP-MPC 13.626, 0.109 s, 4.27%.) Two facts follow. (a) The TTP-MPC QoE lead is +0.0697 with a
bootstrap 90% interval about +-0.0143 (SE about 0.009); the browser value in RP10 was +0.068 (`PARTB8_REPORT.md:1064` "ML minus TTP-MPC +0.068 (p
0.0001)"), the same size, so for r11c the simulator margin transferred; RP9's +0.013 was r10b, whose false alarms R11 fixed. (b) The P.1203 lead over
TTP-MPC is +0.0039 (SE 0.0025-0.0031), z about 1.3-1.5: a coin flip even before any browser loss; vs TTP-MPC6 it is negative. The finding
fairness-4 said the primary QoE test "became an order of magnitude easier"; this table confirms it for QoE (+0.07 vs +0.32 to +0.92 for the nearest
R13 comparator MPC) and shows the cost is on P.1203, not QoE.

## 4. The change

### 4.1 New modules (nothing locked is edited)

* `comparator14.FuguObjective(FuguPolicy)`: Fugu with the DP's objective as a parameter. `objective="ssim"` (rebuffer price 20, switching 1, SSIM
  dB) is Fugu as `fugu13` runs it; `objective="linear"` replaces the quality table by the nominal bitrate in Mb/s (`[[kbps/1000]*n_seg ...]`,
  the metric's own quality term), rebuffer price `mu` (default 16, the metric's), switching price `sw = 1`. The planning buffer, the 62-input TTP
  layout, the bans and the TCP source binding are the parent's; only `plan` (to insert the optional bias stretch and the recording) and `_dp` (to
  take `mu`/`sw`) are copied, line for line. Optional `bias`: per-size-bin correction of the TTP's time distribution, mean-preserving
  re-binning (`stretch(p, c, shift_s)`): multiplicative where the bin's mean predicted time is at least 0.8 s (large chunks, the audit's 20-25%), additive below
  it (small chunks, whose time is the round trip). Optional `record`: pairs (size, raw TTP-predicted mean, actual time, corrected predicted mean)
  of chunks decided and delivered (abandoned refetches skipped), the audit's probe made a by-product of every run.
* `comparator14.fit_bias(pairs)`: the table (bins `<1000, 1000-2200, 2200-3000, 3000-4000, >4000` packets, the audit's); a bin with fewer than 30
  chunks is left alone; stretch clipped to [0.8, 1.6], shift to [0, 1] s.
* `comparator14.SendBuffer`: wraps any policy; while playing, the decision buffer is `min(buffer, cap - segment)` = 10.996 s (fairness-6).
* `comparator14.build14(spec)` / `from_name(name)`: specs `{"kind": "fugu14", ...}`, `{"kind": "sendbuf", "inner": spec}`; a `fugu14` spec carrying the
  trigger keys of `planner_ablation.with_trigger` becomes a `Tracked13` policy with `fetch_learned11` (the construction `planner_ablation.build` uses
  for `fugu13`/`bba13`); everything else delegates to `planner_ablation.build` (-> `specs13.build` -> `r11.build`), which already attaches the trigger to
  PREREG9's comparators (it wraps them in `r9.Tracked`, so the learned rule can read `_hist`). Names: `fugulin`, `fugu_bc`, ..., `trig14:<label>:s<k>`.

### 4.2 How it plugs into the existing runners

* Simulator: every arm is played by `r13.play_one` (physics v5 fill 0.5 through `physics5.penalized`, rule A1 unless the policy has a `fetch_rule`,
  metrics4 + metrics13 SSIM + P.1203, Fugu on `SimTCP`), the function `r13.py play` uses, so rows have the repository's format and
  `claim13.sim_target` scores them unchanged. `r13.py` itself cannot play the new arms (its `specs13.build` has no `fugu14`), hence the new runner.
  The ML arms are `cand13.specs("r11c")` seeds; the pool is `specs13.pool()`; TTP-MPC is `specs8.comparators()["ttp_mpc"]`.
* Windows: `windows6_rp9.npz` read once per worker (`fast_windows`; `r9.windows` took 121 s to load 2500 windows in this session, and `ssimb_core.fast_windows`'s note attributes it to per-element
  cache reads). Development split only. `dev6` and `devcheck` caches are **not on this machine** (`r9.windows("dev6", [0])` -> `FileNotFoundError`;
  `ls datasets/puffer | grep -i "dev6\|devcheck"` is empty), so the evidence is RP9's week; the script is split-agnostic once `puffer6.py build dev6` exists.
* Browser (where the fix touches the real player; specified, not written, it belongs to `realplayer14`, task planner-3): `control._spec(name)` returns
  `comparator14.from_name(name)` for the new labels and `make_policy` calls `build14` (the decider is a separate process, so the module must be
  importable there: `sys.path` as `control.py` sets it). Fugu-linear needs nothing else (RealTCP binds through `specs13.needs_tcp`, a subclass
  passes); `trig14:*` needs `make_abandon` to return `Learned11` bound to the `Tracked13` policy (its `_hist`), plus the 30-window parity test of
  `Learned11` against `fetch_learned11` for comparator+trigger sessions that planner-3 specifies; `bba_send` needs only `SendBuffer`.

### 4.3 Evidence plan on development data

**Simulator, `exp_comparator_hardening.py --full --go` (about 5 h on 4 workers, resumable by (arm, window)).**

| stage | data | what |
|---|---|---|
| fit | RP9 positions 0-499 | uncorrected Fugu and Fugu-linear record (size, predicted, actual) pairs; the two bias tables are written (`bias_fugu.json`, `bias_fugulin.json`) |
| play | RP9 positions 500-2999 (2500 windows, never used to fit) | all 73 arms of section 0's list, 5 trigger seeds each |
| score | the rows | per-arm means; claim13's 10 tests (ML 5-seed mean vs each comparator; plus the registered units mean + s0..s4 for the R13 pool + TTP-MPC + Fugu-linear); the trigger decomposition; the bias table; rules R1-R5 |

Pre-stated analysis (fixed before the full run, in the script): the contrasts are "comparator + trigger minus comparator" and "ML minus
comparator + trigger" on QoE, rebuffer time, stall count, stalled share, P.1203, mean SSIM, with the paired recording-clustered bootstrap
(`planner_ablation.contrast` = `claim13.clustered_bootstrap`, 10,000 resamples, alpha 0.05); descriptive, none of it is a registered test.

**Browser pilot (specified, not run; needs `realplayer14`).** Slots on the 241-window RP9-week set planner-3 specifies (160 hard + every 37th):
`fugulin`, `trig14:fugulin:s0`, `bba_send`, `a1:ttp_mpc` (planner-3's name for TTP-MPC), next to `r11c`, `fugu`, `bba`, `robustmpc` which the other
pilots play anyway. Analysis fixed now: browser-minus-v5 shift per comparator on QoE, bitrate, stalled share, P.1203 and mean SSIM (the
`rp13risk_gap_v5.py` style); the shift of ML-minus-TTP-MPC P.1203 is the number that decides whether P.1203 vs TTP-MPC can be a superiority test.
About 4 extra slots x 241 windows = 964 sessions, ~7 h on one 8-lane machine scaling planner-3's 10.5 h per 1450 sessions (**not verified**). The
bias tables are simulator-specific (the simulator estimates TCP_INFO); a browser fit needs its own pairs from the decider's log.

## 5. Results so far (what was actually run today)

### 5.1 Tests

`cd /home/user/fc-abr-r14/abr_v2 && python -m pytest ../pipeline/r14/test_comparator14.py -q -p no:cacheprovider` -> `7 passed in 2.89s`:
`stretch` is the identity at (1, 0) and mean-preserving for stretch and shift; `fit_bias` recovers a 1.28 stretch and a 0.15 s shift and leaves a bin with
5 chunks alone; the linear DP follows its prices (mu 0 -> top rung, mu 1000 -> a non-stalling rung, huge switching price keeps the last rung);
**`FuguObjective(ssim)` reproduces `specs13`'s Fugu exactly (all metrics equal on two hard windows)**; Fugu-linear plays a higher bitrate than Fugu;
`SendBuffer` caps the decision buffer at 10.996 s only while playing; the trigger arm builds with a `fetch_rule` and `_hist` and every label resolves.

### 5.2 Dry run (5 windows; plumbing and timing only, no statistical meaning)

`cd /home/user/fc-abr-r14/abr_v2 && python ../pipeline/r14/exp_comparator_hardening.py --dry` (33 s on 4 workers; full output in
`results_comparator_hardening/dry.out`, rows in `results_comparator_hardening/dry/`). The 5 eval windows are spread over capacity ranks 3-40% of
RP9 positions 500-2999 (on easy windows every competent arm plays the top rung and all arms coincide; the first dry run showed it, so dry and pilot use
the hard end; **they are not representative**). Fit windows: 5 spread over positions 0-499.

```
[fit] fugu: 226 chunks, stretch per size bin [1.0, 1.0, 1.0, 1.298, 1.313], shift s [0.081, 0.259, 0.0, 0.0, 0.0] (n [30, 31, 0, 34, 131])
[fit] fugulin: 213 chunks, stretch per size bin [1.0, 1.0, 1.0, 1.0, 1.39], shift s [0.0, 0.0, 0.0, 0.0, 0.0] (n [0, 1, 0, 0, 212])
[dry] 5 eval windows x 37 arms, 4 workers
[score dry] rp9 eval slice (500, 3000): 5 windows, 37 arms, 5 recordings
arm                            qoe_lin  rebuffer_s stall_count     stalled bitrate_mbps     ssim_db    ssim_qoe       p1203    abandons
ML(5-seed)                     13.7462      0.0000      0.0000      0.0000     14.5946     20.8644     18.7539      4.1534      0.4000
planner_a1(5)                  13.8062      0.0000      0.0000      0.0000     14.6216     20.9176     18.8698      4.2452      0.4400
ttpmpc_a1                      13.7909      0.2330      0.4000      0.2000     14.6388     20.9148     18.7609      4.1761      0.6000
pool_fugu                       5.0425      0.0000      0.0000      0.0000     11.0306     20.3594     19.2370      3.1495      0.4000
pool_bba                       11.5524      0.0000      0.0000      0.0000     13.6673     20.9840     18.9837      4.3563      0.0000
pool_mpc                       13.3234      0.2835      0.2000      0.2000     14.1918     20.8305     18.6906      4.2399      0.6000
pool_robustmpc                 12.5466      0.0000      0.0000      0.0000     13.1143     20.6187     18.6981      4.2176      0.2000
pool_bola                      12.6792      0.0000      0.0000      0.0000     13.1980     20.7004     18.7256      4.2355      0.2000
pool_pensieve_puffer           13.1445      1.8864      2.8000      0.2000     14.4812     20.9019     18.1177      3.9109      0.4000
fugu_rec                        5.0425      0.0000      0.0000      0.0000     11.0306     20.3594     19.2370      3.1495      0.4000
fugu_own                        4.9177      0.0000      0.0000      0.0000     11.2020     20.5704     19.4433      3.1800      0.4000
fugu_bc                         5.0262      0.0000      0.0000      0.0000     11.0143     20.3557     19.2368      3.1496      0.4000
fugulin                        12.6294      4.4102      6.2000      0.2000     15.0314     20.9365     16.9610      3.8733      1.2000
fugulin_mu32                   12.6294      4.4102      6.2000      0.2000     15.0314     20.9365     16.9610      3.8733      1.2000
fugulin_bc                     13.1425      2.4276      3.2000      0.2000     14.7567     20.9151     17.8021      3.9290      1.0000
mpc_h8                         13.1343      0.0000      0.0000      0.0000     13.7061     20.7765     18.7791      4.3070      0.2000
robustmpc_h8                   11.0687      0.0000      0.0000      0.0000     11.9702     20.5969     18.7666      4.2213      0.4000
bola_bt12                      11.7017      0.0000      0.0000      0.0000     12.8286     20.6140     18.6401      4.1524      0.2000
bba_send                        8.9973      0.0000      0.0000      0.0000      9.4837     20.6362     18.8388      4.3135      0.4000
bola_send                      12.6792      0.0000      0.0000      0.0000     13.1980     20.7004     18.7256      4.2355      0.2000
pool_trig_fugu_s0..0            4.8711      0.0000      0.0000      0.0000     10.9555     20.3067     19.0761      3.1304      0.6000
pool_trig_bba_s0..0            11.4977      0.0000      0.0000      0.0000     13.6600     20.9655     18.8967      4.3391      0.2000
pool_trig_mpc_s0..0            13.0571      0.0202      0.2000      0.2000     13.8486     20.7228     18.6810      4.1229      0.4000
pool_trig_robustmpc_s0..0      12.5123      0.0000      0.0000      0.0000     13.0914     20.6108     18.6912      4.1555      0.2000
pool_trig_bola_s0..0           12.6564      0.0000      0.0000      0.0000     13.1865     20.6948     18.7256      4.1956      0.2000
pool_trig_pensieve_puffer_s0..0     13.0095      0.0000      0.0000      0.0000     14.0608     20.7985     18.6687      4.1215      1.0000
ttpmpc_trig_s0..0              13.5560      0.0000      0.0000      0.0000     14.4894     20.8259     18.6618      4.1660      0.8000
fugulin_trig_s0..0             12.6288      0.1107      0.2000      0.2000     14.3878     20.6183     18.0544      3.8905      3.0000
robustmpc_h8_trig_s0..0        11.4500      0.0000      0.0000      0.0000     12.2567     20.6389     18.7894      4.2023      0.2000

[parity] FuguObjective(ssim) vs specs13 Fugu: max |diff| over 20 metrics x 5 windows = 0.00e+00 OK
[bias] TTP-predicted mean / actual transmission time, per size bin (1000.0, 2200.0, 3000.0, 4000.0) packets (1.0 = unbiased; the audit's probe: 0.78-0.80 on the top rungs)
   fugu_rec     raw  0.431(n30)  0.870(n28)    nan(n0)  0.777(n28)  0.737(n142)
   fugu_bc      raw  0.431(n30)  0.873(n29)    nan(n0)  0.771(n27)  0.738(n142)  | corr  0.801  1.175    nan  1.001  0.966
   fugulin      raw    nan(n0)    nan(n0)    nan(n0)    nan(n0)  0.707(n224)
   fugulin_bc   raw  0.386(n1)  1.034(n1)    nan(n0)  0.912(n10)  0.703(n213)   | corr  0.386  1.034    nan  0.912  0.976
[rule] R1 parity: True; R2 {'ttpmpc_a1': False, 'fugulin': False}; R3 {'mpc': False, 'robustmpc': False, 'bola': False}; R4 False; R5 by construction
```

(The `[tests]`, `[sim_target]` and `[trigger]` blocks are in `dry.out`; on 5 windows with zero stalls in most arms they are noise: R2/R3 read False because
a comparator with no stall in 5 windows cannot be beaten strictly. `fugulin == fugulin_mu32` on these 5 windows only; they differ on 20.)
Real in the dry run: the fit stage, the recording, the bias stretch, all 37 arms, the parity check, the tests, the decomposition, the bias table and
the rules. Stub: nothing in the simulator path; the fit table is 5 windows, so its numbers (and R4) mean nothing yet.

### 5.3 Pilot (20 hard windows, 2 trigger seeds; indicative only)

`python ../pipeline/r14/exp_comparator_hardening.py --pilot` (106 s of play on 4 workers; `results_comparator_hardening/pilot.out`). Fit on 40
windows of positions 0-499. 20 eval windows spread over capacity ranks 3-40% of positions 500-2999, so they are the hardest 40%: **do not read the
means as the week's**. Selected rows (QoE, rebuffer s, stalled share, bitrate Mb/s, mean SSIM dB, P.1203, abandons per session):

```
ML(5-seed)         13.359  0.000  0.000  13.94  20.856  4.335  0.08      pool_bba     11.031  0.000  0.000  12.98  20.915  4.330  0.30
ttpmpc_a1          13.256  0.004  0.050  13.95  20.872  4.323  0.60      bba_send      8.758  0.000  0.000   9.32  20.612  4.317  0.20
fugulin            11.669  3.030  0.250  13.96  20.816  3.914  4.90      pool_robustmpc 11.611 0.000  0.000  12.19  20.506  4.166  0.40
fugulin_bc         12.192  2.958  0.250  14.09  20.857  3.962  1.85      robustmpc_h8  10.785  0.000  0.000  11.48  20.541  4.174  0.30
pool_fugu           4.488  0.036  0.100  10.44  20.273  2.921  0.90      mpc_h8        12.512  0.004  0.050  13.07  20.686  4.250  0.50
fugu_own            4.287  0.126  0.100  10.57  20.495  2.935  1.15      bola_bt12     10.862  0.000  0.000  11.86  20.483  4.115  0.15
ttpmpc_trig(2 seeds) 13.272 0.000 0.000  13.96  20.825  4.274  0.33      fugulin_trig(2) 11.422 0.125 0.150 13.49 20.306 3.796 4.28
```

* Parity: `max |diff| over 20 metrics x 20 windows = 0.00e+00 OK`.
* ML minus Fugu-linear: QoE +1.69, rebuffer -3.03 s (ML better), P.1203 +0.42; bitrate -0.018 Mb/s (NI margin 0.28; p 0.061 at n = 20).
* ML minus TTP-MPC (A1): QoE +0.10, P.1203 +0.013, mean SSIM -0.016 dB (NI margin 0.2).
* Trigger gain `(a)`: TTP-MPC +trigger removes 0.004 s of rebuffer (n.s.); Fugu-linear + trigger removes 2.9 s (p 0.011); Pensieve + trigger 0.74 s.
  `(b)` ML minus comparator + trigger: QoE +0.086 vs TTP-MPC (p 0.077), +1.94 vs Fugu-linear, +1.52 vs RobustMPC, P.1203 +0.062 vs TTP-MPC (p 0.009).
* Bias (pred/actual, large bins): Fugu 0.738 / 0.745 raw (the audit's probe: 0.78-0.80), 0.975 / 0.896 after the correction; Fugu-linear 0.703 raw,
  0.894 corrected. R4 is False here **because the fit windows (typical) and the eval windows (hardest 40%) are different regimes**: the ratio is not
  constant over the capacity range, so a single per-size-bin table under-corrects on hard windows. The full run (fit and eval windows from one
  population) is the real test; if R4 still fails the correction is reported as partial.
* Timing: 21 CPU-s per window for 46 arms on hard windows; the 73-arm full run is estimated 31 CPU-s per window, 5.4 h on 4 workers (a
  conservative estimate: 27 arms are untimed and charged at the mean of all arms; easy windows are faster).

## 6. Expected effect on each primary test (direction and rough size)

Existing primary tests vs the six R13 comparators are unchanged by this fix (the ML rows are the same arms). The fix adds tests; effect on P(pass):

| new or changed test | expected margin (source) | direction for P(pass of the registered target) |
|---|---|---|
| QoE vs TTP-MPC (sup) | sim +0.0697, SE about 0.009 (section 3); RP10 browser +0.068 | small cost: z about 8 in the simulator; the browser value matched |
| rebuffer time, stall count, stalled share, longest stall vs TTP-MPC | sim +0.086 s, +0.048, +0.035, +0.077 s, all p 0.0001 | negligible cost |
| **P.1203 vs TTP-MPC (sup)** | sim **+0.0039, p 0.062** | **large cost**: P(pass) about 0.4-0.6 before any browser shift (normal approximation); the ML already loses 0.063 P.1203 between v5 and Chromium against BBA (rp13risk-1), TTP-MPC's browser shift is unknown (**not verified**) |
| bitrate / startup / mean SSIM NI vs TTP-MPC | -0.007 Mb/s vs margin 0.27; startup identical (0); SSIM -0.016 dB (pilot) vs 0.2 | negligible |
| 10 tests vs Fugu-linear | pilot: QoE +1.69, stalls far fewer; bitrate NI inside margin | easiest comparator; negligible cost, no information about the QoE competitor |
| stall tests vs robustmpc_h8 / mpc_h8 / bola_bt12 | audit (dev6, v4, r9i): stall count p 0.15, stalled share p 0.17 vs RobustMPC h8; ML keeps +0.9 to +1.5 QoE; **not re-measured on r11c yet** | the largest new risk after P.1203 vs TTP-MPC; a Pareto statement ("higher QoE and no more stalls") is the honest alternative |
| everything vs bba_send | easier than vs BBA on QoE, bitrate, SSIM; P.1203 ML +0.019 (p 0.08, pilot), no relief of the weakest test | none if bba_send is only a disclosed arm |
| secondary: ML vs comparator + trigger, ML planner + A1 | pilot: planner lead +0.09 QoE over TTP-MPC+trigger | descriptive; supports the paper's sentence that most of the stall win is the rule, not the planner |

None of the margins on the existing tests improves, so **the section 4 rule "improves the weakest margins" cannot be met by this fix and is not
the right test for it** (section 7). Mean effect on the registered target: P(pass) falls; the claim that survives is more defensible.

## 7. Acceptance rule (written into `exp_comparator_hardening.py` before any result; section 4 of the brief, adapted)

The brief's rule (no primary test lost, weakest margins improved) is about candidate changes. This fix changes the pool, so:

* **R1** `FuguObjective(ssim)` is exactly the repository's Fugu (parity, rows equal): else reject. (Dry and pilot: OK; unit test: OK.)
* **R2** the ML's 5-seed mean passes all 10 tests against each added comparator (TTP-MPC, Fugu-linear). A failure is **not** a reason to drop the
  comparator; it is a result that must change the sentence the paper may write (e.g. "ties TTP-MPC on P.1203") and must be decided before R14's draw.
* **R3** the ML passes all 10 tests against both settings of each planning comparator (QoE-max and stall-conservative). A failure means the stall claim
  must be stated as Pareto dominance, not "beats on every stall metric".
* **R4** the bias-corrected arm is within 0.95-1.05 predicted/actual in every size bin with >= 30 chunks on the eval slice: else the correction is
  reported as partial and `fugu_bc` stays a disclosed arm only.
* **R5** the ML rows are untouched (same arms as `r13.py`/`planner_ablation.py`): by construction.
* **Adoption** (independent of results R2-R4, so the pool is not chosen by the outcome): TTP-MPC, Fugu-linear (mu 16), both settings of MPC/RobustMPC/BOLA
  and the trigger arms are registered in PREREG_R14; a hardening that makes a comparator weaker (`bba_send`) is a disclosed arm, never a replacement.

## 8. Risks

1. **It lowers P(pass), by design** (section 6). The owner's goal is a clean proof; a pool the ML cannot beat on P.1203 is information, not a defect of this fix.
2. **Fugu-linear invites a second strawman charge**: Fugu's predictor is optimistic on this ladder (reproduced: 0.70-0.75 predicted/actual on the top rungs) so
   Fugu-linear stalls. Mitigation: label it the objective-conflict control; keep `fugulin_bc`, `fugulin_trig`; do not call it "Puffer's linear Fugu". A retrained
   TTP covering this ladder (fairness-3's first option) is the real fix and is **not done** here.
3. **The bias table is simulator-specific** (the simulator estimates TCP_INFO from the trace) and regime-dependent (section 5.3); in the browser it needs its own fit.
4. **Dev data is one week.** `dev6`/`devcheck` caches are absent, selection and evaluation both use RP9's week (disjoint positions, same week and recordings
   possibly shared between positions 0-499 and 500-2999: the recording-clustered bootstrap is on the eval slice only; leakage of the fit into eval is limited to the
   bias tables' four numbers). Stated, not removed.
5. **Rule A1 is shared by every comparator arm** (fairness-2 untouched): any "comparator + trigger" number here is relative to a comparator rule that is not dash.js's.
   Rerun the arms when `abandon_dashjs.py` exists; `build14` takes any spec, so the rerun is a one-line change of the fetch rule.
6. **More tests, more ways to miss**: the registered target grows from 6 comparators (60 tests) to 8 (80), or to 11 (110) with the second settings of MPC, RobustMPC and BOLA;
   an intersection-union test only gets harder with every added test.
7. **Compute**: ~5 h wall on 4 workers for the full simulator run; the browser pilot (~7 h on one 8-lane machine, **not verified**) needs `realplayer14`.

## 9. Text for PREREG_R14 and the LEDGER

* Comparators (all at frozen settings, listed once, none tuned on R14 data): Fugu (SSIM objective, startup "lowest"), BBA (decision-time buffer), MPC, RobustMPC, BOLA,
  Pensieve-Puffer, **TTP-MPC (PREREG9 setting)**, **Fugu-linear (mu 16, the metric's price)**; MPC h8/mu24, RobustMPC h8/mu16/own, BOLA bt12 as the second setting of their families.
  Disclosed arms: Fugu startup "own", bias-corrected Fugu and Fugu-linear, BBA/BOLA on the send-time buffer, Fugu-linear mu 32.
* Secondary descriptive arms: "each comparator + the ML's trigger (seed k)", "ML planner + A1".
* Title/verdict clause: "...beats a professional pool of comparators *as they run in dash.js's player (rule A1)*".
* P.1203 vs TTP-MPC: decide now, from this document's evidence, between (a) superiority (P(pass) about 0.4-0.6 in the simulator, lower in the browser) and (b)
  non-inferiority with a margin fixed before the R14 draw, with the sentence "ties TTP-MPC on P.1203" in the verdict.
* LEDGER line (the coordinator writes it): `R14-comparator-hardening`: comparator14.py + exp_comparator_hardening.py + test (7 pass); dry 5 and pilot 20 windows; TTP-MPC P.1203 lead +0.0039 p 0.062 on RP9's week (3000
  windows, v5, committed rows); Fugu-linear stalls (pilot rebuffer 3.03 s); not an ML improvement; full run pending (`--full`).

## 10. How to run

```
cd /home/user/fc-abr-r14/abr_v2 && python ../pipeline/r14/exp_comparator_hardening.py --dry          # 33 s, 5 windows
cd /home/user/fc-abr-r14/abr_v2 && python ../pipeline/r14/exp_comparator_hardening.py --pilot        # 2 min, 20 windows
cd /home/user/fc-abr-r14/abr_v2 && python ../pipeline/r14/exp_comparator_hardening.py --full         # prints the estimate and this command:
cd /home/user/fc-abr-r14/abr_v2 && nohup setsid python /home/user/fc-abr-r14/pipeline/r14/exp_comparator_hardening.py --full --go --workers 4 > /home/user/fc-abr-r14/pipeline/r14/results_comparator_hardening/full.log 2>&1 &
cd /home/user/fc-abr-r14/abr_v2 && python ../pipeline/r14/exp_comparator_hardening.py --score full   # after (or during) the run
```

`--full` output (`results_comparator_hardening/full_estimate.out`): `73 arms, 31.0 CPU-s per window ... eval 2500 windows: 5.4 h wall on 4 workers (21.5 CPU-h); fit stage ~1 min`.
A killed run resumes where it stopped (per-label done-window sets). Code and inputs are read from the read-only main checkout (`PYTHONDONTWRITEBYTECODE`), nothing is written there.

## 11. Real vs stub

Real: `FuguObjective` (both objectives, bias stretch, recording), `fit_bias`, `SendBuffer`, `build14`/`from_name`, the experiment (fit, play, score, rules), the 7 tests, the
margins re-derivation (section 3), the dry and the pilot runs. Not done: the browser binding and parity test for comparator + trigger sessions (`realplayer14`), the dash.js
abandonment rule (fairness-2), a retrained TTP (fairness-3), `tune14.py` and the rule-based choice of the conservative settings (the three picks are the audit's, its numbers
not re-derived here), the full 2500-window run, `dev6`/`devcheck` evidence, the browser pilot. Not verified: TTP-MPC's browser P.1203 shift, the browser behaviour of every new arm.
