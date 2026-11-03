## 1. Fairness of the comparison

Auditor "fairness", R14 audit, 2026-11-02. Checkout audited: `/home/user/fc-abr` at commit 691ca83 (read only).
Every number below was re-derived from rows, look files or code in this session; the commands and their output are
quoted. Upstream sources were fetched to an isolated scratch directory and read, never executed: Puffer at commit
7694567 (`src/abr/puffer.{hh,cc}`, `puffer_ttp.{hh,cc}`, `linear_bba.{hh,cc}`, `src/scripts/ttp.py`,
`src/media-server/ws_client.hh`, `src/net/socket.cc`) and dash.js v4.7.4 (`src/streaming/rules/abr/AbandonRequestsRule.js`,
`BolaRule.js`). Sealed rows were never opened; the only sealed artefacts read are `p13_runs/sealed_confirm13/look.json`
and `p13_runs/sealed_test13/look.json` (allowed). Development data used: dev6 rows already on disk (`p8_runs/tune8*`,
`p9_runs/r9i`), the burned RP9 week (`windows6_rp9`, rows in `p10_runs/comps_f0.5`, `p11_runs/t15_rp9`), and two
simulator probes of 20 RP9-week windows each (scripts in
`/tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/fairness/`).

**Verdict.** The comparators are implemented carefully and none of them saw a sealed week, but they are not run at
their best reasonable configuration for the tests they are judged on, and two load-bearing statements in the record are
inaccurate. (1) Every planning comparator's frozen setting was chosen by maximum pooled linear QoE on dev6 (`tune8.py`),
which for RobustMPC, MPC and BOLA selects the most stall-prone end of their own grids; against a RobustMPC configured
for fewer stalls (horizon 8) the registered-type stall tests fail on dev6 (stall count p 0.15, stalled share p 0.17; 15
of 30 per-seed tests missed), so the "beats RobustMPC on every stall metric" result is a property of the tuning
criterion, and RobustMPC's stall tests are exactly the thinnest registered margins. (2) The comparators' abandonment
rule "A1" is not dash.js's AbandonRequestsRule: it adds a stall-projection condition dash.js does not have, lacks
dash.js's stable-buffer skip and usefulness test, and refetches by buffer feasibility instead of by bandwidth; since the
ML's advantage is mostly its own abandonment rule, the comparators' rule is the crux of the stall claims and it is a
bespoke, more lenient rule. (3) The Fugu port is faithful in code (constants, DP, TTP input layout verified against
puffer.cc / puffer_ttp.cc / ttp.py) but its TTP is run far outside its training distribution: the ladder's two top rungs
(3.2-5.8 k packets) lie beyond the 99th percentile of the training chunk sizes (2.2 k packets), the TTP under-predicts
their download times by 20-22% in a probe that persists when the simulator's TCP_INFO estimate is replaced by a
goodput-based one (so it is a data mismatch, not only a simulator artefact, and it will persist in the browser), and
the TTP is trained once on January 2022 whereas Puffer retrains it daily. (4) Dropping TTP-MPC from the pool removed
the only comparator within +0.07 linear QoE of the ML and replaced it by a Fugu that optimises SSIM and loses linear
QoE by 8.5-8.9: the primary linear-QoE test became an order of magnitude easier. The single most important problem for
the ML winning honestly is (1)+(2) together: the stall superiority over the low-stall comparators, the claim's weakest
link, is measured against comparators whose settings and whose abandonment rule were both chosen in ways that make them
stall more than their standard forms would.

### 1.1 Comparator settings maximise QoE and therefore sit at the stall-worst end of their grids (high)

**Evidence.** `pipeline/tune8.py:2` "Equal-budget comparator tuning for PREREG8 (audit finding A3), on dev-select-6
(open data) by pooled linear QoE"; `tune8.py:76-81` `pooled = {k: float(np.mean([r["m"][k]["qoe_lin"] ...]))` ...
`best = max(..., key=lambda k: pooled[k])`. Frozen result `pipeline/p8_runs/comparators8.json`: `"mpc": "mpc|h3|mu32|lowest"`,
`"robustmpc": "robustmpc|h3|mu16|lowest"`, `"bola": "bola|bt6|lowest"`; R13 keeps them (`pipeline/specs13.py:20-29`
`KEEP8 = ("mpc", "robustmpc", "bola", "pensieve_puffer")`, `c8 = specs8.comparators()`; `R13_DESIGN.md:18-19` "stay at
PREREG9's frozen settings").

Re-derived means of every grid point on the same 1500 dev6 windows (physics v4 + A1, the tuning physics), from
`p8_runs/tune8*/dev6_0_1500.jsonl` (160 grid points; script output saved to the scratch directory as `tune8_means.json`):

| comparator | chosen (QoE-max) | QoE | stalled | rebuffer s | stall count | stall-conservative point | QoE | stalled | rebuffer s | stall count |
|---|---|---|---|---|---|---|---|---|---|---|
| RobustMPC | h3 mu16 lowest | 11.412 | 2.73% | 0.588 | 0.121 | h8 mu16 own | 10.818 | 1.20% | 0.547 | 0.104 |
| MPC | h3 mu32 lowest | 12.039 | 11.93% | 0.744 | 0.303 | h8 mu24 lowest | 11.865 | 4.60% | 0.621 | 0.157 |
| BOLA | bt6 lowest | 11.461 | 2.40% | 0.570 | 0.119 | bt12 lowest / bt15 lowest | 10.943 / 6.283 | 2.00% / 1.53% | 0.568 / 0.552 | 0.114 / 0.108 |

RobustMPC's chosen point is among the three most stall-prone of its 18 grid points (only the h3 "own"-startup
variants stall more: 2.93% and 3.07%); BOLA's is the most stall-prone of its 10; MPC's h3 points stall in 12-15% of
windows against 4.6-4.9% at h8.

The ML of that era (r9i = PREREG9's final9, `p9_runs/r9i/dev6_0_1500.jsonl`, 5-seed mean: QoE 12.323, stalled 0.91%,
rebuffer 0.535 s, stall count 0.1005, longest 0.037 s) against these points with the project's own statistic
(`common.clustered_bootstrap`, one-sided, recording-clustered, 10,000 resamples, seed 13050; command run from
`abr_v2` with `PYTHONPATH=abr_v2/src:pipeline`, output in
`/tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/tasks/bggie4oka.output`):

```
== r9i (5-seed mean) vs robustmpc|h3|mu16|lowest (the frozen setting)
    qoe_lin +0.9111 p0.0001 | rebuffer_s +0.0521 p0.0001 | rebuffer_ratio +0.0003 p0.0001 | stall_count +0.0201 p0.0001 | longest_stall_s +0.0485 p0.0001 | stalled +0.0183 p0.0001
    per-seed tests missed (of 30): 0
== r9i (5-seed mean) vs robustmpc|h8|mu16|own
    qoe_lin +1.5048 p0.0001 | rebuffer_s +0.0116 p0.0473 | rebuffer_ratio +0.0001 p0.0410 | stall_count +0.0035 p0.1483 MISS | longest_stall_s +0.0125 p0.0311 | stalled +0.0029 p0.1686 MISS
    per-seed tests missed (of 30): 15
== r9i (5-seed mean) vs robustmpc|h8|mu16|lowest
    ... stall_count +0.0041 p0.1110 MISS | ... stalled +0.0036 p0.1254 MISS      per-seed tests missed (of 30): 10
== r9i (5-seed mean) vs robustmpc|h5|mu16|own
    ... stalled +0.0056 p0.0451                                                  per-seed tests missed (of 30): 9
== r9i (5-seed mean) vs bola|bt15|lowest
    qoe_lin +6.0395 p0.0001 | ... | stall_count +0.0075 p0.0117 | ... | stalled +0.0063 p0.0224   per-seed missed: 0
== r9i (5-seed mean) vs mpc|h8|mu24|lowest
    qoe_lin +0.4575 p0.0001 | ... | stalled +0.0369 p0.0001                     per-seed missed: 0
```

The ML Pareto-dominates every point (it keeps a QoE lead of +0.9 to +1.5 over every RobustMPC setting), but the
intersection-union stall tests against RobustMPC pass only at the QoE-tuned setting. The registered record shows the same
thinness at the frozen setting: RP10's weakest test was RobustMPC rebuffer time +0.035 s p 0.0025 (`PARTB8_REPORT.md:1065-1070`);
test13's weakest was RobustMPC stall count, seed 3, p 0.031 (`p13_runs/sealed_test13/look.json`, re-read: `('s3',
'robustmpc', 'stall_count', +0.0093) p 0.0313`; mean p 0.0030).

**Why it matters.** The claim is "beats every comparator on every metric". A comparator's configuration is part of
its definition, and here the configurations were chosen by the one criterion (QoE) that pushes them off the stall
tests. The paper must say "RobustMPC, MPC and BOLA at their QoE-tuned settings"; a reviewer who re-tunes RobustMPC for
stalls will not reproduce the stall superiority. For RP13 nothing can change (frozen); the risk is that the thin
RobustMPC/BOLA margins are structural, not accidental.

**Fix and test.** In `PREREG_R14.md` register each planning comparator at two frozen settings, the QoE-max one and a
stall-conservative one chosen by a pre-stated rule (e.g. minimum dev stalled share subject to QoE within 1.0 of the
QoE-max point: RobustMPC h8, MPC h8, BOLA bt12), and require the ML to beat both, or state the claim as Pareto
dominance (higher QoE and no more stalls) and test it as such. New script `pipeline/tune14.py` (new file): the
`tune8.py` grid replayed under physics v5 on development weeks with every stall metric written next to the QoE, so the
frontier is on record; then `r13.score`-style tests against both settings before the freeze. Development data only.

### 1.2 The comparators' "A1" is not dash.js's AbandonRequestsRule (high)

**What the record says.** `pipeline/PREREG4.md:65` "The rule is dash.js's AbandonRequestsRule semantics at dash.js
defaults"; `abr_v2/src/abr/eval/abandon.py:1` "Player abandonment rule A1 (PREREG4 section 3.6): dash.js
AbandonRequestsRule semantics at dash.js defaults"; `FINAL_REPORT_2026.md:71` "The comparators run under dash.js's
standard abandonment rule (A1)"; `:107` "The comparators run as in dash.js (rule A1). This is their standard player";
`AUDIT_2026-10-20.md:177` "rule A1 (`abandon.py`) applied identically to every controller" under "Checked and found
sound". `R13_DESIGN.md:27-28` and `PREREG_R13.md:30` repeat "the player's standard abandonment rule A1".

**What the code does** (`abandon.py:89-100`, the page `realplayer13/player.html:68-86` is the same formula):
```
projected = sizes[rung] / est if est > 1e-9 else float("inf")
left = buffer_s - k
if projected > ABANDON_MULTIPLIER * seg_s and projected - k > left:
    ... for r in range(rung - 1, 0, -1): if est > 1e-9 and sizes[r] / (SAFETY * est) <= room: new = r; break
```
checked at every whole second after the request (`MIN_ELAPSED_S = 1.0`, `abandon.py:25`).

**What dash.js v4.7.4 does** (`AbandonRequestsRule.js`, fetched 2026-11-02):
- line 82-86: `const stableBufferTime = mediaPlayerModel.getStableBufferTime(); const bufferLevel = ...; if (bufferLevel >
  stableBufferTime) { return switchRequest; }` -- the rule is skipped whenever the buffer is above the stable buffer
  time (default 12 s); there is no other buffer term;
- line 108-116: after `minLengthToAverage` (5) throughput samples and more than `graceTimeThreshold` (500 ms) since the
  first byte, `estimatedTimeOfDownload = bytesTotal * 8 / measuredBandwidthInKbps / 1000`; `if (estimatedTimeOfDownload <
  segmentDuration * abandonMultiplier || quality === 0) return switchRequest;`
- line 120-128: `quality = abrController.getQualityForBitrate(mediaInfo, measuredBandwidthInKbps * bandwidthSafetyFactor,
  streamId)`; `estimateOtherBytesTotal = bytesTotal * bitrateList[newQuality].bitrate / bitrateList[current].bitrate`;
  `if (bytesRemaining > estimateOtherBytesTotal) { switchRequest.quality = newQuality; ... }`.

Differences, in order of weight: (i) the study abandons only when a stall is projected (`projected - k > left`);
dash.js abandons any download projected at 1.8 times the segment duration while the buffer is at or below the stable
buffer time (12 s), which with this player's 15 s cap and 4 s segments is nearly always (the buffer at a request is at
most 11 s: `player.html:137-139`, `simulator.py:154-160`); (ii) dash.js refuses an abandonment that would not save
bytes (`bytesRemaining > estimateOtherBytesTotal`); the study has no such test for the comparators (its ML rule has one,
`abandon10.worth_it`); (iii) the refetch target is the highest quality whose *bitrate* is at most 0.9 x the measured
bandwidth in dash.js, against the highest rung whose *real size* downloads within the remaining buffer at 0.9 x the
estimate, else the lowest, in the study; (iv) timing and estimator: 5 progress samples and 0.5 s after the first byte,
mean of the running throughputs since the first byte, against whole seconds since the request including the round trip.
The `ABANDON_MULTIPLIER 1.8` and `SAFETY 0.9` constants do match (`abandon.py:23-24`).

**Why it matters.** "Most of the win comes from using in-download progress (abandonment)" (`FINAL_REPORT_2026.md:106`;
PREREG9's ablation `PARTB8_REPORT.md:667-689`: comparators given the ML's trigger close most of the stall gap), and the
R9 design note motivates the ML's rule by "the player's rule A1 ... abandons late" (`PARTB8_REPORT.md:440-441`). The
comparators' lateness is partly this implementation: a dash.js player would abandon a projected-slow 16 Mb/s download
with 10 s of buffer; the study's A1 lets it run until a stall is projected. The direction of the net effect on the
stall tests is not measured here (dash.js also refetches higher, by bandwidth), but the statement "as in dash.js" is
false as written, and the comparators' standard-player behaviour is the one thing the stall claims rest on.

**Fix and test.** New module `abr_v2/src/abr/eval/abandon_dashjs.py` implementing the v4.7.4 rule (stable-buffer skip
at 12 s, 5 samples / 0.5 s after the first byte, 1.8 x duration on the total estimate, the bytes-remaining test,
bandwidth-based refetch at 0.9), and the same rule in a new page variant for the browser; parity test between the two
on synthetic traces as `realplayer13/tests/test_abandon11_parity.py` does for the ML's rule. Run the R13 pool under it
on the burned RP9 week (3000 windows, physics v5) and in a browser pilot of the same kind as R13-pilot2 (81 windows);
report both rules' stall and QoE means. In `PREREG_R14.md` make the dash.js rule the comparators' player rule (or
register both as arms) and correct `FINAL_REPORT_2026.md:71,107`, `R13_DESIGN.md:27`, `PREREG_R13.md:30` to describe the
rule actually used ("a dash.js-style abandonment rule: 1.8 x duration and a projected stall; buffer-feasible refetch").

### 1.3 Fugu's TTP: trained once on January 2022, never on chunks this large; optimistic on the top rungs in a way that is mostly a data mismatch, not the simulator (high)

**Code fidelity, verified.** `fugu13.py` constants (`:39-48`) equal `puffer.hh:19-27` (8 past chunks, horizon 5,
rebuffer coefficient 20, SSIM-difference coefficient 1, unit 0.5 s, 20 as the last sending-time index, eps 1e-5) and
`puffer_ttp.hh:15` (`BAN_PROB_ = 0.5`); `fugu13.time_bin` (`:57-59`) equals `ttp.py:122-126` (`floor((t + 0.25)/0.5)`
clipped to `BIN_MAX = 20`, `DIM_OUT = 21`, `ttp.py:48-50`); the buffer discretisation `int((buf + 0.25)/0.5)` equals
`puffer.cc:204-207`; `n_buf 30`, `chunk_len 8` follow from `WebSocketClient::MAX_BUFFER_S = 15.0` (`ws_client.hh:129`) and
4.004 s. The DP (`fugu13.py:239-267`) matches `puffer.cc:134-194` (`get_qvalue`: SSIM of the current format, the
switching term except at `i == 0 and is_init_`, expectation over `st` of `value(i+1) - 20 x rebuffer`; the branch at
`puffer.cc:184-186`, `if (curr_buffer - st == 0) real_rebuffer = ... * 0.25`, is a no-op because `rebuffer` is 0 there).
The TTP input layout and padding (`fugu13.py:177-191`) match `puffer_ttp.cc:138-186`; the ban/last-bin logic
(`fugu13.py:223-232`) matches `puffer_ttp.cc:251-277` and `deal_all_ban` (`puffer.cc:109-132`). The repository's parity
test runs and passes: `cd abr_v2 && python -m pytest ../pipeline/tests13/test_fugu13.py -q` -> `2 passed in 3.86s`
(note: its reference `puffer_cc` at `test_fugu13.py:18-53` is a Python transcription of puffer.cc, which I compared
line by line; it is a self-consistency test of the tabulated DP, not an execution of Puffer's code).

**Data mismatch.** Training chunk sizes (`pipeline/p13/tcp_stats.json`): `"size_pkts_q50_q99_max": [439.9, 2163.3,
6924.5]`. This ladder's real segment sizes (re-derived from `LadderConfig.with_real_sizes`, kbit x 1000 / 8 / 1500):
```
rung 5   6000 kbps: packets mean 2056 min 1948 max 2161
rung 6  10000 kbps: packets mean 3420 min 3232 max 3591
rung 7  16000 kbps: packets mean 5466 min 5211 max 5772
```
Rungs 6 and 7, which carry most of the bitrate, are beyond the 99th percentile of what the TTP ever saw; rung 5 sits at
it. The TTP is trained once on TRAIN 2022-01-01..14 (`p13/fugu_ttp.meta.json` `"data": "Puffer TRAIN 2022-01-01..14"`;
`puffer13.py:167-170` refuses non-TRAIN days) and tested on 2023-02, 2023-11, 2023-12 traffic, whereas Puffer's
`ttp.py:33-35` is a continual-learning recipe (`CL_MAX_DATA_SIZE = 1000000`, `CL_DISCOUNT = 0.9`, `CL_MAX_DAYS = 14`)
retrained daily; the port also samples days uniformly (`puffer13.py:21,41`, 72,000 rows a day) and early-stops on a 5%
hold-out (`fugu13_train.py:30-33`) where Puffer trains 500 epochs (`ttp.py:30`). Only the epochs/hold-out difference is
disclosed (`R13_DESIGN.md:48-51`).

**Measured bias.** LEDGER line 384 (R13-fugu): "predicted mean download time 1.30 s vs actual 1.66 s for chunks >3000
packets (about 25% under)". That was a measurement, not a correction: nothing in `fugu13.py` or `specs13.py` adjusts the
TTP (the brief's "was calibrated for it" is not what happened). Re-derived on 20 RP9-week windows (`probe_rp9.py 20
fugu`, physics v5 + A1, Fugu on `SimTCP`, 891 decided-and-delivered chunks; predicted = mean of the step-0 distribution
of the chosen rung, bin 20 taken as 10 s):
```
  size     0-1000    pkts: n  148  predicted mean 0.428 s  actual mean 0.433 s  ratio pred/actual 0.987  rungs 0-4
  size  1000-2200    pkts: n  129  predicted mean 1.070 s  actual mean 1.223 s  ratio pred/actual 0.875  rungs 4-5
  size  3000-4000    pkts: n  117  predicted mean 1.085 s  actual mean 1.389 s  ratio pred/actual 0.781  rung 6
  size  4000-        pkts: n  497  predicted mean 0.988 s  actual mean 1.239 s  ratio pred/actual 0.797  rung 7
  all: predicted 0.919 actual 1.123; share of chunks with actual > predicted: 0.669
```
With `SimTCP`'s delivery rate replaced by the previous chunk's measured goodput (what an application-limited TCP sender
reports; `probe_ttp_dr.py 20`): ratios 1.028, 0.986, 0.780, 0.856. The rung-4/5 optimism disappears, the rung-6/7
optimism stays. So about two thirds of the top-rung bias is the size extrapolation (plus the convexity of time in rate
over a 1-2 s transfer), which real TCP_INFO in the browser will not remove; `R13_DESIGN.md:78-79` ("it can only flatter
Fugu's predictor in the simulator") is contradicted in direction for the top rungs. Fugu's resulting behaviour in the
same probe: `qoe_lin 4.43 bitrate 10.15 switches 30.2 p1203 2.92 stalled 0.10 abandons 1.45` per window; in the
registered looks it stalls in 6-10 points more of the windows than the ML (`look.json` mean-unit `stalled` diff vs fugu:
confirm13 +0.0639, test13 +0.0944; LEDGER line 385: Fugu stalled 6.3% vs r11c 0.7% on rp9), the opposite of what Yan et al.
(NSDI 2020) report for Fugu in deployment (from the paper, not re-verified here).

**Why it matters.** The "real Fugu" in the pool is handicapped on this ladder by its own predictor: it buys 10-16 Mb/s
chunks it believes are 20% faster than they are, stalls, and is then abandoned by A1 1.45 times a window. Wins over it
on stalls and P.1203 are therefore not evidence against Fugu as deployed, and the handicap travels to RP13. Fugu's
loss on linear QoE (section 1.4) is a different matter (its objective).

**Fix and test.** (a) A TTP trained for this ladder: `pipeline/ttp8_train.py`-style simulator rollouts of the R13 pool
on TRAIN windows with this player's fetch times as labels and the 62-input layout, plus the Puffer rows, so the size
range is covered; or at least (b) a disclosed size-bin correction (scale each format's predicted distribution by the
development-measured ratio per size bin) as a second Fugu arm. Test: the probe above on the burned RP9 week (ratios
within 0.95-1.05 in every bin), then `r13.score` of r11c against the corrected Fugu; report Fugu's stall share before
and after. Disclose the data age and the absence of daily retraining in `R13_DESIGN.md` section 2b regardless.

### 1.4 Dropping TTP-MPC removed the only close linear-QoE competitor; Fugu is a strawman for linear QoE (high)

**Evidence.** `R13_DESIGN.md:14-15`: "TTP-MPC and TTP-MPC6 leave the pool: they were stand-ins for Fugu". The ML's
linear-QoE margins over TTP-MPC in the record: RP9 real +0.0130, p 0.107, the one failed test (`PARTB8_REPORT.md:785,811`);
RP10 real +0.068 (`:1064`). On the burned RP9 week under physics v5 (re-derived from `p11_runs/t15_rp9/rp9.jsonl` = r11c,
confirmed by `p11_specs/cand_r11c.json` `"thr_scale": 1.5, "guard_s": "inf", "min_k": 1.0, "steady_min_k": 1.0,
"persist": 1`, and `p10_runs/comps_f0.5/rp9_0_3000.jsonl`, 3000 windows, seed 13050):
```
r11c 5-seed mean on rp9 (sim v5): qoe 13.6961 bitrate 14.266 stalled 0.0074
  vs ttp_mpc          comp qoe 13.626 | qoe_lin +0.0697 p0.0001 | bitrate_mbps -0.0073 p0.9561
  vs ttp_mpc6         comp qoe 13.622 | qoe_lin +0.0745 p0.0001
  vs mpc              comp qoe 13.377 | qoe_lin +0.3188 p0.0001
```
In the registered R13 looks the nearest linear-QoE comparator is MPC: `look.json` mean-unit `qoe_lin` diff vs mpc
+0.3232 (confirm13), +0.4631 (test13); vs fugu +8.8911 and +8.5176, with `bitrate_mbps` +3.71 / +3.45 and the secondary
`ssim_qoe` -0.2934 / -0.1442 (p 1.000). Fugu's linear QoE is 4.71 against r11c's 13.70 on rp9 (LEDGER line 385) because
it optimises SSIM dB - |dSSIM| - 20 x stall over a table whose top-rung steps are 0.50 and 0.47 dB
(`p13/ssim_ladder.json` mean dB per rung 14.19, 15.37, 16.40, 17.95, 18.78, 20.07, 20.57, 21.04) and switches on
30 of 49 chunks a window (probe above).

**Why it matters.** The headline "beats a professional pool on linear QoE" was decided in RP9/RP10 at +0.013 / +0.068
against TTP-MPC and is decided in R13 at +0.3-0.5 against MPC, with a Fugu that is not trying to win that metric. The
hardest QoE competitor the study ever had is no longer tested, and the pool change coincided with the move to a new
registration. This is disclosed as a design decision but not as a change in difficulty.

**Fix and test.** Register TTP-MPC (frozen since PREREG9, `p8_runs/comparators8.json`, no new tuning) and/or a
"Fugu-linear" arm (Puffer's DP with the study's linear objective, the brief's section 4 candidate) as primary
comparators in `PREREG_R14.md`; keep Fugu with its SSIM objective and report its linear-QoE loss as the objective
conflict it is, not as a QoE win. Test on development weeks with `r13.score` before the freeze; the expected weakest
QoE margin is the one against TTP-MPC and must be reported as such.

### 1.5 The "comparator + ML trigger" arm is not registered; the asymmetry is disclosed, but not where the headline is read (medium)

**Evidence.** The only ablation is `PARTB8_REPORT.md:667-689`: dev6, physics v4, r9i's seed-0 trigger at threshold
0.24, the PREREG9 pool (`p9_runs/abl9i/target_r9i_vs_trig_dev6.json`), "r9i passes 193 of 288 tests on dev6" against
the trigger-equipped comparators. Nothing of the kind exists for physics v5, for r11c's threshold (1.5 x), for Fugu or
BBA, or in the browser (`ls p10_runs p11_runs p13_runs | grep -i "abl\|trig"` -> only `trigeval_abandon10.log`). The
registered secondary tests are SSIM-QoE and SSIM variation only (`claim13.py:31` `SECONDARY = {"ssim_qoe": True,
"ssim_var_db": False}`); `specs13.POOL` has no trigger arm; the browser harness runs the ML's rule only for the ML slot
(`realplayer13/control.py:77-79` `if "abandon" not in spec: return None`; `player.html:148` `d.rule === "ml"`).
Disclosure: present in `FINAL_REPORT_2026.md:71,103-108`, `PREREG9.md:166-168`, `PREREG_RP10.md:58`, `R13_DESIGN.md:27-28`,
`PREREG_R13.md:30`; absent from the title and verdict (`FINAL_REPORT_2026.md:1,8-9` "The ML controller beats six ABR
algorithms in simulation and in a real browser"), from `PREREG_R13.md` sections 3-5 and from `R13_DESIGN.md` section 4
(the test list), i.e. from the places a reader takes the claim from.

**Answer to the brief's question.** Yes: a registered secondary arm "comparator + ML trigger" (RobustMPC, BOLA, Fugu,
MPC with `fetch_learned11` at the ML's thresholds) in the simulator looks, and "ML planner + A1" as a third arm, are
the only way the paper can quantify the planner's share on registered data; the current evidence for "most of the win
is the trigger" is a stale dev6/v4 table. Cost: six more controllers a window in the simulator (cheap); in the browser
a pilot only (lanes), unless the final test's budget allows it.

**Fix and test.** New builder path (new file `pipeline/specs14.py`) attaching `fetch_learned11` to a comparator spec
and a `MeasuredSession` variant that runs the ML's rule for a comparator slot; parity test as for the ML; register the
arms as secondary in `PREREG_R14.md`; add the one clause to the title and verdict ("as they run in dash.js's player").
This overlaps with task 6 (the planner's contribution) and should be designed with it.

### 1.6 BBA (and BOLA) decide on a buffer up to 4 s higher than the one their download will start with; the A1 planning correction was applied to every planner but not to the buffer-map rules (medium)

**Evidence.** The player decides before the full-buffer wait: `realplayer13/player.html:134-139` "decide first, then
wait, as the simulator does ... `for (let w = bufferS() + cfg.segment_duration_s - cfg.buffer_cap_s; w > 0.001; ...)
await sleep(w)`"; `simulator.py:154-160`. Planners were corrected for it (`comparators8.py:7-11,33-37`
`start_buffer = min(buffer_s, cap - segment)`; `fugu13.py:233-236` `buf = min(buf, cap - segment)`), BBA was not
(`fugu13.py:286-287` `buf = min(max(state.buffer_s, 0.0), cap)`) nor BOLA (`classics.py:145` `n_buf = state.buffer_s /
segment`). Puffer's BBA decides at send time on the buffer it has then (`linear_bba.cc:21-22,55-59`), and with a 4.004 s
segment under the 15 s cap this player never sends with more than 11 s of buffer, below BBA's upper reservoir of 12 s
(`linear_bba.hh:15-16` 0.2 / 0.8 of `MAX_BUFFER_S`). Probe on 20 RP9-week windows (`probe_rp9.py 20`, physics v5 + A1):
```
bba (specs13: decision-time buffer): qoe_lin 12.1093 bitrate_mbps 13.4036 switches 10.75 p1203 4.1004 rebuffer_s 0.4511 stalled 0.1000 ssim_db 20.8397 ssim_var_db 2.0768 ssim_qoe 18.6211 abandons 1.30
bba fed the send-time buffer:        qoe_lin  8.1603 bitrate_mbps  8.9791 switches  6.95 p1203 4.0798 rebuffer_s 0.4511 stalled 0.1000 ssim_db 20.4809 ssim_var_db 1.8721 ssim_qoe 18.4630 abandons 1.25
```
The BBA in the pool reaches its upper reservoir only because it sees a buffer it will not have at send; fed the
send-time buffer it tops out at rung 6 (bitrate 9.0 against 13.4 Mb/s, QoE 8.2 against 12.1). Stalls are identical
in these 20 windows (two stalled windows, same rebuffer), but a BBA that requests 16 Mb/s chunks with 11 s of buffer
is the one that A1 abandons 1.3 times a window.

**Why it matters.** Which BBA is "Puffer's BBA" decides the P.1203-vs-BBA test, the expected weakest browser test
(LEDGER line 389: +0.024 on 81 windows, p 0.20; line 392), and the mean-SSIM non-inferiority against BBA (confirm13
`ssim_db` -0.107, test13 -0.146 against a 0.2 dB margin). The present choice makes BBA stronger on QoE, bitrate and SSIM
(harder for the ML there) and more stall-prone (easier for the ML on stalls); it is undisclosed and inconsistent with
the correction applied to the planners. For BOLA at target 6 s the effect is small (its top rung is reached at 6 s).

**Fix and test.** Decide and disclose: either feed BBA and BOLA the send-time buffer (`min(buffer, cap - segment)`
while playing, a one-line wrapper, new file) as "Puffer's/dash.js's rule in this player", or keep the decision-time
buffer and say so in `R13_DESIGN.md` section 1; register the chosen form in `PREREG_R14.md`, with the other as a
disclosed arm. Test: the probe on the full burned RP9 week (3000 windows) and in a browser pilot; report BBA's stall
share, bitrate and P.1203 under both.

### 1.7 "Pensieve-Puffer" is this study's A2C re-implementation at a small budget, trained without the rule it is evaluated under (medium)

**Evidence.** `abr_v2/src/abr/policy/pensieve.py:1-8` "A faithful re-implementation trained IN THIS substrate";
`pipeline/pensieve4_train.py:2-9` physics v4, 5000 updates of 4 episodes, TRAIN hash positions 0..8999, selection on
TRAIN 9000..9499; `abr/training/pensieve_rl.py:31-32` `updates: int = 5000`, `episodes_per_update: int = 4`;
`p4_models/pensieve_puffer.json` released seed 42 at `best_update 3000`. It was trained without rule A1
(`AUDIT_2026-10-20.md:101-116`, finding A4); the A1-retrained seeds were worse and were dropped by Amendment 2
(`comparators8.json` `"pensieve": "p4"`; re-derived dev6 means: `pensieve_p4 qoe 11.825 stalled 10.20%` against
`pensieve8|s0..s4 qoe 11.10-11.42 stalled 17.7-21.9%`). It is evaluated under physics v5 with A1 and the drain cost.
Result in every look: below plain MPC on QoE and 2-4 x its stalls (test9 `PARTB8_REPORT.md:644-648`: Pensieve 12.911 /
rebuffer 0.250 against MPC 13.082 / 0.108; rp9 v5 re-derived: Pensieve stalled 5.50% against MPC 5.90%, QoE 13.243
against 13.377). No sealed week was seen: `windows4_train` is built from `puffer.SPLITS3["train"]` (`puffer4.py:110`,
`puffer.py:43` = 2022-01-01 for 14 days); every sealed week is in 2022-03 or later (list in "found sound").

**Why it matters.** The name says Puffer's deployed Pensieve; the object is a 20,000-episode A2C agent trained in a
simulator whose physics and abandonment rule differ from the evaluation's. It is the weakest comparator on stalls by
far, and a reviewer will ask whether it is Pensieve at all. It also saw none of the browser's reality.

**Fix and test.** Rename and describe it in the paper and `R13_DESIGN.md` ("Pensieve, A2C re-implementation trained on
Puffer traces in the study's simulator (v4, no A1), 20,000 episodes"); as a disclosed hardening arm, a retrain under
physics v5 with A1 and a budget stated in advance (development data only, selected on TRAIN-select), kept only if it
beats the PREREG4 checkpoint on dev QoE (the Amendment 2 rule).

### 1.8 BOLA's throughput safeguard and parameters differ from dash.js's (low)

**Evidence.** `classics.py:151-154` "dash.js safeguard, applied unconditionally as the deployed rule does ... `return
min(best_r, self._throughput_cap(state))`". dash.js v4.7.4 `BolaRule.js:462-467`: `if (quality > bolaState.lastQuality
&& quality > qualityForThroughput) { // only intervene if we are trying to *increase* quality to an *unsustainable*
level ... quality = Math.max(qualityForThroughput, bolaState.lastQuality); }` -- it intervenes only on upward switches
and never below the last quality. dash.js's Lyapunov parameters come from `bufferTime = Math.max(stableBufferTime,
MINIMUM_BUFFER_S + MINIMUM_BUFFER_PER_BITRATE_LEVEL_S * bitrates.length)` (`:52-53,99`: 10 + 2 x 8 = 26 s) and
`gp = (utilities[highest] - 1) / (bufferTime / MINIMUM_BUFFER_S - 1)`, `Vp = MINIMUM_BUFFER_S / gp` (`:106-107`);
the study derives them from a dev-tuned 6 s target (`classics.py:113-118`, `comparators8.json` `bt6`). The utility
`ln(S_m/S_0) + 1` does match (`BolaRule.js:86,118`). Direction: the unconditional cap makes the study's BOLA more
conservative than dash.js's (fewer stalls, lower bitrate), so it does not flatter the ML on stalls; the 6 s target makes
it a stronger QoE competitor than dash.js's default on a 15 s cap. The docstring's "as the deployed rule does" and
`R13_DESIGN.md:16-17` "as dash.js runs it" are inaccurate. **Fix:** wording, or a dash.js-faithful BOLA as a disclosed
arm in R14.

### 1.9 `tcpinfo.py`'s struct offsets are not covered by the test its docstring cites (low)

**Evidence.** `realplayer13/tcpinfo.py:4` "checked in `tests/test_tcpinfo.py` against bytes_acked on a loopback
transfer"; `find /home/user/fc-abr -name "test_tcpinfo*"` -> nothing; `realplayer13/tests/` holds only the two
abandonment parity tests. The field set matches Puffer's `socket.cc:282-286` (`tcpi_snd_cwnd`, `unacked - sacked -
lost + retrans`, `tcpi_min_rtt`, `tcpi_rtt`, `tcpi_delivery_rate`). My loopback check on this kernel (client side, after
receiving 300,000 bytes): `cwnd 10.0, in_flight 0.0, min_rtt_us 135.0, rtt_us 135.0, delivery_rate_Bps 0.0, bytes_acked
1.0` -- plausible for an idle receiver, so offsets 24-36, 68, 80, 148 are consistent; the 64-bit `delivery_rate` at
offset 160 and `bytes_acked` at 120 were not exercised on the sending side. Fugu's browser inputs depend on these
offsets being right on the worker machines' kernels. **Fix:** add the test (new file) that sends data from the socket
under test and asserts `bytes_acked == bytes sent` and `delivery_rate > 0`; run it in `rp13_machine_setup.sh`.

### 1.10 Fugu's startup rule and the TCP_INFO estimate's direction were settled on 30-60 windows (low)

**Evidence.** LEDGER line 384: startup "lowest" chosen on QoE 4.56 against 4.36 "(30 windows)"; the TTP bias measured
on "60 rp9 windows". `R13_DESIGN.md:78-79` asserts the estimate "can only flatter Fugu's predictor in the simulator";
section 1.3's probe shows the opposite sign for the top rungs. `tcp_stats.json` `inflight_over_cwnd 0.0`
(`inflight_zero_share 0.972`) and `cwnd_over_bdp 4.50` are medians of Puffer's own send-time records and are therefore
in-distribution, which is sound. **Fix:** restate 2d as a limit of unknown sign, and re-choose Fugu's startup rule on a
full development week (3000 windows) before R14's freeze.

### What I checked and found sound

- **No comparator saw a sealed week.** Fugu's TTP: TRAIN 2022-01-01..14 only (`p13/fugu_ttp.meta.json`; `puffer13.py:20,
  167-170`). Pensieve: `windows4_train` positions 0..8999, validation 9000..9499 (`pensieve4_train.py:26`;
  `puffer4.py:110` streams `SPLITS3[split]`; `puffer.py:43` `"train": _days("2022-01-01", 14)`). MPC, RobustMPC, BOLA:
  tuned on dev6 = 2022-02-15..21 (`tune8.py:2`; `puffer6.py:10-11`). SimTCP ratios: TRAIN (`tcp_stats.json` `"source"`).
  Fugu's startup rule: 30 windows of RP9's week, 2024-07, burned since LEDGER line 382-383 (R11-start / R13-start).
  Sealed weeks, from the protocols and `TEST_LOOKS.jsonl`: 2022-03 (PREREG4 dev-select), 2022-04 (dev5), 2022-06
  (test4), 2022-09 (test5), 2022-11 (confirm6), 2023-01 (test6), 2023-03 (test7), 2023-08 (RP1), 2023-10 (confirm8),
  2024-01 (test8), 2023-05 (confirm9), 2024-06 (test9), 2024-07 (RP9), 2024-04 (RP10), 2024-08 (S11), 2023-11
  (confirm13), 2023-02 (test13), 2023-12 (RP13). None overlaps 2022-01-01..14 or 2022-02-15..21.
- **Fugu port constants, DP, TTP input layout, ban logic, 21 bins, SSIM objective** against puffer.hh/cc,
  puffer_ttp.hh/cc, ttp.py (section 1.3, first paragraph); `ssim_db` clamp [0, 60] (`fugu13.py:48,53-54`;
  `abr_algo.hh:11-12` `MAX_SSIM = 60`, `MIN_SSIM = 0`); the parity test passes (2 of 2). Planning buffer
  `min(buffer, cap - segment)` for Fugu is the right value for this player and is disclosed (`R13_DESIGN.md:63-65`).
  The first decided chunk is scored with the switching term because chunk 0 (forced lowest for every controller) is a
  past chunk, which matches puffer.cc's `is_init_` semantics for a second chunk.
- **Fugu's TCP_INFO in the browser.** `server.py:97` `protocol_version = "HTTP/1.1"` (keep-alive); `:139-145` TCP_INFO
  read when the segment request arrives (Puffer's send-time semantics for past chunks); `control.py:101-131` `RealTCP`
  (the chunk about to be chosen gets the live connection's reading at decision time, or the latest request's reading
  after an abandonment closed the connection, else `(0, 10, 0, 0, 0)`); disclosed at `R13_DESIGN.md:67-70,85-87`.
  Field set equals Puffer's (`socket.cc:282-286`). Caveat: the live reading is taken before the full-buffer wait, up to
  4 s before the send, and `in_flight` at that moment is 0, which is in-distribution (97% of Puffer's records).
- **BBA against `linear_bba.cc`**: reservoirs 0.2 / 0.8 (`linear_bba.hh:15-16` = `specs13.py:23`), `MAX_BUFFER_S 15`
  (`ws_client.hh:129` = `fugu13.py:43`), largest/smallest chunk by real size, the linear `max_serve_size`
  (`linear_bba.cc:62-65` = `fugu13.py:296-297`). Puffer picks the highest-SSIM chunk under the size; the port picks the
  largest rung under it (`fugu13.py:298-299`); the SSIM table is monotone in rung except four inversions of at most
  0.01 dB (rung 2 vs 1 at segments 34, 40, 42, 43), so the two agree to within those. Huang et al. 2014's BBA-0 uses a
  90 s reservoir and a 216 s upper reservoir on a 240 s buffer (37.5% / 90%; from the paper, not re-verified here); Puffer's 20% / 80% of 15 s is Puffer's
  choice, and the study uses Puffer's, as stated (`R13_DESIGN.md:21-23`). The upper-reservoir issue is section 1.6.
- **MPC / RobustMPC against Yin et al. 2015.** Harmonic-mean forecast (`comparators8.py:101-105`), robust discount by
  the largest recent relative error (`classics.py:201-215`), linear QoE with the switching term, real segment sizes,
  horizon and `mu` tuned, planning from the send-time buffer (A1). The metric's rebuffer weight 16 = R_max follows Yin's
  QoE_lin convention (`config.py:72-75`). Caveat (not a finding): the throughput window is the state's 10-sample history
  (`config.py:86` `window: int = 10`; `simulator.py:257`), not Yin's 5, and was not in the grid.
- **A1 in the page equals A1 in the simulator** (`player.html:26,68-86` against `abandon.py:23-25,89-100`; the page uses
  the live buffer where the simulator uses `buffer_s - k`, equivalent while playing). The deviation from dash.js is
  section 1.2.
- **Browser session order** is shuffled per window from a fixed seed (`play.py:5,96`; `gate_r13.py:58` `ORDER_SEED`), so
  no controller systematically plays first on a lane.
- **The comparators' rows and the ML's are scored by the same code path** (`r13.play_one`, `gate_r13.py:202-205`);
  comparators get `fetch_a1` because their built policies carry no `fetch_rule` (`specs13.py:71`; `r13.py:63`).
- **Locks cover the comparator artefacts**: `lock_r13.py:22-26` lists `p13/fugu_ttp.json`, `p13/ssim_ladder.json`,
  `p13/tcp_stats.json`, `fugu13.py`, `specs13.py`, `tests13/test_fugu13.py`; `comparators8.json` is in S11's base set
  (`lock_r13.py:3-4`, not re-verified here; task 4).

### Not verified / open

- The direction and size of the dash.js-faithful abandonment rule's effect on the comparators' stalls (section 1.2):
  requires the new rule and a 3000-window development run; not run here (20-window limit).
- Whether the frozen RobustMPC/BOLA settings remain the stall-worst under physics v5 and against r11c: the tune8 rows
  are physics v4 and the ML rows are r9i's; the v5 grid was never played. Expected to hold (the ordering is a property
  of horizon and buffer target), not shown.
- Fugu's behaviour in the real browser (real TCP_INFO, A1-closed connections): no Fugu pilot rows are in the repository
  (`realplayer13/runs/` holds R11-era runs only; LEDGER lines 387, 389 cite local files). The size-extrapolation bias is
  expected to persist there (it survives the goodput-based estimate), not measured.
- The SSIM table's effect on Fugu and BBA is "one content, sizes from another encode" (`R13_DESIGN.md:104-105`); whether
  Fugu's 30 switches a window are an artefact of the 0.47-0.50 dB top-rung steps of this particular content is not
  tested (a second content's table would show it).
- The 64-bit TCP_INFO fields (`delivery_rate`, `bytes_acked`) on the worker machines' kernels (section 1.9).
- Pensieve's original training budget for a like-for-like statement (not re-derived from the paper here); only the
  study's budget is quoted.
- Puffer's `ws_client`/server scheduling that decides *when* Fugu and BBA choose a format (at send, with buffer up to
  15 s and 2.002 s chunks) was read from `linear_bba.cc` and `puffer.cc` (`client_.video_playback_buf()` at selection),
  not from the media server's scheduling code.
