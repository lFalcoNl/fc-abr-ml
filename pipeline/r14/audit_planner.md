## 6. The planner's contribution

Auditor "planner", R14. Main checkout `/home/user/fc-abr` read only (imports and inputs); everything written under
`pipeline/r14/` of the worktree. Development data only: RP9's week `rp9` (2024-07, burned since LEDGER R11-start),
dev6 rows of PREREG9/R10 already on disk. Nothing sealed was opened.

**Verdict.** The project's statement that "most of the win comes from the abandonment rule, not the planner"
(`FINAL_REPORT_2026.md:103-106`, `PARTB8_REPORT.md:684-689`) rests on one ablation of a superseded candidate (r9i, its
PREREG9 rule `fetch_learned` fallback 5, seed 0's trigger at 0.24) under physics v4 on dev6, 1500 windows, run once
(`p9_runs/abl9i`, LEDGER R9-ablation). For the registered candidate r11c (rule `learned11` at 1.5x the threshold),
physics v5, R13's pool, the registered metrics (P.1203, SSIM) and the browser, the planner's share has never been
measured; the arm "ML planner + A1" has never been played for the RC-ABR 10 planner at all. Everything that exists
points the same way: the planner alone, under A1, does not beat TTP-MPC on QoE (fb_p0 under A1 on dev6: -0.0012, p
0.564, 31 of 48 tests; PREREG8C/8D failed), and a comparator given the ML's rule closes the gap to within 0.01 QoE and
ties on every stall metric (TTP-MPC6 + trigger, dev6/v4). The 20-window smoke test of the new runner
(`pipeline/r14/planner_ablation.py`, physics v5, rp9) is consistent with this and adds nothing statistically: the
trigger-first decomposition gives the planner 1% of the QoE gain over TTP-MPC+A1 and 0% of the stall gain, and
"planner + A1" is 0.008 QoE below TTP-MPC+A1. The most important problem is therefore one of claims, not of validity:
the registered PASSes are PASSes of the system "RC-ABR 10 planner + learned11 rule" against comparators under A1, and
the paper may claim exactly that; it may not attribute the win to the learned planner, and the sentence "most of the
win is the trigger" needs the v5/r11c ablation (3.4 h of simulator time, script delivered) before it is stated for the
registered candidate. A full run and a small browser pilot are specified below; if they confirm the smoke test, the
honest headline is "an abandonment rule that reads in-download progress, carried by a planner that matches TTP-MPC".

### 6.1 The planner's share has never been measured for the registered candidate, physics or pool (medium)

**Claim.** The only ablation in the repository is PREREG9's, and none of its ingredients is the registered one.

**Evidence.**
- `pipeline/LEDGER.jsonl:336` (R9-ablation-rule): "the six frozen comparators each get the ML's abandonment rule with
  seed 0's trigger network and threshold (abandon9c_s0.pt, 0.24, fallback 5, margin 0) in place of A1, on dev6 (1500
  windows; r9.py ablation)". `pipeline/r9.py:242` `if a.cmd == "ablation":  # the comparators with the ML's trigger
  (network of seed 0)`; `r9.py:11` "played under rule A1 ... physics" is PREREG9's v4 (`r9._one` has no `penalized`).
- Re-derived from `pipeline/p9_runs/abl9i/dev6_0_1500.jsonl`, `p9_runs/r9i/dev6_0_1500.jsonl`,
  `p8_runs/final8/dev6_0_1500.jsonl` (1500 windows each; command in the appendix of this section):

  | dev6, physics v4 | QoE | rebuffer s | stall count | longest s | stalled | abandons/window |
  |---|---|---|---|---|---|---|
  | r9i seeds 0-4 | 12.3190-12.3260 | 0.5340-0.5367 | 0.0993-0.1020 | 0.0361-0.0378 | 0.87-0.93% | 0.41-0.45 |
  | TTP-MPC + trigger | 12.2969 | 0.5431 | 0.1113 | 0.0451 | 2.00% | 0.69 |
  | TTP-MPC6 + trigger | 12.3100 | 0.5361 | 0.1020 | 0.0378 | 1.07% | 0.53 |
  | RobustMPC + trigger | 11.3586 | 0.5330 | 0.0960 | 0.0349 | 0.47% | 0.23 |
  | BOLA + trigger | 11.4695 | 0.5371 | 0.0973 | 0.0377 | 0.53% | 0.21 |
  | TTP-MPC, A1 | 12.2881 | 0.6891 | 0.2133 | 0.1674 | 8.73% | 1.01 |
  | TTP-MPC6, A1 | 12.2798 | 0.6351 | 0.1533 | 0.1277 | 5.20% | 0.87 |

  These match `PARTB8_REPORT.md:672-678` to the printed precision. `p9_runs/abl9i/target_r9i_vs_trig_dev6.json`:
  193 of 288; the mean unit against TTP-MPC6+trigger: QoE +0.0128 p 0.0325 (pass), rebuffer +0.0007 p 0.332,
  stall count +0.0015 p 0.220, longest +0.0008 p 0.294, stalled +0.0016 p 0.155 (all fail: ties).
- What changed since: the rule (`abr_v2/src/abr/eval/abandon10.py:1-14`: the v5 cost in both tests;
  `abandon11.py:9-20`: guard/persist/min_k options and `thr_scale`), the threshold (`p11_specs/cand_r11c.json`
  `"thr_scale": 1.5`), the stall nets and prices (`p10_specs/cand_r10b.json` `stall10_s*.pt`, prices 316-720 vs
  r9i's 8-129 in `PREREG9.md:93-97`), the physics (`r13.py:63` `with use(penalized(... or abandon.fetch_a1, fill))`),
  the pool (`specs13.py:5-6` "TTP-MPC and TTP-MPC6 ... leave the pool. Every comparator plays with the player's rule
  A1") and the metrics (`claim13.py:27-28` P.1203, SSIM NI).
- No ablation rows exist for any of this: `ls pipeline/p10_runs pipeline/p11_runs pipeline/p13_runs` has no
  trigger-equipped comparator and no ML-under-A1 directory (only `p11_runs/trigeval_abandon10.log`, which scores the
  trigger alone on the observe-only real run). The R13 development rows themselves (`LEDGER.jsonl:385` "file":
  "pipeline/p13_runs/rp9/score_r11c.json (local)") are not in the repository: `git ls-files pipeline/p13_runs` lists
  only `rp13_ops`, `s13_dry`, `sealed_confirm13`, `sealed_test13`.
- The "ML planner + A1" arm for the RC-ABR 10 planner was never run. The nearest evidence is `p9_runs/fb_p0_a1`
  (planner fb_p0 = the same networks `rc8_g8c_s0.pt`/`ttp8_parity_s5.npz`/`stall9_s0.pt` with price 0 and no low-rung
  cap, `p8_specs/fb_p0.json` vs `cand_r9i.json`), dev6, v4, seed 0: `screen_dev6.json` 31 of 48; vs TTP-MPC QoE
  -0.0012 p 0.564, vs TTP-MPC6 QoE +0.0071 p 0.108 and rebuffer -0.0141 p 0.958, vs RobustMPC rebuffer -0.0616 p 1.0,
  vs BOLA rebuffer -0.0789 p 1.0. `PREREG9.md:168`: "whether the planner alone, under A1, beats them. It does not
  (PREREG8C/8D)"; `TEST_LOOKS.jsonl:21,23`: PREREG8C 165 of 192, PREREG8D 133 of 137, both FAIL.

**Why it matters.** The paper's attribution sentence is about the registered candidate but its evidence is about
another candidate, rule, physics and metric set. Under v5 an abandonment costs more (stale bytes drain first), so the
trigger's share could be smaller or larger than under v4; with Fugu and BBA in the pool, and P.1203/SSIM as metrics,
the planner's share on those metrics is simply unknown. A reviewer who asks "what does the learned planner add?" can
only be answered with a 2026-10-23 dev6 table of r9i.

**Fix.** Run `pipeline/r14/planner_ablation.py` (section 6.4) on rp9 (3000 windows, 34 arms, about 3.4 h wall at 3
workers) and, if the dev6 window cache is built, on dev6; put the two-order decomposition table in the report next to
the PREREG9 one; register "comparator + ML trigger" (Fugu, BBA, MPC, RobustMPC, BOLA, Pensieve, each with
`fetch_learned11` at the ML seed's threshold) and "ML planner + A1" as *descriptive secondary arms* of the R14
simulator looks (they cost 0.1-0.3 s per window per arm, `planner_ablation_smoke.out` timing table), as the fairness
section (1.5) also asks. **Test:** `score` reproduces the smoke numbers from the dry rows (`score_all.json`), and on
the full run the contrast "full_ml - ttpmpc_trig" has a CI; the claim in the paper then quotes that CI.

### 6.2 What the evidence supports now: the planner adds little; the paper must say so (medium)

**Claim.** Every measurement available, old and new, says the planner's own contribution to QoE is about +0.01 and to
the stall metrics about zero, once the comparator has the ML's abandonment rule.

**Evidence.**
- PREREG9 ablation (6.1): r9i minus TTP-MPC6+trigger QoE +0.0128 (p 0.0325), every stall metric a tie (p 0.15-0.33);
  `LEDGER.jsonl:337`: "TTP-MPC6 with the trigger ties the ML on every stall metric and nearly on QoE (+0.009, n.s. for
  seeds 0 and 2)". R10-floor (`LEDGER.jsonl:338`): "superiority on every stall metric over the trigger-equipped
  RobustMPC and BOLA is unattainable for any controller on dev6".
- Smoke test of the new runner (descriptive; 20 windows of rp9, every 150th, physics v5, 34 arms; 1 stalled window;
  `pipeline/r14/planner_ablation_smoke.out`, rows in `pipeline/r14/planner_runs_dry/rp9/`):

  | rp9, 20 windows, v5 | QoE | rebuffer s | stalled | bitrate | P.1203 | SSIM dB | abandons |
  |---|---|---|---|---|---|---|---|
  | full ML (r11c), seed mean 0-4 | 14.8596-14.8663 | 0.0000 | 0.00 | 15.286-15.292 | 4.369-4.372 | 21.003-21.005 | 0.05 |
  | planner + A1, seeds 0-4 | 14.6806-14.6856 | 0.0169 | 0.05 | 15.228-15.233 | 4.346-4.349 | 20.983-20.985 | 0.35-0.40 |
  | TTP-MPC + trigger, seeds 0-4 | 14.8497 | 0.0000 | 0.00 | 15.276 | 4.366 | 21.000 | 0.10 |
  | TTP-MPC, A1 | 14.6909 | 0.0169 | 0.05 | 15.227 | 4.352 | 20.981 | 0.40 |
  | TTP-MPC6 + trigger | 14.8487 | 0.0000 | 0.00 | 15.287 | 4.370 | 21.004 | 0.05 |

  Contrasts (paired, recording-clustered bootstrap, descriptive): full ML - planner+A1: QoE +0.179 [+0.029, +0.380],
  P.1203 +0.023 [+0.001, +0.055]; full ML - TTP-MPC+trigger: QoE +0.012 [-0.026, +0.058] p 0.29, stall metrics
  identical (0.000), P.1203 +0.0035 [-0.0005, +0.0096]; planner+A1 - TTP-MPC+A1: QoE -0.008 [-0.035, +0.012],
  P.1203 -0.005 [-0.017, +0.003], stall metrics identical. Decomposition of (full ML - TTP-MPC+A1), planner share
  (two-order Shapley): QoE 0.01, every stall metric 0.00, P.1203 -0.03, bitrate 0.13, SSIM 0.16
  (`planner_ablation_smoke.out:358-371`). On the 13 windows where nobody abandons, every TTP-MPC arm and every ML arm
  produce the identical row (e.g. window 0: QoE 14.973 for all 20 of them), i.e. on a fast link the planner decides as
  TTP-MPC does.
- In the same smoke rows the comparators given the trigger abandon far less than under A1 (RobustMPC 0.30 -> 0.05,
  BOLA 0.35 -> 0.05, Fugu 0.20 -> 0.05, MPC 0.40 -> 0.05 per window) and gain QoE (+0.39, +0.20, +0.09, +0.12; CIs
  include 0 at 20 windows). Under v4 on dev6 this was not so (RobustMPC+trigger 11.359 vs 11.412 under A1), so whether
  A1's own false alarms now handicap the comparators under v5 is an open question for the full run, not a finding.
- The ML's QoE edge over TTP-MPC under A1 in the simulator is small in absolute terms everywhere: dev6 v5 r10b
  12.295-12.305 vs 12.238 (+0.06), rp9 v5 r11c 13.692-13.699 vs 13.626 (+0.07) (`p10_runs/r10b`, `p10_runs/comps_f0.5`,
  `p11_runs/t15_rp9`, re-derived); in the browser RP9 found +0.013 (p 0.107, `PARTB8_REPORT.md:785`).

**Why it matters.** Whether the ML wins "honestly" in RP13 is not at stake here: the registered claim is the system
against A1 comparators, and it is what the tests measure. What is at stake is the paper: "a learned ABR controller"
suggests the planner learned something the baselines lack, while the evidence says the learned component that wins is
the abandonment classifier, and the planner's value is that it does not lose QoE to TTP-MPC while the rule removes the
stalls. A claim beyond that would not survive a reviewer who re-runs the ablation.

**Fix (wording, before the full run).** In `FINAL_REPORT_2026.md` section 5 and the paper: (i) state the unit of the
claim as "the ML system (RC-ABR 10 planner + learned11 abandonment rule) against the comparators as they run in
dash.js's player"; (ii) replace "most of the win comes from ... not from the planner alone" by the measured sentence
"in PREREG9's dev6 ablation (physics v4, r9i) a comparator given the ML's rule came within 0.013 QoE and tied on every
stall metric; the planner's own contribution under A1 was not significant (fb_p0_a1 31/48; PREREG8C/8D FAIL)"; (iii)
after the full v5/r11c run, quote its decomposition table and CIs. **Test:** `grep -n "planner" FINAL_REPORT_2026.md`
shows no sentence attributing the win to the planner without a cited ablation row.

### 6.3 No browser ablation exists and the browser harness cannot run one; the pilot is specified (medium)

**Claim.** The browser harness runs the ML's rule only for an ML slot and resolves only pool names or
`<candidate>:ml_s<k>`, so neither "comparator + ML trigger" nor "ML planner + A1" can be played in Chromium today; the
R13 pilots had no ML stalls, so a browser ablation on stall metrics needs the hard windows.

**Evidence.**
- `realplayer13/control.py:74-79` `def make_abandon(name, policy): ... spec = _spec(name); if "abandon" not in spec:
  return None`; `control.py:58-65` `_spec`: pool names or `"<candidate>:ml_s<k>"` through `cand13.specs`, which
  only derives from r11c (`pipeline/cand13.py:6-8` "A successor is a file p13_specs/cand_<name>.json {"base": "r11c",
  ...}"): a comparator spec with an "abandon" key cannot be named. `player.html:148` applies `"ml"` for any slot whose
  decision says `d.rule === "ml"`, so the page side needs no change. The ML's own rule needs `policy._hist`
  (`abandon9.py:223` `h = policy._hist` in `session_context`; `abandon10.py:31` in `queue_estimate`), which a
  comparator lacks unless wrapped (`r9.py:80-98` `Tracked`, `rcabr9.py:114,129` for the ML).
- Browser stall evidence on development data: `LEDGER.jsonl:387` R13-pilot1 "too few stalls to test stall metrics (ML
  0 stalls ...)" (40 windows), `:389` R13-pilot2 "ML no stalls" (81 windows), `:391` pilot3 "no stalls for either ML".
  The rows of those pilots are "(local)" and not in the repository (`ls realplayer13/runs` -> no such directory). The
  only real-player rows here with ML stalls are R11's on RP9's week: `realplayer11/runs/r11c_pilot.jsonl` 293 windows
  (ML only): real QoE 11.06, rebuffer 0.127 s, stalled 3.4%, abandons 1.03/window vs the simulator's 11.85 / 0.085 /
  1.7% / 0.47 on the same windows; `r10b_extra.indices.json` lists the 160 "hard" windows (RP9's ML abandoned more in
  the browser than in the simulator); `r11c_pilot.log`: "293 windows, 7696 s this run" on 8 lanes (26 s wall per
  session).

**Why it matters.** RP9 showed that the trigger behaves differently in the browser (false alarms, `abandon11.py:4-9`);
a browser-only ablation is the one place where the planner could matter more (or less) than in the simulator, for
example if the real link's bursty progress makes TTP-MPC+trigger abandon more than the ML does. Without it the
browser part of the paper has no attribution evidence at all.

**Fix: the pilot (specification, development data only, logged in LEDGER before its result).**
1. New files only: `realplayer14/` as a copy of `realplayer13/` whose `control.py` resolves three extra name forms,
   `trig:<comparator>:s<k>` (pool comparator + seed k's learned11 rule, trigger and threshold), `a1:<candidate>:ml_s<k>`
   (the ML seed without its "abandon" keys) and `a1:ttp_mpc`/`a1:ttp_mpc6`; `make_policy` builds them through
   `planner_ablation.build` (the `Tracked13`/`r9.Tracked` wrapper gives `_hist`); `make_abandon` attaches `Learned11`
   whenever the resolved spec has "abandon" (as now). `MeasuredSession` then calls `policy.decide(st)` per segment,
   which feeds `_hist` exactly as the simulator does.
2. Parity test first (as `realplayer9/tests`): for 30 windows, the comparator+trigger session's decisions and
   abandonment seconds in the step-function `Learned11` against `fetch_learned11` in the simulator, 30 of 30.
3. Windows: the 160 `extra` windows (`realplayer11/runs/r10b_extra.indices.json`) plus every 37th window from 18 of
   RP9's week (R13-pilot2's 81), about 241 windows; seed = i mod 5. Slots per window: `r11c` (full ML),
   `a1:r11c:ml_s<k>`, `trig:ttp_mpc:s<k>`, `a1:ttp_mpc`, `robustmpc`, `trig:robustmpc:s<k>`: 6 sessions, about 1450;
   at 26 s wall per session on 8 lanes about 10.5 h on one machine (two machines, 5-6 h). Each ML progress check
   logged (`RP11_CHECKLOG`), so false alarms can be counted per arm as in `r11_obseval.py`.
4. Analysis, fixed now: per-arm means; the paired recording-clustered bootstrap of full ML - planner+A1, full ML -
   TTP-MPC+trigger, TTP-MPC+trigger - TTP-MPC+A1, RobustMPC+trigger - RobustMPC on QoE, rebuffer, stalled, P.1203; the
   same two-order decomposition as the simulator's; the abandonment and false-alarm counts per arm. Descriptive only
   (the `extra` windows are selected hard windows); the report states that. **Test:** the parity test passes and the
   pilot's `score` runs on the same `planner_ablation.score` code path with `--out realplayer14/runs/...`.

### 6.4 The deliverable: `pipeline/r14/planner_ablation.py`, its smoke test, and the cost of the full run

- Script: `/home/user/fc-abr-r14/pipeline/r14/planner_ablation.py` (`play | score | estimate | arms`). Arms: the
  three required (`full_ml_s<k>`, `planner_a1_s<k>`, `ttpmpc_trig_s<k>`, k = 0..4), the reference `ttpmpc_a1`, R13's
  pool under A1, and with `--arms all` `ttpmpc6_trig_s<k>`, `ttpmpc6_a1` and `pool_trig_<c>_s0` (every pool comparator
  given seed 0's trigger, as PREREG9 did). Physics v5 through `r13.play_one` (metrics4 + SSIM/P.1203; Fugu on
  `fugu13.SimTCP`). The ML and PREREG9's comparators go through `specs13.build -> r11.build -> r10.build -> r9.build`
  (`r9.py:127` wraps a comparator in `Tracked`; `r11.py:59-61` attaches `fetch_learned11` at the seed's threshold x
  thr_scale); Fugu/BBA with the rule get the script's `Tracked13` (same `History`, `inner` exposed for the TCP
  binding). "planner + A1" is the r11c seed spec minus `abandon`, `abandon_net`, `abandon_threshold`, so `r9.build`
  leaves `fetch_rule = None` and `play_one` falls back to `abandon.fetch_a1` under `penalized`.
- Resumable and detached-friendly: one JSON line per window per arm (`{"i","name","m"}`), appended and flushed; a
  killed run resumes per label; `--workers`; no interaction; `nohup setsid ... &` works. Dev splits only
  (`r13.DEV_SPLITS`); code and inputs imported from the main checkout when the worktree lacks them (it lacks
  `p9_runs/draw_rp9.json`), with `PYTHONDONTWRITEBYTECODE` so nothing is written there; rows under
  `pipeline/r14/planner_runs[_dry]/`.
- Smoke test run (this audit): `cd /home/user/fc-abr-r14/abr_v2 && python ../pipeline/r14/planner_ablation.py play
  --split rp9 --dry --arms all --workers 3` then `score --split rp9 --dry --arms all`: 20 windows x 34 arms in 89 s
  wall (user 4 m 7 s), output `pipeline/r14/planner_ablation_smoke.out`, rows and `score_all.json` in
  `pipeline/r14/planner_runs_dry/rp9/`. Measured seconds per window per arm: full ML 0.73-0.79, planner+A1 0.74-0.79,
  TTP-MPC(+trigger) 0.24-0.28, pool 0.07-0.12. **Estimated full run** (printed by the script): rp9, 3000 windows, 34
  arms, 3 workers: 3.4 h wall (10.1 CPU-h); dev6 1500 windows: 1.7 h (needs its window cache, not present:
  `ls datasets/puffer | grep windows6` has rp9/rp10/rp13/s11/train6 only). Command for the coordinator, when the
  machine is free of RP13 work:
  `cd /home/user/fc-abr-r14/abr_v2 && nohup setsid python ../pipeline/r14/planner_ablation.py play --split rp9 --arms all --workers 3 > ../pipeline/r14/planner_full_rp9.log 2>&1 &`
  then `python ../pipeline/r14/planner_ablation.py score --split rp9 --arms all`.
- A note on the dry statistics: with 20 windows and one stalled window the claim13 target prints 168 of 360 for every
  ML variant and p 0.368 on every stall test; these lines are in the smoke output to show the code path runs, not as
  results.

### 6.5 The brief names the wrong trigger files (low)

**Claim.** `AUDIT_PROMPT_R14.md:24` "the triggers `pipeline/p10_models/abandon10_s*.pt`" is wrong for r11c; the
candidate's triggers are `pipeline/p9_models/abandon9c_s{k}.pt`.

**Evidence.** `pipeline/r11.py:68` `specs = r10.ml_specs(json.loads(CAND.read_text()), "learned10:0.2,0,0.5", "c")`;
`pipeline/r10.py:112-113` `v["abandon_net"] = (f"pipeline/p10_models/abandon10_s{seed}.pt" if net_tag == "10" else
f"pipeline/p9_models/abandon9{net_tag}_s{seed}.pt")`; printed `cand13.specs("r11c")`: `ml_s0 ... "abandon_net":
"pipeline/p9_models/abandon9c_s0.pt", "abandon_threshold": 0.24` (all five seeds abandon9c). The abandon10 nets are
r10c's v5-trained trigger (`PARTB8_REPORT.md:752` "r10c | r10b + a v5-trained trigger at threshold 0.15"), rejected.
The locks are right: `RP10.lock:107-111` and `R13.lock:107-111` hash `p9_models/abandon9c_s0..4.pt`.

**Why it matters.** Anyone retraining or auditing "the trigger" from the brief would open the wrong network; a fix
candidate "trigger trained on real browser progress" (brief section 4) must replace abandon9c, not abandon10.

**Fix.** Correct the line in the brief/AUDIT_R14 summary; the planner ablation reads the nets from `cand13.specs`, so
it is unaffected. **Test:** `python -c "import cand13; print({k: v['abandon_net'] for k, v in
cand13.specs('r11c').items()})"` from `abr_v2` with `PYTHONPATH=../pipeline`.

### What I checked and found sound

- The PREREG9 ablation table is reproducible from its rows: `p9_runs/abl9i/dev6_0_1500.jsonl` (6 trigger-equipped
  comparators), `p9_runs/r9i/dev6_0_1500.jsonl`, `p8_runs/final8/dev6_0_1500.jsonl`, 1500 windows each; means match
  `PARTB8_REPORT.md:672-678` (e.g. TTP-MPC+trigger 12.2969 / 2.00%, RobustMPC+trigger 11.3586 / 0.47%, BOLA+trigger
  11.4695 / 0.53%), and `target_r9i_vs_trig_dev6.json` gives 193 of 288 as `PARTB8_REPORT.md:684` says.
- The ablation mechanism is faithful: `r9.py:80-98` `Tracked.decide` calls `self._hist.observe(state)` before the
  comparator decides, exactly what `rcabr9.py:129` does for the ML, so the trigger sees the same session features
  (`abandon9.py` `session_context`, `features6(h.sizes_kbit, h.dls_s, h.rtts_ms, context=True)`); the trial rows
  confirm the rule is active on comparators (window 1650: TTP-MPC+trigger 2 abandonments, 0 s rebuffer, vs TTP-MPC A1
  2 abandonments, 0.34 s rebuffer; RobustMPC+trigger vs RobustMPC likewise).
- "planner + A1" is the same planner: on the 13 smoke windows with no abandonment, `planner_a1_s<k>` and
  `full_ml_s<k>` rows are identical to the last digit (e.g. window 0 QoE 14.973, bitrate 15.36, P.1203 4.390 for
  both), as `r9.build` pops the abandon keys before `load_rcabr10` (`r9.py:113-122`).
- Physics v5 is applied to every arm, A1 included: `r13.py:63` `with use(penalized(getattr(pol, "fetch_rule", None) or
  abandon.fetch_a1, fill))`, same as `r11.py:90` and `r10.py:70`.
- Disclosure of the ablation and its meaning exists where the fairness section says (`FINAL_REPORT_2026.md:103-108`,
  `PREREG9.md:166-171`, `PARTB8_REPORT.md:660,684-689`); R10-floor (`LEDGER.jsonl:338`) correctly records that the
  trigger-equipped RobustMPC/BOLA sit at the unavoidable-stall floor, so "win all" against them is impossible for any
  controller (this is why a registered *superiority* test against trigger-equipped comparators would be wrong; the
  arms must be descriptive).
- The locks cover the candidate's real trigger files (`RP10.lock:107-111`, `R13.lock:107-111` abandon9c_s0..4.pt;
  `R13.lock:137-141` stall10_s0..4.pt).

### Not verified / open

- The planner's share for r11c under v5 on 1500-3000 windows: not measured (needs the 3.4 h run; 20 windows are not
  evidence). The direction on 20 windows (planner share about 0) agrees with PREREG9's 1500-window v4 ablation, but
  the P.1203 and SSIM shares have no prior measurement at all.
- Whether A1's false alarms handicap the comparators under v5 (smoke rows: comparators given the trigger abandon
  3-8x less and gain 0.1-0.4 QoE): open; the full run's `pool_trig_*` arms answer it. If confirmed, the fairness
  section's "comparator + ML trigger" arm becomes more than a disclosure: part of the ML's QoE win over RobustMPC/BOLA
  would be A1's cost, not the planner's merit.
- The R13 development rows (`p13_runs/rp9/score_r11c.json`, "local" in `LEDGER.jsonl:385`) and the R13 browser pilot
  rows (`realplayer13/runs/*.jsonl`, "(local)" in `LEDGER.jsonl:387`) are not in this checkout; the LEDGER numbers
  (384 of 396; pilot P.1203 ML-BBA +0.024) could not be re-derived.
- dev6 under v5 for the ablation: the `windows6_dev6` cache does not exist in either checkout; building it reads raw
  Puffer 2022-02 (allowed) but was not done here (heavy, and outside the smoke-test budget).
- The browser pilot (6.3) is specified, not run: no `realplayer14`, no parity test; the runtime estimate (26 s wall per
  session on 8 lanes) is RP9-week pilot data from `realplayer11/runs/r11c_pilot.log`, one machine, 2026-10-29.
- Whether the planner matters more in the browser than in the simulator (bursty progress changes what the trigger
  does to a comparator) is exactly what the pilot would show; no prior data.

### Appendix: commands run (all read-only on the main checkout; outputs quoted above)

```
# PREREG9 ablation re-derivation (dev6, v4)
python3 - <<'EOF'   # loads p9_runs/abl9i, p9_runs/r9i, p8_runs/final8 dev6 rows; prints per-arm means over 1500 windows
...
EOF
# -> abl ttp_mpc_trig qoe 12.2969 rebuffer 0.5431 stall_count 0.1113 longest 0.0451 stalled 0.0200 abandons 0.6947 ...
python3 -c "...target_r9i_vs_trig_dev6.json..."   # -> 193 288; ttp_mpc6_trig qoe (+0.0128, p 0.0325, True), rebuffer (+0.0007, 0.3317, False) ...
python3 -c "...p9_runs/fb_p0_a1/screen_dev6.json..." # -> 31 48; ttp_mpc qoe_lin (-0.0012, 0.564, False) ...
# v5 development means: p10_runs/comps_f0.5 + p10_runs/r10b (dev6, devcheck, confirm8), p11_runs/t15_rp9 (rp9)
# smoke test
cd /home/user/fc-abr-r14/abr_v2 && python ../pipeline/r14/planner_ablation.py play  --split rp9 --dry --arms all --workers 3
cd /home/user/fc-abr-r14/abr_v2 && python ../pipeline/r14/planner_ablation.py score --split rp9 --dry --arms all
# -> pipeline/r14/planner_ablation_smoke.out (373 lines), planner_runs_dry/rp9/{34 arms}.jsonl, timing.jsonl, score_all.json
```
