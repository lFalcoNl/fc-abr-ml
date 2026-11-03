# AUDIT_R14: independent audit of FC-ABR (what is wrong, why the ML could fail, what to change, what to run)

> **Superseded (2026-11-03, branch claude/r14-fable).** This Opus audit is kept as history. The audit of record for R14 is
> `pipeline/AUDIT_R14F.md` (Fable re-audit: every finding below re-checked by a finder and two skeptical verifiers, 52 new
> findings, RP13's registered result read in). Statements here about files being "not built" or gates being "pre-stated"
> are stale; `AUDIT_R14F.md` section 5 gives the status of the four open critic gaps and section 2 the status of each finding.


Written 2026-11-03 for the R14 audit (brief: `pipeline/AUDIT_PROMPT_R14.md`), branch `claude/r14-audit`. The audited
checkout is `main` at 691ca83 (the brief's commit); later `main` commits up to 0118091 (2026-11-03T03:52:47Z) add only coordinator logs, STATE
check-ins and timestamp files (`git log` of the main checkout; `git show --stat 0118091` -> `STATE.json` only; the head read at
2026-11-03T05:07Z is 3d11312, 05:02:47Z, and `git diff --stat 36ea42a 3d11312` -> `STATE.json` only). This file was assembled from seven task drafts
(`pipeline/r14/audit_*.md`), fourteen verification notes (`pipeline/r14/verify_<task>_{refute,reproduce}.md`), nine
tiebreak notes (`pipeline/r14/tiebreak_*.md`) and six fix designs (`pipeline/r14/fix_*.md`). Scripts and raw outputs
cited as `pipeline/r14/...` are in this branch; scripts in the session scratch directory are named as such and are not
committed. Every finding below carries its verification status and its final severity; refuted findings stay in the
record with the reason. Section 9 says how the audit was run; section 10 lists the brief items that were not done.

**State of the registered test at the time of writing (snapshot read 2026-11-03T05:07Z).** RP13 (the browser test of r11c against the R13 pool) has **0
windows pushed to `main`**: the final poller's last cycle (`pipeline/p13_runs/rp13_ops/m0/final_poller.log`, last modified 04:13:24Z at the snapshot, 191 lines; it was modified 02:43Z when this file was first written) ends
`6000 of 6000 windows not yet played; nothing scored` (`final_poller.log:180`, the cycle stamped `2026-11-03T04:03:05Z`; the same
line closes every cycle, `grep -n 'not yet played'` -> lines 59, 70, ..., 180, 191; no cycle was appended between 04:13Z and the
snapshot, why is not verified), and `pipeline/p13_runs/sealed_rp13/` holds no
tracked file on `main` (`git ls-tree -r --name-only HEAD pipeline/p13_runs/ | grep -c sealed_rp13` -> `0`). That log line
counts pushed shards only (`gate_r13.py:335-353`: `merged_rows` reads `SHARD_DIR`; `cmd_final` prints the windows missing
from it), so it is not a count of windows played. `pipeline/LEDGER.jsonl:398` (R13-ops-1, 2026-11-02T20:00:46Z) says
"Workers K=0..48 are playing since ~19:05-19:20Z (8 rows each at ~19:50Z)": 49 x 8 = about 390 local rows (one row per
window, `realplayer13/play.py:86`), none pushed (a worker pushes only after each 50-window segment, and the push carries
only the shard files and the ops log: `gate_r13.py:325-332`).
**Unpushed local rows (status: LEDGER claim read; existence not verified).** Whether those rows still exist, and how many
more were written after 19:50Z, is **not verified**: the worker disks are unreachable from here, nothing has been pushed,
and rows are not to be inspected. If a worker's container survives, its keeper restarts the shard, `play()` reads the
local `rows.jsonl` and plays only the windows still missing (`play.py:86-87`), so the rows are kept; `restore_own`
(`gate_r13.py:297-313`) matters only on a replaced container and brings back rows that were already pushed, which for
RP13 is none. If the container is replaced, the unpushed rows are lost and their windows are replayed unseen
(`RP13_WORKER.md:16` step 5, "windows in flight replay"). Nothing in this audit opened RP13's rows or any other sealed row
(section 9 lists the sealed paths that were queried for metadata only).

---

## Summary (one page)

**Bottom line.** r11c stays the candidate. No ML-side fix met the brief's acceptance rule on development data (two failed
their own gates, two are unproven and low-leverage); the two comparator-side packages can only make the claim harder or
more honest. The registered results (RP10 48/48, confirm13 and test13 360/360) stand. The audit changes what the paper
may claim and how R14 is registered. Numbers, cites and verification status: sections 1-8; unmet brief items: section 10.

### What is wrong (46 findings verified: 2 high, 8 medium, 34 low confirmed; 2 refuted; ids in the index below)

- **RP13 has 0 windows pushed to `main`**, stopped a second time by the account usage limit (operations-1, high, 7.1).
  About 390 unpushed local rows may exist on the workers (`LEDGER.jsonl:398`; existence not verified).
- **P.1203 against BBA is a near coin flip in the browser** (rp13risk-1, high, 5.1): the ML's own false abandonments.
- **The comparison is easier than it looks** (medium): comparators at their stall-prone QoE-max settings (fairness-1,
  1.1), TTP-MPC dropped from the pool (fairness-4, 1.4), an "A1" that is not dash.js's rule (fairness-2, 1.2), Fugu's
  TTP optimistic on the top rungs (fairness-3, 1.3).
- **Two measurement issues** (medium): the P.1203 test assumes a 4K display, and the ML's margin shrinks by a third or
  flips sign at 1080p (metrics-1, 2.1); RP10's weakest margins carry an early-stopping bias (statistics-1, 3.1).
- **Evidence and operations** (medium): the browser pilots behind the freeze are in no repository (rp13risk-2, 5.2); one
  failed session kills all 8 lanes (operations-2, 7.2). The other 34 findings are disclosure, hardening and hygiene.

### Why the ML could fail (or has failed where it did)

- **RP9 (r10b) failed QoE vs TTP-MPC** (+0.013, p 0.107): about 90% of real abandonments were false alarms on bursty
  real progress; r11c's x1.5 threshold fixed it (RP10 48/48; 8.1 measures the false-alarm counts again).
- **RP13 cannot pass or fail while nothing is pushed**: the most likely outcome today (7.1).
- **If it is played**: P.1203 vs BBA passes with P about 0.64; mean-SSIM vs BBA is 10-23% risk; the RobustMPC stall
  family about 10-15%; a 60-of-60 PASS is less likely than not (about 0.32-0.40; table in 5.7).
- **Where the ML wins, the planner is not why**: the only ablation puts the stall win in the abandonment rule (6.1);
  the paper must claim the system (`FINAL_REPORT_2026.md:103-111`).
- **Unexplained and favourable**: the comparators lose far more between simulator and browser than the ML (5.5).

### What to change (no locked file is edited; RP13 stays as registered)

- **RP13, operations only**: resume workers only when the account has capacity; confirm each worker's HEAD is at or after
  691ca83 before its keeper restarts (7.1, 4.1).
- **Record now (coordinator, append-only)**: the S11 abandonment line for `TEST_LOOKS.jsonl` (3.3, 4.5; prepared, not
  appended, in `pipeline/r14/results_from_findings/TEST_LOOKS_append_s11.jsonl`).
- **Wording for the paper and the RP13 report**: comparators at QoE-tuned settings under the study's A1 rule; the exact
  P.1203 input with its 1080p sensitivity; the early-stop caveat on RP10 margins; each simulator column labelled with its
  physics; "highest QoE" qualified (sections 1, 2, 3, 5, 6).
- **PREREG_R14 (`pipeline/PIPELINE_R14.md`; skeleton `pipeline/r14/PREREG_R14.md`, drafted, self-tested (PIPELINE_R14.md 10.9), not run live; `prereg14_check.py --self-test` OK, 25 open-marker lines D1-D8, D10-D12)**: TTP-MPC back in the pool; stall-conservative comparator settings or a Pareto
  claim; a dash.js-faithful arm; descriptive "comparator + trigger" arms; one P.1203 input on the study's ladder; one fixed
  look; the lock from the import closure; lane retry, watchdog, cleanup; committed pilot rows (sections 1-7, 8.5, 8.6).
- **LEDGER, append-only (coordinator)**: `pipeline/r14/LEDGER_R14_append.jsonl` (9 lines: six fixes, `R14-audit`, `R14-pipeline`, one provenance
  note; prepared, not appended; `pipeline/LEDGER.jsonl` has 398 lines and no `R14` string at the snapshot; 8.9).

### What to run (development data only; none of it on the RP13 coordinator while RP13 is live)

1. RP13 itself, resumed per K when capacity exists (`pipeline/RP13_WORKER.md` steps 3 and 5; 7.1).
2. `exp_from_findings.py --run --stage all --workers 3` (about 2.5 h, 8.6) and `exp_comparator_hardening.py --full --go
   --workers 4` (about 5.4 h, 8.5), both in `pipeline/r14/`.
3. `planner_ablation.py play --split rp9 --arms all --workers 3` (about 3.4 h, 6.1).
4. A committed full-pool browser pilot on RP9-week windows on a non-coordinating machine (5.2; also P-A of 8.2).
5. Optional, only for a new candidate: `exp_ssim_bounded.py --full --go` (about 8.5 h, 8.3). Not recommended: the
   simulator stages of the rejected candidates 8.1 and 8.4.

The exact command for every brief item that was not done, and the rule that blocked it, is in **section 10**.

---

## Finding index

Status: **confirmed** = the refute lens and the reproduce lens both held; **confirmed after tiebreak** = the lenses
disagreed and a third verifier held it; **refuted** = it does not hold as stated (the reason is given in its section).
No finding ended "disputed" or "unverified"; one draft item (operations 7.8) was not submitted to the two lenses; its three
facts were checked by command in a later pass (section 7.8), by one verifier, not by the two-lens procedure. "Draft" is the auditor's severity, "final" the verified one.

| id | finding (short) | draft | final | status |
|---|---|---|---|---|
| fairness-1 | comparator settings QoE-max, stall-prone end of grid | high | medium | confirmed |
| fairness-2 | A1 is not dash.js's AbandonRequestsRule | high | medium | confirmed |
| fairness-3 | Fugu TTP beyond training sizes, 20-22% optimistic on top rungs | high | medium | confirmed |
| fairness-4 | TTP-MPC dropped; QoE test much easier | high | medium | confirmed |
| fairness-5 | comparator + trigger arm unregistered; asymmetry absent from title | medium | low | confirmed |
| fairness-6 | BBA/BOLA decide on decision-time buffer | medium | low | confirmed |
| fairness-7 | Pensieve-Puffer is a v4, no-A1 re-implementation | medium | low | confirmed after tiebreak |
| fairness-8 | BOLA safeguard/parameters differ from dash.js | low | low | confirmed |
| fairness-9 | tcpinfo.py cites a test that does not exist | low | low | confirmed |
| fairness-10 | Fugu startup rule and TCP_INFO sign settled on 30-60 windows | low | low | confirmed |
| metrics-1 | P.1203 depends on 4K display / 2160p ladder assumption | high | medium | confirmed |
| metrics-2 | P.1203 audio fixed at O21 = 5; warning leaks | medium | low | confirmed |
| metrics-3 | SSIM table not regenerable; 60- vs 49-segment means | low | low | confirmed |
| metrics-4 | nominal bitrates; P.1203 told h264 30 fps | low | low | confirmed after tiebreak |
| statistics-1 | RP10 margins carry early-stopping bias | high | medium | confirmed |
| statistics-2 | registered percentile p most favourable on stall durations | medium | low | confirmed |
| statistics-3 | abandoned S11 missing from the record | medium | low | confirmed |
| statistics-4 | NI tests add little; counts overstate | low | low | confirmed |
| statistics-5 | bootstrap resolution and interval labels | low | low | confirmed |
| statistics-6 | ML seed confounded with machine | low | low | confirmed |
| statistics-7 | per-window results in worker logs | low | low | confirmed |
| statistics-8 | no rule for repeated session failure | low | low | confirmed |
| leakage-1 | amendment effective before push; no forced pull | high | low | confirmed after tiebreak |
| leakage-2 | locks miss 12 runtime modules and a data table | medium | low | confirmed |
| leakage-3 | gate does not bind lock hash or constants | medium | low | confirmed |
| leakage-4 | one ML seed per machine | low | low | confirmed |
| leakage-5 | abandoned S11 look still executable | low | low | confirmed |
| leakage-6 | brief names wrong trigger files | low | low | confirmed |
| rp13risk-1 | P.1203 vs BBA near coin flip in the browser | high | high | confirmed |
| rp13risk-2 | development evidence behind the freeze not in the repo | high | medium | confirmed |
| rp13risk-3 | RobustMPC stall count/share "one in five" | high | low | **refuted** (tiebreak) |
| rp13risk-4 | mean-SSIM NI vs BBA headroom 0.05-0.09 dB | medium | low | confirmed after tiebreak |
| rp13risk-5 | comparators' browser gap largest and unexplained | medium | low | confirmed |
| rp13risk-6 | "simulator on the same windows" is physics v4 | medium | low | confirmed |
| planner-1 | planner share never measured for r11c/v5/pool | medium | low | confirmed |
| planner-2 | "paper must claim the system, not the planner" | medium | low | **refuted** (tiebreak) |
| planner-3 | no browser ablation; harness cannot run one | medium | low | confirmed |
| planner-4 | brief names wrong trigger files (= leakage-6) | low | low | confirmed |
| planner-5 | R13 dev and pilot rows absent (overlaps rp13risk-2) | - | low | confirmed |
| operations-1 | usage limit stopped RP13 again | high | high | confirmed |
| operations-2 | one failed session kills 8 lanes | high | medium | confirmed |
| operations-3 | segment barrier idles lanes | medium | low | confirmed after tiebreak |
| operations-4 | browser profiles leak; disk at 90% | medium | low | confirmed |
| operations-5 | committed logs cannot split failure classes | medium | low | confirmed after tiebreak |
| operations-6 | no Chromium check after restart | medium | low | confirmed |
| operations-7 | m0 path shared; coordinator.log hand-committed | low | low | confirmed after tiebreak |

Counts: 46 findings; 44 confirmed (37 by both lenses, 7 after tiebreak), 2 refuted (both after tiebreak); final
severity of the confirmed ones 2 high, 8 medium, 34 low. Verification lowered the severity of 28 findings and raised none.
Duplicates: leakage-6 = planner-4; statistics-6 ~ leakage-4; statistics-3 ~ leakage-5; planner-5 ~ rp13risk-2.

---
## 1. Fairness of the comparison

Source: `pipeline/r14/audit_fairness.md` (auditor "fairness"), verified by `verify_fairness_refute.md`,
`verify_fairness_reproduce.md`, `tiebreak_fairness-7.md`. Upstream code read (never executed) in an isolated scratch
directory: Puffer at commit 7694567 (`src/abr/puffer.{hh,cc}`, `puffer_ttp.{hh,cc}`, `linear_bba.{hh,cc}`,
`src/scripts/ttp.py`, `src/media-server/ws_client.hh`, `src/net/socket.cc`) and dash.js v4.7.4
(`AbandonRequestsRule.js`, `BolaRule.js`). Development data only: dev6 rows on disk (`pipeline/p8_runs/tune8*`,
`pipeline/p9_runs/r9i`), RP9's burned week (`windows6_rp9`, `pipeline/p10_runs/comps_f0.5`, `pipeline/p11_runs/t15_rp9`),
two 20-window simulator probes, and the allowed `look.json` of confirm13/test13.

**Verdict (edited after verification).** The comparators are implemented carefully and none saw a sealed week. They are
not run at their stall-best configuration, and two statements in the record are inaccurate as labels ("A1 as in
dash.js", "Pensieve-Puffer ... the one Puffer itself deployed"). The draft rated four findings high; verification
confirmed all four as medium: each is real, each is partly disclosed, and none changes a registered result. The draft's
headline, that the RobustMPC stall superiority is "a property of the tuning criterion", holds for RobustMPC only and was
measured for the PREREG9-era ML (r9i), not for r11c.

### 1.1 fairness-1: comparator settings maximise dev QoE and sit at the stall-worst end of their grids (medium; confirmed)

**Evidence.** `pipeline/tune8.py:2` "Equal-budget comparator tuning for PREREG8 ... on dev-select-6 (open data) by
pooled linear QoE"; `tune8.py:76-81` `best = max(..., key=lambda k: pooled[k])`. Frozen result
`pipeline/p8_runs/comparators8.json`: `"mpc": "mpc|h3|mu32|lowest"`, `"robustmpc": "robustmpc|h3|mu16|lowest"`,
`"bola": "bola|bt6|lowest"`; R13 keeps them (`pipeline/specs13.py:20-29`; `pipeline/R13_DESIGN.md:18-19`). Re-derived
grid means on the same 1500 dev6 windows (physics v4 + A1, 160 grid points from `p8_runs/tune8*/dev6_0_1500.jsonl`):

| comparator | chosen (QoE-max) | QoE | stalled | stall count | stall-conservative point | QoE | stalled | stall count |
|---|---|---|---|---|---|---|---|---|
| RobustMPC | h3 mu16 lowest | 11.412 | 2.73% | 0.121 | h8 mu16 own | 10.818 | 1.20% | 0.104 |
| MPC | h3 mu32 lowest | 12.039 | 11.93% | 0.303 | h8 mu24 lowest | 11.865 | 4.60% | 0.157 |
| BOLA | bt6 lowest | 11.461 | 2.40% | 0.119 | bt12 lowest | 10.943 | 2.00% | 0.114 |

r9i (PREREG9's final ML, 5-seed mean) against these points with `common.clustered_bootstrap` (one-sided, recording
clusters, 10,000 resamples, seed 13050):
```
vs robustmpc|h3|mu16|lowest (frozen): all six stall/QoE tests p 0.0001; per-seed tests missed 0 of 30
vs robustmpc|h8|mu16|own: qoe_lin +1.5048 p0.0001 | rebuffer_s +0.0116 p0.0473 | stall_count +0.0035 p0.1483 MISS |
   longest_stall_s +0.0125 p0.0311 | stalled +0.0029 p0.1686 MISS; per-seed tests missed 15 of 30
vs bola|bt15|lowest: stall_count +0.0075 p0.0117, stalled +0.0063 p0.0224; missed 0
vs mpc|h8|mu24|lowest: stalled +0.0369 p0.0001; missed 0
```
**Verification.** Both lenses reproduced the grid means and the bootstrap (refute: "stall_count p0.148, stalled p0.169
miss"; reproduce: same with seed 13050). Both narrowed it: MPC h8 and BOLA bt12/bt15 pass every stall test, so only
RobustMPC is affected; the ML rows are r9i under physics v4, not r11c under v5; the QoE tuning criterion is disclosed
(`pipeline/PARTB8_REPORT.md:84`, `pipeline/FINAL_REPORT_2026.md:107`, `pipeline/LEDGER.jsonl:175`); the ML Pareto-dominates
every grid point (QoE lead +0.9 to +1.5). Final severity medium.

**Why it matters.** RobustMPC's stall tests are already the thinnest registered margins (RP10 rebuffer +0.035 s, p
0.0025; test13 seed 3 stall count p 0.0313, re-read from `pipeline/p13_runs/sealed_test13/look.json`). A reviewer who
re-tunes RobustMPC for stalls may not reproduce "beats RobustMPC on every stall metric".

**Fix and test.** PREREG_R14 registers each planning comparator at its QoE-max and at a stall-conservative setting chosen
by a pre-stated rule (lowest dev stalled share within 1.0 QoE of the QoE-max point; the rule reproduces RobustMPC h8 mu16
own, MPC h8 mu24, BOLA bt12, test `repo_conservative_selection` in `pipeline/r14/test_from_findings14.py`), and requires
the ML to beat both or states Pareto dominance. r11c against both settings under v5 is measured by section 8.6
(`exp_from_findings.py --stage arms`) and 8.5 (`robustmpc_h8`, `mpc_h8`, `bola_bt12` arms). A `tune14.py` replaying the
grid under v5 is not written (not verified whether the ordering holds under v5).

### 1.2 fairness-2: the comparators' "A1" is not dash.js's AbandonRequestsRule (medium; confirmed)

**The record says** `pipeline/PREREG4.md:65` "dash.js's AbandonRequestsRule semantics at dash.js defaults";
`abr_v2/src/abr/eval/abandon.py:1` the same; `pipeline/FINAL_REPORT_2026.md:71` "The comparators run under dash.js's
standard abandonment rule (A1)", `:107` "The comparators run as in dash.js (rule A1)".

**The code does** (`abandon.py:89-100`; `realplayer13/player.html:68-86` is the same formula):
```
projected = sizes[rung] / est if est > 1e-9 else float("inf")
left = buffer_s - k
if projected > ABANDON_MULTIPLIER * seg_s and projected - k > left:
    ... for r in range(rung - 1, 0, -1): if est > 1e-9 and sizes[r] / (SAFETY * est) <= room: new = r; break
```
**dash.js v4.7.4 does** (`AbandonRequestsRule.js`): skips the rule when `bufferLevel > stableBufferTime` (12 s,
lines 82-86); after 5 throughput samples and 500 ms, abandons if `estimatedTimeOfDownload >= segmentDuration *
abandonMultiplier` (lines 108-116); refetches the quality whose bitrate fits 0.9 x the measured bandwidth, only if
`bytesRemaining > estimateOtherBytesTotal` (lines 120-128). Differences: (i) the study adds `projected - k > left` (abandon
only when a stall is projected); (ii) no bytes-remaining usefulness test for the comparators; (iii) refetch by buffer
feasibility on real sizes, not by bandwidth; (iv) whole-second checks from the request. The constants 1.8 and 0.9 match
(`abandon.py:23-24`). A property test in `pipeline/r14/test_from_findings14.py` (`repo_dashjs_rule_properties`): a 16 Mb/s
rung over a 6 Mb/s link with 12 s of buffer is kept by A1 and abandoned after 0.54 s by the dash.js transcription.

**Verification.** Both lenses fetched dash.js v4.7.4 and confirmed the differences. Both narrowed it: the exact rule is
specified in `pipeline/PREREG4.md:66-71` and the `abandon.py` docstring, so the rule itself is disclosed and only the
"as in dash.js" label is wrong; the label appears in `PREREG4.md:65`, `abandon.py:1`, `FINAL_REPORT_2026.md:71,107`,
not in `R13_DESIGN.md`/`PREREG_R13.md` (which say "the player's standard abandonment rule A1"); the direction of the effect
on the comparators' stalls is unmeasured. In the 5-window dry run of section 8.6 it differs by comparator: BBA stalls
10.0 s under the dash.js rule vs 4.2 s under A1, RobustMPC 1.47 s vs 1.57 s (5 hard windows, no statistical meaning).

**Fix and test.** Wording now ("a dash.js-style rule: 1.8 x duration and a projected stall; buffer-feasible refetch").
For R14, the dash.js-faithful rule as a comparator arm: `pipeline/r14/from_findings14.py` `make_fetch_dashjs` (real in the
simulator; check spacing 0.25 s is a stub; browser page variant and parity test not built). Run in section 8.6.

### 1.3 fairness-3: Fugu's TTP is run beyond its training chunk sizes and is 20-22% optimistic on the top rungs (medium; confirmed)

**Code fidelity (sound).** `abr_v2/src/abr/policy/fugu13.py:39-48` constants equal `puffer.hh:19-27` and
`puffer_ttp.hh:15`; `fugu13.time_bin` (`:57-59`) equals `ttp.py:122-126` (21 bins, `BIN_MAX = 20`); the DP (`:239-267`)
matches `puffer.cc:134-194`; input layout (`:177-191`) matches `puffer_ttp.cc:138-186`. The parity test passes:
`cd abr_v2 && python -m pytest ../pipeline/tests13/test_fugu13.py -q` -> `2 passed in 3.86s` (its reference is a Python
transcription of puffer.cc, compared line by line by the auditor).

**Data mismatch.** `pipeline/p13/tcp_stats.json` `"size_pkts_q50_q99_max": [439.9, 2163.3, 6924.5]`; the ladder's top
rungs are 3232-3591 packets (10 Mb/s) and 5211-5772 packets (16 Mb/s). The TTP is trained once on TRAIN 2022-01-01..14
(`pipeline/p13/fugu_ttp.meta.json`; `pipeline/puffer13.py:167-170`), whereas Puffer's `ttp.py:33-35` retrains daily.
LEDGER line 384 measured the bias ("1.30 s vs actual 1.66 s for chunks >3000 packets"); nothing in `fugu13.py` or
`specs13.py` corrects it (the brief's "was calibrated for it" is not what happened).

**Probe** (20 RP9-week windows, physics v5 + A1, auditor scratch `probe_rp9.py 20 fugu`, 891 chunks):
```
size 0-1000 pkts   ratio pred/actual 0.987 | 1000-2200 0.875 | 3000-4000 0.781 | 4000- 0.797
with the delivery rate replaced by the previous chunk's goodput (probe_ttp_dr.py 20): 1.028, 0.986, 0.780, 0.856
```
**Verification.** Both lenses re-ran both probes and got these ratios exactly, and confirmed q99 = 2163 packets. Caveats
from the refute lens: the bias and the 2022-01 training are already disclosed (`R13_DESIGN.md:51-58`, `LEDGER.jsonl:384`);
how much of Fugu's 6-9 point stall deficit is due to the bias is not isolated; 20 windows; persistence in the browser is
an inference (with goodput, rung 7 is only -14%). Final medium.

**Fix and test.** A per-size-bin bias-corrected Fugu as a disclosed arm (`pipeline/r14/comparator14.py` `fit_bias`,
`from_findings14.py` `BinnedTTP`), acceptance "pred/actual 0.95-1.05 in every bin with >= 30 chunks" (rule R4, section
8.5). In the 20-window pilot the correction moved Fugu's large-bin ratios from 0.738/0.745 to 0.975/0.896 but did not pass
R4 because the fit and evaluation windows were different regimes. A TTP retrained for this ladder is the real fix and is
not done.

### 1.4 fairness-4: dropping TTP-MPC removed the only close linear-QoE competitor (medium; confirmed)

**Evidence.** `R13_DESIGN.md:14-15` "TTP-MPC and TTP-MPC6 leave the pool: they were stand-ins for Fugu". ML minus TTP-MPC on
linear QoE: RP9 browser +0.0130 p 0.107 (r10b, the one failed test); RP10 browser +0.068 (r11c); RP9's week under v5
(r11c rows `p11_runs/t15_rp9/rp9.jsonl` vs `p10_runs/comps_f0.5/rp9_0_3000.jsonl`, 3000 windows) +0.0697 p 0.0001. In the R13
looks the nearest comparator is MPC: `look.json` mean-unit `qoe_lin` vs mpc +0.3232 (confirm13), +0.4631 (test13); vs fugu
+8.8911, +8.5176; secondary `ssim_qoe` vs fugu -0.2934, -0.1442.

**Verification.** Both lenses re-derived the numbers. The reproduce lens corrected "an order of magnitude easier" to
4.6-7x (vs RP10's +0.068). The refute lens noted the exclusion was reasoned before data (`R13_DESIGN.md:14-16`) and that
r11c already passed against TTP-MPC in RP10, so "no longer tested" is overstated; the residual is that R13's QoE tests are
much easier and the pool lacks a linear-objective arm.

**New fact from the fix design** (`pipeline/r14/fix_comparator_hardening.md` section 3, same rows): against TTP-MPC the
ML's P.1203 lead is +0.0039 (p 0.0623) and against TTP-MPC6 -0.0003 (p 0.549). Re-registering TTP-MPC with R13's test list
adds a P.1203 superiority test the ML ties in the simulator.

**Fix.** Register TTP-MPC (frozen PREREG9 setting) in PREREG_R14 and decide before the draw whether P.1203 against it is
superiority or non-inferiority; keep Fugu with its SSIM objective and report its linear-QoE loss as the objective
conflict; Fugu-linear as a disclosed control (section 8.5: it stalls, 3.03 s vs 0 on the 20-window pilot, so it is not a
close competitor).

### 1.5 fairness-5: the comparator + ML trigger arm is not registered; the asymmetry is missing from the title (low; confirmed)

**Evidence.** The only ablation is `PARTB8_REPORT.md:660-689` (dev6, physics v4, r9i's seed-0 trigger at 0.24, PREREG9
pool, 193 of 288). `ls pipeline/p10_runs pipeline/p11_runs pipeline/p13_runs | grep -i "abl\|trig"` -> only
`trigeval_abandon10.log`. `pipeline/claim13.py:31` `SECONDARY = {"ssim_qoe": True, "ssim_var_db": False}`; the browser runs
the ML's rule only for an ML slot (`realplayer13/control.py:77-79`, `player.html:148`). The asymmetry is disclosed in
`FINAL_REPORT_2026.md:71,103-108`, `PREREG9.md:166-168`, `PREREG_RP10.md:58`, `R13_DESIGN.md:27-28`, `PREREG_R13.md:30`,
but not in the title (`FINAL_REPORT_2026.md:1` "The ML controller beats six ABR algorithms in simulation and in a real
browser") or in `PREREG_R13.md` sections 3-5.

**Verification.** Both lenses confirmed the facts; the refute lens rated it low because the ablation and the "ML is a
system" caveat are disclosed prominently and a registered arm is a design choice. Fix: descriptive secondary arms in
PREREG_R14 (built in `pipeline/r14/planner_ablation.py` and `comparator14.py` `from_name("trig14:<c>:s<k>")`; browser
variant specified, not built) and the clause "as they run in the study's player (rule A1)" in the title.

### 1.6 fairness-6: BBA and BOLA decide on the decision-time buffer (low; confirmed)

**Evidence.** The player decides before the full-buffer wait (`realplayer13/player.html:134-139`;
`abr_v2/src/abr/eval/simulator.py:154-160`). Planners plan from `min(buffer, cap - segment)` (`comparators8.py:7-11,33-37`;
`fugu13.py:233-236`); BBA does not (`fugu13.py:286-287` `buf = min(max(state.buffer_s, 0.0), cap)`), nor BOLA
(`classics.py:144-145`). Puffer's BBA decides at send (`linear_bba.cc:21-22,55-59`), where this player never has more than
11 s, below BBA's 12 s upper reservoir. Probe (20 RP9-week windows): decision-time BBA QoE 12.1093, bitrate 13.40 Mb/s;
send-time BBA QoE 8.1603, bitrate 8.98; rebuffer 0.4511 s and stalled 0.10 in both.

**Verification.** Both lenses reproduced the probe exactly and both refuted the draft's "more stall-prone" (stalls are
identical); the decision-time BBA is the stronger opponent on QoE, P.1203 and SSIM, i.e. conservative for the ML. The
20-window pilot of section 8.5 agrees (send-time BBA QoE 8.76 vs 11.03; P.1203 margin vs it +0.019 p 0.08 vs +0.005 p 0.35
against the decision-time BBA). **Fix:** keep the decision-time BBA as the primary comparator, disclose it in
`R13_DESIGN.md` section 1, report send-time BBA/BOLA as Puffer-faithful arms (`comparator14.SendBuffer`,
`from_findings14.SendTimeBuffer`).

### 1.7 fairness-7: "Pensieve-Puffer" is this study's A2C re-implementation, trained without A1 and evaluated with it (low; confirmed after tiebreak)

**Evidence.** `abr_v2/src/abr/policy/pensieve.py:1-8` "A faithful re-implementation trained IN THIS substrate";
`pipeline/pensieve4_train.py:2-9` physics v4, 5000 updates x 4 episodes, TRAIN positions 0..8999;
`p4_models/pensieve_puffer.json` best_update 3000; no `abandon` in `abr/training/pensieve_rl.py`. Training data is TRAIN
2022-01-01..14 (`puffer.py:43`); every sealed week is 2022-03 or later, so it saw no sealed week. `R13_DESIGN.md:20` calls
it "the one Puffer itself deployed".

**Verification.** Refute lens: refuted, because the A1 mismatch was already found (`AUDIT_2026-10-20.md` A4/A6) and an
A1-trained retrain (pensieve8, 5 seeds) was tried and was worse (dev6 QoE 11.10-11.42, stalled 17.7-21.9% vs the PREREG4
checkpoint 11.825 / 10.2%), and the checkpoint was kept by the `comparators8.json` rule. Reproduce lens: provenance
reproduced, "2-4x more stalls" not reproduced (stall count 1.4-2.3x MPC; stalled share below MPC's). Tiebreak: holds, low:
provenance reproduced; `R13_DESIGN.md:20` "the one Puffer itself deployed" overstates; rename and describe; state the
stall comparison by metric. Untried: a retrain under v5 with A1 and a larger budget.

### 1.8 fairness-8: BOLA's throughput safeguard and Lyapunov parameters differ from dash.js's (low; confirmed)

`classics.py:151-154` caps BOLA's choice by throughput unconditionally; dash.js v4.7.4 `BolaRule.js:462-467` intervenes
only on upward switches to unsustainable levels and never below the last quality, and derives Vp/gp from
`bufferTime = max(12, 10 + 2 x 8) = 26 s` (`:99`), where the study uses a dev-tuned 6 s target (`comparators8.json` `bt6`).
Both lenses confirmed; direction conservative for BOLA (fewer stalls) is a judgement. Fix: wording ("as dash.js runs it",
`R13_DESIGN.md:16-17`, is inaccurate), or a dash.js-faithful BOLA as a disclosed arm.

### 1.9 fairness-9: `tcpinfo.py`'s struct offsets are not covered by the test its docstring cites (low; confirmed)

`realplayer13/tcpinfo.py:4` cites `tests/test_tcpinfo.py`; `find /home/user/fc-abr -name "test_tcpinfo*"` -> nothing.
The risk part was refuted by both lenses: loopback transfers of 5 MB and 8 MB gave `bytes_acked` exactly equal to the bytes
sent and `delivery_rate > 0`, so offsets 120 and 160 are right on this kernel; `rp13_machine_setup.sh:18` checks
`cwnd > 0`. What remains is the dangling docstring and no test on the worker kernels. Fix: add the test (new file) and run
it in the R14 machine setup; it is a precondition of the TCP_INFO capture pilot (section 8.2).

### 1.10 fairness-10: Fugu's startup rule and the sign of the TCP_INFO estimate's effect settled on 30-60 windows (low; confirmed)

LEDGER line 384: startup "lowest" chosen on QoE 4.56 vs 4.36 over 30 windows; TTP bias on 60 windows. `R13_DESIGN.md:78-79`
says the estimate "can only flatter Fugu's predictor in the simulator". Both lenses confirmed the counts; the reproduce
lens re-ran 20 windows (own 4.234 vs lowest 4.427, SE about 0.45: within noise); the refute lens judged "can only flatter"
to be about the estimate's information content, not contradicted by the bias. Fugu's QoE is about 4.4 against the ML's
13, so the startup rule is immaterial to any test. Fix: `fugu_own` arm on 2500 windows (section 8.5); restate 2d as a limit
of unknown sign.

### Checked and found sound (fairness)

No comparator saw a sealed week (Fugu TTP TRAIN 2022-01-01..14; Pensieve TRAIN positions 0..8999; MPC/RobustMPC/BOLA tuned
on dev6 2022-02-15..21; Fugu's startup rule on RP9's burned week). Fugu port constants, DP, 21 bins, ban logic, SSIM
objective and dB clamp [0, 60] match Puffer at 7694567. Fugu's browser TCP_INFO: keep-alive server (`server.py:97`), read at
request arrival (`:139-145`), field set equal to `socket.cc:282-286`. BBA's reservoirs 0.2/0.8 of 15 s equal
`linear_bba.hh:15-16` (Puffer's choice, not Huang et al.'s 90 s/216 s of 240 s, which the study does not claim). MPC/RobustMPC
follow Yin et al. (harmonic mean, robust discount); throughput window 10 samples, not 5 (caveat). A1 in the page equals A1 in
the simulator. Session order is shuffled per window from a fixed seed. Comparator and ML rows go through the same scoring
path. Locks cover the comparator artefacts (`lock_r13.py:22-26`).

**Not verified (fairness).** The dash.js rule's effect on 3000 windows; the v5 grid against r11c; Fugu in the real browser
(no committed Fugu pilot rows); a second content's SSIM table; the 64-bit TCP_INFO fields on the worker kernels.

---

## 2. Correctness of every metric

Source: `pipeline/r14/audit_metrics.md`, verified by `verify_metrics_refute.md`, `verify_metrics_reproduce.md`,
`tiebreak_metrics-4.md`. Data: realplayer11 pilots, the burned RP9 week's browser logs
(`pipeline/p9_runs/sealed_rp9/rows.jsonl.logs.jsonl.gz`, allowed), `pipeline/p8_runs/sealed8`, the gate's dry run
`pipeline/p13_runs/s13_dry`.

**Verdict.** The arithmetic of every registered metric is correct and identical in the simulator and the browser. Both
score the same `Session` with the same functions (`pipeline/p4.py` `metrics4` -> `pipeline/metrics3.py` `metrics14`, and
`pipeline/metrics13.py` `session_ssim`). Linear QoE = bitrate - 16 (rebuffer + startup)/49 - switches x size/49 holds on
70,600 committed sessions (max deviation 1.8e-15); SSIM-QoE holds to 3.6e-15; 10,307 real sessions were re-derived from the
raw player logs by an independent re-implementation (every stored metric reproduced, max deviation 7.1e-15), and the
dry-run rows by replay (33 sessions x 20 metrics, worst difference 0.0). SSIM-QoE is Puffer's objective (coefficients 20 and
1, first chunk without the difference term). The one real problem is the P.1203 input, which verification rated medium
because it was disclosed for the earlier testbed, though not where R13 made P.1203 primary.

### 2.1 metrics-1: the P.1203 primary test rests on a 4K-display / 144p-2160p ladder assumption; the ML's margin shrinks by a third or changes sign under equally defensible inputs (medium; confirmed)

**What the code assumes.** `abr_v2/src/abr/eval/extra_metrics.py` (locked; commit 076480e, 2026-10-05, before every
sealed look):
```
45: P1203_LADDER = {200: "256x144", 400: "426x240", 800: "640x360", 1500: "854x480", 3000: "1280x720",
46:                 6000: "1920x1080", 10000: "2560x1440", 16000: "3840x2160"}
86:             segs.append({"bitrate": kbps, "codec": "h264", "duration": seg_s, "fps": 30.0, ...
91:     return {"I11": {"segments": [], "streamId": 1},
94:             "IGen": {"device": "pc", "displaySize": "3840x2160", "viewingDistance": "150cm"}}
```
`pipeline/metrics3.py:38` stores O46. With a 4K display every rung below 16 Mb/s is charged for upscaling
(`itu_p1203/p1203Pv.py:75-79`). The media are `"resolution": "320x180"`, `"codec": "vp09.00.31.08"`
(`realplayer/media/manifest.json`); the study's SSIM table assigns 1080p to 6, 10 and 16 Mb/s (`pipeline/ssim13.py:36`), so
the two quality metrics assume different ladders.

**Measured effect** (auditor scratch `p1203_mapping2.py 400`: the first 400 RP9-week windows with all seven RP9
controllers, sessions rebuilt with `realplayer13/harness.to_session`, stored `p1203` reproduced exactly; ML = r10b):
```
pipeline (4K display, 144p-2160p)  ML minus mpc +0.0639 robustmpc +0.2358 bola +0.1474 pensieve +0.1091 ttp_mpc -0.0337
ssim_res (4K display, 180p-1080p)  ML minus mpc +0.0320 robustmpc +0.1588 bola +0.0897 pensieve +0.0815 ttp_mpc -0.0350
disp1080 (144p-2160p)              ML minus mpc -0.0323 robustmpc +0.0082 bola -0.0349 pensieve +0.0276 ttp_mpc -0.0570
disp1080 + ssim_res                ML minus mpc -0.0360 robustmpc -0.0042 bola -0.0447 pensieve +0.0198
audio128 (pipeline)                ML minus mpc +0.0680 robustmpc +0.2566 bola +0.1614 pensieve +0.1176
```
With the media's real 320x180 at every rung O46 is 1.855-1.857 for every session (12 sessions; not verified by the
lenses). The 5-window dry run of section 8.6 gives the same direction for BBA: +0.356 registered, -0.010 on a 1080p
display, -0.042 under the R14 input.

**Verification.** Reproduce lens: rebuilt the 400 windows with its own script and got every number above. Refute lens:
reproduced the sensitivity on 60 windows; "undisclosed" is wrong. `abr_v2/BROWSER_PUBLICATION_RULE.md:58-70` (Amendment 2,
b44097f), `abr_v2/scripts_p1203.py:12-29` and `pipeline/PREREG3.md:59` state the 3840x2160 display, the 144p-2160p ladder,
h264, no audio, and the caveat that the 1440p/2160p rungs lie outside P.1203's validated range; the same rule called P.1203
"a secondary, indicative measure only" (`BROWSER_PUBLICATION_RULE.md:70`). The residual, confirmed by the writer:
`PREREG_R13.md:38-39` and `R13_DESIGN.md:111,126` promote P.1203 to a decisive primary metric without restating the input
or the caveat. Final medium.

**Why it matters.** confirm13/test13 passed P.1203 vs BBA and MPC by +0.03 to +0.05 (`look.json` mean unit), smaller than
the swing produced by the display assumption alone on real windows (0.10 to 0.23). The registered result is not p-hacked
(the input predates every look and is locked), but "superior on P.1203" means "under a 4K-display, 2160p-top-rung
scenario", and it is the most likely way the P.1203-vs-BBA test passes or fails for a reason unrelated to ABR.

**Fix and test.** Disclose the exact input in the RP13 report, with a labelled post-hoc sensitivity from the RP13 player
logs. For R14, `pipeline/r14/from_findings14.py` `p1203_input14` (study ladder, 1920x1080 display, explicit audio) and
`p1203_variants`, parity with `extra_metrics.p1203_o46` exact on 3 synthetic sessions and 5 played windows; register it
with the 4K input as the reported sensitivity; if they disagree in sign on P.1203 vs BBA, report that as the result.

### 2.2 metrics-2: P.1203 audio assumed perfect and constant (O21 = 5.0); the warning leaks past the redirect (low; confirmed)

`extra_metrics.py:91` `"I11": {"segments": [], ...}`; `itu_p1203/p1203Pq.py:188-191` then logs "O21 has no scores, will
assume constant high quality audio" and sets O21 = 5.0. `extra_metrics.py:106-110` redirects `sys.stderr`, but the package's
`StreamHandler` bound the original stream at import, so every scored session prints the warning (reproduce lens: 8000
WARNING lines for 8000 scorings). With a 128 kbit/s AAC track declared, O46 falls by 0.07 on 400 RP9 windows and
ML-minus-comparator differences move by at most 0.02. **Verification.** Both lenses held it at low; the refute lens showed
the no-audio assumption is stated (`BROWSER_PUBLICATION_RULE.md:64`, `scripts_p1203.py:15`), so "nothing discloses it" is
false for the earlier testbed; the R13 documents do not restate it. Fix: name the metric "P.1203 mode 0, video-only, audio
fixed at MOS 5"; in R14 pass O21 explicitly or silence the logger (section 8.6, tested: `warnings registered path 1,
explicit O21 0`).

### 2.3 metrics-3: SSIM table locked but not regenerable; quoted 14.2-21.0 dB are 60-segment means (low; confirmed)

`pipeline/p13/ssim_ladder.json` records clip names and the ffmpeg version but no checksum of the external source clips or
of the encodes (kept in `/tmp/ssim13`, absent). Recomputed: `max |db - (-10 log10(1-ssim))| = 0.0`; 60-segment means
14.19-21.04 dB; sessions play chunks 0..48 (`metrics13.py:29`), whose means are 14.66-21.51 dB; 4 segments (34, 40, 42, 43)
have rung 2 below rung 1 by 0.01 dB, where the BBA port's "highest rung under the size" (`fugu13.py:272-273`) differs from
Puffer's highest-SSIM rule by 0.01 dB. Both lenses reproduced it; the refute lens notes the method is disclosed
(`R13_DESIGN.md:93-106`) and "14.2-21.0" appears only in `AUDIT_PROMPT_R14.md:62`, so no repo document misstates it; the
table is pinned by `R13.lock`. Fix: a provenance file with sha256 of clips and encodes (new script), quote 49-segment means.

### 2.4 metrics-4: bitrate-type inputs are nominal rung bitrates; P.1203 told h264 at 30 fps for VP9 at 29.97 fps (low; confirmed after tiebreak)

`metrics3.py:26` and `extra_metrics.py:82,86` use the nominal rung kbps and h264/30 fps; the manifest is VP9, 4.004 s
segments. Refute lens: refuted, because `itu_p1203/p1203Pv.py:502-509` accepts only h264 (VP9 cannot be declared), the
nominal ladder is the design, `abr_v2/src/abr/config.py:54-58` documents the overhead and `AMENDMENT_1.md:32-35` defines
bitrate as the ladder rung. Reproduce lens: reproduced, with a magnitude nuance. Tiebreak: holds, low: undisclosed in the
pipeline documents; identical for every arm, so no fairness effect; the real overhead is a per-rung mean of 2.4-17.2%
(heaviest on the lowest rungs, about 3% at 3-16 Mb/s), and 7.6-20.4% is the range of per-rung maxima, so the
`config.py:56-58` comment "on every rung" is also loose. Fix: one sentence in the metric definitions.

### Checked and found sound (metrics)

Linear QoE (`metrics3.py:16-21`, mu 16, n = 49 everywhere, shown by the identity); stall metrics, startup, bitrate,
switches (`metrics3.py:30-48`; browser `realplayer13/harness.py:232-245`); the browser-only 0.2 s hiccup rule is immaterial
and symmetric (excluded waits 0.22-0.56 s per controller against 47.5-294.5 s of stalls on 1,304 RP9 windows; ML-minus-
RobustMPC rebuffer identical to four decimals at thresholds 0.2-2.0 s); startup differs by a constant +0.42 s harness
overhead for every controller in the browser and cancels in paired tests; P.1203 mechanics identical in both environments,
package pinned by commit (`rp9_machine_setup.sh:27`); SSIM per segment indexed k mod 60 at the delivered rung in both
environments; SSIM-QoE equals Fugu's objective (`puffer.hh:22-23`, `puffer.cc` `get_qvalue`); NI margins as registered
(`claim13.py:28`).

**Not verified (metrics).** The R13 browser pilot rows (absent, see 5.2); regeneration of the SSIM table; P.1203 on the
worker machines; the P.1203 sensitivity on R13-pool browser rows (only RP9's pool is in the repository).

---
## 3. Statistics

Source: `pipeline/r14/audit_statistics.md`, verified by `verify_statistics_refute.md`, `verify_statistics_reproduce.md`.
Scripts and outputs: `pipeline/r14/statistics_*.py` / `*.out` (run with `/usr/bin/python3 -I`, read-only on the main
checkout). Data: `pipeline/p9_runs/sealed_rp9/rows_look3.jsonl` (RP9's burned week), `pipeline/p8_runs/sealed8`, and the
registered `look*.json` files (test summaries only).

**Verdict.** The registered statistic is implemented correctly and reproducibly: the verbatim port of
`common.clustered_bootstrap` (`pipeline/common.py:230-244`) on RP9's final-look rows reproduces all 48 registered
(diff, CI, p) triples with zero deviation (`statistics_rp9_reanalysis.out`: `max abs deviation ... = 0.00e+00; mismatches
0`); clusters are Puffer `session_id`s, so every window cut from one recording is in one cluster; the O'Brien-Fleming levels
0.00068/0.01609/0.04518 are right (recomputed 0.00069/0.01614/0.04506, total one-sided error 0.0501); the
intersection-union rule is coded as registered; RP13 is one analysis at 0.05 of exactly 6000 windows with no reachable
interim. Nothing here invalidates RP10's PASS or confirm13/test13's PASS. The real issue is how RP10's margins are used.

### 3.1 statistics-1: RP10's reported margins carry an early-stopping bias; RP13's risk is understated (medium; confirmed)

**Evidence.** RP10 stops at the first look where all 48 tests pass (`pipeline/claim_rp10.py:21-26`; `gate_rp10.py:255`); it
stopped at look 2 (`TEST_LOOKS.jsonl:34`, `"look": 2, "final": true, "n_windows": 4000`). At look 1 the five tests not yet
passing were RobustMPC/BOLA stall tests (`p11_runs/sealed_rp10/look1.json`: `robustmpc rebuffer_s diff +0.01805 p
0.09239`); at look 2 `robustmpc rebuffer_s diff +0.03481 p 0.00250 ci [+0.00582, +0.06912]`. These are quoted as effects
in `FINAL_REPORT_2026.md:87-88` and `PARTB8_REPORT.md:1065-1070`; `grep -ci bias` on both -> 0. Monte Carlo
(`pipeline/r14/statistics_early_stop_bias.py`, one paired test, SE 0.0124 at 4000 windows, 400,000 runs per effect):
```
true theta  P(stop2)  E[est|stop2]  bias|stop2
  0.0000     0.0155     0.0309        0.0309
  0.0200     0.2819     0.0339        0.0139
  0.0348     0.6364     0.0384        0.0036
theta whose E[est|stop at look 2] equals the observed 0.0348: ~0.0235
```
A single one-sided 0.05 test on 6000 windows has power about 0.75 at theta 0.0235 and 0.96 at the naive 0.0348.

**Verification.** Both lenses re-derived look1/look2 and ran their own Monte Carlo (reproduce lens: 2 million runs,
E[est | first cross at look 2] = 0.031 at theta 0, corrected theta 0.0238; power 0.75 vs 0.96 reproduced). The refute lens
kept it at medium with caveats: the PASS is unaffected; the SE (0.012) makes the correction within noise; the rp13risk
analysis already uses test13's fixed-size margins; RP9's independent +0.0253 supports the corrected value. Single-test
model; the joint selection over 48 tests is not modelled.

**Fix and test.** Report RP10's margins with the caveat and the conditional-bias-corrected estimate
(`statistics_early_stop_bias.py`); size RP13/RP14 risk from fixed-size looks (test13); PREREG_R14 keeps one fixed-size look.

### 3.2 statistics-2: the registered percentile-bootstrap p is the most favourable variant on the thin stall-duration tests (low; confirmed)

`common.py:242` `p_sup = (1 + int(np.sum(means <= 0.0))) / (BOOT + 1)`. Near the boundary on RP9 subsamples
(`statistics_rp9_subsample.out`, 300 cluster subsamples of about 1040 windows) the registered p is 2.6x smaller than the
basic bootstrap p, 1.5-1.6x smaller than the cluster sign-flip p and 1.8x smaller than the cluster-robust t p on rebuffer
time and longest stall; in 5-14% of near-boundary subsamples the registered test passes at 0.05 while a reference does not
(the reverse happens for stall count against the t test, 1-6%). Under equal-mean nulls the registered p holds its level
(`statistics_null_sim.out`: 0.043-0.052 at 0.05). `python3 -I pipeline/r14/statistics_sensitivity.py
pipeline/p9_runs/sealed_rp9/rows_look3.jsonl --claim partb --seed 9950 --alpha 0.04518 --check
pipeline/p9_runs/sealed_rp9/look3.json` -> `OK, exact` (48 tests). **Verification.** Both lenses reproduced the
calibration and the ratios (reproduce: rebuffer basic/pct 2.39, flip 1.62, t 1.80; never reverse on durations). Refute lens:
the statistic is named and locked in `PREREG_RP9.md:102`, `PREREG_RP10.md:63`, `PREREG_R13.md:46`, is size-correct (best
calibrated in null C), and has reverse cases on stall count; a robustness table, not a defect. Final low. The draft's
extrapolation that test13's seed-3 stall-count p (0.0313) would be about 0.049 under the sign-flip test was **not verified**
(test13 rows are sealed). Fix: run `statistics_sensitivity.py` on RP13's and RP14's rows and report the table as
non-decisive; consider the cluster sign-flip test as co-reported in PREREG_R14.

### 3.3 statistics-3: the abandoned S11 registration is missing from the record of registered tests (low; confirmed)

`TEST_LOOKS.jsonl:35` logs PREREG_S11 (r11c, week 2024-08-01, 3000 windows, 2026-10-30T23:45:34Z) with no result;
`LEDGER.jsonl:382` records the abandonment ("no result was computed or seen ... The 2024-08 week counts as read (burned)");
`pipeline/p11_runs/sealed_s11/` holds only `ml.jsonl` (1,683,669 bytes, not opened), consistent with the gate playing the
ML first; `grep -n S11` in `FINAL_REPORT_2026.md`, `FINAL_REPORT.md`, `PARTB8_REPORT.md`, `R13_DESIGN.md` -> no match.
**Verification.** Both lenses confirmed; the refute lens showed `FINAL_REPORT_2026.md` (mtime 23:33) predates S11's
logging (23:45), so the omission is staleness, not concealment, and `PREREG_R13.md:55` excludes 2024-08. Low. Fix: append an
`abandoned` line to `TEST_LOOKS.jsonl` (prepared: `pipeline/r14/results_from_findings/TEST_LOOKS_append_s11.jsonl`, not
appended; the coordinator does it), list S11 in the paper's registration table, and make every R14 gate refuse an
abandoned look (`from_findings14.check_looks14`; test: `open_looks(TEST_LOOKS.jsonl)` returns `['s11', 'rp13']` today).

### 3.4 statistics-4: non-inferiority tests add almost no evidence; test counts overstate the claim (low; confirmed)

NI margins are 8-106 standard errors wide (`ml8.py:36`, `claim13.py:28`): RP10 look 2 startup vs TTP-MPC margin/SE about
106, bitrate vs RobustMPC about 8; test13 startup vs Fugu and MPC `diff -0.0 CI [-0, 0]` (identically 0 in the simulator);
the one binding NI test is mean SSIM vs BBA: test13 `-0.1455 CI [-0.1557, -0.1355]` against a 0.2 dB margin. So 12 of RP10's
48 and 108 of test13's 360 tests cannot fail at this precision. Both lenses re-derived it; the refute lens notes
`FINAL_REPORT_2026.md:85-86` reports NI separately and `PREREG_R13.md:41,60` states the margins; presentation only. Fix:
count superiority and NI separately ("36 superiority + 12 NI") and state the SSIM-vs-BBA loss.

### 3.5 statistics-5: bootstrap resolution and interval labels (low; confirmed)

`common.py:36` `BOOT = 10000`; `:241` intervals at the look's nominal level (99.93%, 98.4%, 95.48%), while
`PARTB8_REPORT.md:785` labels RP9's 95.48% interval "95% CI [-0.0083, +0.0351]"; the p floor 1/10001 is printed as "p
0.0001" (`:1071`); the Monte Carlo SE of a p at the look-1 level 0.00068 is 0.00026 (38%). Both lenses confirmed; the refute
lens rated it "none": no RP10 p sat near 0.00068 (they were 0.0015-0.092 or at the floor), so no decision was affected.
Fix: BOOT = 100,000 in R14, "p < 0.0001" at the floor, label every interval's level. A BOOT = 100,000 re-decision of RP9 was
not re-run (not verified).

### 3.6 statistics-6: ML seed confounded with machine in the browser tests (low; confirmed)

`gate_rp10.py:150,157` (`r11c_s{i % 5}`, `i % MACHINES`, MACHINES 10) and `gate_r13.py:253,278` (MACHINES 60): 5 divides
both, so machine K plays only seed K mod 5. Registered tests pool the ML slot and pair within window on one machine
(`PREREG_R13.md:50`; `claim13.final` 6 x 10), so only exploratory per-seed browser statements are confounded. Same as
leakage-4. Fix: owner(i) = (i // 5) % M in R14 (`from_findings14.owner14`, `seed_coverage`; test shows 5 seeds per machine).

### 3.7 statistics-7: per-window results of every policy are written to worker logs during the sealed run (low; confirmed)

`realplayer13/play.py:114-116` prints each window's QoE and rebuffer for every slot; `pipeline/rp13_machine_keeper.sh:16,32-33`
appends it to `gate_run.log`; `pipeline/RP13_WORKER.md` forbids reading the rows, not this log; `PREREG_R13.md:73` says "No
row is inspected before its analysis". Both lenses confirmed; the refute lens notes each log covers 100 of 6000 windows, is
git-excluded (`rp13_machine_setup.sh:14`), and nothing locked can change in response: a discipline gap. Fix: a quiet
per-window line in the R14 harness copy and an explicit worker rule.

### 3.8 statistics-8: failed or timed-out sessions replay with no rule for repeated failure (low; confirmed)

`realplayer13/harness.py:65,214-221` (`SESSION_TIMEOUT_S = 1200.0`, raise on timeout, missing or erroneous result); the
whole window replays with no row kept. The replay rule is registered (`PREREG_RP9.md:132-133`, `PREREG_RP10.md:89`,
inherited by R13); what is missing is a rule for the same window failing repeatedly, which would block RP13's "all 6000
windows" (`gate_r13.py:351-354`). RP10's logs show 32 "lane failure" restarts plus 3 "shard not running (exit 1)"
(reproduce lens: 35 restarts in all; the draft lumped them); `PARTB8_REPORT.md:1028-1029` says none recurred. Fix:
PREREG_R14 rule (record the failed slot or exclude and disclose after N failures; `from_findings14.failure_row` is a stub)
and a log line naming the failed slot.

### Checked and found sound (statistics)

Statistic implementation (deterministic cluster order, ratio-of-sums resampled mean, `default_rng(seed)`); clustering by
Puffer `session_id` (`puffer.py:71-86`, `puffer4.py:81`, `common.py:94-95`; design effects 1.00-1.36); O'Brien-Fleming
levels and information fractions; one-sidedness and directions (`claim13.py:29,39`); intersection-union counts (48, 60,
360); RP13 single look (`claim13.py:33-34,69-77`, `gate_r13.py:346-371`, `check_looks` refuses a second run); seeds (10050/
10051, 11050/11051 unused, 13050/13051) recorded and the second seed agreed at every registered look; lock coverage of the
statistic; within-lane order randomised; resume logic cannot select on outcome.

**Multiplicity across 5 seeds plus the mean, and the unused seeds 11050/11051 (brief 3.3; added from
`pipeline/r14/audit_statistics.md:14-15`; status: re-read in `claim13.py` by the gap-fill pass, 2026-11-03).**
- *No correction is owed.* The simulator claim tests 6 units (the 5-seed mean and s0..s4, `claim13.py:91`) against 6
  comparators (`claim13.py:26`) on 10 tests (`TESTS = SUPERIOR + tuple(NI)`, 7 + 3, `claim13.py:27-30`), every one at ALPHA
  0.05 one-sided, and it passes only if all 360 pass: per unit `all(...)` over comparators (`claim13.py:100`) and
  `out["of"] = len(units) * len(comps) * len(TESTS)`, `out["PASS"] = out["passed"] == out["of"]` (`claim13.py:101-104`).
  That is an intersection-union rule: the claim is not rejected unless every component rejects, so its size is at most the
  size of one component (0.05) and adding seeds or the mean as units cannot inflate it; it only makes a PASS harder. What
  the rule does not give is power: the joint risk of section 5.7 is the price of 60 (browser) or 360 (simulator) conjuncts.
- *The browser claim has no seed units.* `final()` runs one analysis of 6 comparators x 10 tests = 60 and passes iff all
  pass (`claim13.py:73-77`); each machine plays one ML seed (K mod 5), so the five seeds are pooled in the ML slot, not
  tested separately (leakage-4, 4.4).
- *Seeds 11050/11051 are unused because S11 was abandoned.* They are S11's bootstrap seeds (`gate_s11.py:37`
  `SEEDS = (11050, 11051)`; `PREREG_S11.md:33`: "Bootstrap seed 11050 decides; 11051 is reported"). The owner stopped the
  S11 simulator look before it finished and "no result was computed or seen" (`LEDGER.jsonl:382`, 2026-10-31T00:26:19Z);
  the gate writes both seeds only in `look.json` (`gate_s11.py:130`) and `pipeline/p11_runs/sealed_s11/look.json` does not
  exist (`ls` -> No such file). The seeds in use are 10050/10051 (RP10, `gate_rp10.py:47`) and 13050/13051 (`claim13.py:35`).

**Not verified (statistics).** Whether one Puffer client carries several `session_id`s in a week (clusters possibly too
fine; design effects near 1 make the exposure small); test13/RP10 rows not re-analysed (sealed); the joint early-stop
selection over 48 tests; which slot failed in each RP10 lane failure.

---

## 4. Leakage and integrity

Source: `pipeline/r14/audit_leakage.md`, verified by `verify_leakage_refute.md`, `verify_leakage_reproduce.md`,
`tiebreak_leakage-1.md`. Scripts and outputs: `pipeline/r14/leakage_import_walk.py`, `leakage_dyn_imports.py`,
`leakage_dyn_gate_r13.json`, `leakage_dyn_gate_rp10.json`, `leakage_walk_gate_{r13,rp10}.json`.

**Verdict.** The data record is clean. The chain of draws reproduces from its seeds; the rebuilt list of Puffer months
ever read matches the draw scripts' READ sets; every sealed week was drawn after its lock and built after its look was
logged and committed; no look was rerun (`TEST_LOOKS.jsonl` is append-only in git); the candidate hash `12e335a7...` of
`pipeline/p11_specs/cand_r11c.json` is identical at RP10, S11, confirm13, test13, RP13 and today. The integrity machinery is
weaker than the documents say (locks miss runtime imports, the gate does not bind its own constants, the abandoned S11
look is still executable), but nothing found affects a registered result. The draft rated leakage-1 high; verification
lowered it to low after a tiebreak.

### 4.1 leakage-1: Amendment RP13-1 took effect before it was pushed; nothing forces a worker onto the amended gate (low; confirmed after tiebreak)

**Evidence.** `LEDGER.jsonl:397` "worker sessions K=0..59 (created 18:25-18:40Z)"; `git show --format=%ad 691ca83` ->
`2026-11-02 18:44:18 +0000`; `pipeline/p13_runs/rp13_ops/coordinator.log:2` "18:44:34Z ... amendment pushed to origin/main
(691ca83)". `rp13_machine_setup.sh` and `rp13_machine_keeper.sh:26-35` contain no `git pull`; `gate_r13.py:56-57`
`MACHINES`/`PUSH_EVERY` are module constants read before the first `_pull()` (`:326-327`); `git diff ece3bff main --
pipeline/gate_r13.py` changes only those two constants; the pre-amendment checkout is self-consistent (its `R13.lock`
records the old gate hash `8404a153...`), so a stale clone passes every check.

**Verification.** Refute lens: refuted. `RP13_WORKER.md` steps 1 and 5 (also at ece3bff) mandate `git pull`; workers began
playing about 19:05-19:20Z, after the push; K >= 10 workers playing proves the amended gate (a 10-machine gate refuses
them at `gate_r13.py:320`). Reproduce lens: reproduced the mechanism (and noted a stale clone self-heals on a later
restart). Tiebreak: holds, low: the mechanism is real (a stale K < 10 worker would make `final` refuse its shard: loud,
not a bias), but the pull is a mandated step and 39 of the 49 playing workers had K >= 10; the residual is no scripted
enforcement and K < 10 clones are not verifiable from this machine. Fix: confirm each worker's `git rev-parse HEAD` before
restarting a keeper; for R14, the keeper pulls before start and the gate logs and checks `machines`/`push_every`
(`from_findings14.check_gate_vs_look`, `foreign_windows`).

### 4.2 leakage-2: the lock chain misses 12 runtime-imported modules and the segment-size manifest (low; confirmed)

`python3 -B pipeline/r14/leakage_dyn_imports.py gate_r13` (run from `abr_v2`; builds `cand13.specs("r11c")`, the pool and
the realplayer13 sessions, never calls a sealed command): repository modules in no `*.lock`: `abr/__init__.py`,
`abr/data/__init__.py`, `abr/data/chunk_sizes.py`, `abr/data/traces.py`, `abr/eval/__init__.py`, `abr/features/__init__.py`,
`abr/features/pipeline.py`, `abr/features/schema.py`, `abr/policy/__init__.py`, `abr/policy/conformal.py`,
`abr/policy/lcb.py`, `abr/training/__init__.py` (all under `abr_v2/src/`), and the data file
`_work/scopus/pensieve/video_sizes.json` (read via `chunk_sizes.py:29`; the real per-segment sizes). The same set comes out
for `gate_rp10`. None changed after 2026-10-02 (`git log --since=2026-10-22 main -- <files>` empty); `R13.lock` also omits
`pipeline/p13_runs/draw_r13.json`, mitigated by the gate's draw-hash check (`gate_r13.py:104-105`). Both lenses re-ran the
dynamic import and got the same 12 modules (reproduce lens: 52 modules imported, not 54; immaterial). Tamper-evident through
git and the look's draw hash, not gate-enforced; no result affected. Fix: `lock_r14.py` built from the dynamic closure plus
draw outputs, and a test that walks it (stage 1 of the brief).

### 4.3 leakage-3: gate checks do not bind the look's lock hash or protocol constants (low; confirmed)

`gate_r13.py:162` logs `lock_sha256`; `_checks` (`:95-106`) never compares it. `TEST_LOOKS.jsonl:40` (rp13) carries `lock
26778c77...`, `machines 10`; `R13.lock` today hashes to `f5bef5dc...`. `lock_r13.py write` rewrites unconditionally
(`:46-55`) and appends a LEDGER lock event. Both lenses confirmed; the refute lens notes the LEDGER event and
`AMENDMENT_RP13_1.md` sections 1 and 4 disclose the rewrite and that this is the same design as the earlier gates. Fix: R14
gate refuses unless the look's lock hash equals the current lock or a later committed amendment names the new hash.

### 4.4 leakage-4: each machine plays exactly one ML seed (low; confirmed)

Computed: owner(i) = i % M and seed = i % 5 give one seed per machine for M = 10 and 60 (2 or 12 machines per seed);
owner(i) = (i // 5) % M gives five. Registered tests are pooled and paired within window (`claim13.py:15`), unaffected; the
confound is undisclosed and affects only descriptive per-seed/per-machine tables (`PREREG_RP10.md:99-100` promises
"descriptive checks by machine"). Duplicate of statistics-6.

### 4.5 leakage-5: the abandoned S11 look is still executable (low; confirmed)

`gate_s11.py:68-72` refuses only when no S11 look is logged or a result exists; the abandonment lives only in
`LEDGER.jsonl:382`; `lock_s11.py check` -> OK; `windows6_s11` exists. So `gate_s11.py run` would play and score a "sealed"
look on a burned week (not run; the end-to-end path would need the forbidden 2024-08 data, so executability was checked by
code only). Fix as in 3.3.

### 4.6 leakage-6: the brief misnames the trigger files (low; confirmed)

`pipeline/r11.py:68` uses net tag `"c"`, which `pipeline/r10.py:112-113` maps to `pipeline/p9_models/abandon9c_s{seed}.pt`
(locked in five locks, `RP10.lock:107-111`, `R13.lock:107-111`); `pipeline/p10_models/abandon10_s*.pt` (r10c's rejected
v5-trained trigger) are in no lock and in no spec; `AUDIT_PROMPT_R14.md:24` names abandon10. `PREREG9.md:93-114` names
abandon9c correctly; only the brief is wrong. **The candidate's networks, for the record:** trigger
`p9_models/abandon9c_s0-4.pt`, stall classifier `p10_models/stall10_s0-4.pt`, planner `p8_models/rc8_g8c_s0-4.pt`, TTP
`p8_models/ttp8_parity_s5-9.npz`. Same finding as planner-4.

### Checked and found sound (leakage and integrity)

- **Months ever read (rebuilt).** Read or reserved, 22 months: 2022-01 02 03 04 06 07 09 11; 2023-01 02 03 05 08 09 10 11 12;
  2024-01 04 06 07 08. Never read, 14: 2022-05 08 10 12; 2023-04 06 07; 2024-02 03 05 09 10 11 12 (= `draw_r13.json`
  `never_read` minus its three draws). Cross-check by `grep -rhoE '20(22|23|24)-(0[1-9]|1[0-2])'` over code and configs:
  exactly the READ sets plus the gate constants. Training reads only TRAIN (`puffer13.py:167-169`, `pensieve4_train.py`).
  Burn decisions at `LEDGER.jsonl:369` (R11-start: 2024-07 and confirm9/test9 become development data) and `:382` (S11).
- **Draws reproduce.** `random.Random(seed).shuffle(months)` for seeds 20261022/20261024/20261028/20261031/20261113 gives
  `seed_match True never_read_match True order_match True` for all five draw files.
- **Order of events.** R13: `a7c0bd3` 16:42:50 PREREG text, `c2c8919` 16:42:53 R13.lock (draw file empty there), `7477b9e`
  16:43:13 weeks drawn, `77b00a9` 16:43:26 confirm13 logged, `8020f56` 17:25:34 PASS, `7f08957` 17:26:45 test13 logged,
  `b88888b` 18:36:21 PASS, `ece3bff` 18:37:25 rp13 logged (GitHub push 18:37:29Z); the RP13 week was first built at
  19:06-19:50Z on 2026-10-31. RP10 and S11 likewise (lock, look, then week build). `puffer6.py:37` `SEALED_OK = False`.
- **No look rerun.** `git log -p main -- pipeline/TEST_LOOKS.jsonl | grep -E '^-[^-]'` returns nothing; each look file
  committed exactly once.
- **Candidate hashes** equal at every look; `cand_r10b.json` `25dcb7e3...` unchanged since 2026-10-24.
- **Amendment RP13-1** changed only `MACHINES` and `PUSH_EVERY`, with 0 rows played; slot order, seed rule, draw and claim
  untouched; pairing stays within machine. No bias of the 60 registered tests found.
- **Locks.** `lock_{r13,s11,rp10,rp9}.py check` -> OK; lock key sets equal the locked lists.

**Not verified (leakage).** Where confirm13/test13's window files were built (another session's container); which commit
each RP13 worker clone holds; the nine first-launch worker sessions' activity; non-inspection of S11's partial rows (only
absence of references); row-level checks inside sealed files (out of bounds); external timestamp anchors (owner steps not
yet done).

---
## 5. Why the ML could still fail RP13 (browser, new pool)

Source: `pipeline/r14/audit_rp13risk.md`, verified by `verify_rp13risk_refute.md`, `verify_rp13risk_reproduce.md`,
`tiebreak_rp13risk-3.md`, `tiebreak_rp13risk-4.md`. Scripts and outputs: `pipeline/r14/rp13risk_*.py` / `*.out` /
`*.json` (`python3 -I`, read-only). Data: committed look files (`p13_runs/sealed_test13/look.json`,
`sealed_confirm13/look.json`, `p11_runs/sealed_rp10/look1.json`, `look2.json`, `p9_runs/sealed_rp9/look3.json`), the burned
RP9 week's rows (`p9_runs/sealed_rp9/rows_look3.jsonl`), the R11 simulator runs on that week (`p11_runs/t15_rp9/rp9.jsonl`,
`p10_runs/comps_f0.5/rp9_0_3000.jsonl`), `realplayer11/runs`, `p13_runs/s13_dry/rows.jsonl`, and the LEDGER. Nothing of
2023-12, 2024-04, 2024-08, 2023-11 or 2023-02 was read.

**Model** (`rp13risk_risk.py`): the browser margin on RP13's week is normal with mean = test13's 5-seed-mean margin +
(browser-minus-v5 shift) and variance SE^2 + tau^2 + se_shift^2 (SE: browser clustered SE at 6000 windows; tau: between-week
SD of the simulator margin; se_shift: the shift's SE). A superiority test passes when margin > 1.645 SE; NI when margin + NI
> 1.645 SE. Shifts for Fugu and BBA come from LEDGER pilot prose where it exists, otherwise 0 +- 30% of the margin (marked
ASSUMED).

**Verdict (edited after verification).** If RP13 is played, the protocol's self-declared weakest test, P.1203 against BBA,
is near a coin flip (P about 0.64), and 60 of 60 is less likely than not (about 0.32-0.40 under independence, at most
0.64: the draft's product over independent comparator groups is 0.314, `pipeline/r14/rp13risk_risk.out:63-70`; replacing
its BBA-SSIM (0.803) and RobustMPC (0.807) values by the tiebreak ranges gives 0.32-0.40, central 0.36, the writer's
arithmetic on the same group table). The most likely failing test is one the protocol named in advance
(`PREREG_R13.md:25-26`). The draft's second and third risks were overstated: the RobustMPC stall family's "one in five" was refuted (about
10-15% risk), and the mean-SSIM-vs-BBA risk is about 10-23%, not the 0.47 scenario. The rest of the 60 tests are safe. The
largest browser-vs-simulator gap is in the MPC-type and BOLA comparators, and it favours the ML.

### 5.1 rp13risk-1: P.1203 against BBA is a near coin flip in the browser (high; confirmed)

**Evidence.** Simulator margins (5-seed mean, seed 13050): test13 `bba p1203 sup 0.0533 [0.0426, 0.0648]`, confirm13
`0.0280 [0.0167, 0.0397]` (the refute lens: week difference z = -3.1, so tau 0.018 is real); dry run on RP9-week windows
0-39 `p1203 ML 4.2344 bba 4.1939 (d +0.0405)`. The ML's browser loss on the whole RP9 week (browser r10b rows vs r11c under
v5, `rp13risk_gap_v5.out`): `p1203 real 4.1900 | v4 4.2574 | v5 unit 4.2529`, i.e. -0.063; `windows with extra real
abandons -0.3322 (n 258)`, 8.6% of windows. Cause per `LEDGER.jsonl:389`: "refetch at rung 0 after an abandonment ... 4x more
abandonments in the real player". BBA's loss: `LEDGER.jsonl:387` "ML real-minus-sim P.1203 -0.054 vs BBA -0.009" (40
windows). Browser margins in the record: `:389` "+0.024 (p 0.20)" on 81 windows; "Pooled with pilot1 ... about +0.006".
Projection: shift -0.035 +- 0.020, SE6000 0.0052, tau 0.0179 -> `mu_proj 0.0183 ... P 0.639`; sensitivity: shift 0 ->
0.95-0.99, -0.045 -> 0.50, -0.063 -> 0.25.

**Verification.** Both lenses held it high. Reproduce: re-ran the gap and risk scripts (identical output), re-derived the
-0.0628 and the 258-window -0.332, closed form P 0.639. Refute: the disclosure is in `PREREG_R13.md:25-26` ("this
registration accepts that risk"); two caveats: (a) the -0.063 compares r10b in the browser with r11c in v5; on the same
293 windows r11c's real-minus-sim P.1203 is -0.156 against r10b's -0.219, so r11c loses about 30% less (whole-week about
-0.045); the central shift -0.035 already sits there, so P 0.64 stands but the 0.25-0.37 sensitivity rows are overstated;
(b) BBA's -0.009 rests on 40 windows whose file is absent, while every other comparator loses 0.11-0.23 P.1203 in the
browser (BOLA -0.17): if BBA behaves like BOLA the margin grows; the direction of this error is unknown.

**Why it matters.** It is the most likely single cause of an RP13 FAIL, and it is the ML's own weakness (trigger false
alarms, rung-0 refetch), not a comparator artefact; metrics-1 adds that its sign also depends on the P.1203 input. The
paper must quote the pre-run estimate. **Fix.** Nothing for RP13. For R14 the target is the ML's browser P.1203 loss: the
real-progress trigger was tried and rejected (section 8.1); a refetch above rung 0 conditioned on an outage forecast is
untried (r13a's graded refetch did not help in the browser, `LEDGER.jsonl:391`). Acceptance for any R14 candidate: browser
ML-minus-BBA P.1203 shift within 0.02 on a committed pilot.

### 5.2 rp13risk-2: the development evidence behind the freeze is not in the repository (medium; confirmed)

`LEDGER.jsonl:385` `"file": "pipeline/p13_runs/rp9/score_r11c.json (local)"`, `:387` `"realplayer13/runs/r11c_pool.jsonl
(local)"`, `:390` `"pipeline/p13_runs/rp9/score_r13a.json (local)"`. `ls realplayer13/runs pipeline/p13_runs/rp9` -> no
such directory; `find / -xdev` for the file names -> nothing; `git log --all -- <paths>` -> empty. These pilots are the only
browser evidence for Fugu and BBA. Both lenses confirmed; the refute lens lowered it to medium: the "(local)" tag is a
disclosure, `PREREG_R13.md:25` quotes the numbers, it does not change RP13's outcome, and RP13's `final.json` will carry the
first committed Fugu/BBA browser rows. Fix: commit pilot rows as development data from now on; rerun a full-pool pilot on
RP9-week windows: `cd abr_v2 && python ../realplayer13/pilot13.py --windows step10 --tag r14_pool_rp9 --lanes 8` (300
windows, 7 slots, about 15 h on one 8-lane machine; `step5`, 600 windows, gives SE about 0.012 on P.1203). planner-5 is the
same finding from the planner audit.

### 5.3 rp13risk-3: "RobustMPC stall-count/share margins erode in the browser; about one in five chance of failing" (low; **refuted**)

**Draft claim.** Count-type stall margins vs RobustMPC shrink in the browser (shift -0.0017 on RP9, -0.0035 on RP10); test13's
+0.0126 projects to +0.010 with SE 0.0024 and between-week SD 0.006; P(pass) about 0.80. **Numbers reproduce**
(`look.json`: test13 stall_count 0.0126 p 0.0030, seed 3 0.0093 p 0.0313, confirm13 0.0212; `rp13risk_risk.out` P 0.807).
**Refuted because** (refute lens and tiebreak agree): the RP9 shift -0.0017 has SE 0.0028 (z -0.6), and RP10's -0.0035 is
against the v4 column (rp13risk-6), so no erosion is shown; the "ML stalled share grows 2.4-3.1x" mechanism is a v4 ratio,
against v5 it is 1.08x for the ML and 1.00x for RobustMPC; tau 0.006 is mostly sampling noise (three weeks with SEs about
0.0044/0.0049/0.0030; Q = 4.0 on 2 df, DerSimonian-Laird tau 0.004); the same candidate's browser margin in RP10 was 0.009 (p
0.0006). Tiebreak re-derivation: P(pass) about 0.85-0.90 (range 0.70-0.95), risk about 10-15%. **What remains true:** this
is still the thinnest stall family on every week seen (RP9 p 0.0003, RP10 p 0.0006, test13 seed 3 p 0.031), and more
windows (9000: SE 0.0020) is the only generic lever.

### 5.4 rp13risk-4: mean-SSIM non-inferiority vs BBA has 0.05-0.09 dB of headroom (low; confirmed after tiebreak)

test13 `bba ssim_db NI -0.1455 [-0.1557, -0.1355]`, confirm13 `-0.1069 [-0.1162, -0.0983]`, margin 0.2 dB; the only browser
measurement is `LEDGER.jsonl:389` "mean SSIM ML-BBA -0.13 dB (NI p 0.001)" on 81 windows (file absent; p not recomputable).
Refute lens: refuted, the one browser datum is within 0.01-0.02 dB of the simulator (dry run -0.112/-0.1175), and the
0.80/0.47 rest on an assumed shift SD and a -0.05 dB scenario four times the observed shift. Reproduce lens: margins and P
0.803 reproduced. Tiebreak: holds, low: the ML's browser bitrate loss is shared by all comparators (it widens the ML's
bitrate margin over MPC: +0.90 vs +0.26), so it does not imply a wider ML-BBA SSIM gap; fair central P(pass) 0.77-0.91;
a disclosed forecast risk, not a defect. The SSIM-bounded planner (section 8.3) is the one fix aimed at this test.

### 5.5 rp13risk-5: the largest browser-vs-simulator gap is in the comparators, and it is unexplained (low; confirmed)

`rp13risk_gap_v5.out` (RP9 week, browser minus v5): `robustmpc qoe_lin real 11.2704 | v4 12.8329 | v5 12.7810`; `mpc
12.3768 | 13.4082 | 13.3773`; `bola 12.1058 | 12.9573 | 12.9369`; `ml 13.3175 | 13.6921 | 13.6958`. The ML's QoE margin over
RobustMPC is +2.0471 in the browser vs +0.9148 in v5; RP10 `look2.json` +2.1608 vs +0.9813. `PARTB8_REPORT.md:905-908`
discusses only the ML's gap. Both lenses reproduced; corrections: MPC/RobustMPC/BOLA lose 0.83-1.51 QoE and 0.66-1.36 Mb/s
(the draft's 0.45 lower bound is Pensieve's). `realplayer11/decider.py` runs the exact Python controllers on measured fetch
times, so it is not a weaker port; the gap favours the ML, so this is a paper-validity note. Fix: log the planners'
throughput estimate per decision in both environments on a development pilot and report the explained share.

### 5.6 rp13risk-6: the reports' "simulator on the same windows" is physics v4, not the registered v5 (low; confirmed)

`realplayer11/play.py:23` "PREREG9's simulator (physics v4, its own abandonment rule)"; `pipeline/p4.py:76` `"physics":
"v4"`; `realplayer13/play.py:25` and `pipeline/r13.py:63-64` use v5. `FINAL_REPORT_2026.md:92-93` ("The simulator on the
same 4000 windows ... 0.63% stalled") does not label the physics. ML stalled share on RP9's week: real 0.0090, v4 0.0037,
v5 0.0083. Both lenses confirmed; corrections: v5 closes 56-87% of the stall gap (not "half to two thirds"), and the
draft's v4 column is r10b while its v5 column is r11c, so candidate and physics are mixed (the comparators alone show the
physics effect). Fix: label every simulator column with its physics.

### 5.7 Per-test table (draft values; verified corrections in the last column)

| test | test13 margin [CI] | confirm13 | browser shift | P(pass) draft | after verification |
|---|---|---|---|---|---|
| BBA P.1203 sup | +0.0533 [0.0426, 0.0648] | +0.0280 | -0.035 +- 0.020 | 0.64 (0.35-0.70) | 0.64 stands; low rows overstated |
| BBA mean SSIM NI 0.2 dB | -0.1455 [-0.1557, -0.1355] | -0.1069 | -0.012 +- 0.030 | 0.80 (0.47-0.95) | 0.77-0.91 |
| RobustMPC stall count sup | +0.0126 [0.0040, 0.0213] | +0.0212 | -0.0026 +- 0.0028 | 0.81 (0.65-0.95) | 0.85-0.90 (refuted as "1 in 5") |
| RobustMPC stalled share sup | +0.0137 [0.0077, 0.0198] | +0.0172 | -0.0007 +- 0.0027 | 0.97 | not re-examined |
| RobustMPC rebuffer, ratio, longest | +0.0807, +0.0004, +0.0870 | +0.0311, +0.0002, +0.0294 | +0.0065 | 0.98 | not re-examined |
| BOLA stall count / stalled | +0.0153 / +0.0111 | +0.0185 / +0.0145 | -0.0012 / +0.0001 | 0.90 / 0.91 | not re-examined |
| Fugu and BBA stall tests (10) | Fugu +0.64 s, BBA +0.99 s rebuffer | | 0 +- 30% ASSUMED | 0.92-0.99 | > 0.97 per the draft's own note |
| Fugu QoE, P.1203, bitrate, SSIM | +8.52, +1.24, +3.45, +0.49 dB | | | > 0.999 | |
| MPC, RobustMPC, BOLA, Pensieve: QoE, P.1203, bitrate | e.g. RobustMPC QoE +1.14 | | +0.45 to +1.2 (5.5) | 1.000 | |
| startup NI, other SSIM NI, MPC/Pensieve stalls | | | | > 0.997 | |

**Not verified (rp13risk).** The three realplayer13 pilots and R13-dev1 (files absent); test13/confirm13 per-controller
means (sealed rows); browser shifts for Fugu and BBA other than the LEDGER pilot prose; the RP13 week's hardness.

---

## 6. The planner's contribution

Source: `pipeline/r14/audit_planner.md`, verified by `verify_planner_refute.md`, `verify_planner_reproduce.md`,
`tiebreak_planner-2.md`. Deliverable: `pipeline/r14/planner_ablation.py` (`play | score | estimate | arms`), smoke output
`pipeline/r14/planner_ablation_smoke.out`, rows in `pipeline/r14/planner_runs_dry/rp9/`.

**Verdict (edited after verification).** The statement that most of the stall win comes from the abandonment rule rests on
one ablation of a superseded candidate (r9i, physics v4, dev6, 1500 windows). For r11c, physics v5, R13's pool, P.1203/SSIM
and the browser the planner's share has never been measured. Everything that exists points one way: the planner alone
under A1 does not beat TTP-MPC on QoE, and a TTP-MPC6 given the ML's trigger ties every stall metric. The report already
claims the system, not the planner (`FINAL_REPORT_2026.md:103-111`), which is why planner-2 was refuted. The full v5/r11c
ablation (3.4 h) is specified and not run.

### 6.1 planner-1: the planner's share was never measured for the registered candidate, physics, pool or metrics (low; confirmed)

**Evidence.** `LEDGER.jsonl:336` (R9-ablation: comparators with `abandon9c_s0.pt` at 0.24, fallback 5, dev6, 1500 windows);
`pipeline/r9.py:242`; `r9._one` has no `penalized` (physics v4). Re-derived from `p9_runs/abl9i`, `p9_runs/r9i`,
`p8_runs/final8` (dev6, v4):

| dev6, physics v4 | QoE | rebuffer s | stall count | stalled |
|---|---|---|---|---|
| r9i seeds 0-4 | 12.3190-12.3260 | 0.5340-0.5367 | 0.0993-0.1020 | 0.87-0.93% |
| TTP-MPC + trigger | 12.2969 | 0.5431 | 0.1113 | 2.00% |
| TTP-MPC6 + trigger | 12.3100 | 0.5361 | 0.1020 | 1.07% |
| RobustMPC + trigger | 11.3586 | 0.5330 | 0.0960 | 0.47% |
| BOLA + trigger | 11.4695 | 0.5371 | 0.0973 | 0.53% |
| TTP-MPC, A1 | 12.2881 | 0.6891 | 0.2133 | 8.73% |

`target_r9i_vs_trig_dev6.json`: 193 of 288; mean unit vs TTP-MPC6+trigger QoE +0.0128 p 0.0325, rebuffer p 0.332, stall
count p 0.220, stalled p 0.155. No ablation rows exist for r11c/v5/R13's pool. Both lenses re-derived the table; the refute
lens notes `FINAL_REPORT_2026.md:103` and `PARTB8_REPORT.md:684` already scope it to "PREREG9's ablation", and only
`FINAL_REPORT_2026.md:105` is unscoped; the system claim is unaffected. Low.

**Fix.** `cd /home/user/fc-abr-r14/abr_v2 && nohup setsid python ../pipeline/r14/planner_ablation.py play --split rp9
--arms all --workers 3 > ../pipeline/r14/planner_full_rp9.log 2>&1 &` then `... planner_ablation.py score --split rp9
--arms all` (rp9, 3000 windows, 34 arms, about 3.4 h wall, 10.1 CPU-h); dev6 needs its window cache (absent). Register
"comparator + ML trigger" and "ML planner + A1" as descriptive secondary arms in PREREG_R14 (not superiority tests: the
trigger-equipped RobustMPC/BOLA sit at the unavoidable-stall floor, `LEDGER.jsonl:338`).

### 6.2 planner-2: "all evidence says the planner adds about nothing; the paper must claim the system, not the planner" (low; **refuted**)

**Draft claim.** The planner under A1 does not beat TTP-MPC (fb_p0 under A1 on dev6: QoE -0.0012, p 0.564, 31 of 48;
PREREG8C/8D FAIL, `TEST_LOOKS.jsonl:21,23`), TTP-MPC given the ML's rule comes within about 0.01 QoE and ties every stall
metric; the 20-window v5 smoke gives the planner a share of 0.01 of QoE and 0.00 of every stall metric. **Numbers
reproduce.** **Refuted because:** the report already states the system claim and disclaims the planner alone
(`FINAL_REPORT_2026.md:103-111`; `PREREG9.md:162-170`; `PARTB8_REPORT.md:685-689`), so the demanded change exists; the
stall tie is with TTP-MPC6 + trigger, not TTP-MPC + trigger (against TTP-MPC + trigger the ML passes all stall tests, p <=
0.03); fb_p0_a1 passes four stall tests vs TTP-MPC (p <= 0.0084); the 20-window smoke has one stalled window, so its shares
are noise. **Residual (tiebreak):** `FINAL_REPORT_2026.md:106` "The ML keeps the highest QoE ... with or without the trigger"
needs the qualifier "not significantly above TTP-MPC (A1, -0.0012 n.s.) or TTP-MPC6 + trigger (+0.009 n.s.)".

Smoke rows for the record (20 RP9-week windows, v5, descriptive): full ML 14.8596-14.8663 QoE, 0 rebuffer; planner + A1
14.6806-14.6856, 0.0169 s; TTP-MPC + trigger 14.8497, 0; TTP-MPC A1 14.6909, 0.0169 s. On the 13 windows where nobody
abandons, every TTP-MPC arm and every ML arm produce identical rows (window 0: QoE 14.973).

### 6.3 planner-3: no browser ablation exists and realplayer13 cannot run one (low; confirmed)

`realplayer13/control.py:58-65,74-79` resolves only pool names or `<candidate>:ml_s<k>` and attaches the ML's rule only to
specs with an `abandon` key; a comparator lacks `_hist` unless wrapped (`abandon9.py:223`, `abandon10.py:31`; `r9.Tracked`).
The R13 pilots had no ML stalls (`LEDGER.jsonl:387,389,391`); the only real-player rows with ML stalls are
`realplayer11/runs/r11c_pilot.jsonl` (293 windows: real stalled 3.41%, abandons 1.031 vs simulator 1.71%, 0.471). Both lenses
confirmed; the refute lens notes it is an unperformed optional pilot, not a defect. **Pilot specification** (development
data, logged before its result): `realplayer14/` (copy of realplayer13) resolving `trig:<comparator>:s<k>`,
`a1:<candidate>:ml_s<k>` and `a1:ttp_mpc` (the resolution is drafted in `pipeline/r14/realplayer14/control.py`, section 10 row 2); parity test first (30 windows, decisions and abandonment seconds equal to the
simulator); about 241 windows (the 160 `r10b_extra` hard windows plus every 37th from 18), 6 slots, about 10.5 h on one
8-lane machine; analysis fixed: paired clustered bootstrap of full ML - planner+A1, full ML - TTP-MPC+trigger,
TTP-MPC+trigger - TTP-MPC+A1, RobustMPC+trigger - RobustMPC on QoE, rebuffer, stalled, P.1203. Not built.

### 6.4 planner-4: the audit brief names the wrong trigger files (low; confirmed)

Same as leakage-6: `cand13.specs('r11c')` prints `abandon_net pipeline/p9_models/abandon9c_s0..4.pt` for all seeds; the
abandon10 nets belong to the rejected r10c (`LEDGER.jsonl:351`, `PARTB8_REPORT.md:752`). Test: `python -c "import cand13;
print({k: v['abandon_net'] for k, v in cand13.specs('r11c').items()})"` from `abr_v2` with `PYTHONPATH=../pipeline`.

### 6.5 planner-5: R13 development and browser pilot rows cited in the LEDGER are not in the repository (low; confirmed)

`git ls-files pipeline/p13_runs` lists only `draw_r13`, `rp13_ops`, `s13_dry`, `sealed_confirm13`, `sealed_test13`; the
R13-dev1 score (384 of 396) and pilots 1-3 cannot be re-derived. The refute lens: disclosed by the "(local)" tag and
regenerable via `pipeline/r13_runs/dev_rp9.sh`; development data only. Same gap as rp13risk-2.

### Checked and found sound (planner)

The PREREG9 ablation table reproduces from its rows; the ablation mechanism is faithful (`r9.Tracked.decide` feeds `_hist`
as `rcabr9.py:129` does); "planner + A1" is the same planner (identical rows when nobody abandons); physics v5 applies to
every arm (`r13.py:63`); the locks cover the candidate's real trigger files.

**Not verified (planner).** The planner's share for r11c under v5 on 1500-3000 windows; whether A1's false alarms handicap
the comparators under v5 (smoke: comparators given the trigger abandon 3-8x less and gain 0.1-0.4 QoE, CIs include 0);
dev6 under v5 (cache absent); the browser pilot (not built).

---

## 7. Operations

Source: `pipeline/r14/audit_operations.md`, verified by `verify_operations_refute.md`, `verify_operations_reproduce.md`,
`tiebreak_operations-{3,5,7}.md`. Counter: `cd /home/user/fc-abr/abr_v2 && python -I
../../fc-abr-r14/pipeline/r14/operations_count_interruptions.py`.

**Verdict.** No interruption touched a measured value in RP10 (every failure lost only windows in flight, which replayed
unseen). The structural weakness is that everything that keeps a machine playing after a container restart depends on
the worker's model session, while the sessions consume the account capacity they depend on. RP13 has stopped on that
twice. The second cost is the all-or-nothing lane rule. The rest is hygiene.

### 7.1 operations-1: the usage limit stopped RP13 again; worker sessions burn the capacity the keepers depend on (high; confirmed)

**Evidence.** Read-only `list_sessions` at 2026-11-03T00:38Z: "RP13 worker 0".."48" `status_bucket: FAILED`, updated
20:15:01Z..21:01:23Z on 2026-11-02; "RP13 worker 49".."59" archived (never started). Worker 0's events: `"api_error":
"usage_limit_reached"`, `"rateLimitType": "five_hour"`, `"resetsAt": 1793664000` (2026-11-03T00:00:00Z); its last
successful turn (20:01:07Z) shows `cacheReadInputTokens: 1557849` after 4 turns in about two hours (each 55-minute status
check re-reads about 77k tokens). `coordinator.log:4` (00:02:43Z) records the same limit stopping the coordinator.
`m0/interruptions.log:4` records the first stop (weekly limit, all 9 workers at launch, 2026-10-31T18:40Z). Progress: no
`sealed_rp13/shards` on origin at 00:35Z (`gh api` 404; `git ls-tree` 0); the final poller's last cycle reads "6000 of
6000 windows not yet played; nothing scored" (log modified 02:43Z). `RP13_WORKER.md:14-17` makes the session the only
thing that restarts a keeper after a container restart (the keeper's `setsid nohup`, `rp13_machine_keeper.sh:11`,
survives a CLI restart, not a container restart).

**Verification.** Both lenses held it high (reproduce: `resetsAt` decoded, 49 FAILED sessions listed, worker 0 and 23
transcripts show the 429; the other 47 transcripts were not read). Caveats: whether the detached keepers on the worker
containers are still running is unknown from here (the expected first pushes at 22:00-23:45Z did not appear); the account
is shared with the audit and publication workflows, which also consume capacity.

**Unpushed local rows (added by the gap-fill pass; LEDGER claim read, existence not verified).** "0 of 6000" above means 0
windows pushed to `main`, not 0 played. `pipeline/LEDGER.jsonl:398` (R13-ops-1, 2026-11-02T20:00:46Z): "Workers K=0..48
are playing since ~19:05-19:20Z (8 rows each at ~19:50Z)", about 390 rows (49 x 8; one row is one window, `play.py:86`).
Nothing is pushed before a worker's first 50-window segment ends (`gate_r13.py:325-332`), so these rows exist only on the
worker disks. Container survives: the keeper's next `gate_r13.py shard` reads the local `rows.jsonl` and plays only the
missing windows (`realplayer13/play.py:86-87`), so the rows are kept. Container replaced: `restore_own`
(`gate_r13.py:297-313`) restores only rows already pushed, here none, so the windows are replayed unseen
(`RP13_WORKER.md:16`). Whether either case applies to a given worker now is **not verified**.

**Fix (new files; scheduling within the limit, never circumvention).** (1) A launch check before creating sessions:
refuse after a recent 429 and cap live sessions (`from_findings14.launch_decision`, CLI `launch-check`; tested with
fakes). (2) Silent workers: one long background wait that exits only on finished/stopped/giving-up, one-line status
outputs, no periodic model turns; budget target under 50k tokens per worker per day. (3) The keeper as the unit of
resume: a heartbeat committed with each shard and a documented take-over per K (no separate `RP14_RESUME.md`: the resume procedure is section C of `pipeline/r14/launch_checklist_r14.md`, drafted, self-tested (PIPELINE_R14.md 10.9), not run live). (4) Fewer,
longer workers (10-12, as RP10 ran with 10). **Test:** dry run with a fabricated 429 refuses; a 2-worker dev pilot for 3
hours stays under budget and recovers from a killed container. **For RP13 now:** resume per K when the account has
capacity, check each worker's HEAD first (leakage-1).

### 7.2 operations-2: one failed session kills all 8 lanes; "Failed to fetch" is the init-segment fetch; the other class is a post-restart 1200 s hang (medium; confirmed)

**Evidence.** `realplayer13/play.py:47-59` has `try/finally` and no `except` around `run_session`; `harness.py:214-221`
raises on timeout (1200 s), missing result or player error; the lane exits 1, `_next_result` raises, the shard ends, and the
other 7 lanes' windows in flight are lost. Class A: all 8 logged "Failed to fetch" errors (RP9 and RP10 logs, e.g.
`p11_runs/rp10_ops/m0/gate_run.log:481`, `realplayer11/runs/r10b_extra.log:37-38`) are at `player.html:118:44`, the
warm-up `init.mp4` fetch to the segment server before the session clock starts (`player.html:117-118`): nothing measured.
Class B: all 7 `TimeoutExpired` on machine 0 occurred in the first shard after a container restart (10-30 07:46, 09:26,
18:45), 36-38 min each with 0 windows; RP13 opened with the same signature (`rp13_ops/m0/gate_run.log`, 2026-10-31T19:16Z).
RP10 counts (`p11_runs/rp10_ops/m*/interruptions.log`): 32 lane failures (m0..m9 = 5,5,1,1,4,1,5,5,5,0), 3 "shard not
running (exit 1)", 3 "no new window for 45 min", matching `PARTB8_REPORT.md:1023-1026`.

**Verification.** Both lenses confirmed and lowered it to medium: the cost is about 1.85 h of 32.5 h on machine 0 (about
6%); the draft's "drove the 60-session layout" contradicts `AMENDMENT_RP13_1.md` section 3; the 3 post-restart blocks are 3
of 5 machine-0 restarts, not 3 of 3. Not verified: Chromium's exact net error (the server and Chromium stderr are not
logged) and where the hang sits.

**Fix and test.** A per-window retry inside the lane (replay the whole window so the within-window pairing stays "same
lane, back to back"), a `retries` field in the row, and a liveness watchdog (no player event for 180 s -> error) so class
B fails in 3 minutes: `from_findings14.run_window_with_retry`, `classify_failure`, `quiet_watchdog` (real, tested with
fakes; wired in `pipeline/r14/realplayer14/play.py:60-74` (retry, `retries` in the row) and `session.py:97-147` (a stdlib copy of the
watchdog, `--quiet` default 180 s): drafted, self-tested (PIPELINE_R14.md 10.9), not run live; `test_play14.py` and `test_session14.py` 12 passed when re-run in this pass, no browser). Test: a fake that raises once leaves one
`retries` entry and a live lane; a segment-server fault injector on one init request completes a 16-window dev pilot.

### 7.3 operations-3: the segment barrier idles lanes at each segment's tail (low; confirmed after tiebreak)

`realplayer13/play.py:117-118` joins all lanes per segment. RP13 as amended: 50 windows per worker segment = 6 x 8 + 2, two
segments, 14 rounds instead of 13 (about 25 min of wall time, about 38 min of idle lane time, at an assumed 25 min per
window). The draft's RP10 figure was wrong (reproduce lens: not reproduced; tiebreak): `gate_rp10.py:49` `PUSH_EVERY = 250`
gives 25 windows per machine per segment (3 x 8 + 1), 16 segments to look 2, about 5.8 h per machine, not 12 x 50 and 3.8
h (the 3.8 h matches PREREG_R13's original, never-run design). Already known (`AUDIT_PROMPT_R14.md:47`). Fix: per-machine
segment a multiple of the lane count, or a pusher without a barrier.

### 7.4 operations-4: browser profiles leak on every kill; coordinator disk at 90% (low; confirmed)

`realplayer13/session.py:101` creates `/tmp/rp_profile_*`, removed only in the `finally` at `:116`, which SIGTERM/SIGKILL
skip (no signal handler; `rp13_kill.py` sends SIGTERM then SIGKILL). Measured: 181 profiles (60/45/20/42/14 for Oct
27-31), 1.2 GB; `df -h /` 4.0 GB free, 90%. Both lenses reproduced it exactly; the refute lens lowered it: the coordinator
plays nothing in RP13 (no new leaks), RP10's shards were 112 MB, workers have 18 GB free, and `.git` loose objects (3.07 GiB)
are the bigger consumer. Fix: SIGTERM handler, profile in the per-session work dir, keeper cleanup of profiles older than 3
hours, refuse to start below 10 GB free (`from_findings14.clean_profiles`, `disk_ok`).

### 7.5 operations-5: committed logs cannot distinguish lane-failure classes (low; confirmed after tiebreak)

`rp13_machine_keeper.sh:58` labels every lane death "lane failure"; `.git/info/exclude` keeps every `m*/gate_run.log` out of
git (0 tracked). Refute lens: refuted, `PARTB8_REPORT.md:1028` already scopes the class statement to the inspected machines
and the keeper-category counts are reproducible from the committed `interruptions.log`. Tiebreak: holds, low: an
auditability gap, not a wrong number. Fix: the keeper appends the class and the failing sid to the interruptions line; the
`retries` field of 7.2 makes the counts committed data.

### 7.6 operations-6: no Chromium/mahimahi/rp-user check before a keeper restarts after a container restart (low; confirmed)

`RP13_WORKER.md:16-17` restarts the keeper with no binary check; `harness.py:123-124` `stage()` copies `/opt` Chromium into
RAM unhashed; the platform CA-store step (`ps`: `ccr-ca-store` alive, re-run at each restart, skipping while its marker
`programs.c31f6e89a142` exists) once zeroed root-store keys in this Chromium (`p11_runs/rp10_ops/m0/chromium_restored.txt`,
607 bytes). Today's `sha256sum` equals the locked value (`rp9_machine_setup.sh:40`). Both lenses confirmed; the refute lens
notes setup verifies the hash on every worker, the marker is present, the alteration is disclosed (`PARTB8_REPORT.md:1007`),
and the trigger is speculative. Fix: the R14 keeper's `start()` runs the three checks of `rp10_m0_restore.sh:11-12` and
refuses on mismatch.

### 7.7 operations-7: the m0 path is shared by worker 0 and the coordinator's poller; coordinator.log committed by hand (low; confirmed after tiebreak)

`rp13_final_poller.sh:8,20` writes its stop line to `m0/interruptions.log`, which `gate_r13.py:324,331-332` commits for
worker 0 and which `AMENDMENT_RP13_1.md:67-68` says the coordinator never changes; `coordinator.log` was committed by hand
(f1c3c35, b2deb4c, d3f38cc, 1db849d). Refute lens: refuted, because `rp13_final_poller.sh:16` sends pull errors to
`final_poller.log`, so nothing fails silently, and the stop line is written once after the loop. Tiebreak: holds, low: the
shared path contradicts the amendment and the pull exit status is not logged; the "silent failure" part is wrong. Fix: the
R14 poller writes and commits only `coordinator.log` and logs the pull's exit status.

### 7.8 Keeper stall rule and restore scripts (draft: low; verified by command in the gap-fill pass, one verifier)

The draft found the RP10 keeper fix in place (`rp13_machine_keeper.sh:37,59-61`: 3-hour build allowance, 45-minute stall
rule reset when the week appears) and two gaps: "giving up" after 30 restarts has no notification path, and there is no
`rp13_m0_restore.sh` (the coordinator restored by hand, `coordinator.log:4`). Proposed (draft verification; since then drafted, 7.9): `rp14_m0_restore.sh`
parameterised by test name and the keeper's final states written to the heartbeat of 7.1.

**Verification (commands run 2026-11-03 in the main checkout, read only; status: verified by one verifier, not by the
two-lens procedure).**
- `for l in 37 59 60 61; do sed -n ${l}p pipeline/rp13_machine_keeper.sh; done`:
  ```
  37: n=0; tick=0; built=0; [ -f "$WEEK" ] && built=1
  59:   if [ $built = 0 ] && [ -f "$WEEK" ]; then built=1; last_t=$(date +%s); fi
  60:   limit=2700; [ $built = 1 ] || limit=10800
  61:   [ -z "$why" ] && [ $(( $(date +%s) - last_t )) -gt $limit ] && why="no new window for $((limit / 60)) min"
  ```
  That is 10800 s (3 h) until the week file exists, 2700 s (45 min) after, and the timer `last_t` is reset at the moment
  the week appears (line 59). **Holds.**
- The restart counter `n` is set once (line 37) and incremented at each restart (line 62), never reset, so "30 restarts;
  giving up" (line 64) counts every restart of the keeper's life, progress or not; the only output is one line appended to
  `interruptions.log`, which is committed only with the next shard push (`gate_r13.py:331-332`). No notification path.
  **Holds.** (`keeper_r14.sh` counts restarts without progress instead; 7.9.)
- `ls pipeline/rp13_m0_restore.sh pipeline/rp14_m0_restore.sh` in the main checkout and in this worktree: `No such file or
  directory` for all four paths. Only `pipeline/rp10_m0_restore.sh` exists. **Holds.** `rp14_m0_restore.sh` is proposed, not
  built at that time (`pipeline/r14/fix_from_findings.md:154`: "Not built"); it exists in the r14 tree now, drafted, self-tested (PIPELINE_R14.md 10.9), not run live (7.9).

### 7.9 Container restarts: counts, cause, fix and test (added by the gap-fill pass; counts verified by command)

Brief 3.7 lists container restarts first. A container restart kills every process in the container (the detached keeper,
the pollers, the week build), resets `origin` to the session's source repository and leaves the next step to whoever is
alive. **Counts** (`cd /home/user/fc-abr/abr_v2 && python3 -I /home/user/fc-abr-r14/pipeline/r14/operations_count_interruptions.py`;
`grep -n -i 'container restart' p11_runs/rp10_ops/m*/interruptions.log p13_runs/rp13_ops/*/interruptions.log
p13_runs/rp13_ops/coordinator.log`; `grep -c '(keeper start)' <each log>`):

| run / machine | container restarts | source |
|---|---|---|
| RP10 m0 | 5 documented (about 15:00Z and 16:24Z on 10-29; 07:45Z, 09:25Z, 18:45Z on 10-30) | `rp10_ops/m0/interruptions.log:5,6,10,13,17` |
| RP10 m1-m9 | none documented; 16 keeper starts after each machine's first (m1 3, m2 2, m3 1, m4-m8 2 each, m9 0), 15 of them at more than 0 rows | `rp10_ops/m*/interruptions.log` |
| RP13 m0 | 1 (2026-11-02T18:12:33Z); plus one SIGKILL during the week build (below) | `rp13_ops/m0/interruptions.log:2,4` |
| RP13 coordinator | 2 (2026-11-03T00:02:43Z and 01:13:45Z) | `rp13_ops/coordinator.log:4,5` |
| RP13 workers K=0..48 | not known: their logs are not on `main` | none |

On m0, where the coordinator annotated each start, all 5 keeper starts after the first are container restarts; the
worker prompt tells a worker to start the keeper again "for example after a container restart"
(`p11_runs/rp10_ops/worker_prompt.txt:22`), so the 16 extra starts on m1-m9 are at most 16 container restarts. That is an
upper bound by inference, not a count: the cause of a start is not logged on the workers. Total: 5 documented + at most 16
inferred for RP10; 3 documented for RP13 (one worker machine, two coordinator). All 7 `TimeoutExpired` blocks on RP10 m0
follow a restart (7.2); no restart lost a measured value (verdict above).

**Cause: not determinable from the repository.** The logs say "container restart (about HH:MMZ)" and nothing about why.
What they do show: (i) the restarts of RP10 m0 and of the RP13 coordinator all record an `origin` reset (`m0/interruptions.log:5,6,10,13,17`; `coordinator.log:4,5`); (ii) a
keep-alive did not prevent one (`m0/interruptions.log:10`, "with the keep-alive running"; line 6, "the coordinating session
had no keep-alive running"); (iii) the RP13 coordinator restart of 00:02:43Z and the m0 restart of 11-02 18:12:33Z are logged
together with usage-limit stops of the model sessions (`coordinator.log:4`, `m0/interruptions.log:4`), so the platform recycles the
container with the session; whether the limit causes the recycle is not shown. The one `exit 137` of RP13 m0
(`p13_runs/rp13_ops/m0/gate_run.log:12-14`: `Killed`, `=== exit 137`, restart at 19:16:24Z, ten minutes after the 19:06:13Z
start and after the first week-build progress line, day 1 of 7) is a SIGKILL of the shard during the week build; an out-of-memory kill
and a platform kill both fit and nothing here separates them (no kernel or cgroup log is available): **not determinable**.

**Fix.** (1) A restore script that does what the coordinator did by hand: `git remote set-url origin`, the Chromium
sha256 / mahimahi / rp-user check, one log line, restart of the keeper and poller if absent. The RP10 template is
`pipeline/rp10_m0_restore.sh`; `rp13_m0_restore.sh` was never written (7.8) and `rp14_m0_restore.sh` is now drafted, self-tested (PIPELINE_R14.md 10.9), not run live: `pipeline/r14/rp14_m0_restore.sh` (coordinator side; the worker side is
`RP14_WORKER.md` section 4; `sh rp14_m0_restore.sh --self-test` -> `rp14_m0_restore self-test OK` when re-run in this pass).
(2) A keeper that survives its own mistakes: `pipeline/r14/keeper_r14.sh` (built; local file) with the 3-hour build
allowance, the 45-minute rule from when the week appears, 30 restarts *without progress*, stale-profile cleanup, a
`check` command for the post-restart quick check and a heartbeat file `$OPS/heartbeat` rewritten every tick
(`keeper_r14.sh:13,196`). The heartbeat is a local file in the keeper; **the commit with each shard push, which lets the
coordinator see a dead container without a model turn, is now drafted, self-tested (PIPELINE_R14.md 10.9), not run live**: `pipeline/r14/gate_r14.py:458`
(`extra = [p for p in (ops / "interruptions.log", ops / "heartbeat") if p.exists()]`, added to the shard commit) and the reader
`rp14_status.sh:80-89` (`git show "$REF:pipeline/p14_runs/rp14_ops/m$k/heartbeat"`). `fix_from_findings.md:153-154` called it not built
before these files existed. `gate_r14.py --self-test` printed `gate_r14 self-test OK` when run from `pipeline/r14`; run from `abr_v2`
it printed `FAIL lock_r14.py is found: got False expected True` (a path assumption of the self-test, not of the gate). (3) The structural
dependency of 7.1 stays: after a container restart something alive must run the restore script.

**Test.** Status of what exists: `sh -n` and `dash -n` on `keeper_r14.sh` pass (run in this pass: `sh-n-ok`, `dash-n-ok`);
`keeper_r14.sh --self-test` reported "keeper self-test OK / ALL PASS" (implementer-reported,
`fix_from_findings.md:320`; not re-run, because the script refuses any directory outside the implementer's scratch
directory, `keeper_r14.sh:253`); `test_from_findings14.py` `run_all()` re-run in this pass: 16 of 16 pass (it covers the
launch check, retry and watchdog, not the restore). **Proposed, not run** (needs a non-coordinator machine): start
`keeper_r14.sh K` on a 16-window dev pilot, kill the keeper, the shard and the lanes with `python3 pipeline/rp13_kill.py`
(never `pkill -f`) and set `origin` to a wrong URL (the effect of a restart), run the restore script, and require within
5 minutes: `origin` correct, `keeper_r14.sh check` exits 0, `$OPS/heartbeat` fresh, the shard resumed at the same row
count with no window played twice (`check_identity`). A second run of the restore script with the keeper alive must start
nothing.

### Checked and found sound (operations)

RP10 interruption counts match the logs exactly (32/3/3/31; per machine 5,5,1,1,4,1,5,5,5,0); resume is by rows already
written and refuses foreign windows; no row was inspected or changed by any restart; the keeper's FINAL pattern matches
`gate_r13.py`'s key order; `rp13_kill.py` matches PIDs from `/proc` and never the keeper, poller or itself (no `pkill -f`);
push contention handled (`gate_r13.py:143-153`); machine 0's Chromium is the locked build; origin is `lFalcoNl/fc-abr-ml`;
the coordinator runs only `rp13_final_poller.sh`.

**Not verified (operations).** The Chromium net error behind "Failed to fetch" (not reproduced: a browser pilot is
forbidden on the coordinator); where the post-restart hang sits; whether the RP13 workers' detached keepers survived; the
RP13 m0 `exit 137` during the week build (OOM or platform; not determinable, 7.9); the RP10 class split on machines other than 0; why the Oct 27-28
profiles reappeared.

---
## 8. Fixes

Six candidates were designed, implemented as new files under `pipeline/r14/`, and dry-run on at most 5 development windows
(some also on a 20-window pilot). After every run `python pipeline/lock_r13.py check` printed `R13.lock OK` and the main
checkout's `git status --short` was empty (stated in each fix file). The brief's acceptance rule: "A fix is accepted only
if, on development data, it does not lose any primary test the current candidate wins and improves the weakest margins.
If no fix is accepted, state that r11c stays the candidate and why." **No fix is accepted; r11c stays the candidate.** Two
ML-side candidates failed their own gates (stated in untracked files; order relative to results not verifiable (mtimes, 8.9)); two are unproven and low-leverage; the two comparator-side
packages cannot improve any ML margin by construction and are recommended as protocol changes for R14.

**How to launch the full runs.** Every script reads code, models and windows from the read-only main checkout
(`/home/user/fc-abr`, e.g. `planner_ablation.py:49`, `exp_ssim_bounded.py:54` `SSIMB_REPO`, `exp_tcpinfo_planner.py:47`
`TCPPLAN_REPO`) and writes only under `pipeline/r14/`. They are multi-hour CPU jobs: under the owner's rules they are not
launched by an agent, not on the machine coordinating RP13 while RP13 is live, and only with the owner's agreement. The
commands below are those printed by each script's `--full`; all are resumable (rerun the same line after a kill). The
`dev6` and `devcheck` window caches are absent on this machine, so every full run uses `rp9` (RP9's burned week) and
`trainsel` (TRAIN positions 8000-8999) only.

### 8.1 A trigger trained on real browser progress (rejected; `pipeline/r14/fix_real_trigger.md`)

**Problem.** rp13risk-1 (the ML's browser P.1203 loss from false abandonments), rp13risk-4. **Change.** Fine-tune each seed's
abandon9c trigger (StallNet format, warm start, L2-SP) on the real progress checks of the observe-only run
`realplayer11/runs/r10b_obs` (275 RP9-week windows: 26,028 checks, 10,207 downloads, 59 real stalls), labels "real
continue-stall vs trace-based abandon-stall"; rule unchanged at x1.5 plus the steady test; spec
`pipeline/r14/p14_specs/cand_r14rt.json`; code `real_trigger14.py`, `exp_real_trigger.py`.

**Evidence** (`exp_real_trigger.py --run offline`, cross-validated by window, `results_real_trigger/offline.json`):
```
r11c rule = old trigger x1.5     fires 315  false_alarms 258  stalled_fired 57  on_time 42  stall_s_averted 142.4
EQUAL FALSE ALARMS (<= 258): real head x1.2: 299 fires, 244 FA, 55 stalled, 35 on time, 141.12 s
paired by window, head minus r11c: stalled on time -7 [-16, +1]; per-check AUC 0.9376 vs 0.9402; seconds 1-3: 0.9128 vs 0.9293
```
Six head variants (including pos_weight 1; specified in untracked files, order relative to results not verifiable, 8.9) do not reach r11c's 42 on-time catches at equal false alarms (best 40).
The same file gives the R10 rule at x1.0: 383 fires, 326 false alarms (85%); r11c's x1.5: 315 fires, 258 (82%)
(`offline.json` `cv.r10_rule_x1.0`, `cv.r11c_rule_x1.5_reference`).
The steady-rate test alone produces 118 of r11c's 258 false alarms, so any trigger replacement can remove at most 54%.

**Acceptance rule (offline gate, `gate_status`; stated in untracked files; order relative to results not verifiable (mtimes, 8.9): `exp_real_trigger.py`, gate at line 150, was last written 02:05:34Z, after `results_real_trigger/offline.json`, 01:54:34Z).** At the equal-false-alarm point the head must fire on time on
at least as many stalled downloads as r11c and avert at least 98% of its stall seconds. **Result: FAILED** (35 vs 42; 141.12
vs 142.42 s). The rule is a conjunction and only its first term fails: 35 < 42 on time, while 141.12 s is 99.1% of 142.42 s and
clears the 98% bar (re-derived in 8.8). The simulator stage was not run. Expected effect if adopted anyway: P.1203 vs BBA about +0.003 (needs +0.03
to +0.05); QoE about +0.002; stall family flat to worse. **Decision: rejected; r11c stays.** By-product: a labelled dataset
of 26,028 real checks (`results_real_trigger/dataset_r10b_obs.npz`) on which any alternative rule can be scored in minutes.

**Commands.** Dry: `cd /home/user/fc-abr/abr_v2 && python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_real_trigger.py --dry`
(49 s). Detached (stage 2 refuses while the gate is failed; add `--ignore-gate` only to document the loss; 16 arms x 3725
windows, 10 CPU-h, about 2.5 h at 4 workers):
`cd /home/user/fc-abr/abr_v2 && WORKERS=4 nohup setsid python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_real_trigger.py --run all --workers 4 > /home/user/fc-abr-r14/pipeline/r14/results_real_trigger/full.log 2>&1 &`.
Not recommended.

### 8.2 A TCP_INFO-aware planner (viable, not accepted; `pipeline/r14/fix_tcpinfo_planner.md`)

**Problem.** fairness-3, fairness-10 (the sign of the simulator estimate's effect), fairness-9 (prerequisite), rp13risk-2
and planner-3 (its capture pilot is also the missing Fugu/BBA browser evidence), rp13risk-5 (partly). **Change.** The
transmission-time predictor (weight 0.75 of RC-ABR 10's download-time mixture, `rcabr9.py:69`) gets 15 extra inputs (the
Fugu TCP5 tuple of the next chunk and the two before it), via one function `tcp_feat5`; browser source the segment
server's real TCP_INFO, simulator source `SimTCP` or a degraded `SimTCP` fitted to real reads; initialised from
`ttp8_parity_s5..9` with zero rows for the new inputs (reproduces r11c exactly: parity PASS, max rel diff 0); fine-tuned in
`clean` and `aug` variants. Code `tcpplan_core.py`, `exp_tcpinfo_planner.py`.

**Evidence so far.** Dry run only (5 rp9 windows, toy net). No real TCP_INFO from this player is in the repository. The dry
marginals already show structural differences between `SimTCP` and Puffer's real TCP_INFO: rtt/min_rtt 1.012 vs 1.495,
cwnd median 1998 vs 504, rate x1.47. Expected effect (reasoning, not measurement): stall tests about 0; QoE 0 to +0.05 in the
simulator; P.1203 vs BBA/Fugu 0 to +0.01 (about +-4 points of P(pass)); mean SSIM vs BBA 0 to +0.05 dB.

**Acceptance rule (section 8 of the fix; stated in untracked files; order relative to results not verifiable (mtimes, 8.9)).** Decisive arms `aug_sim` and `aug_deg`: (a) no test lost that r11c
passes (any unit, any comparator) and the ten weakest passing tests not weaker on average; (b) the offline real-download
test (lower cross-entropy than the zero-init predictor on held-out pilot windows, top-third bias no further from 1); (c) in
browser pilot P-B, stall differences not worse than 0 beyond the thinnest registered margin and the ML's BBA-relative
P.1203 shift no worse than r11c's. Validation of the simulator estimate (before any of this): capture pilot P-A
(`cd <clone>/abr_v2 && python ../realplayer13/pilot13.py --windows step75 --tag r14_tcp_capture --lanes 8`, 40 RP9-week
windows x 7 slots, about 1 h, on a non-coordinating machine; precondition: the `test_tcpinfo.py` of fairness-9 passes on
that kernel), then `--validate-pilot` with a pre-fixed rule (rate, rtt, min_rtt medians within x1.25; rate robust sigma <=
0.5; rank correlation >= 0.6).

**Command** (after P-A; about 8 h wall at 3 workers for rp9: rollouts 0.6 h, fine-tuning 0.3 h, play 7.0 h):
`cd /home/user/fc-abr/abr_v2 && nohup setsid python /home/user/fc-abr-r14/pipeline/r14/exp_tcpinfo_planner.py --full --go --workers 3 --splits rp9 > /home/user/fc-abr-r14/pipeline/r14/results_tcpinfo_planner_full.log 2>&1 &`.
Recommendation: run P-A for its by-products (first measured bias of the Fugu estimate; real TCP_INFO in this player); the
planner itself is low leverage.

### 8.3 An SSIM term in the planner, bounded so linear QoE stays above TTP-MPC's (viable, not accepted; `pipeline/r14/fix_ssim_bounded.md`)

**Problem.** rp13risk-4 (primary target: mean-SSIM NI vs BBA), fairness-4, statistics-4, rp13risk-1 (risk only), rp13risk-2,
planner-5, planner-1, metrics-3. **Change.** `ssimb_core.RCABR14S`: r11c's planner with RC-ABR 13's SSIM level/variation
terms, restricted per decision to rungs whose linear plan value is within delta of the best (delta 0 = r11c, inf =
rcabr13). Draft browser spec `pipeline/r14/cand_specs/cand_ssimb_s8.json`.

**Evidence.** Baseline from committed RP9-week rows: r11c's QoE lead over TTP-MPC +0.0697 [+0.0554, +0.0839] (90% CI), so the
linear-QoE budget is 0.035. Pilot (20 hard `trainsel` windows, 2 seeds, indicative only): the variation term is harmful
(`u_v4`: QoE -1.27, SSIM -1.11 dB); the level term raises mean SSIM; bounded `b_s8_d2` gives SSIM +0.065 dB, QoE +0.002, 0
stalls; level weight 16 unbounded stalls (rebuffer 0.088 s where r11c has 0). SSIM-QoE vs Fugu is unreachable at any weight
within budget (best 18.42 at QoE -0.8 against Fugu 18.57). The confirm path on 20 rp9 windows prints REJECT, correctly (no
acceptance can be read from 20 windows).

**Acceptance rule (`accept`; stated in untracked files; order relative to results not verifiable (mtimes, 8.9); `exp_ssim_bounded.py` was last written 02:33:45Z, after `baseline.json` 02:13:41Z and `pilot20.out` 02:30:39Z, before `pilot20/verdict.json` 02:35:05Z).** Selection on `trainsel` by F1 (QoE loss <= budget and lower bound vs TTP-MPC >
0), F2 (stall upper bounds <= 25% of r11c's gap to the nearest comparator), F3 (P.1203 change >= -0.01); confirmation on
`rp9` with 5 seeds: (A1) no test r11c passes is failed, (A2) QoE vs TTP-MPC passes, (A3) the mean-SSIM NI margin vs BBA gains
>= 0.5 SE in z and none of r11c's five weakest tests loses more than 0.5 SE. Even if accepted in the simulator, it needs the
browser pilot (more high-rung downloads mean more trigger fires, the mechanism behind rp13risk-1) and it creates a new
candidate whose evidence chain (RP10, confirm13, test13) does not transfer.

**Command** (about 8.5 h on 4 workers; selection 4.0 h, confirmation 4.5 h):
`cd /home/user/fc-abr/abr_v2 && nohup setsid python /home/user/fc-abr-r14/pipeline/r14/exp_ssim_bounded.py --full --go --workers 4 --n-sel 1000 --n-eval 3000 > /home/user/fc-abr-r14/pipeline/r14/results_ssim_bounded/full.log 2>&1 &`.
Browser pilot (200 RP9-week windows, about 8-9 h on one 8-lane machine; needs a `realplayer14` hook for the bounded arm):
not run. Expected gain small (+0.02 dB surviving the browser moves P(pass) of the SSIM test from 0.80 to 0.90); drop it if
the week-average gain is below about 0.02 dB.

### 8.4 A better outage forecast (rejected; `pipeline/r14/fix_outage_forecast.md`)

**Problem.** rp13risk-1, planner-1, and the brief's lead "the remaining stalls are outage-driven". **Change.** A hazard head
P(collapse in the next 8 s | session history, features6 context, 4 RTT precursors) with two entries: an outage scenario atom
in rcabr9's DP and a hazard-scaled trigger threshold. Code `outage14.py`, `exp_outage_forecast.py`.

**Evidence (E1-E3, run).** E1 (trace-level ceiling, train6 -> rp9, 147,000 decisions): the RTT precursor adds +0.0053 AUC
at 8 s, 95% CI [-0.0027, +0.0129]; time adds 0; fresh onsets (12% of collapses) AUC 0.73-0.76. E2 (r11c seed 0 on its 20
stalliest RP9-week windows, 75.6 s of stall): 35.0 s is the floor no rung survives; perfect request-time foresight removes
the other 40.7 s, worth 0.0044 linear QoE per window; R10's clairvoyant abandonment removes only 8.4 s under v5. E3 (20 evenly
spaced windows): a planner given an uninformative hazard loses 0.018/0.043/0.333 QoE at p 0.003/0.01/0.03, 4-10x the value of
all avoidable stalls.

**Acceptance rule (gate; stated in untracked files; order relative to results not verifiable (mtimes, 8.9): `exp_outage_forecast.py`, `gate_status` at line 267, was last written 02:39:54Z, after its newest result file, 02:38:04Z).** (a) dAUC(RTT) >= +0.01 with CI above 0: FAIL; (b) avoidable stall >= 10% of the
RobustMPC margin: ok; (c) the linear-QoE value of all avoidable stalls above the price of a no-information hazard: FAIL (10x).
**Decision: rejected; r11c stays.** (E1, E3 and the gate verdict re-derived in 8.8; E2 only partly.) Expected effect if built anyway: stall tests at most +0.006 s/window; linear QoE -0.02 to
-0.04 (more than half the TTP-MPC margin); P.1203 and SSIM vs BBA 0 to negative. Cheaper untested alternative: the existing
`cautious_start` knob (`RCABR9Config`), since avoidable stalls concentrate in a session's first requests.

**Command** (only to document the loss; 12.1 CPU-h through phase A, 44.7 with phase B):
`cd /home/user/fc-abr/abr_v2 && nohup setsid nice -n 19 python3 -I /home/user/fc-abr-r14/pipeline/r14/exp_outage_forecast.py --run all --workers 4 --ignore-gate > /home/user/fc-abr-r14/pipeline/r14/results_outage_forecast/full.log 2>&1 &`.
Not recommended.

### 8.5 Comparator hardening: Fugu (SSIM) and Fugu-linear, TTP-MPC, comparator + ML trigger arms (viable as a protocol fix; `pipeline/r14/fix_comparator_hardening.md`)

**Problem.** fairness-4 (primary), fairness-5, -1, -3, -6, -10, planner-1, rp13risk-2, statistics-4. **Change.**
`comparator14.py`: `FuguObjective` (Fugu's DP with the objective as a parameter: `ssim` equals the repository's Fugu exactly;
`linear` = Fugu-linear, mu 16), a per-size-bin bias-corrected TTP, `SendBuffer` (send-time buffer for BBA/BOLA), and
`build14`/`from_name` including `trig14:<c>:s<k>` (comparator + ML trigger). `exp_comparator_hardening.py` plays 73 arms on
RP9's week under v5 (bias fit on positions 0-499, evaluation on 500-2999) and scores them with claim13's tests and rules
R1-R5. `test_comparator14.py`: 7 tests pass.

**Evidence.** Re-derived from committed RP9-week rows (3000 windows, v5, ML 5-seed mean minus comparator): vs TTP-MPC QoE
+0.0697 p 0.0001, rebuffer +0.0859 s, stalled +0.0353, **P.1203 +0.0039 p 0.0623**; vs TTP-MPC6 P.1203 -0.0003 p 0.549. Pilot
(20 hard windows, indicative): Fugu-linear stalls (rebuffer 3.03 s vs 0, 4.9 abandons per session); bias correction moves
Fugu's large-bin pred/actual 0.738/0.745 -> 0.975/0.896; send-time BBA is weaker (QoE 8.76 vs 11.03); ML minus TTP-MPC +
trigger QoE +0.086 (p 0.077), P.1203 +0.062 (p 0.009); RobustMPC h8 has zero stalls on these windows, as does every
low-stall comparator. Parity: `max |diff| over 20 metrics x 20 windows = 0.00e+00`.

**Acceptance rule (stated in untracked files; order relative to results not verifiable (mtimes, 8.9); the brief's rule does not apply because the candidate is unchanged).** R1 `FuguObjective(ssim)`
equals the repository's Fugu (OK); R2 the ML passes all 10 tests against each added comparator, and a failure changes the
paper's sentence, not the pool; R3 the ML passes against both settings of each planning comparator, else the stall claim is
stated as Pareto dominance; R4 the bias-corrected arm within 0.95-1.05 pred/actual in every size bin with >= 30 chunks, else
reported as partial; R5 the ML rows untouched. Adoption is independent of R2-R4 (the pool is not chosen by the outcome); a
hardening that weakens a comparator (send-time BBA) is a disclosed arm, never a replacement. Expected effect: existing
margins unchanged; P(pass) of the registered target falls (P.1203 vs TTP-MPC about 0.4-0.6 in the simulator before any
browser shift; stall tests vs RobustMPC h8 the next risk).

**Command** (73 arms, 2500 windows, about 5.4 h wall on 4 workers, 21.5 CPU-h):
`cd /home/user/fc-abr-r14/abr_v2 && nohup setsid python /home/user/fc-abr-r14/pipeline/r14/exp_comparator_hardening.py --full --go --workers 4 > /home/user/fc-abr-r14/pipeline/r14/results_comparator_hardening/full.log 2>&1 &`,
then `python ../pipeline/r14/exp_comparator_hardening.py --score full`. Browser pilot (about 7 h on one 8-lane machine)
needs `realplayer14`: the harness and the arm resolution (`trig:`/`a1:` in `realplayer14/control.py:80-83,99,149`) are drafted, self-tested (PIPELINE_R14.md 10.9), not run live
(test status in section 10, row 2); the pilot itself is not run.

### 8.6 The fixes from the findings that no named candidate covers (viable as a measurement, protocol and operations package; `pipeline/r14/fix_from_findings.md`)

**Problem.** fairness-1, -2, -3, -4, -6; metrics-1, -2; statistics-1, -3, -5, -6, -8; leakage-1, -3, -4, -5; rp13risk-2;
operations-1, -2, -4, -5. **Change** (`from_findings14.py`, `exp_from_findings.py`, `test_from_findings14.py`: 16 tests pass,
including exact parity with `r13.play_one`, difference 0.0):
- comparators: a dash.js v4.7.4 AbandonRequestsRule as a simulator fetch rule (`make_fetch_dashjs`; browser page variant and
  parity test not built); stall-conservative RobustMPC h8 / MPC h8 / BOLA bt12 by a rule stated in the fix (untracked file; order relative to results not verifiable) that reproduces the
  three picks; send-time buffer for BBA/BOLA; TTP-MPC arms; a per-size-bin Fugu TTP bias probe and corrected arm;
- metrics: `p1203_input14` (study ladder, 1080p display, explicit audio) and `p1203_variants`;
- protocol: `check_looks14`/`open_looks` (abandoned looks), `check_gate_vs_look`, `owner14` + `seed_coverage`,
  `foreign_windows`, `fmt_p`, `failure_row` (stub);
- operations: `launch_decision` (refuses after a limit signal), `run_window_with_retry`, `classify_failure`,
  `quiet_watchdog`, `clean_profiles`, `disk_ok` (tested with fakes; wired into `realplayer14` (`play.py`, `session.py`), `keeper_r14.sh` (stale-profile cleanup, `keeper_r14.sh:112-134`) and
  `RP14_WORKER.md`: drafted, self-tested (PIPELINE_R14.md 10.9), not run live).

**Evidence (dry run, 5 development windows x 24 arms; no statistical meaning).** P.1203 ML minus BBA: +0.356 (registered
input), -0.010 (1080p display), -0.042 (R14 input), the sign flip of metrics-1; dash.js rule: BBA stalls 10.0 s vs 4.2 s
under A1, RobustMPC 1.47 s vs 1.57 s; Fugu bias probe: actual/predicted 1.235 in the top bin.

**Acceptance rule (section 5 of the fix; stated in untracked files; order relative to results not verifiable (mtimes, 8.9)).** (1) An item enters PREREG_R14 as a measured, disclosed arm if its
tests pass, `R13.lock OK`, and no locked file is edited (all hold). (2) A hardened comparator set becomes primary only if,
on rp9's 1500 even windows with the ML as the 5-seed mean and claim13's bootstrap at 0.05, the ML loses no test against it;
otherwise it stays secondary and the claim wording is limited ("against RobustMPC at horizon 8 the stall superiority is not
established"). (3) "Weakest margins improved" does not apply. (4) The P.1203 input of record for RP14 is R14's, with the 4K
input reported next to it; a sign disagreement on P.1203 vs BBA is reported as the result. Expected effect: likely loss of 1-3
stall tests vs RobustMPC h8; P.1203 vs BBA may change sign under the R14 input (the biggest risk); QoE vs TTP-MPC is the new
weakest QoE test.

**Command** (28 arms x 1500 rp9 windows 1.90 h, grid 0.47 h, probe 0.10 h: about 2.5 h wall at 3 workers, 7.4 CPU-h):
`cd /home/user/fc-abr/abr_v2 && mkdir -p /home/user/fc-abr-r14/pipeline/r14/results_from_findings && nohup setsid python -B /home/user/fc-abr-r14/pipeline/r14/exp_from_findings.py --run --stage all --workers 3 > /home/user/fc-abr-r14/pipeline/r14/results_from_findings/run.log 2>&1 < /dev/null &`.
Stages can run alone (`--stage probe|arms|grid|score`). The 600-window browser pilot (`pilot13.py --windows step5`, about
15 h on a worker machine) is not part of the script. The S11 abandonment line is prepared, not appended
(`results_from_findings/TEST_LOOKS_append_s11.jsonl`).

### 8.7 Decision and order

| candidate | addresses | viable | gate / rule result | decision | verification (gap-fill pass, 8.8) |
|---|---|---|---|---|---|
| real-progress trigger (8.1) | rp13risk-1, -4 | no | offline gate FAILED (35 vs 42 on time) | rejected | gate **re-derived**: fails on the on-time term (35 < 42, no frontier point reaches 42); the seconds term passes (141.12 >= 139.57). AUC and paired -7 [-16, +1] read in `extra_stats.txt:4-5`, not recomputed. Effects "if adopted" are reasoning, not measured |
| TCP_INFO planner (8.2) | fairness-3, -10, rp13risk-2 | yes | not tested (needs P-A, then 8 h) | not accepted; run P-A for its by-products | implementer-reported, not independently verified (dry-run marginals and expected effects) |
| SSIM-bounded planner (8.3) | rp13risk-4 | yes | 20-window pilot only; REJECT at n = 20 | not accepted; optional 8.5 h run | REJECT at n = 20 **re-derived** (8.8): `stage_score` re-run on the stored `pilot20` rows gives the same `verdict.json` byte for byte in content, `ACCEPT` false (A1 lost test s4/mpc/p1203, A2 QoE vs TTP-MPC +0.0441 p 0.290); budget 0.0349 = 0.5 x 0.0697 re-derived from `baseline.json`; the dry-run marginals and the other pilot figures implementer-reported, not independently verified |
| outage forecast (8.4) | rp13risk-1, planner-1 | no | gate FAILED on (a) and (c) | rejected | `ceiling.json` (75.64 / 34.98 / 40.66 s) **re-derived** earlier; E1, E3, the gate verdict and the (c) denominator **re-derived** now; E2's 8.4 s clairvoyant-abandonment figure re-derived from `ceiling.json`; rest implementer-reported |
| comparator hardening (8.5) | fairness-4, -5, -1 | yes (protocol) | not an ML improvement by design | recommended for PREREG_R14 after the full run | the margins behind the recommendation **re-derived** (8.8): TTP-MPC P.1203 +0.0039 p 0.0623, QoE +0.0697, rebuffer +0.0859 s, stalled +0.0353 from the committed RP9-week rows; Fugu parity max |diff| 0.00e+00 re-derived on the 5 dry and 20 pilot rows; the 73-arm full run does not exist, the pilot figures and Fugu-linear are implementer-reported, not independently verified |
| from-findings bundle (8.6) | 21 findings | yes (protocol) | not an ML improvement by design | recommended for PREREG_R14 after the full run | implementer-reported, not independently verified; its unit tests re-run: 16 of 16 pass (7.9) |

**r11c stays the candidate.** Recommended order (development data only, not on the RP13 coordinator while RP13 is live):
8.6 full run (2.5 h), 8.5 full run (5.4 h), the planner ablation of section 6 (3.4 h), the committed full-pool browser pilot
(rp13risk-2, also P-A of 8.2); then decide PREREG_R14's pool and P.1203 input from those results before any R14 week is
drawn. If the owner wants a new candidate, 8.3's full run and browser pilot come next; any changed candidate needs the whole
evidence chain again (confirm14, test14, RP14).

### 8.8 Verification of the fix gates and numbers (gap-fill pass, 2026-11-03)

Labels: **re-derived** = recomputed in this pass from the named files with the command shown; **implementer-reported, not
independently verified** = taken from `pipeline/r14/fix_*.md` or the experiment outputs without recomputation. Nothing was
written outside `pipeline/r14/` and the scratch directory; the main checkout stayed clean (`git status --short` empty).

**8.1, offline gate (re-derived).** `cd /home/user/fc-abr-r14/pipeline/r14 && python3 -I -` on
`results_real_trigger/offline.json` and `offline_grid.json`: scan every point of `cv.frontier_head` that has at most the
258 false alarms of r11c's rule, and apply the gate's two terms (`exp_real_trigger.py:150-159`):
```
r11c ref: fa 258 ontime 42 averted 142.42
frontier_head: best point with FA<=258: x1.2 {'fires': 299, 'false_alarms': 244, 'stalled_fired': 55, 'stalled_fired_no_later_than_ref': 35, 'stall_s_averted_first_order': 141.12}
max on-time over ALL frontier_head points with FA<=258: 35
gate on-time: 35 >= 42 False
gate seconds: 141.12 >= 139.572 True ratio 0.9909
l2sp3e-4 x1.2 fa 249 ontime 35 s 140.12
l2sp3e-2 x1.15 fa 254 ontime 37 s 142.08
pos5 x1.5 fa 251 ontime 38 s 141.05
ep30_lr1e-3 x1.7 fa 254 ontime 33 s 132.19
pos1 x1.6 fa 252 ontime 40 s 141.37
```
The script's own verdict (`cd /home/user/fc-abr/abr_v2 && python3 -I -c "import exp_real_trigger as e; print(e.gate_status())"`
with `pipeline/r14` and `abr_v2/src` on `sys.path`): `(False, 'head x1.2: on-time 35 vs r11c 42, averted 141.12 vs 142.42 at <= 258
false alarms')`. The rejection holds, on the on-time term only; the best of the five grid variants and the main head is 40,
so "best 40" holds.

**8.4, E1 and E3 and the gate (re-derived).** Same style of command on `results_outage_forecast/{info,caution,ceiling}.json`:
```
E1 mlp {'point': 0.005335032939910889, 'ci95': [-0.0027352824807167055, 0.012880113720893866]}
E1 logit {'point': 0.009176007246355145, 'ci95': [0.004019505906924089, 0.013238608619913184]}
time adds (A+R+T minus A+R, mlp auc, 8s): -4e-05
fresh onset share 8s: 0.123 onset auc A+R, A+R+T 4/8/12s: [0.734, 0.746, 0.749, 0.763, 0.747, 0.749]
E3 loss in qoe_lin vs base: {'const0.003': 0.0184, 'const0.01': 0.0429, 'const0.03': 0.3327}
(False, '(a) dAUC(RTT) at 8 s +0.0053 CI [-0.0027, 0.0129] -> FAIL; (b) avoidable stall 0.0136 s/window vs 10% of the 0.0155 s margin -> ok; (c) linear-QoE value of ALL avoidable stalls 0.0044 per window vs the price of a no-information hazard +0.0429 -> FAIL')
```
The last line is `exp_outage_forecast.gate_status()`. E1 (+0.0053, CI [-0.0027, +0.0129]; time adds 0; fresh onsets about 12% with
AUC 0.73-0.76) and E3 (0.018 / 0.043 / 0.333) match section 8.4. Two readings the section did not state: (a) is
evaluated on the MLP head; the logistic head gives +0.0092 [+0.0040, +0.0132], CI above 0 but still below 0.01, so (a)
fails with either estimator. (c) divides the 20-window avoidable stall by 3000 (`avoid_per_window = avoidable_s / 3000`);
that is sound only if the 20 windows hold nearly all of r11c seed 0's stall, which was checked on the rows
(`p11_runs/t15_rp9/rp9.jsonl`, `ml_s0.rebuffer_s`): `3000 77.16428577759433 0.02572142859253144 25` (windows, total stall
s, mean, windows with stall) and `sum of top20 75.63830785473121` = `ceiling.json` `stall_s_base`. The 20 windows are the
20 stalliest of 3000 and hold 98.0% of the stall, so the 9.75x ratio (0.0429 / 0.0044) stands. E2's
"R10's clairvoyant abandonment removes only 8.4 s": `sum(base - orc_abandon)` over `per_window` = 8.409 s (re-derived).

**8.3, the `accept` verdict and the budget (re-derived in the second gap-fill pass, 2026-11-03).** A copy of
`pipeline/r14/results_ssim_bounded/pilot20/` was placed in the scratch directory and `exp_ssim_bounded.stage_score` was called on it
with the same 20 evaluation positions (`positions("rp9", 20, True)` -> 25, 400, 466, ..., 2665), from `/home/user/fc-abr/abr_v2`
(script `scratchpad/r14/gapfill2/rederive_83.py`, not committed; it wrote only into the scratch copy):
```
[score rp9] r11c (ctrl) vs pool + TTP-MPC: 227 of 420 tests
[score rp9] b_s8_d2: 227 of 420 tests; lost vs r11c: [('s4', 'mpc', 'p1203')]; dz(SSIM NI vs BBA) +1.85; QoE vs TTP-MPC +0.0441 p 0.290 -> REJECT
same verdict as stored: True
{'A1_no_test_lost': False, 'A2_ttp_mpc_qoe_passes': False, 'A3_weakest_margins': True, 'ACCEPT': False} 0.04406122448979557 0.28957104289571045
```
REJECT holds at n = 20 and is not an acceptance reading (20 hard windows cannot accept). The budget quoted as 0.035 is
`baseline.json:131` `budget_qoe` 0.034855 = 0.5 x the lead 0.069710 (`baseline.json`, `ttp_mpc.qoe_lead.diff`); the 20-window selection
used its own 0.02644 (`pilot20/selection.json`, half of the 20-window lead 0.05288). The lead 0.0697 is re-derived in the next paragraph.

**8.5, the TTP-MPC margins and parity (re-derived).** `cd /home/user/fc-abr/abr_v2 && python3 -B scratchpad/r14/gapfill2/rederive_85.py`
(own script: ML = mean of `ml_s0..4` of `p11_runs/t15_rp9/rp9.jsonl`, comparators `p10_runs/comps_f0.5/rp9_0_3000.jsonl`, 3000 windows,
2309 recordings; `common.clustered_bootstrap(diff, clusters, 0.0, 0.05, 13050)`; positive favours the ML; these are RP9-week
development rows):
```
windows 3000 clusters 2309
ttp_mpc   qoe_lin    diff +0.0697 p_sup 0.0001
ttp_mpc   rebuffer_s diff +0.0859 p_sup 0.0001
ttp_mpc   stalled    diff +0.0353 p_sup 0.0001
ttp_mpc   p1203      diff +0.0039 p_sup 0.0623
ttp_mpc6  p1203      diff -0.0003 p_sup 0.5490
```
These equal `fix_comparator_hardening.md:92` (and `results_ssim_bounded/baseline.json`, which holds P.1203 +0.003942, CI [-0.0003, +0.0083]).
So the one-sided p of 0.0623 is above 0.05: P.1203 against TTP-MPC does not pass on development data even in the simulator. Parity:
`python3 -I` over `results_comparator_hardening/{dry,pilot}/rp9/{fugu_rec,pool_fugu}.jsonl` (key `m`): `dry 5 windows 20 metrics
max|diff| 0.0` and `pilot 20 windows 20 metrics max|diff| 0.0`, equal to the `0.00e+00` of `dry.out:48` and `pilot.out:98`
(`exp_comparator_hardening.py:372-374` computes the same maximum). The pilot figures (Fugu-linear stalls, send-time BBA, ML minus
TTP-MPC plus trigger) were not recomputed.

**Not re-derived (implementer-reported, not independently verified).** Everything in 8.2 (dry-run and expected effects); in 8.3 the dry-run
marginals and the pilot means other than the verdict above; in 8.5 Fugu-linear, the 73 arms, TTP-MPC on 2500 windows, the pilot figures
and the bias table; all of 8.6; the time and CPU-hour estimates of all commands; the expected effects of 8.1 and 8.4
"if adopted anyway".

### 8.9 LEDGER R14-* entries (prepared, not appended) and the order of rules and results

Status: inserted in the second gap-fill pass from `pipeline/r14/LEDGER_R14_append_AUDIT8.md`, with counts re-read on 2026-11-03.
`pipeline/r14/LEDGER_R14_append.jsonl` holds one JSON line per deliverable, ready for the coordinator to append to
`pipeline/LEDGER.jsonl` (398 lines and no `R14` string at the snapshot: `wc -l` -> 398, `grep -c R14` -> 0; the file the note was
written against had 395): `R14-real-trigger`, `R14-tcpinfo-planner`, `R14-ssim-bounded`, `R14-outage-forecast`,
`R14-comparator-hardening`, `R14-from-findings` (files with sha256 and mtime, the acceptance rule with `file:line`, result, decision,
verification status), `R14-audit`, `R14-pipeline`, and one `note` line `R14-ledger-provenance` (9 lines: `wc -l`). Before this file, only
`fix_comparator_hardening.md:316` and `fix_tcpinfo_planner.md:216` carried suggested LEDGER text. Two other fix files
(`fix_outage_forecast.md:182-183`) say the rejection itself is the entry. Status: drafted, not appended; nothing was run to append it.

**Order of rules and results is not externally verifiable.** The acceptance rules were written into untracked files
(`fix_*.md`, `exp_*.py`), but no commit or external timestamp exists (`git status --short` shows `?? pipeline/r14/`), and filesystem
mtimes record only the last write. In fact no full run exists for any of the six fixes. The evidence is dry runs, 20-window pilots,
and for 8.1 and 8.4 the offline gate and E1-E3. The mtimes show that for 8.4 `exp_outage_forecast.py` (02:39:54Z, holds the gate:
`gate_status` at line 267 in the note's reading) is later than every result file (latest 02:38:04Z), and for 8.1
`exp_real_trigger.py` (02:05:34Z, gate at line 150) is later than `offline.json` (01:54:34Z), so "gate written before the first
number" is not verifiable for either. Re-read in this pass with `stat` (UTC): `exp_ssim_bounded.py` 02:33:45Z against
`baseline.json` 02:13:41Z, `pilot20.out` 02:30:39Z and `pilot20/verdict.json` 02:35:05Z (the file holding `accept` was last written
after the pilot output and before its verdict; whether `accept` changed in between is not verifiable). To fix this, commit
`pipeline/r14/` before any further run and cite the commit hash in the ledger. Every "pre-stated" of this file's first assembly is
therefore worded "stated in untracked files; order relative to results not verifiable (mtimes)" in 8 and 9.

Re-run in the first gap-fill pass: `exp_real_trigger.gate_status()` and `exp_outage_forecast.gate_status()` (both False, same strings as
8.8); `test_comparator14.py` 7 passed; `test_from_findings14.run_all()` 16 of 16 (pytest collects 15 from that file);
`gate_r14.py --self-test` OK. Re-run in the second pass: `test_from_findings14.run_all()` (all entries True), `gate_r14.py --self-test`
(OK from `pipeline/r14`), `rp14_m0_restore.sh --self-test` OK, `keeper_r14.sh --self-test` OK. Not re-run: every full-run figure, the
browser items, `lock_r14.py`, `draw_r14.py`, `claim14.py`.

---

## 9. Method

**Auditors.** Seven task auditors, one per item of the brief's section 3, each wrote a draft: `pipeline/r14/audit_fairness.md`,
`audit_metrics.md`, `audit_statistics.md`, `audit_leakage.md`, `audit_rp13risk.md`, `audit_planner.md`,
`audit_operations.md`. Each draft lists its findings with evidence (file:line, commands, outputs), what was checked and
found sound, and what was not verified. Together they raised 46 findings for verification (12 rated high, 18 medium, 15 low,
one unrated); one further draft item (operations 7.8) was not submitted to the lenses and was checked by command in the gap-fill pass (below).

**Verification lenses.** Every finding was examined by two independent verifiers per task: a **refute** lens (try to show
the finding is wrong, already disclosed, or overstated, and re-rate its severity) and a **reproduce** lens (re-run the
commands and re-derive the numbers from rows and code). 14 notes: `pipeline/r14/verify_<task>_{refute,reproduce}.md`.

**Tiebreaks.** Where the two lenses disagreed on whether a finding holds, a third verifier re-derived it:
9 tiebreaks (`pipeline/r14/tiebreak_*.md`: fairness-7, metrics-4, leakage-1, rp13risk-3, rp13risk-4, planner-2,
operations-3, operations-5, operations-7). 7 held (at low severity), 2 refuted (rp13risk-3, planner-2).

**Counts.** 46 findings verified: 44 confirmed (37 by both lenses, 7 after tiebreak), 2 refuted, 0 disputed, 0 unverified.
Final severities of the confirmed findings: 2 high, 8 medium, 34 low. Verification lowered 28 severities (10 high, 18
medium) and raised none; the two highs that survived are operational (operations-1) and a pre-declared risk (rp13risk-1).

**Fix designs.** Six research engineers each implemented one candidate as new files under `pipeline/r14/`, ran a dry run
on at most 5 development windows (three also ran a 20-window pilot), wrote an acceptance rule into an untracked file (stated in untracked files; order relative to results not verifiable (mtimes, 8.9); no full result exists), and
printed the detached full-run command (section 8). None of the full runs was launched.

**Writer.** This file was written by one agent, the only one allowed to write it, from the drafts, the verification notes,
the tiebreaks, the fix designs and the verified findings table; the writer checked selected citations in the read-only main
checkout (`abr_v2/BROWSER_PUBLICATION_RULE.md:58-70`, `PREREG_R13.md:22-42`, `R13_DESIGN.md:20,79,111,124-128`,
`FINAL_REPORT_2026.md:1,69-72,101-112`, `pipeline/p13_runs/rp13_ops/*`, `realplayer13/pilot13.py:37-42`) and recomputed the
joint RP13 probability from `pipeline/r14/rp13risk_risk.out:63-70` with the tiebreak values. Nothing was committed by any
agent; the coordinator commits.

**Rules obeyed.**
- The main checkout `/home/user/fc-abr` was read only: no edit, no git add/commit/checkout/stash/reset/pull, no simulator run
  above 20 windows there, no browser, no training (the 20-window probes and pilots read from it and wrote under
  `pipeline/r14/` or the session scratch directory).
- Every write went under `/home/user/fc-abr-r14/pipeline/r14/` (and this file) or the session scratch directory.
- No process that an agent did not start was killed or signalled; no `pkill -f`/`pgrep -f`; the live `rp13_final_poller.sh`
  was left alone. Worker sessions were only listed and read (`list_sessions`, `list_events`).
- `python pipeline/lock_r13.py check` printed `R13.lock OK` after every fix run; no locked file was edited.
- Upstream code (Puffer 7694567, dash.js v4.7.4) was fetched to an isolated scratch directory and read, never executed.
- Numbers were re-derived from rows and code, not copied from reports; what could not be verified is labelled.

**Data never opened.** Anything under `pipeline/p13_runs/sealed_rp13/`; every `rows.jsonl` and `*.logs.jsonl.gz` under
`p11_runs/sealed_rp10`, `p11_runs/sealed_s11`, `p13_runs/sealed_confirm13`, `p13_runs/sealed_test13`, `p9_runs/sealed9`;
`datasets/puffer/windows6_{rp13,rp10,s11,confirm13,test13}.*`; raw Puffer files for 2023-02, 2023-11, 2023-12, 2024-04,
2024-08. **Data used.** `look.json` files of the registered looks (test summaries only), `pipeline/LEDGER.jsonl`,
`pipeline/TEST_LOOKS.jsonl`, all code, the burned weeks `p9_runs/sealed_rp9` (2024-07) and `p8_runs/sealed8`, dev6 rows on
disk (`p8_runs/tune8*`, `p9_runs/r9i`, `p9_runs/abl9i`), `p10_runs`, `p11_runs/t15_rp9`, `p13_runs/s13_dry`,
`realplayer11/runs`, `datasets/puffer/windows6_rp9.*` and `windows6_train6.*`, TRAIN 2022-01.

**Sealed paths queried for metadata only (disclosure added in the gap-fill pass; the paths of the previous paragraph were
not opened, and nothing under `pipeline/p13_runs/sealed_rp13/` was opened, listed by content or decompressed).** Metadata
about `sealed_rp13` was obtained as follows, by whom, and with what status:
- *Sizes on the coordinator's disk, by the leakage auditor* (`pipeline/r14/audit_leakage.md:84`): "`p13_runs/sealed_rp13/`
  holds `rows.jsonl` of 0 bytes and a 47-byte empty `rows.jsonl.logs.jsonl.gz`; nothing under it is tracked". The draft
  records **no command** for this and does not say how "empty" was established. The only evidence in the record is the
  two sizes, so they stand as: `rows.jsonl` 0 bytes (size only); `rows.jsonl.logs.jsonl.gz` 47 bytes (size only). "Empty"
  is an inference from size, not a read, and is **not verified** for the `.gz`: an empty gzip member is 20 bytes plus its
  stored name, so 47 bytes does not by itself exclude a few small entries; the file cannot be checked without
  decompressing it, which is forbidden. The 0-byte `rows.jsonl` fits the coordinator's own record, which stopped its shard at
  0 rows before any window was pushed (`rp13_ops/m0/interruptions.log:4,6`).
- *Existence on origin, by the operations auditor and both operations verifiers*: `gh api
  repos/lFalcoNl/fc-abr-ml/contents/pipeline/p13_runs/sealed_rp13/shards` -> `404 Not Found` (also for `.../sealed_rp13`)
  and `git ls-tree -l -r origin/main pipeline/p13_runs/sealed_rp13/shards/ | wc -l` -> `0`
  (`audit_operations.md:43-44`); `git ls-tree -r origin/main | grep -c sealed_rp13` -> 0 and `git ls-remote origin`
  (`verify_operations_refute.md:12`); the same 404 (`verify_operations_reproduce.md:9`); and the leakage auditor's
  `git ls-tree -r --name-only origin/main pipeline/p13_runs/sealed_rp13` -> empty (`audit_leakage.md:20`). These return
  tree entries and HTTP status only.
- *Tree listing, by the writer and by the gap-fill pass*: `git ls-tree -r --name-only HEAD pipeline/p13_runs/ | grep -c
  sealed_rp13` -> `0` (the header of this file). The gap-fill pass also ran `git check-ignore -v` on the path
  `pipeline/p13_runs/sealed_rp13/rows.jsonl` (an ignore-rule lookup on a path string) and read the matching line of
  `.git/info/exclude`; it did not read the directory or the file.
- *Build times and existence of two other forbidden week files (added in the second gap-fill pass).* (a) `pipeline/r14/audit_leakage.md:82`
  gives "`windows6_rp10.npz` built 16:37 the same day" (RP10) and "`windows6_s11.npz` 00:13 next day" (S11): a file-level timestamp of
  two sealed-week caches. **Method not recorded**: the note shows no `stat`, `ls -l` or log command for either time, so they are marked
  **not verified (size/mtime only)** and were not re-read in this pass (that would touch the forbidden files again). What this pass
  could read are the two committed log lines that record that the files were written, without times:
  `pipeline/p11_runs/rp10_ops/m0/gate_run.log:42` "[puffer6 rp10] wrote /home/user/fc-abr/datasets/puffer/windows6_rp10.npz: first 6000
  of 253512 windows in hash order" and `pipeline/p11_runs/s11_ops/run.log:16` "[puffer6 s11] wrote .../windows6_s11.npz: first 3000 of
  551612 windows in hash order" (`grep -n` on the logs). (b) `verify_leakage_refute.md:26` says "datasets/puffer/windows6_s11.{json,npz}
  exist": existence only; no command recorded (it fits an `ls` or `test -e` on the path); **not verified (existence only)**. It says
  "I did NOT run gate_s11 run". (c) `verify_planner_reproduce.md:32` says `git ls-files pipeline/p13_runs` lists "draw_r13.json,
  rp13_ops, s13_dry, sealed_confirm13, sealed_test13 only (plus untracked sealed_rp13 on disk, not opened)": the tracked list comes from
  `git ls-files` (index query); "on disk" has no recorded command and rests on the sizes of the first bullet: **not verified (size/mtime
  only)**. No `windows6_*` file of a sealed week is named in any script output of `pipeline/r14/` (`grep -rnE
  'windows6_(rp13|rp10|s11|confirm13|test13)' --include=*.py --include=*.sh --include=*.out` -> nothing); `import_graph_report.md:476` names
  `windows6_rp10.npz` only as a path found in `gate_rp10.py:147`.
- *Check that no content was read*: `grep -rn sealed_rp13` over every `.py`, `.sh`, `.json` and `.out` under
  `pipeline/r14/` returned nothing in the first pass (not re-run in the second; the scripts added since, `gate_r14.py` and `realplayer14/`, are the RP14 gate and name `p14_runs` paths), and no note under `pipeline/r14/` contains a decompress or read command for any
  `sealed_rp13` file (`grep -rnE 'zcat|gunzip|gzip\.open'` on the notes, filtered for rp13 -> nothing; re-run in the second pass for `zcat|gunzip|gzip.open|np.load|open(` followed within 120 characters by `sealed_rp13`, `windows6_{rp13,rp10,s11,confirm13,test13}` or `sealed_{rp10,s11,confirm13,test13,9}` over `*.md *.py *.sh *.out *.json` of `pipeline/r14`, excluding the two critic notes: only `rp13risk_risk.py:11-13`, which open the allowed `look.json` / `look2.json` files); the completeness
  review (`critic_completeness.md`, "Forbidden-file grep") found no opening of row or window content either. The
  statement that no content was read therefore rests on the absence of any such command in the record and on the
  auditors' statements, not on a log of their sessions.

**No per-window result was read in `rp13_ops/m0/gate_run.log` (second gap-fill pass).** `grep -c 'qoe' pipeline/p13_runs/rp13_ops/m0/gate_run.log` -> `0` and
`grep -ci 'qoe'` -> `0`; the log cited in 3.7 and 7.9 therefore holds no per-window metric line (a count only: the file's lines were
read only where this file cites them).

**Gap-fill pass (2026-11-03).** After the first assembly the completeness review (`pipeline/r14/critic_completeness.md`)
listed gaps; a second pass filled seven of them and marked each addition with its status: the header and 7.1 (RP13 rows
pushed versus played; LEDGER claim read, existence not verified), 8.7 and 8.8 (verification column; the 8.1 gate and the
8.4 E1/E3/gate re-derived, the rest labelled implementer-reported), 7.8 and 7.9 (container restarts; 7.8 verified by
command), section 10 (deviations from the brief), the sealed-metadata disclosure above, the multiplicity and unused-seed
answers in section 3, and the trim of the summary. The pass wrote only this file, re-ran existing scripts read only and
changed no other file.

**Limits of the method.** The two lenses read the same drafts, so a problem no auditor raised was not verified (the drafts'
"not verified / open" lists are the known gaps). Several verifications rest on LEDGER prose for development files marked
"(local)" (rp13risk-2). The risk model of section 5 is a normal approximation with two or three weeks for tau. No browser was
run by this audit.


---

## 10. Deviations from the brief (what was asked and not done)

Status: written in the gap-fill pass (rows 2, 6, 7, 8 updated in the second pass against the r14 tree) from the brief (`pipeline/AUDIT_PROMPT_R14.md`, section numbers as there), the files
named and the commands marked; **no command in the last column was run** (rows 2, 6 and 8 name what exists and was re-run in the second pass in the middle column) (each is the closing step, not evidence). The list
holds the unmet items found by `pipeline/r14/critic_completeness.md` and this pass; it was not re-checked against every
sentence of the brief. Items the brief assigns to `PIPELINE_R14.md` are in that file.

Binding rules that blocked work: **R1** the owner's compute rule: the main checkout `/home/user/fc-abr` is read only and
nothing heavy runs in it (no simulator run above 20 windows, no training), nor on the machine that coordinates RP13;
**R2** the RP13 coordinator machine: it runs `rp13_final_poller.sh` while RP13 is live, so no heavy job or browser may run
on it and no process not started by the audit may be signalled (worker machines also run nothing else while a keeper
plays: `RP13_WORKER.md`, "Never" list); **R3** no browser: no Chromium, mahimahi or
real-player run was made for this audit; **R4** commits: no agent commits, and the coordinator alone writes the LEDGER and
`TEST_LOOKS.jsonl`.

| # | brief item | what exists | blocked by | command that closes it (not run) |
|---|---|---|---|---|
| 1 | 3.6: ablation "ML planner + A1" vs "TTP-MPC + ML trigger" vs full ML, "design and run", physics v5 | designed (`planner_ablation.py`, 34 arms); only a 20-window smoke run (`planner_ablation_smoke.out`, 89 s) and its rows in `planner_runs_dry/rp9/` (6.2) | R1, R2: 3000 windows x 34 arms is 10.1 CPU-h | on a non-coordinator machine: `cd /home/user/fc-abr-r14/abr_v2 && nohup setsid python ../pipeline/r14/planner_ablation.py play --split rp9 --arms all --workers 3 > ../pipeline/r14/planner_full_rp9.log 2>&1 &`, then `python ../pipeline/r14/planner_ablation.py score --split rp9 --arms all` (about 3.4 h; 6.1) |
| 2 | 3.6: the same ablation "in a small browser pilot" | the arm resolution is now drafted, self-tested (PIPELINE_R14.md 10.9), not run live: `pipeline/r14/realplayer14/control.py:80-83,99,149` resolves `trig:<comparator>:s<k>`, `a1:<candidate>:ml_s<k>`, `a1:ttp_mpc` (the R13 `control.py:58-65,74-79` cannot), with `realplayer14/tests/test_control14_arms.py`: re-run in this pass, 19 passed, 1 failed in that file (`test_a_fake_measured_session_runs_every_arm[trig:fugu:s0]`, `ConnectionRefusedError` raised from `control.py:207` `observe` through `startup_fairness.py:45`; cause not investigated: a socket the fake session does not provide here is the likely reading, not verified); the whole `realplayer14/tests` directory (including `test_abandon11_parity.py`, `test_abandon13_parity.py`) was run in this pass: **39 passed, 1 failed** in 420 s (the same fugu test). The pilot itself is not run | R3, R2 | the pilot only: play about 241 windows, 6 slots (about 10.5 h on one 8-lane machine) with the harness once the failing test is understood, analysis as fixed in 6.3 |
| 3 | 4: development-data evidence of the fixes on dev6 / devcheck | every fix ran on `rp9` (RP9's burned week) and `trainsel`; `ls datasets/puffer` shows no `windows6_dev6.*` and no devcheck cache, and only the 2022-01 raw files (`_stream*` empty) | R1: building a cache writes into the main checkout's `datasets/puffer/` and needs the raw weeks | in a clone outside the coordinator: `cd abr_v2 && python ../pipeline/puffer6.py build dev6` and `python ../pipeline/puffer8.py build devcheck` (usage in `puffer6.py:4`, `puffer8.py:4`); that the raw 2022-02 and 2022-07 weeks are reachable from there: not verified. Then the full commands of 6.1, 8.3, 8.5, 8.6 with the extra splits where the script takes them (not verified per script) |
| 4 | 4: browser pilots "where the fix touches the real player" | none run: 8.1 stopped at its offline gate; 8.2's capture pilot P-A, 8.3's 200-window pilot and 8.6's 600-window pilot are not run | R2, R3 | P-A (8.2): `cd <clone>/abr_v2 && python ../realplayer13/pilot13.py --windows step75 --tag r14_tcp_capture --lanes 8` (40 windows x 7 slots, about 1 h). Full-pool pilot (5.2, 8.6): `... --windows step10 --tag r14_pool_rp9 --lanes 8` (5.2: 300 windows) or `--windows step5` (8.6: 600 windows); both sections quote about 15 h, which cannot hold for both sizes: not resolved. 8.3's pilot needs a `realplayer14` hook for the bounded arm (no command yet) |
| 5 | 3.7: reproduce "Failed to fetch" on dev windows (segment server, decider socket or Chromium) | classified from logs only: the warm-up `init.mp4` fetch (`player.html:117-118`, 7.2); the net error and the hang's location are not verified | R3, R2 | none captures the error today: the segment server and Chromium stderr are not logged. Specified in 7.2, not built: log both, add a one-shot fault injector on one init request, run a 16-window dev pilot on a worker machine (`pilot13.py --windows step75 --tag r14_fetch_repro --lanes 8` is the command shape, the injector flag does not exist) |
| 6 | 3.7: "a per-session retry inside the lane" | `from_findings14.run_window_with_retry`, `classify_failure`, `quiet_watchdog`, built; wiring now drafted, self-tested (PIPELINE_R14.md 10.9), not run live: `realplayer14/play.py:60-74` (retry, `retries` field), `session.py:97-147` (watchdog, `--quiet` 180 s), `keeper_r14.sh:112-134` (stale profiles). Unit tests re-run in this pass: `test_from_findings14.run_all()` all entries True; `test_play14.py` + `test_session14.py` 12 passed (fake sessions and clock). No wired lane test in a browser | R3 for the live test | unit tests: `cd /home/user/fc-abr/abr_v2 && PYTHONPATH=/home/user/fc-abr/abr_v2/src:/home/user/fc-abr/pipeline:/home/user/fc-abr-r14/pipeline/r14 python3 -B -c "import test_from_findings14 as t; print(t.run_all())"`; the wired lane test is item 5 |
| 7 | 4 and 6: "each as its own commit with a LEDGER R14-* entry", commit after every step | nothing is committed: `git status --short pipeline/r14` -> `?? pipeline/r14/`; `grep -c 'R14-' pipeline/LEDGER.jsonl` -> `0` (398 lines at the snapshot). The entries are now drafted, self-tested (PIPELINE_R14.md 10.9) as files, not appended: `pipeline/r14/LEDGER_R14_append.jsonl` (9 lines, 8.9) | R4 | the coordinator, one commit per fix with the trailers of the brief's section 6 and one appended LEDGER line (`{"event": "fix", "prereg": "R14", "id": "R14-n", ...}` with the verdict of section 8): `git -C /home/user/fc-abr-r14 add` the files of that fix, namely R14-1 `fix_real_trigger.md real_trigger14.py exp_real_trigger.py p14_specs results_real_trigger`; R14-2 `fix_tcpinfo_planner.md tcpplan_core.py exp_tcpinfo_planner.py results_tcpinfo_planner`; R14-3 `fix_ssim_bounded.md ssimb_core.py exp_ssim_bounded.py cand_specs results_ssim_bounded`; R14-4 `fix_outage_forecast.md outage14.py exp_outage_forecast.py results_outage_forecast`; R14-5 `fix_comparator_hardening.md comparator14.py test_comparator14.py exp_comparator_hardening.py results_comparator_hardening`; R14-6 `fix_from_findings.md from_findings14.py test_from_findings14.py exp_from_findings.py keeper_r14.sh results_from_findings` (all under `pipeline/r14/`; sizes of the results directories not checked) |
| 8 | 5, ops: `rpX_m0_restore.sh` and "a documented resume procedure if sessions are lost" | drafted, self-tested (PIPELINE_R14.md 10.9), not run live: coordinator side `pipeline/r14/rp14_m0_restore.sh` (`--self-test` OK, 12 checks, re-run in this pass; the main checkout has only `pipeline/rp10_m0_restore.sh`), worker side `RP14_WORKER.md` section 4, resume procedure `pipeline/r14/launch_checklist_r14.md` section C (there is no `RP14_RESUME.md`), heartbeat committed with each shard `gate_r14.py:458`, `keeper_r14.sh` heartbeat `:196` (self-test OK, re-run) | none for the audit; the files are owned by the `PIPELINE_R14.md` writer and move into `pipeline/` at the freeze | never run on a real restart: that test is `PIPELINE_R14.md` 6.1/6.3 (kill a dev-pilot keeper, mis-set `origin`, run the restore script) |

What the deviations cost: items 1-2 leave the planner's share for r11c under v5 and in the browser unmeasured (6.1, 6.3);
items 3-4 leave every ML-side fix without a browser or dev6/devcheck result, which does not change today's decision (no fix is
accepted, and acceptance would need exactly this evidence) but means a rejected or unproven candidate was judged on
`rp9`/`trainsel` and its own gates alone; items 5-6 leave
the failure class of 7.2 classified but not reproduced; item 7 is a process gap the coordinator closes at commit time.
