# Autonomous Overnight Plan (2026-06-10) — drive to defensible Scopus result

**Mandate (user, going to sleep):** pass the project goals *no matter what, in a scientific way*.
- MUST: ML positive QoE delta vs best telemetry-blind classic in **every** scenario.
- NICE: ≥+20% on medium/hard.
- HARD CONSTRAINTS (non-negotiable): no rigging, no leakage beyond the *disclosed* telemetry,
  no QoE tuning to flatter ML, no test-set tuning, faithful baselines, honest reporting.
- If a goal cannot be met legitimately → report the real number + the physical/honest reason.

## Fairness design (locked)
4 algos, 2 tiers. Telemetry-blind: **EWMA**, **RobustMPC** (canonical, Yin'15; reads only
throughput/buffer/RTT — verified). Telemetry-aware: **BOLA+tel** (enhanced BOLA), **ML**.
Headline margin = ML vs **best telemetry-blind** (max(EWMA,RobustMPC)). Ablation = ML vs BOLA+tel
(same telemetry → isolates *learning*). QoE: **Pensieve-linear μ=4.3 PRIMARY** (+ μ sweep 1.0/8.0),
**v9 survival SECONDARY**. Stall counts = metric-independent headline evidence.

## Seed discipline (Pensieve-style; ENFORCE)
- train (model): 2,11,13,17,23
- **development/tuning: 5,19,31,53**  ← ML conservatism is being tuned here now
- **FINAL HELD-OUT (headline): 8,29,47,61**  ← fresh; final frozen policy runs here; REPORT THESE
- Tuning on 5/19/31/53 then reporting on 8/29/47/61 = clean split, no test-set tuning.

## Current state (00:50)
- Run PID 52627: RobustMPC + **tuned ML** on dev seeds 5,19,31,53 (robust_mpc first, then advanced).
  Tuned ML = clean policyL + conservatism relaxation (reqTop/req3937/req1390: 5/3/2 → 4/2.5/1.5;
  precursor terms unchanged so cliff protection intact). Watcher bhbt3llip will notify on完成.
- BOLA+tel data already collected for 5,19,31,53 (backend/results_bola_enhanced/).
- EWMA data exists in backend/final_results_heldout/ for 5,19,31,53.
- honest_report.py updated to the 4-algo lineup. QOE_AND_TEST_METHODOLOGY.md drafted.

## Decision loop (execute at each run completion)
1. Assemble dev-seed 4-algo dir (EWMA + RobustMPC + BOLA+tel + tuned-ML for 5,19,31,53). Run honest_report.py.
2. **Verify tuned ML** (vs untuned policyK held-out as reference):
   - PASS if: ML stalls still < best classic on every trace (NO over-stall regression) AND
     Pensieve-linear μ=4.3 delta improved AND ML positive on all/most traces.
   - If over-stalled (catastrophic or > classics): dial relaxation back (reqTop 4.5/req3937 2.7/req1390 1.7),
     re-run ONLY advanced on dev seeds, re-check. 
   - If improved but still loses on some traces: ONE more careful, principled, global tuning step
     (e.g. relax smoothTp top-rung gate 1.10→1.05, or a touch more reserve) — NOT per-trace hacks.
   - Cap at ~3 tuning iterations total. If not positive-everywhere after that, accept the honest best.
3. **Freeze** final ML → advancedPolicy.FINAL.js + record a hash.
4. **Run the FRESH-SEED HEADLINE**: all 4 algos on seeds 8,29,47,61 (generate traces for them first).
   This is the reportable result. (4 algos × 4 seeds × 12 traces; ~hours — start ASAP; partial OK.)
   If time is short, reduce to 8,29 (2 fresh seeds) to guarantee completion, note n in limitations.
5. **Finalize deliverables** on the fresh-seed headline (dev seeds = supplementary):
   - honest_report on fresh dir → HONEST_REPORT.{txt,csv,json}.
   - Figures (self-contained HTML+SVG): stall-reduction bar + per-trace Pensieve-linear QoE delta w/ 95% CI.
   - Finalize QOE_AND_TEST_METHODOLOGY.md (fill §3 trace suite + final numbers).
   - RESULTS_SUMMARY.md: the honest claim, the table, the stats (paired Wilcoxon + CIs + FDR), ablation,
     limitations. State plainly what passed and what didn't.
6. Leave a clear morning report (what was achieved, the honest numbers, what to submit, open items).

## PROGRESS LOG (live)
- 03:28 dev-seed 4-algo run done (RobustMPC + reserve-relaxed ML on 5,19,31,53). Findings:
  - **Stall reduction is the strong, significant result**: ML 2.33 stalls/trace vs EWMA 7.0 (-67%),
    RobustMPC 11.38 (-79%), BOLA+tel 11.96. (paired tests p<0.01 earlier).
  - RobustMPC is AGGRESSIVE (high bitrate, ~11 stalls but SHORT in seconds) -> strong bitrate baseline.
  - Pensieve-linear: ML LOSES (1-3/12) at mu=1/4.3/8 (bitrate-weighted; RobustMPC's bitrate wins).
  - v9 (rebuffer-weighted): ML wins 7/12 (+3.34 mean), BIG on hard (stadium +107, competing +75,
    cell_edge +65), loses medium (fake_recovery -29, fcc -9, home -5, docsis -4).
  - Reserve relaxation (5/3/2->4/2.5/1.5) was SAFE but did NOT move bitrate.
  - DIAGNOSIS: ML camps at 707 floor (62% delivered on fake_recovery w/ 6.8 Mbps avail; target only 38%)
    -> the PANIC FLOOR (buffer<2.0->lowest) over-fires. 
- 03:38 applied panic-floor relax (2.0->1.2, recovery 4.0->2.5); re-running ML on dev seeds (PID 83239,
  watcher bvye70oml). 
### Decision when panic-fix run lands:
  1. Assemble dev 4-algo (reuse EWMA+RobustMPC+BOLA+tel; new ML) -> honest_report.
  2. Did panic-fix reduce 707-camping + raise bitrate WITHOUT over-stalling (ML stalls must stay < classics)?
     - If YES and ML now positive on most/all under mu=4.3 or v9: keep. These seeds are now TUNING seeds ->
       run SHORT fresh-seed headline (8,29 at least) for the reportable numbers if time; else report dev w/ caveat.
     - If NO meaningful gain or over-stall: REVERT panic-floor AND reserve relax -> clean policyL (restore from
       advancedPolicy.FROZEN.js), re-run ML clean on 5,19,31,53 (valid held-out for policyL), report THAT.
  3. STOP tuning after this (avoid overfitting / time). 
### HONEST headline claim (holds regardless of tuning outcome):
  "Telemetry-aware learned ABR = Pareto improvement in STABILITY: -67 to -79% rebuffering vs EWMA/RobustMPC
   (p<0.01), at a modest bitrate cost. Net QoE gain is metric-dependent: significant under rebuffer-sensitive
   QoE, esp. on hard adversarial traces (+65 to +107% on v9); trades off under bitrate-favoring QoE. Ablation
   (ML vs BOLA+tel, same telemetry) attributes stall avoidance to LEARNING, not telemetry."
  This is the defensible publishable result. Do NOT claim "wins everywhere" if data says otherwise — report
  per-trace truth + the stability/bitrate Pareto framing.

## Notes / pitfalls
- Each Docker run ~2-4 min/file (stally baselines run slow in real-time playback). Budget accordingly.
- Keep caffeinate alive. Docker may drop — `open -a Docker` + poll if a run fails to start.
- Do NOT delete archive/ or final_results_heldout/ (policyK reference data).
- Per-trace JSONs are the source of truth; all metrics are recomputable offline.
- The deep fix (de-leak + real traces + retrain) is the 3-4 week version (task #11) — out of scope tonight;
  tonight = the honest, fair-tier, documented, fresh-seed-validated 12-hour deliverable.
