# Fix candidate: a TCP_INFO-aware planner (browser: real TCP_INFO, simulator: the trace estimate, one feature definition)

Task owner: R14 audit, section 4, candidate "a planner that takes Fugu's TCP_INFO inputs in the browser (real, from the
segment server) and the trace estimate in the simulator". Files (all new, all under `pipeline/r14/`):
`tcpplan_core.py` (features, planner, degradation, rollouts, fine-tuning, validator), `exp_tcpinfo_planner.py`
(the experiment), `results_tcpinfo_planner/` (rows, nets, the dry output). No locked file was edited; after the dry run
`python /home/user/fc-abr/pipeline/lock_r13.py check` prints `R13.lock OK` and `git -C /home/user/fc-abr status --short`
is empty.

## 0. Verdict

**Status: implementable and wired, not accepted, low expected leverage; r11c stays the candidate unless section 8's rule is met.**
`viable: true` only in this narrow sense: the code runs, the zero-initialised TCP-aware planner reproduces r11c exactly
(parity, section 9), and every later step can be run. Nothing measured so far supports an improvement: the dry run is
5 windows with a toy-trained net, and the repository holds **no real TCP_INFO from this player** (section 4), so the
central claim - the simulator estimate is a faithful stand-in - is untested. Three reasons to expect little:

1. the planner is not where r11c's stall advantage comes from (PREREG9's ablation; `audit_planner.md:106-107` quotes the
   20-window v5 decomposition "planner share ... QoE 0.01, every stall metric 0.00" - taken from the other agent's file,
   not re-derived here);
2. the simulator estimate differs from real TCP in ways the dry run already shows (section 3.2), so a net trained on it can
   look better in the simulator than it is in the browser: the asymmetry favours the fix in the *simulated* looks and
   not in the *browser* test, which is the one that is open;
3. the weakest browser tests (P.1203 vs BBA, mean-SSIM non-inferiority vs BBA, RobustMPC stalls) are driven by the
   trigger's false abandonments and by the ladder, not by the transmission-time predictor.

## 1. Problem and finding ids

| id | how this fix touches it |
|---|---|
| fairness-3 | The TTP bias on the top rungs (20-22% optimistic) is "mostly a data mismatch, not the simulator's TCP_INFO estimate". This fix does not retrain on Puffer rows or fix the chunk-size range; it adds TCP inputs to the *ML's* predictor and measures, on real browser downloads, whether that removes bias (`pred/actual` column of the offline test, top third of sizes). |
| fairness-10 | The sign of the estimate's effect on Fugu was asserted ("can only flatter"), not measured. The same estimate now feeds the ML; the validator (section 5) gives the first measured bias of the estimate against real TCP_INFO in this player and fixes its sign for both Fugu and the ML. |
| fairness-9 | Prerequisite: the validator reads `delivery_rate` (64-bit, offset 160) and `bytes_acked` (offset 120) from `tcpinfo.py`, and nothing tests those offsets (`realplayer13/tests/` holds only two abandonment parity tests; `tcpinfo.py:4` cites a test file that does not exist). Add `realplayer13/tests/test_tcpinfo.py` before the capture pilot is read. |
| rp13risk-1 | Only indirectly: the P.1203 loss between v5 and Chromium comes from false abandonments (the trigger); this planner can improve the *rungs chosen*, not the abandonment rate. Do not count on it. |
| rp13risk-2, planner-5 | The capture pilot (section 6, P-A) is also the missing development evidence for Fugu/BBA browser behaviour if run with the default slots. |
| rp13risk-5 | If the planner's estimator is what separates the comparators' browser from simulator behaviour, the real TCP_INFO vs estimate comparison (section 5) shows it for Fugu directly. |
| planner-1, planner-3 | Adds one more ML-vs-ML arm to the planner-ablation family; the browser pilot P-B needs the `realplayer14` hook of planner-3. |

## 2. What is there today (evidence)

* The ML's predictor input is history only: `abr_v2/src/abr/policy/rcabr9.py:223` `hf = history_features(list(state.throughput_history_kbps), list(state.size_history_kbit), state.rtt_ms, ...)`
  and `:231` `p_ttp = net.probs(np.stack([with_size(hf, sz) for sz in size]))`; the predictor carries weight
  `:69` `ttp_mix: float = 0.75` of the download-time mixture. No TCP field enters.
* Fugu has them: `fugu13.py:92` `def at_send(self, k) -> TCP5` (source protocol); simulator source `fugu13.py:95` `class SimTCP`,
  `:134` `t_rate = self.t_dec[k] - 1e-3 if k > 0 else t`, `:138` `cwnd = max(10.0, self.c_bdp * rate * min_rtt)`,
  `:139` `return (rate, cwnd, self.c_fl * cwnd, min_rtt, rtt)`: rate is the *trace capacity* at the end of the previous
  download, cwnd is a fixed multiple of rate x min_rtt, in_flight is a constant fraction (0.0 in `p13/tcp_stats.json`).
* Browser source: `realplayer13/control.py:101` `class RealTCP`, `:124` `def at_send`, bound at `:159-161`
  (`fugu = specs13.needs_tcp(self.policy)` ... `fugu.bind(RealTCP(sid))`), reading the segment server at
  `realplayer13/server.py:125` (`/tcpinfo`) and `:142` (`"tcp": tcpinfo.read(self.connection)` at request arrival).
  `specs13.needs_tcp` (`pipeline/specs13.py:88`) returns only a `FuguPolicy`, and `r13.play_one` (`pipeline/r13.py:60-62`)
  binds `SimTCP` only to that: the ML cannot receive TCP fields without a new binder (provided: `tcpplan_core.needs_tcp`).
* Real TCP_INFO from this player is not in the repository: `realplayer11/runs/*.logs.jsonl.gz` records have player-log
  keys (`k, decided, rung, bytes, fetch_s, final_s, ttfb_s, request_t, end_t, ...`) and no `tcp` (checked: `grep -n tcp
  realplayer11/server.py harness.py play.py` is empty); the realplayer13 pilots that did record it (`server` records with
  `tcp`, `realplayer13/play.py:58`) are the files `rp13risk-2` found missing.

## 3. The change

### 3.1 Feature definition (identical in both environments)

`tcpplan_core.tcp_feat5` maps the tuple `(delivery_rate pkts/s, cwnd, in_flight, min_rtt s, rtt s)` - the five numbers of
`TCP5` in `fugu13.py:50` and of `realplayer13/tcpinfo.fugu5` - to `[log Mb/s (floor 0.05), log cwnd, in_flight/cwnd (<= 2),
min_rtt/100 ms, rtt/100 ms]`. `tcp_block(now, past)` stacks the chunk about to be chosen and the two before it: 15 inputs.
The browser's tuple comes from `fugu5_of(server dict)` (same arithmetic as `tcpinfo.fugu5`), the simulator's from `SimTCP`;
the planner sees only the tuple, never the source (`RCABR14T.bind(source)`).

### 3.2 Model and planner

* `zero_init_from_ttp8(ttp8_parity_s5..9.npz)`: first-layer input is `[27 history, 15 TCP, 1 size]`; the 15 new rows are **zero**,
  so the TCP-aware predictor starts as exactly r11c's (`ttp8_parity_s{5+k}` is what `cand_r10b.json` pairs with seed k).
  `mu/sd` of the TCP block are set from training rows with a per-feature floor (`SD_FLOOR`): a field constant in the
  simulator (in_flight is always 0 there) must not give astronomically scaled inputs when a real read is not (first dry
  version of the code did exactly that: validation CE 47 on degraded inputs; fixed).
* `upgrade(pol, nets)` turns a built r11c seed (RC-ABR 10, `fetch_rule` = learned11 trigger) into `RCABR14T` **in place**, the
  pattern `rcabr13.upgrade` already uses, so the trigger's reference to the policy stays valid. `RCABR14T._plan` is
  `RCABR9._plan` with the TTP input `[history, tcp_block, size]`; nothing else (forecaster, chance filter, stall classifier,
  trigger, `ttp_mix`, `tail_s`) differs. No file under `abr_v2/src` or `pipeline/` is edited.
* Training (`gen_examples`, `finetune`): `ttp8_train.py`'s recipe (MPC h5, BBA-0, uniform-random behaviours; physics v4 with rule A1; the
  requested rung's real size and whole fetch time as label; TRAIN positions of the `parity` recipe, never 8000..9999) with
  `SimTCP` bound to each behaviour. Two variants per seed: **clean** (fine-tuned on the estimate as is) and **aug** (the TCP
  block degraded afresh every epoch by `DegradeCfg`: rate bias/noise/lag, cwnd noise, rtt inflation, in_flight zero share;
  defaults are **placeholders**, replaced by the values fitted on the capture pilot, section 5).
* Stress source: `DegradedTCP` wraps `SimTCP` with the same degradation, deterministic in (window, k). The `_deg` arms are the
  simulator's best available proxy for "what a real read would look like" until real reads are fitted.

### 3.3 How it plugs into the runners (no edit of a locked file)

| runner | hook |
|---|---|
| `r13.play_one` (simulator v5) | `exp_tcpinfo_planner._one` calls `tcpplan_core.needs_tcp(pol).bind(SimTCP(...) or DegradedTCP(...))` per window and then `r13.play_one(pol, w, tcp)` unchanged (it binds nothing for a non-Fugu policy). Metrics and the pool are R13's. |
| `r11.py` / `specs13.build` | the seed spec is built by `specs13.build(cand13.specs("r11c")["ml_s<k>"])` and upgraded; no new spec kind is needed for the simulator. For the gates a `p14_specs/cand_r14t.json` (candidate manifest with the three net paths + `DegradeCfg` + sha256) would be added with the R14 lock; `cand13.specs` cannot express a changed network, so `specs14.py` builds it. |
| `realplayer13` / `realplayer14` (browser) | realplayer13 is locked. The copy (`realplayer14/control.py`, already planned for planner-3) needs two lines: `_spec`/`make_policy` accept `"tcp14:<variant>:ml_s<k>"` and call `build_arm`-style upgrade (module `tcpplan_core`), and `MeasuredSession.__init__` binds `RealTCP(sid)` to `tcpplan_core.needs_tcp(self.policy)` exactly where it binds Fugu (`control.py:159-161`). `RCABR14T.decide` calls `RealTCP.observe` (one loopback GET of `/tcpinfo` per decision, as Fugu does). **Not written** here (outside this task's write area). |

### 3.4 What is real and what is stub in this delivery

| part | status |
|---|---|
| feature definition, `RCABR14T`, `upgrade`, zero-init nets, `DegradedTCP`, `SimTCP`-bound rollouts, fine-tuning loop, validator, offline test, scoring and acceptance code | **real**, executed in the dry run (the full-target scoring path was also executed on duplicated toy rows in the scratchpad: it runs, its numbers mean nothing) |
| the fine-tuned nets in the dry run | **toy**: 4 TRAIN windows, 1 validation window, 2 epochs, 1 seed. Their differences to r11c are noise. |
| `degrade_fit.json` and `validation_pilot.json` in `dry/` | **synthetic** (`write_synthetic_pilot`: simulator estimate degraded by a known config, written in the exact realplayer13 log format); they test the parser and the fit, not TCP. |
| Puffer rows in the training mix | **not implemented** (would need `puffer13.py build`, streamed from the bucket; needed for the chunk-size range of fairness-3; one extra mixing step in `finetune`). |
| `realplayer14` hook, browser pilots | **not run, not written** (section 6). |
| `dev6` / `devcheck` play | the window caches `windows6_dev6.npz`, `windows6_devcheck.npz` are absent on this machine (`r9.windows` raised `No such file`); the script skips a split whose cache is missing and says so. Only `rp9` is run by default. |

## 4. The simulator estimate versus what is already known to be real

Only real TCP_INFO in the repository is Puffer TRAIN's: `pipeline/p13/fugu_ttp.json` holds the TTP's input normalisation
(means and stds over the 2022-01 sends) and `p13/tcp_stats.json` the medians. The dry run compares `SimTCP`'s fields over rollouts
of 4 TRAIN windows (4272 decisions; underpowered, shown to show the mechanics) with them (output in section 9):
rate 5802 vs 3960 pkts/s (x1.47), cwnd median 1998 vs 504 (x3.96), min_rtt 72 vs 55 ms (x1.31), **rtt/min_rtt median 1.012 vs
1.495**, in_flight == 0 in 100% vs 97.2%. Reading: (i) `cwnd = 4.5 x BDP` was calibrated on the *ratio* in TRAIN, but the BDP
base (trace capacity x min_rtt) is larger than real delivery rate x min_rtt, so the absolute cwnd is ~4x too large; (ii) the
estimate has no self-induced queueing, so rtt/min_rtt is ~1 where real is ~1.5; (iii) in the browser the real delivery rate is
application-limited (chunk bursts, idle waits at a full buffer) and will sit below the capacity. These are structural, so a
predictor trained on the clean estimate would meet inputs in the browser that it has never seen. This is why the `aug`
variant and the `_deg` arms exist and why the acceptance rule below is applied to them.

## 5. How the simulator estimate is validated against real TCP_INFO on development pilots

Validation is **not done**; this is the protocol, implemented in `exp_tcpinfo_planner.py --validate-pilot` and exercised
only on a synthetic log (section 9).

1. **Capture pilot P-A (browser, development windows, no new code).** On a spare worker clone (not the coordinator;
   the coordinator runs the live test and may not run a browser):
   `cd <clone>/abr_v2 && python ../realplayer13/pilot13.py --windows step75 --tag r14_tcp_capture --lanes 8`
   = 40 windows of RP9's week (burned, development data) x 7 slots (r11c + the six pool members, `pilot13.py:42`), about 280
   sessions, ~13,700 segments, ~1 h (rp13risk-2's estimate: 600 windows x 7 slots ~15 h). Every session's `server` records carry
   the socket's TCP_INFO at request arrival (`server.py:142`), stored in `runs/r14_tcp_capture.jsonl.logs.jsonl.gz`.
   Precondition: the `test_tcpinfo.py` of fairness-9 passes on that kernel (64-bit fields).
2. **Pair each real read with the estimate at the same instant.** For segment k of a session, `SimTCP` is evaluated on the same
   window's trace at that session's own request time and previous download end (`sim_at_real_times`; the session clock is
   assumed to coincide with the link clock - the offset of the first request relative to the link start is **not verified**).
3. **Compare field by field** (`compare_sim_to_real`): median and robust sigma of log(real/estimate) for rate, cwnd, min_rtt, rtt;
   the in_flight == 0 share; Spearman-type correlation of the rates; the weight of the current estimate in the real rate
   (lag regression).
4. **Accept as a stand-in iff (rule fixed here, before the pilot, `validated`)**: rate, rtt and min_rtt medians within a factor 1.25,
   rate robust sigma <= 0.5, rate rank correlation >= 0.6. On failure the clean-source simulator results are void for this
   planner (they are reported, not used) and only the `aug`/`_deg` evidence counts; on success they count as simulator evidence
   of the same standing as Fugu's.
5. **Fit the degradation** (`fit_degrade`): the same comparison yields `degrade_fit.json` (rate bias, sigma, lag mix; cwnd and rtt sigma;
   rtt bias; in_flight zero share) that `train` (aug) and the `_deg` arms read. Order matters: P-A first, then `--full --go`.
6. **Offline test on the pilot's real downloads (decisive before any browser play of the new planner).** For each pilot session the
   script builds the planner's inputs from the player log and the server's TCP_INFO (`real_examples`) and prints, for the zero-init
   (= r11c's) predictor and for each tuned one, the cross-entropy over the real (decision, step) examples and
   predicted/actual transmission time on the top third of sizes (fairness-3's bias). The history features are rebuilt from the log
   (goodput = bytes/final_s, last time-to-first-byte as RTT): an approximation of `MeasuredSession`'s state, identical for all
   compared nets. Rule: a tuned net is carried forward only if its real-download CE is lower than zero-init's on held-out pilot
   *windows* (split by window, not by decision) and its top-third bias is no further from 1.
   Nets trained on the simulator estimate cannot have seen these rows.

## 6. Development-data evidence plan

Stage 0 (here, done): dry run, 5 windows. Stage 1 (P-A above, ~1 h browser): validation and fit. Stage 2 (simulator, detached, `--full --go`):
TRAIN rollouts 4000 + 400 windows, 6 epochs, 5 seeds x {clean, aug}; play on `rp9` (3000 windows, burned week) the arms
`ctrl` (r11c), `clean_sim`, `clean_deg`, `aug_sim`, `aug_deg` x 5 seeds + R13's six-comparator pool = 31 arms per window; `dev6` and
`devcheck` (1500 windows each) as soon as their window caches are rebuilt (`python ../pipeline/puffer6.py` path, not
verified here); `claim13.sim_target` per variant and the acceptance rule of section 8. Stage 3 (browser P-B, only if stages 1-2 pass):
`realplayer14` copy with the hook of section 3.3; windows `step25` of RP9's week (120 windows) x slots {r11c, tcp-aware aug} paired
in-lane (same rotation as RP13), plus the pool slots of P-A (their rows exist from P-A for the same windows). Analysis fixed
before the run: paired clustered bootstrap of tcp-aware minus r11c for the primary metrics, and `rp13risk_gap_v5.py`'s shift of the
v5-to-browser gap for the ML (acceptance below). Each iteration is logged in the LEDGER before its result.

Runtime (from the dry run's measured timings, `results_tcpinfo_planner/timing_dry.json`): rollouts 0.6 h + fine-tuning 0.3 h +
simulator play 7.0 h on `rp9` = about 8 h wall at 3 workers; `dev6` and `devcheck` add ~3.5 h each. The browser pilots are separate.
Detached launch (printed by `--full`):

```
cd /home/user/fc-abr/abr_v2 && nohup setsid python /home/user/fc-abr-r14/pipeline/r14/exp_tcpinfo_planner.py --full --go --workers 3 --splits rp9 > /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner_full.log 2>&1 &
```

Resumable: rollouts are cached (`examples.npz`), nets are skipped if present, rows are skipped per window and arm.
(`--workers 3` leaves one core of this 4-core machine free; the machine also hosts the live-test coordinator, so do not
start it before the owner agrees - it is a multi-hour CPU job.)

## 7. Expected effect on each primary test (reasoning, not measurement)

The registered primary tests (`claim13.py:26-30`): superiority on linear QoE, rebuffer time, rebuffer ratio, stall count, longest
stall, stalled share, P.1203; non-inferiority on startup, bitrate (2%), mean SSIM (0.2 dB), each against six comparators.
The planner's contribution to the ML's lead is small (point 1 of section 0), and the thin margins named in the brief
(RobustMPC stall tests; P.1203 vs BBA, `audit_rp13risk.md` "near a coin flip", central P(pass) 0.64) are not planner-limited.

| test family | direction | rough size | reasoning |
|---|---|---|---|
| stall tests (5) vs RobustMPC, BOLA, MPC, Pensieve | 0 | within +-0.002 s rebuffer time, stall counts unchanged | The chance filter, the stall classifier and the trigger decide stalls; `ttp_mix` changes the expected-time mixture only through the planner's value. A better predictor can only move rung choices around the filter's allowed set. |
| linear QoE vs the five (excluding Fugu) | 0 to + | +0.00..+0.05 in the simulator; browser unknown | Better download-time prediction lets the planner pick the top rungs more often where real delivery rate says the link allows them; bounded by the planner's whole share (QoE 0.01 of the ML's 0.17 gap to TTP-MPC+A1 on 20 windows, other agent's v5 smoke). |
| P.1203 vs BBA / Fugu | 0 to small + | +0.000..+0.010 | Same mechanism, smaller; with predictive SD 0.03 around a projected +0.018 (`audit_rp13risk.md`) a +0.005 shift is worth ~+4 points of P(pass); a -0.005 shift costs as much. It does nothing about the trigger's false-abandon loss (0.063 between v5 and Chromium, same file). |
| mean SSIM NI vs BBA (0.2 dB; ML -0.107..-0.146 dB in the simulator) | 0 to small + | +0.00..+0.05 dB if bitrate rises | Only through higher rungs; no SSIM term here (a different candidate). |
| bitrate NI, startup NI | 0 | - | First segments are the lowest rung; bitrate margin is wide. |
| QoE vs Fugu | 0 | - | Fugu loses by 8.5-8.9 (objective conflict), irrelevant to this fix. |

The honest summary: at best a few hundredths of QoE and a few points of P(pass) on one test; at worst a loss of
the same size in the browser if the estimate-trained net mis-reads real TCP. The reason to keep the candidate on the list is that
it is cheap to falsify (stage 1 plus the offline test cost ~1 browser-hour and ~0.5 h of CPU) and that it produces, as a
by-product, the first measurement of the Fugu estimate's bias (fairness-10) and of real TCP_INFO in this player, both of which
the paper and the RP14 design need whether or not the planner is adopted.

## 8. Risks and the acceptance rule

Risks. (1) Sim-to-real mismatch (section 4): a clean-trained net shows simulator gains that vanish or reverse in the browser;
the simulator tests become *easier* (the near-oracle rate input) while the open test is the browser - the `_deg` arms and the
offline test are the guard. (2) The ML's own sessions change TCP's behaviour (A1/ML abandonment reconnects, idle waits), so
off-policy pilot reads (P-A) may differ from the planner's own sessions; P-B re-measures. (3) `delivery_rate`/`bytes_acked` offsets
untested (fairness-9). (4) Per-decision `/tcpinfo` call adds loopback latency to the decider (as Fugu's). (5) The window clock vs
link clock offset in the pairing is unverified. (6) The Puffer-row mix is missing, so the fairness-3 chunk-size range issue is
not addressed. (7) Fine-tuning on a 4-core machine competes with the live test: do not launch without the owner.

Acceptance (brief section 4, applied to the `aug` variant, decisive arms `aug_sim` AND `aug_deg`, on `rp9` and, when their caches
exist, `dev6` and `devcheck`): **accepted only if** (a) `exp_tcpinfo_planner.acceptance` shows no test lost that r11c passes
(any unit, any comparator) and the ten weakest passing tests of r11c do not get weaker on average (lower p); (b) the offline
real-download test of section 5.6 is passed; (c) in P-B the paired browser differences tcp-aware minus r11c on stall metrics
are not worse than 0 with CI excluding a loss larger than the thinnest registered margin, and `rp13risk_gap_v5.py` shows the ML's
BBA-relative P.1203 shift no worse than r11c's. The `clean` variant is reported, never decisive. If any of (a)-(c) fails or
stage 1 cannot be run, **r11c stays the candidate and this fix is rejected**; that is a valid result and costs ~9 CPU/browser hours.

Suggested LEDGER entry (the coordinator commits): `R14-tcpinfo-planner: dry run of exp_tcpinfo_planner.py (5 rp9 windows, 4 TRAIN
windows toy fine-tune): parity PASS (zero-init == r11c, max rel diff 0), wiring probe 3 of 5 windows change with random TCP weights;
no evidence of benefit; stage 1 (capture pilot) pending; r11c unchanged.`

## 9. Dry-run output (`python exp_tcpinfo_planner.py --dry`, then `--full`; verbatim, also in `results_tcpinfo_planner/dry_output.log`)

```
[exp_tcpinfo_planner] DRY: seeds [0], out /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner/dry, code/inputs from /home/user/fc-abr
[prepare] zero-initialised TCP-aware TTPs for seeds [0]: /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner/dry/nets
[train] rollouts on 4 train + 1 validation train6 windows (3 behaviours each, SimTCP bound), 3 workers
[prepare] zero-initialised TCP-aware TTPs for seeds [0]: /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner/dry/nets
[train] clean seed 0
    step 1: val CE zero-init 1.7840 -> tuned (clean inputs) 1.7919, (degraded inputs) 1.7940; TV(zero-init, tuned) 0.021, TV(clean, degraded input) 0.013
    step 2: val CE zero-init 1.8443 -> tuned (clean inputs) 1.8466, (degraded inputs) 1.8460; TV(zero-init, tuned) 0.016, TV(clean, degraded input) 0.007
    step 3: val CE zero-init 1.9201 -> tuned (clean inputs) 1.9120, (degraded inputs) 1.9058; TV(zero-init, tuned) 0.029, TV(clean, degraded input) 0.014
    step 4: val CE zero-init 1.9305 -> tuned (clean inputs) 1.9282, (degraded inputs) 1.9254; TV(zero-init, tuned) 0.015, TV(clean, degraded input) 0.009
    step 5: val CE zero-init 1.9233 -> tuned (clean inputs) 1.9234, (degraded inputs) 1.9255; TV(zero-init, tuned) 0.024, TV(clean, degraded input) 0.008
    step 6: val CE zero-init 1.9734 -> tuned (clean inputs) 1.9719, (degraded inputs) 1.9705; TV(zero-init, tuned) 0.024, TV(clean, degraded input) 0.013
    step 7: val CE zero-init 1.9671 -> tuned (clean inputs) 1.9571, (degraded inputs) 1.9569; TV(zero-init, tuned) 0.019, TV(clean, degraded input) 0.008
    step 8: val CE zero-init 1.9795 -> tuned (clean inputs) 1.9760, (degraded inputs) 1.9733; TV(zero-init, tuned) 0.015, TV(clean, degraded input) 0.007
[train] aug seed 0
    step 1: val CE zero-init 1.7840 -> tuned (clean inputs) 1.7878, (degraded inputs) 1.7901; TV(zero-init, tuned) 0.021, TV(clean, degraded input) 0.015
    step 2: val CE zero-init 1.8443 -> tuned (clean inputs) 1.8449, (degraded inputs) 1.8433; TV(zero-init, tuned) 0.016, TV(clean, degraded input) 0.006
    step 3: val CE zero-init 1.9201 -> tuned (clean inputs) 1.9102, (degraded inputs) 1.9027; TV(zero-init, tuned) 0.028, TV(clean, degraded input) 0.017
    step 4: val CE zero-init 1.9305 -> tuned (clean inputs) 1.9288, (degraded inputs) 1.9274; TV(zero-init, tuned) 0.015, TV(clean, degraded input) 0.008
    step 5: val CE zero-init 1.9233 -> tuned (clean inputs) 1.9246, (degraded inputs) 1.9261; TV(zero-init, tuned) 0.012, TV(clean, degraded input) 0.004
    step 6: val CE zero-init 1.9734 -> tuned (clean inputs) 1.9741, (degraded inputs) 1.9743; TV(zero-init, tuned) 0.012, TV(clean, degraded input) 0.005
    step 7: val CE zero-init 1.9671 -> tuned (clean inputs) 1.9579, (degraded inputs) 1.9599; TV(zero-init, tuned) 0.020, TV(clean, degraded input) 0.011
    step 8: val CE zero-init 1.9795 -> tuned (clean inputs) 1.9735, (degraded inputs) 1.9715; TV(zero-init, tuned) 0.015, TV(clean, degraded input) 0.006
[train] done; report /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner/dry/train_report.json
[marginals] SimTCP on 4272 rollout decisions (TRAIN windows) vs Puffer TRAIN real (2022-01 sends)
  field          sim mean  real mean  ratio |    sim std   real std  ratio
  rate pkts/s    5801.842   3959.998   1.47 |   2477.889   5387.452   0.46
  cwnd           1856.536    617.456   3.01 |    783.264    507.034   1.54
  in_flight         0.000      1.306   0.00 |      0.000     16.473   0.00
  min_rtt s         0.072      0.055   1.31 |      0.006      4.389   0.00
  rtt s             0.074      0.084   0.88 |      0.006      0.120   0.05
  cwnd median sim 1998 vs real 504 (sim cwnd = 4.5 x BDP BY CONSTRUCTION from this very statistic: circular, not a validation)
  rtt/min_rtt median sim 1.012 vs real 1.495
  in_flight==0 share sim 1.000 vs real 0.972 (also by construction: ratio 0)
  Reading: rate/min_rtt/rtt are the non-circular rows; real means are over ALL Puffer sends (every connection type, bitrates and policies), the rollouts over the filtered window pool: compare orders of magnitude, not decimals.
[selftest] injected vs recovered (synthetic rows, 245 segments over 5 windows):
  rate_bias        injected   0.180   recovered   0.188
  rate_sigma       injected   0.400   recovered   0.440
  rate_prev_mix    injected   0.300   recovered   0.252
  cwnd_sigma       injected   0.700   recovered   0.761
  rtt_sigma        injected   0.150   recovered   0.135
  p_inflight_zero  injected   0.950   recovered   0.967
[selftest] acceptance rule applied to the synthetic rows (rate bias x1.2 and the default rtt x1.48 injected): {'rate_median_within_1.25x': True, 'rtt_median_within_1.25x': False, 'min_rtt_median_within_1.25x': True, 'rate_sigma_le_0.5': True, 'rate_rank_corr_ge_0.6': True} -> all=False
[selftest] end-to-end on a SYNTHETIC realplayer13-format pilot log (truth: rate x0.70, rtt x1.48, cwnd sigma 0.7):
[validate] 5 sessions, 245 paired segments
  rate     real/sim median ratio 0.67  robust sigma(log) 0.58  p10..p90 of log ratio [-1.26, +0.38]
  cwnd     real/sim median ratio 1.07  robust sigma(log) 0.86  p10..p90 of log ratio [-1.09, +1.17]
  min_rtt  real/sim median ratio 1.00  robust sigma(log) 0.00  p10..p90 of log ratio [+0.00, +0.00]
  rtt      real/sim median ratio 1.45  robust sigma(log) 0.13  p10..p90 of log ratio [+0.20, +0.55]
  in_flight==0 share real 0.931 sim 1.000; rate rank correlation 0.65; weight of the current estimate in the real rate 0.63
  acceptance rule {'rate_median_within_1.25x': False, 'rtt_median_within_1.25x': False, 'min_rtt_median_within_1.25x': True, 'rate_sigma_le_0.5': False, 'rate_rank_corr_ge_0.6': True} -> NOT accepted
  offline, on 1780 real (decision, step) examples: cross-entropy and predicted/actual time (top size third)
    zero   CE 1.8307  pred/actual 0.479
    clean  CE 1.8415  pred/actual 0.477
    aug    CE 1.8364  pred/actual 0.480
[validate] wrote /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner/dry/degrade_fit.json and validation_pilot.json
[play rp9] window 942 (1/5) 10 s, eta 42 s
[play rp9] window 1032 (2/5) 11 s, eta 16 s
[play rp9] window 1282 (3/5) 11 s, eta 8 s
[play rp9] window 1343 (4/5) 17 s, eta 4 s
[play rp9] window 2838 (5/5) 17 s, eta 0 s
[parity] zero-init TCP-aware planner vs r11c seed 0 on 5 rp9 windows: max relative metric difference 0.00e+00 -> PASS
[wiring probe] planner with random TCP weights: 3 of 5 windows differ from r11c (SimTCP source); 3 differ between SimTCP and degraded SimTCP (the TCP block reaches the plan, and the source matters)
[score] rp9: 5 windows, 5 arms
arm                      qoe_lin  rebuffer_s stall_count     stalled   startup_s bitrate_mbps     ssim_db       p1203    abandons
ctrl_s0                  11.2562      0.0000      0.0000      0.0000      0.3403     12.4980     20.5393      3.9721      1.0000
clean_sim_s0             11.3664      0.0000      0.0000      0.0000      0.3403     12.6033     20.6239      4.0269      0.8000
clean_deg_s0             11.3664      0.0000      0.0000      0.0000      0.3403     12.6033     20.6239      4.0269      0.8000
aug_sim_s0               11.3175      0.0000      0.0000      0.0000      0.3403     12.5543     20.6224      4.0269      0.8000
aug_deg_s0               11.2697      0.0000      0.0000      0.0000      0.3403     12.5539     20.5423      4.0015      1.0000

paired difference to ctrl (variant - r11c, same seeds and windows; positive = better), mean over windows:
  clean_sim  qoe_lin=+0.1102 rebuffer_s=-0.0000 stall_count=-0.0000 longest_stall_s=-0.0000 stalled=-0.0000 p1203=+0.0548 bitrate_mbps=+0.1053 ssim_db=+0.0846
  clean_deg  qoe_lin=+0.1102 rebuffer_s=-0.0000 stall_count=-0.0000 longest_stall_s=-0.0000 stalled=-0.0000 p1203=+0.0548 bitrate_mbps=+0.1053 ssim_db=+0.0846
  aug_sim    qoe_lin=+0.0612 rebuffer_s=-0.0000 stall_count=-0.0000 longest_stall_s=-0.0000 stalled=-0.0000 p1203=+0.0548 bitrate_mbps=+0.0563 ssim_db=+0.0831
  aug_deg    qoe_lin=+0.0135 rebuffer_s=-0.0000 stall_count=-0.0000 longest_stall_s=-0.0000 stalled=-0.0000 p1203=+0.0294 bitrate_mbps=+0.0559 ssim_db=+0.0030
[score] written /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner/dry/rp9/score.json
[dry] timings stored in /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner/timing_dry.json
estimated full run (3 workers): rollouts 0.6 h + fine-tuning 0.3 h (single process, 10 networks x 8 steps, per-step examples = 1/8 of the total) + play 7.0 h (3000 windows x 31 arms, 25.1 s/window)
  total about 8.0 h wall; pilot validation separately: browser, ~1.5 h per 40 windows (see the .md)
[exp_tcpinfo_planner] done in 35 s
[full] splits ['rp9']: 3000 windows; train 4000 + 400 train6 windows, 6 epochs
estimated full run (3 workers): rollouts 0.6 h + fine-tuning 0.3 h (single process, 10 networks x 8 steps, per-step examples = 1/8 of the total) + play 7.0 h (3000 windows x 31 arms, 25.1 s/window)
  total about 7.9 h wall; pilot validation separately: browser, ~1.5 h per 40 windows (see the .md)
detached launch (resumable: rerun the same line after any kill):
  cd /home/user/fc-abr/abr_v2 && nohup setsid python /home/user/fc-abr-r14/pipeline/r14/exp_tcpinfo_planner.py --full --go --workers 3 --splits rp9 > /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner_full.log 2>&1 &
  watch: tail -f /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner_full.log
  order of evidence: run the browser capture pilot FIRST (--validate-pilot <logs>), so that the aug nets and the _deg arms use the fitted degradation instead of the placeholder.
```

How to read it. Parity (max relative metric difference 0) shows the zero-init planner is r11c. The wiring probe (random TCP weights:
3 of 5 windows differ, and the source - SimTCP vs degraded - changes them) shows the TCP block reaches the plan and that a
net which uses it is sensitive to the source's fidelity. The toy training CE changes (validation CE
1.784 -> 1.79 etc.) and the 5-window paired differences (+0.11 QoE for `clean_sim`, +0.01 for `aug_deg`) are noise: 4 training windows,
5 test windows. `aug` degraded-input CE no longer explodes after the `SD_FLOOR` fix. The synthetic validation block shows
the fit recovers an injected bias/sigma (rate bias 0.18 -> 0.19, cwnd sigma 0.70 -> 0.76, in_flight zero share 0.95 -> 0.97) and that
the acceptance rule rejects a biased estimate; the "offline" numbers on the synthetic log (pred/actual 0.48) are properties of the made-up
fetch times and mean nothing.

## 10. Not verified

* Any property of real browser TCP_INFO in this player (no data on this machine); the session-clock = link-clock assumption.
* The 64-bit `tcp_info` offsets on the worker kernel (fairness-9).
* `dev6` / `devcheck` window caches and the play on them; a Puffer-row training mix; multi-seed training results; the browser hook.
* The statements about Yan et al.'s TCP_INFO ablation are from memory of the paper and were not checked; none of the argument depends on them.
* The planner-share figures cited from `audit_planner.md` / `audit_rp13risk.md` were not re-derived here.
