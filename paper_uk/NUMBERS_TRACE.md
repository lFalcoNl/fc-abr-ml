# NUMBERS_TRACE (new): every number in paper_uk/src/article_src.md, fills.json and make_tables_v2.py tables

Sources (all R19, closed round): `paper_uk/figures/data/*.json` (byte copies of `lf/claude/r19-results` d95e2a76, sha256 in PROVENANCE.json),
`paper_uk/src/DESCRIPTIVE_R19.md` (+ `descriptive_r19.json`), `/home/user/main-wt/pipeline/r19/AUDIT_R19_RESULT.md` (AUD),
`/home/user/main-wt/DECISIONS.md` (DEC, pre-R19 history only), `pipeline/r15/AUDIT_RELEASES_R9_R14.md` (REL),
frozen kit `lf/claude/r19-kit` (`pipeline/r19/freeze/r19n/*`, `fcabr/*`, `realplayer/harness.py`) for design constants.
Abbreviations: GML = gate_ml.json `gate`; BM = GML.analysis.secondary.metrics; NM = GML.analysis.natural_mix.metrics;
VER = r19_verdict.json `arms.ml`; CS = CONF19_SIM.json; SM = gate_r19n.json analysis.secondary.metrics;
pct(m,c) = 100·BM[m].ml_advantage[c].mean / |BM[m].arms[c].mean|.

Result: 0 numeric value mismatches against the data. 4 issues: (1) natural-mix % uses the wrong base in the abstract and conclusions (text and EN abstract);
(2) line 220 says the CI "майже торкається" zero, but it contains zero, and calls the cell "час зупинок" (it is частка зупинок);
(3) Table 2 arithmetic "10 місяців × 300 + 300" reads as 3300; (4) formula (8) defines z but the text explains "$h$".
Style hits (rule violations, not numbers): "99-й перцентиль" in fills LAT, "(90-й і 99-й перцентилі)" at l.174, "z-оцінкою" at l.180.

## A. "89 із 92" (l.270, l.313) – resolved

| Item | Source | Computed | Status |
|---|---|---|---|
| 92 = pairs (metric, comparator) | `fig_results.scatter_cells()`: 23 metrics in BM (= SM) × 4 comparators, none skipped (no zero comparator mean) | 92 | OK |
| 89 = pairs where sign(pct browser) = sign(pct sim), (x>0) test | same, GML + gate_r19n.json | 89 | OK |
| 3 disagreements | startup_time_s vs RobustMPC (+10,0 % browser, 0,0 sim), startup_time_s vs Fugu (+11,5 %, 0,0), vmaf_p5 vs Fugu (+1,08 %, −0,50 %) | – | 2 of 3 are sim differences exactly 0 (the browser start-up artefact of the Puffer adapters), 1 is a real sign flip |

Verdict: the count is correct for R19 and fully reproducible. The text does not say what is counted, and it hides that 2 of the 3 disagreements are an exact zero in the simulator. Proposed edit: say "23 показники × 4 алгоритми" and name the 3 disagreements (see edits). No number change.

## B. Abstract (l.15) and ABSTRACT_EN (fills)

| Number | Sentence (short) | Source / field | Computed | Status |
|---|---|---|---|---|
| 0,5; 0,3; 0,2 / P05 P20 P50 | scenario weights | r19-kit fcabr risk.py combine; AUD N1; variant_config weights (0.2,0.3,0.5) for the ramp | 0.5/0.3/0.2 (ramp 0.2/0.3/0.5) | OK |
| 4.7.4 | dash.js | DESCRIPTIVE §7 log meta | 4.7.4 | OK |
| 6000 вікнах | | VER.n_windows | 6000 | OK |
| 10 місяців 2025–2026 | | VER.per_month keys | 10 (2025-02 … 2026-09) | OK |
| 30 000 сеансів | | 6000 × 5 arms (29 965 logs + 35 timeouts) | 30000 | OK |
| 10 первинними | | VER.primary_all_rejected, GML.primary_passed/of | 10/10 | OK |
| 8,24 | min margin | VER.min_z | 8.2441 | OK |
| 2,81 | threshold | VER.bar.primaries.zbar | 2.81 | OK |
| 12 перевірок | NI | VER.ni.cells, all_noninferior_holm | 12, True | OK |
| 11,42 / 4 | sim | CS.arms.r19n.min_z / bar zbar | 11.4225 / 4 | OK |
| 7,5; 9,5; 17,1; 12,3 % | QoE | pct(yin_qoe_bitrate) | 7.54; 9.53; 17.05; 12.28 | OK |
| 2,82; 4,03; 2,60; 0,64 | VMAF | BM.vmaf_mean.ml_advantage | 2.8215; 4.0257; 2.6040; 0.6445 | OK |
| 55–70 % | switches | pct(switch_count) | 55.28–69.58 | OK |
| 36 / 71 / 85 % | stall count vs Thr/RMPC/Fugu | pct(stall_count) | 35.75 / 70.76 / 85.30 | OK |
| 50 % / 4 % | slow share | strata_counts 3000/3000; provenance.natural_slow_share | 0.5 / 0.04015 | OK |
| 1,0–1,6 % | natural-mix QoE gain vs Thr, BOLA | NM.yin.mean / BM arms mean (50/50 sample) | 0.97; 1.59 | **MISMATCH (base)**: as a natural-mix relative gain the base must be the natural-mix mean (natural_mix_arms.json natural_mean 5478.6 / 5457.1): 0.65; 1.05, i.e. **0,7–1,1 %** |
| 0,3–0,5 бала VMAF | | NM.vmaf_mean.mean | 0.306; 0.513 | OK |
| 0,07 с | start-up vs Thr, BOLA | VER.ni.cells startup advantage | −0.0677; −0.0658 | OK |
| 1,18 с | p99 start-up vs Thr | GML.analysis.secondary.tails.startup_time_s_p99.ml_advantage.dashjs_throughput | −1.177 | OK |
| 0,8 % | bytes vs BOLA | pct(total_bytes, bola) | −0.78 | OK |
| 0,5 % | delivered bitrate vs Fugu | pct(delivered_bitrate_kbps, fugu) | −0.47 | OK |

## C. Body text

| Line | Number | Source / field | Computed | Status |
|---|---|---|---|---|
| 55 | +0,7 % QoE, +0,06 VMAF vs R15 (sim) | CS.paired.pooled.metrics yin 29.12 / gate_r15 ml mean 4067.6; vmaf_mean 0.0605 | 0.716 %; 0.061 | OK |
| 61 | {{LAT}} 24 мс, 74 мс, 356 844 | DESCRIPTIVE §5 | p50 24.0, p99 73.7, n 356844 | OK (style: "99-й перцентиль" in fills LAT) |
| 73 | τ = 2 с, 8 щаблів, 145–6000 | harness/media (Table 2), DESCRIPTIVE | – | OK (design) |
| 79 | 28 ознак, 28–256–256–180, 15 квантилів, 12 горизонтів 1–48 с | fcabr/forecaster.py TAUS (15 levels); REL R9 "15 taus, horizons 1–48 s"; 15×12 = 180 | 15; 180 | OK (28 and 256 from code, not re-read) |
| 85 | 12 і 30 с; 0,36 с; 6 сегментів; 2 щаблі | fcabr/player_model.py ("0.36 s, measured in the browser") | 0.36 | OK (design) |
| 89 | μ = 40; κ = 9,7 | REL R14 "J = VMAF − 40·stall"; base config `swk9.7` | 40; 9.7 | OK |
| 97–99 | 1,5; 3; 6000; R_max 5902; 2 ≤ k ≤ 8; weights (0,2;0,3;0,5); first-switch penalty 0 | freeze/r19n/variant_config.json fast_factor 1.5, cap_factor 3.0, k_max 8, weights, multiplier 0.0; startup_capacity_k2.py guard 6000 kbit/s; DESCRIPTIVE §1 top rung 5902.2 | all match | OK |
| 99 | R19g–R19m | DEC 1396 (14 labels R19a–R19n) | – | OK |
| 115 | R=8, S=3, H=7, D≤5; ~120 тис. параметрів | 28·256+256+256·256+256+256·180+180 = 119 476 | ≈120k | OK |
| 129 | 4 паралельні сеанси; 20 с прогріву | DESCRIPTIVE §7 (lane 0–3); r19-kit realplayer/harness.py WARMUP_S = 20 | 4; 20 | OK |
| 135 | Chrome for Testing 141.0.7390.37 | DESCRIPTIVE §7 env block | same | OK |
| 136–139 | buffer 12/30 с; drop-tail 0,5 с; half median RTT; 100 с | AUD EV5 (harness.py L106) | – | OK |
| 140 | PyTorch 2.14.1 ({{TORCH}}) | DESCRIPTIVE §7 torch_version 2.14.1+cu130 | 2.14.1 | OK |
| 141 | 26–27 % ({{HW}}) | DESCRIPTIVE §7 cpu_busy 0.260–0.267 | 26.0–26.7 | OK |
| 143 | 6000 = 3000 + 3000; 5139; 30 000 | VER, strata_counts | OK | OK values; **expression "10 місяців × 300 + 300" reads as 3300 – MISMATCH (arithmetic form)**, should be "10 місяців × (300 + 300)" |
| 144 | 10 гіпотез; 2,81; 4 | VER.bar, CS bar | – | OK |
| 145 | 12 перевірок; 0,25 с; 0,05; 1,0 | VER.ni.cells margin | 0.25; 0.05; 1.0 | OK |
| 146 | B = 10 000; сід 19050 | r19_verdict.verdict.B / seed | 10000; 19050 | OK |
| 148 | 4c6f982e…; 19fbb188…; 578522f8… | VER.identity.tree_sha256; GML.analysis.analysis_sha256; CS.r19_bar_sha256 | match | OK |
| 152 | 2021-07…2022-01; 4000 вікон 2022–2024 (R18); 2025-01…2026-10 pool; сід 19; 300+300; 50 % vs 4,0 % | AUD L1 (training months, written record); DEC R18 4000 windows; per_month keys within pool; natural_slow_share 0.04015 | – | OK |
| 160 | λ = 1; μ_r = μ_s = 3000 | qoe_decomposition.json method "lambda 1, mu 3000, mu_s 3000" | same | OK |
| 168 | vmaf_v0.6.1 | AUD EV3–EV10 list | – | OK |
| 172 | P.1203 режим 0, O.46, 1–5 | AUD (P.1203 mode 0) | – | OK |
| 174 | 10 % / 1 %; 90-й і 99-й | GML tails p90/p99 | – | OK (style: drop "(90-й і 99-й перцентилі)") |
| 176–180 | B = 10 000; 6000 вікон / 5139 записів; 10 тестів | VER | – | OK; **formula (8) uses z, text defines "$h$" – symbol MISMATCH**; "z-оцінкою" (style) |
| 184 | 0,25 с; 0,05; 1,0; 12 перевірок | VER.ni.cells | – | OK |
| 201 | 2026-11-08; 238 файлів; 10 гіпотез; 2 виключені клітинки; 2,81 / 4; 12 | DEC 1253–1254 (FREEZE_MANIFEST 238 files); VER.excluded_cells_descriptive (2) | – | OK |
| 207 | {{DISCLOSE_RUN2}}: 119 вікон (2,0 %; 595 сеансів); 35 тайм-аутів (3, 2, 30); 4 вади; 3 спроби | AUD M4/RB1 (119, 595 = 119·5); VER.accounting.failure_causes_per_arm; provenance.classes.ARM 35; AUD C2 (three re-arms, four post-freeze kit commits) | 119/6000 = 1.98 % | OK |
| 211 | 10; 8,24; 35,5–75,3; 11,42; 1,00 і 0,85 | VER.primary_z (min 8.244, others 35.53–75.33); CS min_z; VER.p2_achieved_power 0.99999 / 0.8465 | – | OK |
| 213 | 6000 / 5139 | VER | – | OK |
| 220 | 7,5/9,5/17,1/12,3 %; 2,82/4,03/2,60; 0,64; 22,99; 4,15 vs 9,29–13,65 | pct(yin); BM.vmaf_mean; VER.excluded_cells_descriptive fugu vmaf z 22.992; BM.switch_count arms | 4.153 vs 9.286–13.650 | OK |
| 220 | "інтервал … «час зупинок проти BOLA» майже торкається його" | VER.excluded_cells_descriptive dashjs_bola rebuffer_ratio ci95 [−0.0000039; 0.000873], z 1.99 | CI contains 0 | **MISMATCH (wording)**: the cell is частка зупинок, and its CI contains zero (as l.239 and Table 6 say) |
| 224 | +0,066; −0,05; +0,042; 0,94; 0,068; 0,066; 0,25; +0,141; +0,165; 0,000 | VER.ni.cells; VER.ni_stall_vs_bola_power effect_+0.042 0.9417; CS ni startup 0.0 | – | OK |
| 224 | {{K1LAT}} 170 і 205 мс | DESCRIPTIVE §6 k=1 p50 170.1 / 204.8 | – | OK |
| 231 | 5514 / 5479 / 5457; 0,04 / 0,10 / 0,08 | natural_mix_arms.json natural_mean | 5514.4 / 5478.6 / 5457.1; 0.045 / 0.100 / 0.081 | OK |
| 231 | 35,8 і 57,3 од. | NM.yin.mean | 35.77; 57.33 | OK |
| 231 | "близько 1,0 і 1,6 % від їхнього середнього у вибірці" | 35.77/3681.6; 57.33/3614.8 | 0.97; 1.59 | arithmetic OK, but the wrong base for a natural-mix gain (on the natural-mix means: 0.65; 1.05). Proposed: 0,7 і 1,1 % |
| 231 | 0,31 і 0,51 | NM.vmaf_mean | 0.306; 0.513 | OK ("поріг помітності" has no source – see unresolved) |
| 231 | 309 і 168; 0,16 і 0,36 | NM.yin, NM.stall_count | 309.2; 167.5; 0.159; 0.360 | OK |
| 231 | −0,35 [−0,43; −0,27]; 1,0 | NM.vmaf_p5.fugu | −0.346 [−0.426; −0.265] | OK |
| 231 | normal median capacity "у багато разів" | AUD M3: normal median capacity 70.7 Mbit/s vs 6 Mbit/s top rung | ×11.8 | OK |
| 233 | 4 %; 6000 | natural_slow_share | – | OK |
| 235 | 3000; 2268 vs 1401–1728; 1,02 vs 1,22–6,85 | natural_mix_arms slow_mean | 2268.3; 1400.7–1727.7; 1.022; 1.218–6.849 | OK |
| 235 | 5650 vs 5636 / 5618; 0,004 vs 0,03–0,14 | natural_mix_arms normal_mean | 5650.2; 5635.5; 5617.9; 0.0040; 0.034–0.135 | OK |
| 235 | sign in both strata and in each of 10 months | VER.per_stratum (20 cells), VER.per_month (100 cells) | all mean_advantage > 0 | OK |
| 239 | 1,99; 20 кбіт/с, 0,5 %; 0,52 МБ, 0,8 % | excluded cell z 1.9917; BM delivered fugu −19.75 (−0.47 %); total_bytes bola −515 413 B (−0.78 %) | – | OK |
| 246 | 41 і 58 %; 55 і 42 %; 5 і 1 %; ~1/5; Fugu half/half | qoe_decomposition.json pooled advantage: Thr 115.1/156.7/13.3 of 282.4; BOLA 203.0/146.1/3.3 of 349.6; RMPC stalls 119.4/579.9; Fugu bitrate −40.7, switch 235.3, stalls 232.6 | 40.8/55.5/4.7; 58.1/41.8/1.0; 20.6 % | OK |
| 253 | 14 % vs 29 / 29 / 44 / 46 % | session_shares any_stall | 13.66; 29.30; 29.33; 44.25; 46.35 | OK |
| 253 | 5,0 vs 9,3; 6,5; 34; 43 % | stall_over_2s | 5.00; 9.30; 6.48; 34.31; 42.66 | OK |
| 253 | 1,1 vs 1,0 і 0,7 % | stall_over_10s | 1.07; 1.03; 0.67 | OK |
| 253 | 15–19 %; 1,4–1,8 % | startup_over_2s / 5s | 15.28–19.01; 1.37–1.83 | OK |
| 253 | 0,43 vs 1,26–12,10 | GML tails stall_duration_s_p90 | 0.426; 1.265–12.103 | OK |
| 253 | 3,30 [−5,32; −1,13] | tails stall_duration_s_p99 ml_advantage bola | −3.30 [−5.32; −1.13] | OK |
| 253 | 1,18 (Holm) і 1,10 (only uncorrected) | GML.analysis.gate.uncorrected_005: startup p99 Thr p_holm 0.041 reject; BOLA p_holm 0.076 not rejected | – | OK |
| 262 | 23 показників; 80; 6 порушень (list); sim 2 | BM 23 metrics; analysis14_gate_crosscheck family 80, 6 violations (startup Thr, BOLA; bytes BOLA; p90 startup Thr, BOLA; p99 startup Thr); CS r19n analysis14_crosscheck 2 (startup Thr, BOLA) | – | OK |
| 266 | 3000; 2,8 vs 2,2–2,4; 0,9 / 1,1 / 1,4 / 3,2 / 6,0; Fugu 2,9 | avg_timelines.json slow: mean bitrate t ≥ 20 s; cum_stalls at t = 100 | 2.79; 2.19 (BOLA), 2.29 (RMPC), 2.38 (Thr); 0.87 / 1.08 / 1.41 / 3.16 / 5.99; Fugu 2.87 | OK |
| 270 | 89 із 92 | see §A | 89/92 | OK (wording edit proposed) |
| 270 | −0,026 і −0,068 с | SM / BM startup_time_s ml_advantage Thr | −0.0264; −0.0677 | OK |
| 270 | 27 і 55 % | pct(switch_count, Thr) sim / browser | 27.12; 55.28 | OK |
| 270 | −0,43 і +0,90 | CS ni vmaf_p5 fugu advantage; VER ni | −0.429; +0.900 | OK |
| 272 | {{C1}}: 5995/5997; 45,7 (6,9; 84,4); 48,8 (9,8; 87,8); 5520/5997; ~1 рішення | DESCRIPTIVE §1: replay 5995/5997; fired 2740/5997, 208/2997, 2532/3000; sim 2928/6000, 295/3000, 2633/3000; both 2595 + neither 2925 = 5520; lever 0.98 decisions | – | OK |
| 274 | 29,1 [27,2; 31,1] (0,7 %); 0,061; 0,20; 0,22; 11,00 | CS.paired.pooled.metrics; CS.arms.r15.min_z 10.997; R15 sim_bar_pass True; AUD M1 (R15 NI met on R18 data) | – | OK |
| 276 | 8,24; 5969 / 9,83; 5881 / 8,27; 8,11–8,28 | VER.sensitivities.symmetric (8.244), complete_case (5969, 9.832); AUD §1 row 1 (5881, 8.27; 5 seeds 8.11–8.28) | – | OK |
| 281 | 6000 кбіт/с; 100 с | design | – | OK |
| 283 | 11 і 27 сегменти на 4500 «у кожному сеансі» | timelines.json normal (4320) and drop (5220): RobustMPC and Fugu take segments 11 and 27 at rung index 6 (4500) | seen in the 2 example sessions only | **UNTRACED** for "у кожному сеансі" (no committed aggregate) – see unresolved |
| 283 | 7,2 % і 9,4 % (SSIM objective) | pct(puffer_objective) RMPC / Fugu | 7.19; 9.43 | OK |
| 283 | {{FUGU_CAVEAT}} 15 с; 2022; 30 тайм-аутів all slow | AUD F4 | – | OK |
| 284 | {{FS}} 1,1 / 8,8 / 11,2 / 13,8 / 6,6; 4–18 % | DESCRIPTIVE §4: 1.12 / 8.76 / 11.22 / 13.75 / 6.64; 4.3–18.4 % | – | OK |
| 296–304 | Table 9: R11c 48/48 (4000 вікон, 6 алгоритмів); R13 58/60; R14 3,67 / 4; R15 7,93, 297 вікон, 0,33; R16 4 варіанти, 0,2 VMAF; R18 6,22 і 7,13, 0,04–0,07 с; R19a–m 0,12 VMAF; R19n 10/10, 12/12, 6000 | REL (48/48, 58/60); DEC 367 (3.67), 418 (7.93), 972 (0.33, N = 297), 956/976 (6.22, 7.13; R15 slower 0.070 browser, 0.040 sim), 1018 (−0.120), 584 (ΔVMAF −0.208) | – | OK (pre-R19 history; "4000 вікон, 6 перенесених алгоритмів" for R11c and R17 row not re-traced) |
| 306 | ~4 бали VMAF; 1 із 40; 12 із 40 | DEC 1051, 1174, 1193/1203 | – | OK |
| 308 | 0,07 с; 80; 12; 0,25 / 0,05 / 1,0; 14 позначень, 13 запущено; 0,5 VMAF | DEC 972, 1396, 1107 | – | OK |
| 313 | 6000; 30 000; 89 із 92 | as above | – | OK (wording) |
| 315 | 8,24 / 2,81; 11,42 / 4; 7,5–17,1 %; 0,64–4,03; 55–70 %; 36–85 %; 1,18; 3,30; 0,8 %; 0,5 % | as in §B | – | OK |
| 315 | 1,0–1,6 % QoE (natural mix) | as in §B | 0.65; 1.05 | **MISMATCH (base)** – 0,7–1,1 % |
| 316 | 0,07 с | DEC R18 | – | OK |

## D. Tables generated by make_tables_v2.py (all cells produced from data, no hand-typed numbers)

`python3 make_tables_v2.py --print` reproduced; every cell is a direct read of the file and field below, so the generated tables match the data by construction.

| Table | Cells | Source fields | Status |
|---|---|---|---|
| T3 (табл. 4) | ml_mean, comparator_mean, advantage [ci95], browser z, sim z, natural-mix mean [ci95] | GML.analysis.primary[*]; CS.arms.r19n.z; NM | OK (spot: P2 8,24 / 11,42; P9 sim 14,87 = CS z fugu:yin) |
| T4 (табл. 5) | margin, advantage, lower95 (browser, sim), natural-mix | VER.ni.cells; CS.arms.r19n.ni.cells; NM | OK |
| T5 (табл. 6) | R19n mean, best comparator mean, advantage [ci95] 50/50 and natural-mix, status | BM, NM, VER primary/NI sets | OK (status labels consistent with protocol: no superiority claimed for stalls vs BOLA, startup "гірше") |
| T6 (табл. 8) | tail values p90 / p99 / max and the differences vs Thr, BOLA | GML.analysis.secondary.tails | OK (imputed n = 6000; DESCRIPTIVE §3 finished-only values differ slightly, e.g. startup p99 6,72 vs 6,64; this is expected) |
| T7 (табл. 7) | bitrate / switching / stalls / startup / total | qoe_decomposition.json strata.*.advantage (complete case 5969 / 2969 / 3000) | OK |
| T1, T2, T9 | hand-written | see §C | OK except the T2 arithmetic expression |
