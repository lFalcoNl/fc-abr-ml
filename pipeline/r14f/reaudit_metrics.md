# R14 re-audit: metrics (P.1203 inputs, SSIM table, bitrate inputs, QoE definitions)

Date: 2026-11-03. Branch claude/r14-fable. Reviewer: independent re-audit (finder_metrics brief). No sealed/registered rows
opened; only rp9 dev rows (D1 `results_from_findings/full/arms_rows.tgz`, extracted to scratch), synthetic sessions and code.
Scratch: /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/metrics/ (rungs.py,
first.py, o22.py, o35.py, parity.py, d1/). All scripts import the checkout via `ff.use_repo(Path("/home/user/fc-abr-ml"))`.

Commands run (outputs quoted in the findings):
- `sed -n 385,495p pipeline/AUDIT_R14.md`; `sed -n 300,365p pipeline/r14/from_findings14.py`; `sed -n 30,130p abr_v2/src/abr/eval/extra_metrics.py`; `sed -n 1,60p pipeline/metrics3.py`
- `python3 rungs.py` (O46 of constant-rung 49-segment sessions under the 4 variants, implicit vs explicit O21)
- `python3 first.py` (first/last-segment, oscillation and stall effects)
- `python3 o22.py`, `python3 o35.py` (O22/O35/O46 intermediates; 29.97 fps; AAC 128 kbit/s audio declared)
- `python3 parity.py` (p1203_variants["p1203_reg"] vs extra_metrics.p1203_o46, 6 random sessions)
- `python3 -I -c ...` paired ML(s0) minus a1_bba / a1_mpc on D1 rows (1500 rp9 windows), all and stall-free windows
- `python3 -I -c ...` on `pipeline/p13/ssim_ladder.json` (60- vs 49-segment means, non-monotone segments, dB identity)
- `python3 pipeline/lock_r13.py check` -> `R13.lock OK`
- `pytest -q test_from_findings14.py -k p1203` -> `1 failed ... ModuleNotFoundError`
- greps: `p1203` in pipeline/r14/{claim14,gate_r14,rp14_*,realplayer14/*,PREREG_R14.md}; `qoe_hd|_HD_UTIL|HD_Q`; `git ls-files | grep pilot`

---

## Existing findings

### metrics-1: P.1203 rests on a 4K display / 144p-2160p ladder - status needs_registration, severity HIGH (was medium)
Evidence (fresh):
- Registered input unchanged: `extra_metrics.py:45-46` ladder 144p..2160p, `:86` h264/30 fps, `:94` displaySize 3840x2160;
  `metrics3.py:38` `"p1203": float(sm.get("p1203_o46", ...))`. lock_r13 check: `R13.lock OK`.
- Remedy code exists (`from_findings14.py:321-362`); parity re-derived: `parity 6 random sessions max|diff| 0`.
- D1 (rp9 1500 windows, my paired recomputation ML_s0 minus a1_bba): `p1203 all +0.0381, stall-free(n=1411) +0.0243`;
  `p1203_14 all -0.0763, stall-free -0.0965`; `p1203_1080 all -0.0666`; `bitrate +0.52 Mb/s`, `switches -7.31`.
  vs a1_mpc: `p1203 +0.0309`, `p1203_14 -0.0076`. score.txt: ML loses p1203_14 vs a1_bba -0.076 p1.000, a1_bola -0.021,
  a1_pensieve -0.023, a1_mpc -0.007 p0.911, cons_robustmpc_h8 -0.037, sb_bba -0.075; the 4K "p1203" is lost against none
  of the A1 set. The input alone decides the sign of the P.1203-vs-BBA test, exactly the case AUDIT 2.1 said to report.
- The study's own quality measure agrees with the 1080p input, not the 4K one: score.txt ssim_db ML 20.788-20.791 vs
  a1_bba 20.8930.
Why HIGH for R14: under intersection-union (PREREG_R14 section 3) a P.1203 superiority test on the R14 input fails against
BBA with certainty on dev evidence; on the 4K input it passes for a reason (4K upscaling charge) unrelated to ABR. Either
choice decides the claim. The remedy is a registration decision (see proposals), not code.
Recommendation: drop P.1203 from the primary superiority family (decision proposal 1); register p1203_14 as secondary
with p1203_reg as sensitivity; disclose that the choice follows D1 and rests on the outcome-independent validity analysis
of F-metrics-1.

### metrics-2: audio fixed at O21 = 5; warning leaks - status needs_registration, severity MEDIUM (was low)
Evidence:
- "Explicit audio" in p1203_14 is the same assumption written out: `from_findings14.py:336-339` sets `O21 = [5.0]*ceil(T)`.
  rungs.py: p1203_14 equals the implicit-O21 score at every rung (e.g. rung 3 `3.9414` vs `p14_implicitO21 3.9414`).
  It only silences the warning; it does not model audio.
- The assumption is not harmless: o22.py on the R14 input, constant sessions: `3000 kbit/s O22 3.8726 O35 5.0000`,
  `6000 O22 4.4361 O35 5.0000`, `16000 O22 4.5445 O35 5.0000`: audiovisual O35 is clipped at 5.0 from 3 Mb/s upward.
  With an AAC 128 kbit/s track declared (o35.py): `3000 O35 4.896`, `6000/10000/16000 O35 5.000`.
- Leak still present on the registered path: parity.py printed one WARNING (the first registered scoring) before
  `ff.p1203_o46` set the logger to ERROR (`from_findings14.py:348`); `extra_metrics.py:106-110` unchanged.
Recommendation: name the metric "P.1203 mode 0, video-only, audio fixed at MOS 5"; report the audio-128 variant as a
sensitivity; nothing in the R14 tooling may claim "explicit audio" models audio.

### metrics-3: SSIM table not regenerable; 60- vs 49-segment means - status still_true, severity LOW
Evidence: `ssim_ladder.json` keys `['ssim','db','mean_db','kbps','res','encoded_kbps','clips','ffmpeg','segment_frames']`,
no checksum of clips or encodes; `grep provenance|ssim_ladder pipeline/r14/*.py PREREG_R14.md PIPELINE_R14.md` -> nothing.
Recomputed: 60-seg means `[14.19 ... 21.04]`, 49-seg `[14.66, 15.8, 16.81, 18.32, 19.12, 20.46, 21.0, 21.51]`;
rung 2 < rung 1 in segments `[34, 40, 42, 43]`; dB identity max diff `0.0`. Table pinned (`lock_r13.py:25`, `R13.lock OK`).
Recommendation: provenance file (sha256 of the four clips and the encodes) before R14 lock; quote 49-segment means.

### metrics-4: nominal bitrates; P.1203 told h264 30 fps - status needs_registration, severity LOW
Evidence: `extra_metrics.py:86` h264/30.0; PREREG_R14 has no sentence on it (`grep -n -i 'nominal|h264|vp9|29.97'
PREREG_R14.md` -> no hit). Effect of fps measured (o22.py): 29.97 vs 30 fps changes O22 by <=1e-4 (`4.4361` vs `4.4362`)
and O46 not at 4 decimals. Encoded SSIM-ladder kbps `202.6, 402.0, 800.5, 1497.6, 2997.6, 5989.5, 9994.8, 16001.4`
(within 1.3% of nominal; the served media overhead is the tiebreak's 2.4-17.2%, not re-derived).
Recommendation: one sentence in PREREG_R14 section 2 metric definitions: bitrate = nominal rung; P.1203 declared h264
30 fps for VP9 29.97 fps (the reference model accepts only h264), effect immaterial.

---

## New findings

### F-metrics-1: on the R14 input P.1203 is blind to the top three rungs and ranks 6 Mb/s above 10/16 Mb/s - needs_registration, HIGH
Evidence (rungs.py, constant 49-segment sessions, startup 0.5 s, no stall), p1203_14: `3000 4.5181`, `6000 4.6077`,
`10000 4.5947`, `16000 4.5947`; with AAC 128 declared `6000 4.5482`, `10000 4.5348`, `16000 4.5348`. Mixed
`7x25+5x24 = 4.5947 = 7x49`. Cause: O35 = 5.000 ceiling (metrics-2 evidence); the residual O46 differences are non-monotone.
The study ladder (`ssim13.py:36`) gives 6, 10 and 16 Mb/s the same 1920x1080. So on R14's input P.1203 measures stalls,
low rungs and recency only; the ML's main lever (more time at 10/16 Mb/s) is invisible or slightly penalised. This is
independent of any ABR outcome and is the defensible reason to remove P.1203 from the primary family.
Recommendation: state this in PREREG_R14 D7 as the reason; keep SSIM dB (monotone over the rungs except 4 segments at
rungs 1/2) as the primary quality guard.

### F-metrics-2: the R14 tooling still tests the registered 4K input - still_true, MEDIUM
Evidence: `realplayer14/play.py:45-49` `_real_metrics` returns `metrics4(s)` + `session_ssim(s)` -> `p1203` is
`extra_metrics.p1203_input` (4K); `claim14.py:48` SUPERIOR contains `"p1203"`, `:53` HIGHER `"p1203"`; `grep p1203_14|
p1203_variants` outside from_findings14/test -> only `exp_from_findings.py:165-181` (simulator dev) and PREREG_R14 D7.
So PREREG_R14 D7 ("1080p display, study ladder ... the 4K input as a sensitivity") is not wired into the browser rows or
the claim.
Recommendation: whatever D7 decides, play.py must store `p1203_variants` per real and sim session (or claim14 recompute
them from the logged player logs) and claim14/prereg14_check must name the key; add a check that the tested key is the
registered one.

### F-metrics-3: D7's named evidence is absent; the input choice is now outcome-informed - needs_registration, MEDIUM
Evidence: PREREG_R14.md:26 cites "the full-pool browser pilot on RP9-week windows (realplayer13/pilot13.py --windows
step10, committed rows)"; `git ls-files | grep -i pilot | grep -i 'jsonl|rows'` lists no realplayer13 pilot rows (only
abr_v2 pilot10 summaries and r14 comparator-hardening simulator rows). D1 (simulator) is the only evidence, and it already
shows which input makes the ML win.
Recommendation: PREREG_R14 must say the P.1203 decision was taken after D1 (rp9, burned), cite the validity argument
(F-metrics-1) as the reason, and fix the D7 evidence column to what exists.

### F-metrics-4: P.1203 recency makes the artificial window end decisive - needs_registration, LOW
Evidence (first.py, p1203_14): `7x49 4.5947`, one rung-0 segment first `0+7x48 4.4993`, in the middle
`7x24+0+7x24 4.4505`, last `7x48+0 4.1629` (-0.43 MOS for 4 s at the window end). Windows end at 49 segments by design.
A 1 s stall costs `4.5947 -> 4.2154`, a 3 s stall `4.1783`; startup 0.5 -> 2.0 s costs 0.01.
Recommendation: disclose that P.1203 treats the window cut as the session end; one more reason for secondary status.

### F-metrics-5: P.1203 repo tests do not run on this checkout - still_true, LOW
Evidence: `from_findings14.py:45` `MAIN = Path("/home/user/fc-abr")` (`ls -d /home/user/fc-abr` -> No such file);
`pytest -q test_from_findings14.py -k p1203` -> `FAILED test_repo_p1203 - ModuleNotFoundError` (also with
FINDINGS_REPO set: the test calls `ff.use_repo()` with the default). The "parity exact" claim of fix_from_findings.md:206
is therefore not reproducible as committed; I reproduced parity separately (`max|diff| 0`).
Recommendation: default `MAIN` to the file's own checkout (Path(__file__).parents[2]) or honour FINDINGS_REPO in use_repo.

### F-metrics-6: two different QoE_hd utility tables - still_true, LOW
Evidence: `metrics3.py:12` `HD_Q = (1,1,2,3,12,15,20,20)` (10 Mb/s -> 20) vs `extra_metrics.py:44` `_HD_UTIL ...
10000: 18.0` used by `hd_qoe` (`:182`). qoe_hd is not an R14 primary test (`claim14.py:48`).
Recommendation: report only metrics3 `qoe_hd` and say so; never quote `hd_qoe`.

---

## Checked and sound
- p1203_variants["p1203_reg"] equals the registered score (6 random sessions, max|diff| 0).
- R14 input has no rung above 1080p (inside P.1203's validated range), unlike the 4K input.
- Linear QoE / stall metrics definitions in metrics3.py:16-48 read; not re-derived on rows (the Opus identity check stands, not re-run).

## Not verified
- Why exactly the ML loses p1203_14 to BBA on stall-free windows (-0.097) despite +0.55 Mb/s: rows carry no per-segment
  rungs; first/last-segment or rung-5-vs-6/7 effects (F-metrics-1, -4) are plausible but not measured on D1 sessions.
- The served-media bitrate overhead 2.4-17.2% (tiebreak_metrics-4) - not recomputed.
- P.1203 on worker machines and browser rows; any realplayer14 run.
- D3/D4 results (other machine).
- Bootstrap CIs for the P.1203 variants (I used means only; p values quoted are from score.txt).

## Decision proposals for PREREG_R14
1. P.1203 leaves the primary superiority family (claim14 SUPERIOR drops "p1203"). Primary set: linear QoE, rebuffer time,
   rebuffer ratio, stall count, longest stall, stalled share (superiority); startup, bitrate, mean SSIM dB 49-segment
   (non-inferiority, margins as R13). Evidence: F-metrics-1 (ceiling, non-monotone 6 > 10 = 16 Mb/s, outcome-independent),
   metrics-1 (the input alone flips the BBA sign: +0.038 vs -0.076).
2. P.1203 secondary, reported with CI under both inputs regardless of sign: p1203_14 (1920x1080, ssim13.RES ladder, video
   only, audio MOS 5 named) as the main secondary, p1203_reg (4K) and an AAC-128 variant as sensitivities. No pass/fail.
3. Rejected alternatives, stated in the prereg: (a) p1203_14 superiority - certain loss vs BBA on dev (-0.076, p 1.000)
   from a metric that cannot see the top rungs; (b) 4K input primary - out of validated range, assumption-driven;
   (c) non-inferiority on p1203_14 - only with a margin not tuned on D1 (D1's worst deficit is -0.076 vs a1_bba); if the
   owner keeps P.1203 primary this is the only defensible form, margin fixed from a validity argument (e.g. 0.1 MOS) and
   disclosed as chosen after D1.
4. Disclosure in section 7: P.1203 declared h264 30 fps for VP9 29.97 fps, nominal rung bitrates (metrics-4); window cut
   treated as session end (F-metrics-4); the decision timeline (after D1).
5. Wiring before lock: play.py stores p1203_variants for real and sim sessions; claim14/prereg14_check assert the tested
   P.1203 key; fix from_findings14 MAIN so the parity test runs (F-metrics-2, F-metrics-5).
6. SSIM provenance file with sha256 of clips/encodes before the R14 lock (metrics-3).
