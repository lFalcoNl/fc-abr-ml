# Number sources for `Makohon_ABR_R15_UA.docx`

## Names used in the paper vs internal project names

| Paper (Ukrainian) | Internal name |
|---|---|
| FC-ABR v15 | R15 = N3c-B3, fcabr config `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`, tree b92fedba |
| модифікації v16, v17 | R16, R17 |
| повторна перевірка | R18 |
| версії v9–v14 | R9 (final9), R10 (r10b), R11 (r11c), R13, R14 |
| вибірка розробки | SEL (1200) |
| підтверджувальна вибірка | CONF (600) |
| калібрувальна вибірка | calib300 |
| незалежна вибірка | reserve_fresh (look 1) |
| дві резервні вибірки | holdout500, stageB500 (never unsealed) |
| додаткова умова | analysis14 gate (secondary_ok over 80 cells) |
| варіанти v16 (табл. 10) | C1a (margin 0.3), C2a (19 ms), C1b (margin 0.6), C4 (refill m=0.2) |
| виправлення А / Б | R18 screen candidate A (brcal) / B (F1 buffer floor) |
| повторна перевірка (табл. 12, 13, рис. 8) | R18 (browser + simulator CONF on the same 4,000 windows) |


Every number in the paper, with its source. Line numbers refer to the file as committed at the commit given.
`main` means this branch's base (84d4142, the same content as `main` for these files).
Decimal points in the sources become decimal commas in the Ukrainian text. Rounding is noted where applied.

Short names used below:

| Short name | File | Commit |
|---|---|---|
| CONF | `pipeline/r14/w3/gate14/results/R15_CONF/GATE.md` (branch claude/r14-w3) | fe99d8db (content of 5fe91af5) |
| RF | `realdash14/results/stage/reserve_fresh/GATE.md` (published look report only; rows not opened) | dce73439 |
| CAL | `realdash14/results/calib_r15/analysis.md` (branch claude/r14-w1) | dff65713 |
| SIM18 | `pipeline/r14/w3/r18s/SIMGATE18.md` (branch claude/r18-simgate) | 542ab1d6 |
| SEL16 | `pipeline/r14/w3/r16/SEL_REPORT16.md` (branch claude/r14-w3) | c960ee6c |
| CFG | `pipeline/r14/fcabr/fcabr/configs/srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch.json` and `pipeline/r14/fcabr/fcabr/forecaster.py`, `planner.py`, `README.md` (branch claude/r14-w6) | abca5fd7 |
| DEC | `DECISIONS.md` | main |
| R15R | `pipeline/r15/R15_RESULT.md` | main |
| R16R | `pipeline/r16/R16_RESULT.md` | main |
| R17R | `pipeline/r17/R17_RESULT.md` | main |
| AUD15 | `pipeline/r15/AUDIT_R15_MOST_ADVANCED.md` | main |
| AUDR | `pipeline/r15/AUDIT_RELEASES_R9_R14.md` | main |
| FR26 | `pipeline/FINAL_REPORT_2026.md` | main |
| R14R | `pipeline/r14/R14_RESULT.md` | main |
| PRE14 | `pipeline/r14/w4/PREREG_R14_REALWORLD.md` | main |
| PRE18 | `pipeline/r18/R18_PREREG.md` | main |
| POL18 | `pipeline/r18/R18_CANDIDATE_POLICY.md` | main |

## Abstract / анотація and conclusions

| Number in paper | Source |
|---|---|
| K = 76 | CFG json `player.n_segments` 76; R15R:3 |
| 10 primaries, 80 secondaries, Holm | DEC:332-333 (14:10Z); CONF:5, :130 |
| CONF 600 windows, 10/10, min z 7,93, 0/80 | DEC:417-418; CONF:3,5 |
| rebuffer 0,0020 vs 0,0042–0,0351 | CONF:100 (0.001967; BOLA 0.00421 … Fugu 0.03507), rounded |
| switches 4,33 vs 5,95–12,72 | CONF:107 |
| VMAF 94,06 vs 94,06 (Fugu) | CONF:101, :68 |
| browser 297 windows, 9/10, z 6,92–16,10, z 0,33 | RF:3,7-20; DEC:446-448; R15R:7,18 |
| R18 4000 windows, z ≥ 2,81 | PRE18:38-39, :53 |
| QoE 4125 vs 3570–3819 (conclusion 1) | CONF:99 |
| browser z 10,53 and 11,52 (conclusion 2) | RF:16,19 |
| ×1,5 browser/sim stalls; z 0,33–3,14 (conclusion 3) | DEC:430 (r_ml 1.49), DEC:431 (z −3.14 = ML better), RF:11 |

## Method

| Number | Source |
|---|---|
| tree b92fedba…, N3c-B3 | R15R:3; DEC:408-410 |
| 2 hidden ReLU layers; 8 past downloads; level = median of last 8; 7 session statistics | CFG forecaster.py:3-6, :35-36 |
| 15 τ from 0,01 to 0,99 | CFG forecaster.py:34 |
| 12 horizons | DEC:674 ("Same 15 taus × 12 horizons", candidate A) |
| PIT level map, terciles, `level_bins` | CFG forecaster.py:8-14; CFG json `forecast.calibration_mode` |
| R15-0 training data 2021-07..12 and 2022-01-15..31; SEL/CONF recordings removed | DEC:363; DEC:308-311 (clean pool) |
| quantiles P05/P20/P50, weights 0,5/0,3/0,2 | CFG json `risk.quantiles`, `risk.weights` |
| buffer targets 12 s and 30 s, dead time 0,36 s | CFG json `player.buffer_target_s`, `top_buffer_target_s`, `quality_change_s` |
| horizon 6, jump 2, beam 1 | CFG json `planner.horizon`, `jump`, `beam`; planner.py:4-6 |
| J terms: stall price 40, terminal 2·min(b, 20) | CFG json `objective.stall_price` 40, `terminal_value_per_s` 2, `terminal_cap_s` 20; AUDR:14 |
| κ = 9,7 per dB, also in rollout | CFG json `planner.switch_cost_per_db`, `switch_cost_in_rollout`; CFG README (N3c/N8) |
| p_r = 0,000529, p_t = 0,000126 | CFG json `objective.redownload_price_per_kbit`, `total_kbit_price` |
| fastSwitch per decision; never abandons | CFG json `planner.fast_switch_action`, `abandon.rule` "never" |
| latency p99 25 ms idle / 30 ms 4 lanes | DEC:410 |
| ~20 candidates screened on SEL | DEC:411; R15R:33 |
| comparator pins (dash.js 4.7.4, Puffer 7694567, bbr-20220115-1) | PRE14:77-80 |
| bridge once per segment, no re-download feedback, no abandonment | PRE14:96-97 |
| Fugu mode c (fixed TCP clock) | DEC:313-321; R14R:28 |
| slow rule: min 8-s mean < 1500 kb/s or median < 6000 kb/s; natural share ~4,7 % | PRE14:135-137 |
| 50/50 enrichment, first N/2 in hash order | PRE14:138-140 |
| Tears of Steel, 8 rungs 145–6000 kb/s, 416×174–1920×800, 2-s segments | PRE14:125-127 |
| 50 segments = 100 s, MPD 76 segments | PRE14:129-131 |
| Chrome for Testing 141.0.7390.37, buffer 12 s / 30 s, fastSwitch on, start rung 2 of 0–7 | PRE14:100-107 |
| QoE formula weights (1, 3000, 3000), nominal kbps | PRE14:163 |
| rebuffer ratio definition, VMAF model vmaf_v0.6.1 | PRE14:164-165 |
| B = 10000, seed 14050 | CONF:3, :49 |
| excluded cells (BOLA rebuffer, Fugu VMAF) | DEC:333 |
| bars: sim z ≥ 4 + gate; browser z ≥ 2,5 + gate | DEC:333, :410, :438; RF:11 |
| smoothness gate uses the switching part | DEC:381-385 |
| Table 2: SEL 1200; CONF 600; calib300 300 (200 slow); reserve_fresh 300 / 297; holdout500, stageB500 500 each; R18 4000 | R15R:13-16; DEC:429, :438; PRE18:53 |

## Simulator CONF (Tables 4–6, Fig. 1–3)

| Number | Source |
|---|---|
| Table 4 means, advantages, CIs, z (10 primaries) | CONF:53-62 (z also CONF:11-20) |
| Table 4 excluded cells (5,74; 0,00; 0,002243 …) | CONF:68-69 |
| Fig. 2 means and CIs (rebuffer ×100, VMAF, Yin/1000, switches) | CONF:99-101, :107 |
| Table 5 P.1203 | CONF:102 |
| stall count | CONF:103 |
| stall duration | CONF:104 |
| worst stall | CONF:111 |
| switches | CONF:107 |
| switch part ΔSSIM | CONF:121 |
| bitrate | CONF:106 |
| VMAF p5 | CONF:113 |
| worst segment VMAF | CONF:112 |
| redownload MB (3.574e+05 B = 0,357 MB …) | CONF:116, bytes / 10^6, rounded |
| total MB (5.401e+07 B = 54,0 MB …) | CONF:117, bytes / 10^6, rounded |
| total bytes lower by 0,7–5,2 MB | DEC:418; CONF:117 advantages 7.306e+05 … 5.229e+06 |
| startup 0,588 / 0,578; 0,0099 s | CONF:105 |
| losses vs Fugu: −154,9 [−197,8; −114,7], −1,54 [−2,129; −1,027], −0,097 dB | CONF:24-28, :106, :113, :118 |
| Table 6 per stratum | CONF:92-93 |
| normal Yin vs Thr −34,31 | CONF:92; AUD15:51 |
| Yin-weight sensitivity: 16 cells p 0,0001 | CONF:140-147 |
| fcabr identity 600/600 CONF, 4800/4800 held-out | DEC:423 |

## calib300 (Table 7, Fig. 4 right)

| Number | Source |
|---|---|
| 300 windows, 200 slow, 118 already played | DEC:429 |
| CONF overlap 28 windows (36 on CONF recordings) | DEC:488 (14:40Z correction; supersedes "67" in DEC:429 and R15R:32) |
| browser/sim slow rebuffer and ratios (R15 .0086/.0058, 1,49 [1,19; 2,47]; Thr .0130/.0095, 1,38 [1,16; 1,79]; BOLA .0097/.0084, 1,16 [0,94; 1,47]; RMPC .0473/.0408, 1,16; Fugu .0719/.0682, 1,05) | DEC:430 |
| slow ML − Thr −0,0044, z −3,14 | DEC:431 |
| Table 7 (N = 297, means) | CAL:3, :48-50, :52, :54, :56 |
| startup losses 0,1015 s and 0,0974 s, Holm-significant | CAL:85-86 |
| ~680 ms first decision | R15R:38 |

## Browser look reserve_fresh (Table 8, Fig. 1, Fig. 4 left)

| Number | Source |
|---|---|
| all 10 z | RF:9-20; DEC:447-448; R15R:18 |
| N = 297, 3 Fugu drops, 1100 s timeout, 1,0 %, 2 % rule | RF:3,5; DEC:441-444, :447 |
| advantage 0,0000 [−0,0016; +0,0021], p_holm 0,37 | DEC:448 |
| 0/80 secondary | DEC:448; R15R:16 |
| slow n = 147 means .00797/.00854/.00646/.0507/.0893; normal n = 150 ML 0, Thr .00005; ML−Thr slow −.00058 [−.0031; +.0041] | R15R:24 |
| ~100 kbps windows; < ~110 kbps | DEC:443-444 |
| audit projection 7,93 × √(500/600) × 0,27 ≈ 2,0 | AUD15:86 |
| ratio-corrected projection z ≈ 3,1 | DEC:460 |
| holdout500 / stageB500 never unsealed | DEC:449; R15R:7 |

## R16, R17 (Table 9, Fig. 5–7)

| Number | Source |
|---|---|
| Fig. 5: SEL 2-D z 7,41 | DEC:404 |
| CONF 7,93; calib300 3,14; reserve_fresh 0,33 | as above |
| R16 strict-slow z −2,91, n = 416 (plotted as +2,91: ML better) | R16R:67 |
| 0,11 s buffered at stall, starving on low rungs | R16R:19-20 |
| 84 % of excess in ~10 windows | DEC:460; R17R:27 |
| ρ 1,12 → 1,18 | R16R:24 |
| 610 windows (416 strict-slow), 4270/4270 sessions, 0 failures | R16R:39-40, :54 |
| Table 9 / Fig. 6 | R16R:49-52 |
| C1b −0,107, C4 −0,166 sim ΔVMAF kills | R16R:31, :33 |
| N_req 1444 vs cap 1200 | R16R:67, :72 |
| replay noise −0,00004 [−0,00086; +0,00089] | R16R:61 |
| arms not interleaved | R16R:78 |
| R17: +0,0099, P20 −0,0026, SD 0,0136, 100/100 sessions, 0 failures | R17R:8-10, :18 |
| per-window deltas (Fig. 7) | R17R:24 |
| 4 of 10 windows reverse sign | R17R:27 |

## Earlier releases (Table 10)

| Number | Source |
|---|---|
| R9 288/288 both looks | FR26:40; AUDR:9 |
| R10 47/48, p 0,107 | FR26:41; AUDR:10 |
| R11 RP10 48/48, 4000 windows | FR26:42, :73; AUDR:11 |
| R13 360/360 sim, RP13 58/60 | AUDR:13 |
| R14 10/10 on SEL, no gate, stopped before CONF | R14R:1-7 |
| margins shrank: R9 +0,049 → +0,013; R13 P.1203 +0,035 → +0,003 | AUDR:33 |
| R10 → R11 only browser FAIL → PASS via observe-only tuning | AUDR:20 |
| SEL (final profile, descriptive): R15 vs R14 pick f100 VMAF +0,408, Yin +79,0, Thr-rebuffer z 4,81 → 9,40; vs base j2 +0,446 / +88,3 | SEL16:9, :15, :16 (signs flipped: table is cell − R15) |
| at freeze: VMAF +0,45, Yin +86 vs R14 | DEC:410 |

## R18 (planned / running)

| Number | Source |
|---|---|
| second registered look; first stays FAILED | DEC:648-655; PRE18:9-14 |
| 10 months list, 400 per month, 4000 = 2000 + 2000, seed 18 | PRE18:51-56, :64 |
| 20 000 sessions, interleaved | PRE18:75-77 |
| bar z ≥ 2,81 = 0,05/(10 × 2); sim z ≥ 4 | PRE18:38-43 |
| fallback claim wording | PRE18:45-47 |
| P2 power: ≈ 1690 slow windows; fresh estimate −0,00058 | PRE18:59-62 |
| ≤ 2 off-by-default fixes, do-no-harm screen | DEC:657-662; POL18:14-21 |
| candidate A: 300 windows / 17 008 decisions | DEC:704 |
| candidate B (F1) sim gate: ΔVMAF −0,017, ΔYin +0,65, slow Δrebuffer −0,00022, min Δz −0,03, Thr-rebuffer z 9,84 vs 9,40 | SIM18:5, :13; DEC:716-720 |
| R15 descriptive sixth arm in every R18 sim run | DEC:724-727 |
| Fugu VMAF: κ 4,85 gives +0,275 VMAF at ~1/3 of the Thr rebuffer margin | AUD15:45-48 |

No R18 confirmation number appears in the paper; all are placeholders `[R18: …]`.

## Added in the professional rewrite (environment, verification, formulas, novelty)

| Number / fact | Source |
|---|---|
| Chrome for Testing 141.0.7390.37 linux64, sha256-checked | PRE14:100-101; runner_setup.sh:64 (claude/r14-w1 89103d0c, `pipeline/realdash14/runner_setup.sh`) |
| dash.js 4.7.4 unmodified, upstream-diff test | PRE14:100 |
| mahimahi commit f1346c38… built from source | runner_setup.sh:39-45 |
| TCP BBR asserted per session | runner_setup.sh:49; PRE14:326 |
| torch 2.14.1, numpy 2.5.3, scipy 1.18.1, pandas 3.0.5 | runner_setup.sh:54 |
| fcabr: Python ≥ 3.13; numpy ≥ 2.0, scipy ≥ 1.13, torch ≥ 2.4 | `pipeline/r14/fcabr/pyproject.toml`:5-6 (claude/r14-w6) |
| itu-p1203 1.11.0 | PRE14:118 |
| vmaf_v0.6.1 | PRE14:165 |
| analysis script sha 19fbb188… | CONF:3; DEC:410 |
| 4 sessions per machine; 8 lanes: +38 % stalls, +0,10 s startup | DEC:243 |
| 45 machines | DEC:438 |
| latency p99 25,3 ms idle, 29,5 ms with 4 lanes on 4 cores | CFG README:23 |
| identity 1200/1200 (dev), browser parity 0 mismatches on 3420 decisions | CFG README:22 |
| identity 600/600 and 4800/4800 | DEC:423 |
| fresh clone: FROZEN OK, lint OK, 99 passed / 22 skipped | DEC:424 |
| ruff, black, mypy --strict clean | AUD15:92 |
| per-machine self-check, replay parity DISAGREEMENTS 0 | runner_setup.sh:77-79 |
| blind rows with row_sha256 | DEC:438, :441 |
| eq. (9): z = advantage / boot_sd | CONF:9 ("Primary z (advantage / boot_sd)") |
| eq. (10): Holm, α 0,05, m 10 | CONF:49; DEC:333 |
| eq. (11): 7,93 · √(500/600) · 0,27 ≈ 2,0; ≈ 3,1 corrected | AUD15:86; DEC:460 |
| eq. (12): 0,05 / (10 · 2) = 0,0025 → z 2,81 | PRE18:39 |
| eq. (13): 1444 · ((2,81 + 1,2816)/(2,5 + 1,2816))² ≈ 1690 | PRE18:59-61 (arithmetic: 4,0916/3,7816 = 1,0820; squared 1,1707; × 1444 = 1690,5) |
| eq. (2) PIT calibration description | CFG forecaster.py:8-14 |
| eq. (3) weights and switch cost on the first rung | CFG json `risk.weights`; planner.py docstring (N3c line) |
| novelty 3: comparators fixed by the browser-faithful sim, FC-ABR not (ρ 1,12 → 1,18) | R16R:22-25; DEC:471 |
| novelty 3: factors 1,49 vs 1,05–1,38 | DEC:430 |
| novelty 4: 4 of 10 sign flips | R17R:27 |
| practical: decision ≤ 30 ms | CFG README:23 (29,5 ms p99) |

Reference [19] (Kuleshov, Fenner, Ermon, ICML 2018) is cited for PIT-based recalibration of regression models; the
implementation detail (level-binned maps) is from CFG forecaster.py.


## R18 numbers (re-test section, abstracts, conclusions)

Sources are committed files on `origin/main`, fetched 2026-11-07: `R18RES` = `pipeline/r18/R18_RESULT.md`,
`R18PRE` = `pipeline/r18/R18_PREREG.md`, `DEC` = `DECISIONS.md` (entry headers given), `R15RES` = `pipeline/r15/R15_RESULT.md`.
No R18 row files and no sealed data were read.

| Number or claim | Source |
|---|---|
| Table 12: browser advantage, 95% CI, z (10 rows); min z 6,22 | R18RES "Browser" table |
| Table 12: simulator z (26,97 … 38,55); min 7,13 | R18RES "Simulator CONF" |
| Table 12: first-look z (6,92 … 11,52; Thr rebuffer 0,33) | R15RES "reserve_fresh primary z" |
| Fig. 8 series: simulator CONF z (12,19 … 16,04) | CONF GATE.md, same values as Fig. 1 |
| Fig. 8 series: look 1 and R18 browser z | R15RES; R18RES |
| Table 13: 0,070 s (p 1,6e-05), 0,072 s (2,5e-07); simulator 0,040 s (8,8e-05) | R18RES "gate_holds = False", "Simulator CONF" |
| p90, p99 startup tails not rejected | R18RES |
| 30 ARM sessions (R15 2, RobustMPC 1, Fugu 27), HARNESS_PERSIST 0, 0 dropped | R18RES "Accounting"; DEC 2026-11-07 17:10Z |
| sensitivities min z 6,22–7,46, same gate | R18RES |
| 4,000 windows, 2,000+2,000, 20,000 sessions, 3,625 recordings, 400 per month, seed 18 | R18RES header; DEC 09:35Z |
| 10 months | DEC 09:35Z (month order) |
| frozen prereg 7 Nov 2026 | R18RES (frozen at b6f3f981, 2026-11-07T07:25:41Z) |
| 13 817 vs 28 202 excluded recordings; month-level disjointness | DEC 07:40Z |
| 348 windows re-played; 281 duplicated rows; 2-hour cap | R18RES "Disclosures"; DEC 14:57Z, 17:10Z |
| screen A: ΔVMAF −0,130, min z diff −3,92, limits −0,05 / −0,5 | DEC 22:20Z |
| screen B (F1) sim gate: −0,017, −0,00022, −0,03 | DEC 22:08Z |
| screen B (F1) browser: Δ rebuffer −0,00108; ΔVMAF −0,081 (≥ −0,05), p2,5 −0,141 (≥ −0,10); ΔYin p2,5 −22,7 (≥ −10,75); 200 windows, 600 sessions | DEC 04:20Z |
| Bonferroni 0,0025 / z 2,81 (eq. 12); simulator z ≥ 4 | R18PRE; R18RES; DEC 07:32Z |
| pooled bitrate 61,7 kbps below Fugu (descriptive) | R18RES "What may be claimed" |
| second look reverses earlier no-re-look default (owner) | R18RES "Disclosures"; R16 A12 |

| independent recompute: browser AGREE, simulator AGREE, max |dz| = 0, same two startup violations | DEC "2026-11-07 18:50Z" (main 4a739e8f) |

Not sourced, therefore not in the paper: the achieved power of P2 for R18.
