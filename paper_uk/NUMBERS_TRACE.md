# NUMBERS_TRACE: every number in the final article (stattia_fcabr_uk_final.md) and its source

Scope: `paper_uk/src/article_src.md`, `src/fills.json` and the tables written by `figures/scripts/make_tables_v2.py`
(final text: FC-ABR name; supervisor-checklist version, 20 pages). Rows are keyed by article section, not by line number.

Sources (closed confirmatory experiment only): `paper_uk/figures/data/*.json` (byte copies of the committed result files,
sha256 in PROVENANCE.json), `paper_uk/src/DESCRIPTIVE_R19.md` (+ `figures/data/descriptive_r19.json`),
`/home/user/main-wt/pipeline/r19/AUDIT_R19_RESULT.md` (AUD), `/home/user/main-wt/DECISIONS.md` (DEC, history before the
confirmatory experiment only), `pipeline/r15/AUDIT_RELEASES_R9_R14.md` (REL), the frozen kit (design constants).
Abbreviations: GML = gate_ml.json `gate`; BM = GML.analysis.secondary.metrics; NM = GML.analysis.natural_mix.metrics;
VER = r19_verdict.json `arms.ml`; CS = CONF19_SIM.json; SM = gate_r19n.json analysis.secondary.metrics;
NMA = natural_mix_arms.json; SS = session_shares.json; DESC = DESCRIPTIVE_R19.md;
pct(m,c) = 100·BM[m].ml_advantage[c].mean / |BM[m].arms[c].mean|. Comparator order: ThroughputRule, BOLA, RobustMPC, Fugu.

Result: 0 numeric mismatches against the data. The four issues of the previous trace are closed in the text
(natural-mix gain now 0,7–1,1 % on the natural-mix base; Table 2 reads «10 місяців × (300 + 300)»; formula (8) uses h;
the «частка зупинок проти BOLA» interval is said to contain zero). Re-computed in this pass with `common.py` loaders:
pct(QoE), pct(switch_count), pct(stall_count), pct(total_bytes), pct(delivered_bitrate), pct(puffer_objective), VMAF
advantages, switch means, min h (browser, simulator, previous version), the ten primary h values, NMA slow means, SS shares.

## A. «89 із 92» (results, conclusion 3)

| Item | Source | Computed | Status |
|---|---|---|---|
| 92 pairs = 23 показники × 4 алгоритми | `fig_results.scatter_cells()`: 23 metrics in BM (= SM) × 4 comparators | 92 | OK |
| 89 pairs with the same sign in browser and simulator | same, GML + gate_r19n.json | 89 | OK |
| 3 disagreements | startup vs RobustMPC, startup vs Fugu (simulator difference exactly 0), vmaf_p5 vs Fugu (−0,43 sim, +0,90 browser) | – | OK, named in the text |

## B. Abstract, ABSTRACT_EN, conclusions (same numbers)

| Number | What | Source / field | Computed | Status |
|---|---|---|---|---|
| P05, P20, P50; 0,5; 0,3; 0,2 | scenario weights | kit fcabr risk.py; AUD N1; variant_config weights | 0.5/0.3/0.2 | OK |
| 4.7.4 | dash.js | DESC §7 log meta | 4.7.4 | OK |
| 6000 вікон; 10 місяців 2025–2026 | sample | VER.n_windows; VER.per_month keys (2025-02 … 2026-09) | 6000; 10 | OK |
| 30 000 сеансів | 6000 × 5 arms | 29 965 logs + 35 timeouts | 30000 | OK |
| 10 первинних гіпотез; 12 перевірок | | VER.primary_all_rejected, GML.primary_passed/of; VER.ni.cells, all_noninferior_holm | 10/10; 12, True | OK |
| «щонайменше у 8 разів»; 8,24; 2,81 | min h, threshold (browser) | VER.min_z; VER.bar.primaries.zbar | 8.2441; 2.81 | OK |
| 11,42; 4 | min h, threshold (simulator) | CS.arms.r19n.min_z; CS bar | 11.4225; 4 | OK |
| 7,5; 9,5; 17,1; 12,3 % (7,5–17,1 %) | QoE | pct(yin_qoe_bitrate) | 7.54; 9.53; 17.05; 12.28 | OK |
| 2,82; 4,03; 2,60; 0,64 (0,64–4,03) | mean VMAF, points | BM.vmaf_mean.ml_advantage | 2.822; 4.026; 2.604; 0.645 | OK |
| 2268 проти 1728; 1612; 1401; 1547 (1401–1728) | QoE, slow networks | NMA.metrics.yin_qoe_bitrate.*.slow_mean | 2268.3; 1727.7; 1611.7; 1400.7; 1546.5 | OK |
| 13,7 % проти 29,3; 29,3; 44,2; 46,3 % (29,3–46,3) | sessions with at least one stall | SS.shares.any_stall | 13.66; 29.30; 29.33; 44.25; 46.35 | OK |
| 36; 71; 85 % | stall count vs Thr, RobustMPC, Fugu | pct(stall_count) | 35.75; 70.76; 85.30 | OK |
| 55–70 % | fewer switches | pct(switch_count) | 55.28; 57.76; 68.68; 69.58 | OK |
| 1,12 проти 6,6–13,8 | segment replacements per session | DESC §4 | 1.12 vs 6.64–13.75 | OK |
| 24 мс | typical decision time | DESC §5 p50 | 24.0 | OK |
| 0,07 с | start-up vs dash.js rules | VER.ni.cells startup advantage | −0.0677; −0.0658 | OK |
| 1,18 с | start-up, worst 1 % vs Thr | GML.analysis.secondary.tails.startup_time_s_p99.ml_advantage.dashjs_throughput | −1.177 | OK |
| 4 % / 50 % | slow share, natural / sample | provenance natural_slow_share; strata_counts 3000/3000 | 0.04015; 0.5 | OK |
| 0,7–1,1 % QoE | natural-mix gain vs Thr, BOLA | NM.yin.mean / NMA natural_mean (35.77/5478.6; 57.33/5457.1) | 0.65; 1.05 | OK |
| EN: 2,268; 1,728; 1,612; 1,401; 1,547; 6,000; 30,000 | same values, English digit grouping | as above | – | OK |

## C. Body text by section

| Section | Number | Source / field | Computed | Status |
|---|---|---|---|---|
| Постановка проблеми | «на 1 %» | cited finding of [dobrian2011; krishnan2012], not our data | – | literature |
| Практичне значення, fill LAT | 24 мс; 74 мс у 99 % рішень; 356 844 рішення; 5997 сеансів | DESC §5 (descriptive_r19.json `5_ml_decision_latency_browser`): all FC-ABR decisions k ≥ 1 in the finished sessions | p50 24.0; p99 73.7; n 356 844; 5997 | OK (AUD quotes 354 090 without naming the subset; the committed derived file gives 356 844) |
| 2 | τ = 2 с; 8 щаблів; 145–6000 кбіт/с | harness / media, DESC | – | OK (design) |
| 2 | 28–256–256–180; 28 ознак; 8 останніх завантажень; 15 квантилів; 12 горизонтів 1–48 с | kit fcabr/forecaster.py TAUS; REL «15 taus, horizons 1–48 s»; 15 × 12 = 180 | 15; 180 | OK (28 and 256 from code) |
| 2 | q ∈ {0,05; 0,20; 0,50}; 12 і 30 с; 0,36 с; 6 сегментів; 2 щаблі | fcabr/player_model.py («0.36 s, measured in the browser»); variant_config | – | OK (design) |
| 2 | μ = 40; κ = 9,7; w = (0,5; 0,3; 0,2); «вага 0,5» | REL «J = VMAF − 40·stall»; base config swk9.7; risk.py | 40; 9.7 | OK |
| 2, formula (4), Algorithm 1 | k = 2; 1,5; 3; 6000; R_max = 5902; 2 ≤ k ≤ 8; (0,2; 0,3; 0,5); штраф 0 | freeze variant_config.json fast_factor 1.5, cap_factor 3.0, k_max 8, weights, multiplier 0.0; startup_capacity_k2.py guard 6000; DESC §1 top rung 5902.2 | all match | OK |
| 2 | 1 із 40; 12 із 40 | DEC 1051, 1174, 1193/1203 (development windows) | – | OK |
| 2 | R = 8; S = 3; H = 7; D ≤ 5 | design (8 rungs, 3 scenarios, 1 + 6 segments, ±2 rungs) | – | OK |
| 3 | 20 с прогріву | kit realplayer/harness.py WARMUP_S | 20 | OK |
| Табл. 2 | Chrome for Testing 141.0.7390.37 | DESC §7 env block | same | OK |
| Табл. 2 | буфер 12 с (30 с); drop-tail 0,5 с; половина медіанного RTT; HTTP/1.1; 8 щаблів 145–6000; сегменти 2 с; сеанс 100 с | AUD EV5 (harness.py); design | – | OK |
| Табл. 2 | PyTorch 2.14.1 (fill TORCH) | DESC §7 torch_version 2.14.1+cu130 | 2.14.1 | OK |
| Табл. 2 | 4 паралельні сеанси; 26–27 % (fill HW) | DESC §7 lanes 0–3; cpu_busy 0.260–0.267 | 4; 26.0–26.7 | OK |
| Табл. 2 | вікна 240 с; 6000 = 3000 + 3000 = 10 × (300 + 300); 5139 записів; 5 алгоритмів; 30 000 | VER, strata_counts | – | OK |
| Табл. 2 | B = 10 000; сід 19050 | r19_verdict.verdict.B / seed | 10000; 19050 | OK |
| 4 | 240 с; 2021-07…2022-01; 4000 вікон 2022–2024; 2025-01…2026-10; сід 19; 10 місяців; 300 + 300; 50 % проти 4,0 % | AUD L1 (training months); DEC (4000 windows of the preliminary experiment); VER.per_month; natural_slow_share 0.04015 | – | OK |
| 5, formula (5) | λ = 1; μ_r = μ_s = 3000 | qoe_decomposition.json method | same | OK |
| 5 | vmaf_v0.6.1; 5-й перцентиль (квантиль 0,05) | AUD EV3–EV10; metric definition vmaf_p5 | – | OK |
| 5 | P.1203 режим 0, O.46, шкала 1–5 | AUD (P.1203 mode 0) | – | OK |
| 5 | найгірші 10 % і 1 % сеансів | GML tails p90 / p99 | – | OK |
| 5 | B = 10 000; 6000 вікон із 5139 записів; 10 тестів; 95 %; δ = 0,25 с; 0,05; 1,0; 12 перевірок | VER; VER.ni.cells margin | 0.25; 0.05; 1.0 | OK |
| 6 | 2026-11-08; 238 файлів; 10 гіпотез (4 + 3 + 3); 2 описові клітинки; 2,81 / 4; 12 | DEC 1253–1254 (FREEZE_MANIFEST 238 files); VER.excluded_cells_descriptive (2); VER.bar | – | OK |
| 6 | 10 гіпотез; 80 показників; 0,04–0,07 с; 12 перевірок | DEC 956/976 (previous version slower by 0.070 s browser, 0.040 s simulator); DEC 972 | – | OK |
| 6, fill DISCLOSE_RUN2 | 119 вікон (2,0 %; 595 сеансів); двогодинне завдання; 35 тайм-аутів (3; 2; 30); 4 вади; 3 спроби | AUD M4/RB1 (119; 595 = 119 · 5); VER.accounting.failure_causes_per_arm; provenance classes ARM 35; AUD C2 | 119/6000 = 1.98 % | OK |
| 7 | 10; 8,24 / 2,81; 35,5–75,3; 11,42 / 4; 12; 1,00 і 0,85 | VER.primary_z (8.244; others 35.53–75.33); CS min_z; VER.p2_achieved_power 0.99999 / 0.8465 | – | OK |
| 7 | 7,5; 9,5; 17,1; 12,3 %; 2,82; 4,03; 2,60; 0,64; 22,99; 10 місяців | pct(yin); BM.vmaf_mean; VER.excluded_cells_descriptive fugu vmaf h 22.992; VER.per_stratum (20 cells), VER.per_month (100 cells) all > 0 | – | OK |
| 7 | 3000 вікон; 2268 проти 1728; 1612; 1401; 1547 | NMA slow_mean | 2268.3; 1727.7; 1611.7; 1400.7; 1546.5 | OK |
| 7 | «на 31–62 % вищу» | 2268.3 / (1727.7; 1611.7; 1400.7; 1546.5) − 1 | +31.3; +40.7; +61.9; +46.7 % | OK (derived) |
| 7 | 1,02 проти 1,22–6,85 зупинки на сеанс | NMA stall_count slow_mean | 1.022; 1.218–6.849 | OK |
| 7 | 20 с; 2,8 проти 2,2–2,4 Мбіт/с; 0,9; 1,1; 1,4; 3,2; 6,0 за 100 с; Fugu 2,9 | avg_timelines.json slow: mean bitrate for t ≥ 20 s; cum_stalls at t = 100 | 2.79; 2.19 (BOLA), 2.29 (RobustMPC), 2.38 (Thr); 0.87; 1.08; 1.41; 3.16; 5.99; 2.87 | OK |
| 7 | 5650 проти 5636 і 5618; 0,004; 0,03–0,14 | NMA normal_mean | 5650.2; 5635.5; 5617.9; 0.0040; 0.034–0.135 | OK |
| 7 | «у багато разів» (normal median capacity vs top rung) | AUD M3: 70.7 Mbit/s vs 6 Mbit/s | ×11.8 | OK |
| 7 | 13,7 % проти 29,3; 29,3; 44,2; 46,3 % | SS any_stall | 13.66; 29.30; 29.33; 44.25; 46.35 | OK |
| 7 | понад 2 с: 5,0 % проти 9,3; 6,5; 34; 43 % | SS stall_over_2s | 5.00; 9.30; 6.48; 34.31; 42.66 | OK |
| 7 | 36; 71; 85 % | pct(stall_count) | 35.75; 70.76; 85.30 | OK |
| 7 | 0,43 с проти 1,26–12,10 с (найгірші 10 %) | GML tails stall_duration_s_p90 | 0.426; 1.265–12.103 | OK |
| 7 | понад 10 с: 1,1 % проти 1,0 і 0,7 % | SS stall_over_10s | 1.07; 1.03; 0.67 | OK |
| 7 | запуск понад 2 с: 15–19 %; понад 5 с: 1,4–1,8 % | SS startup_over_2s / 5s | 15.28–19.01; 1.37–1.83 | OK |
| 7 | 4,15 проти 9,29–13,65; 55–70 % | BM.switch_count arms; pct(switch_count) | 4.153; 9.286–13.650; 55.28–69.58 | OK |
| 7, fill FS | 1,12; 8,76; 11,22; 13,75; 6,64; 4–18 % | DESC §4 | 1.12; 8.76; 11.22; 13.75; 6.64; 4.3–18.4 % | OK |
| 7 | 41 і 58 %; 55 і 42 %; «близько п'ятої частини»; Fugu «приблизно порівну» | qoe_decomposition.json pooled advantage: Thr 115.1 / 156.7 / 13.3 of 282.4; BOLA 203.0 / 146.1 / 3.3 of 349.6; RobustMPC stalls 119.4 / 579.9; Fugu bitrate −40.7, switches 235.3, stalls 232.6 | 40.8 / 55.5; 58.1 / 41.8; 20.6 % | OK |
| 7 | 23 показники; 7,2 % і 9,4 % (SSIM objective) | BM (23 metrics); pct(puffer_objective) RobustMPC / Fugu | 7.19; 9.43 | OK |
| 7 | 12; +0,066; −0,05; +0,042; 0,94; +0,141; +0,165 с; 0,000 с | VER.ni.cells; VER.ni_stall_vs_bola_power effect_+0.042 0.9417; CS ni startup 0.0 | – | OK |
| 7, fill K1LAT | 170 і 205 мс | DESC §6 k = 1 p50 | 170.1; 204.8 | OK |
| 7 (втрати) | 1,99; 95 % | VER.excluded_cells_descriptive dashjs_bola rebuffer_ratio h 1.9917, ci95 [−0.0000039; 0.000873] | CI contains 0 | OK |
| 7 (втрати) | 0,068 с; 0,066 с; 0,25 с | VER.ni.cells startup | −0.0677; −0.0658 | OK |
| 7 (втрати) | 1,18 с (Холм); 1,10 с (без поправки); 3,30 с [−5,32; −1,13] | GML tails startup_time_s_p99 ml_advantage (Thr −1.177, p_holm 0.041; BOLA −1.10, p_holm 0.076); stall_duration_s_p99 vs BOLA | −3.30 [−5.32; −1.13] | OK |
| 7 (втрати) | 20 кбіт/с (0,5 %); 0,52 МБ (0,8 %) | BM delivered_bitrate fugu −19.75 (−0.47 %); total_bytes bola −515 413 B (−0.78 %) | – | OK |
| 7 (втрати) | 80 показників; 6 порушень (list); 2 у симуляторі; найгірші 10 % і 1 % | GML analysis14_gate_crosscheck: family 80, 6 violations (startup Thr, BOLA; bytes BOLA; p90 startup Thr, BOLA; p99 startup Thr); CS r19n analysis14_crosscheck 2 | – | OK |
| 7 (природна суміш) | 50 %; 4 %; 35,8 і 57,3 од.; 0,7 і 1,1 %; 5514 проти 5479 і 5457 | NM.yin.mean; NMA natural_mean | 35.77; 57.33; 0.65; 1.05; 5514.4; 5478.6; 5457.1 | OK |
| 7 (природна суміш) | 0,31 і 0,51 бала; 0,04 проти 0,10 і 0,08 | NM.vmaf_mean; NMA stall_count natural_mean | 0.306; 0.513; 0.045; 0.100; 0.081 | OK |
| 7 (природна суміш) | 309 і 168 од.; 0,16 і 0,36 | NM.yin, NM.stall_count (RobustMPC, Fugu) | 309.2; 167.5; 0.159; 0.360 | OK |
| 7 (природна суміш) | 0,35 бала [−0,43; −0,27]; 1,0 | NM.vmaf_p5.fugu | −0.346 [−0.426; −0.265] | OK |
| 7 (браузер і симулятор) | 89 із 92; 23 × 4; −0,43 і +0,90 | §A; CS ni vmaf_p5 fugu; VER ni | −0.429; +0.900 | OK |
| 7 (браузер і симулятор) | −0,026 с і −0,068 с; 27 і 55 % | SM / BM startup_time_s ml_advantage Thr; pct(switch_count, Thr) sim / browser | −0.0264; −0.0677; 27.12; 55.28 | OK |
| 7, fill C1 | 5995 із 5997; 45,7 % (6,9 і 84,4 %); 48,8 % (9,8 і 87,8 %); 5520 із 5997; «одне рішення» | DESC §1: replay 5995/5997; fired 2740/5997, 208/2997, 2532/3000; simulator 2928/6000, 295/3000, 2633/3000; both 2595 + neither 2925 = 5520; lever 0.98 decisions | – | OK |
| 7 (попередня версія) | 29,1 [27,2; 31,1] (0,7 %); 0,061; 0,20; 0,22; 11,00 | CS.paired.pooled.metrics (yin 29.12 / gate_r15 ml mean 4067.6); CS.arms.r15.min_z 10.997 | 0.716 %; 0.061 | OK |
| 7 (чутливість) | 8,24; 5969 вікон, 9,83; 5881 вікно, 8,27; 5 сідів 8,11–8,28 | VER.sensitivities.symmetric, complete_case; AUD §1 row 1 | – | OK |
| 8 | 6000 кбіт/с; 100 с; dash.js 4.7.4 | design | – | OK |
| 8, fill FUGU_CAVEAT | 15 с; 2022 р.; 30 тайм-аутів, усі в повільних вікнах | AUD F4 | – | OK |
| 8 | 13 запущених варіантів | DEC 1396 (14 labels, 13 launched) | – | OK |
| Висновки | all numbers repeat §B and §7 (8,24 / 2,81; 11,42 / 4; 7,5–17,1 %; 0,64–4,03; 2268 проти 1401–1728; 13,7 % проти 29,3–46,3 %; 55–70 %; 1,12 проти 6,6–13,8; 24 мс; 6000; 30 000; 89 із 92; 0,07 с; 1,18 с; 0,7–1,1 %) | as above | – | OK |

## D. Tables generated by make_tables_v2.py (no hand-typed numbers)

`python3 make_tables_v2.py --print` reproduced; every cell is a direct read of the field below.

| Marker (article table) | Cells | Source fields | Status |
|---|---|---|---|
| T3 (табл. 4) | FC-ABR mean, comparator mean, advantage [95 % CI], h browser, h simulator, natural-mix advantage [95 % CI] | GML.analysis.primary[*]; CS.arms.r19n.z; NM | OK (spot: P2 8,24 / 11,42; P9 simulator 14,87) |
| T7 (табл. 5) | QoE advantage and its bitrate / switching / stall / start-up parts, by stratum | qoe_decomposition.json strata.*.advantage (complete case 5969 / 2969 / 3000 windows) | OK |
| T4 (табл. 6) | margin, advantage and lower one-sided 95 % bound (browser, simulator), natural-mix advantage [95 % CI] | VER.ni.cells; CS.arms.r19n.ni.cells; NM | OK |
| T5 (табл. 7) | FC-ABR mean, best comparator mean, difference [95 % CI] at 50/50 and natural mix, status | BM, NM, VER primary / NI sets | OK (no superiority status for stalls vs BOLA; start-up «гірше (у межах 0,25 с)») |
| Табл. 1, 2, 3 | hand-written | §C | OK |

## E. Figures (drawn from the same files; no number typed into a script)

| Figure | File | Data |
|---|---|---|
| Рис. 3 | fig04_advantage.png | GML primary + two descriptive cells: pct advantages with 95 % CI (QoE +7,5 / +9,5 / +17,1 / +12,3; VMAF +3,1 / +4,5 / +2,9 / +0,7 % relative; stall share +30,6 / +9,0 / +80,0 / +88,0 %) |
| Рис. 4 | fig05_strata.png | natural_mix_arms.json slow_mean / normal_mean with CI |
| Рис. 5 | fig08_avg_timeline.png | avg_timelines.json (slow stratum) |
| Рис. 6 | fig08_session_shares.png | session_shares.json |
| Рис. 7 | fig07_heatmap.png | gate_ml.json: arm means and pct(m, c) for nine metrics |

## F. Removed since the previous trace (no longer in the text)

Round-history table and section, worst-sessions table (marker T6), the «4500 кбіт/с» example sentence, the hash row of
Table 2, the parameter count of the network (≈120 thousand), rows «Первинний критерій» and «Неменшовартісність» of Table 2
(the same numbers remain in sections 5 and 6), references jiang2012, sun2016, nam2021, genet2022, netllm2024, zahran2016,
ernst2023, kan2021, soda2024, akhtar2018.

## Final fixes after review (three reviews: numbers, claims, reader)

Numbers review: no defects, so no existing number was changed. Page count after the rebuild: 18. Numbers that the
fixes added to the text, all already present in the data (multiset comparison of all numbers before and after the
rebuild shows only these additions, plus ISO dates rewritten as words):

| Place | Numbers | Source | Computed | Status |
|---|---|---|---|---|
| Abstract (UA, EN) | бітрейт на 0,5 % нижчий, ніж у Fugu; обсяг даних на 0,8 % більший, ніж у BOLA | BM delivered_bitrate fugu; total_bytes bola (same row as section 7, losses) | −0.47 %; −0.78 % | OK |
| 7 (after Table 5) | бітрейт вищий, ніж у ThroughputRule, BOLA і RobustMPC; нижчий на 0,5 %, ніж у Fugu | BM delivered_bitrate_kbps ml_advantage ci95 | +228 [215; 241]; +295 [280; 310]; +267 [256; 279]; −19.7 [−30.2; −9.2] | OK |
| 7 (start-up artefact) | доданок «Запуск» +8 і +11 од. із 580 і 439 | Table 5 (qoe_decomposition.json), rows «усі» RobustMPC, Fugu | +8; +11; +580; +439 | OK |
| 7 (losses) | різниця −3,30 с [−5,32; −1,13] | GML tails stall_duration_s_p99 vs BOLA (value repeated with its sign) | −3.30 [−5.32; −1.13] | OK |
| 7 (losses) | 6 порушень «значущих після поправки Холма» | GML analysis14_gate_crosscheck: 6 violations, each reject = true on p_holm | max p_holm 0.041 | OK |
| 7 (stalls) | «сумарну тривалість зупинок понад 2 с мають 5,0 % сеансів» | SS method: total stall time over 2 s and over 10 s | wording only | OK |
| 4, 6 | липень 2021 р. – січень 2022 р.; січень 2025 р. – жовтень 2026 р.; 8 листопада 2026 р. | the former 2021-07…2022-01, 2025-01…2026-10, 2026-11-08 | wording only | OK |
| Fig. 7 | cells «Зупинок на сеанс» × BOLA and «VMAF у найгірші моменти» × Fugu read «не гірше» (values 0,63 and 83,3 unchanged) | AUD M5, M3; fig_v2.fig7_heatmap | – | OK |

Symbol only: the data volume in formula (2) is now $W$ (was $B$, which is also the number of bootstrap resamples).
Not in figures/data (source is AUD line 17 only): «5881 вікно, 8,27» and «8,11–8,28».

## Z. Numbers added by the supervisor checklist (sections 1.1–1.4, 4, 6, tables 1, 2, 4, 5)

Source for every row: `paper_uk/supervisor/FACTS_FCABR.md` (FACTS), which cites the code and result file of each value.
P.1203 (4,040; 3,752; +0,288 [0,275; 0,302]; +0,043 [0,038; 0,049]) and the ramp firing rates (45,7 / 6,9 / 84,4 %;
48,8 / 9,8 / 87,8 %) are restored from the previous text (old table 7 and fills `C1`), numbers unchanged.

| Article place | Numbers | FACTS section | Status |
|---|---|---|---|
| 1.2, Table 1 | 28 inputs, 50 / 1000 kbit/s level, 0,5 transfer floor, 1 ms, 1 kbit/s, RTT/100, 50 ms, /16, /64, 10⁻³ (z-score and target floor); τ grid 0,01…0,99; horizons 1–48 s; 15 × 12 = 180 | §1, §2.1 | OK |
| 1.2, Table 2 | Adam 10⁻³, cosine, 16 epochs, batch 1024, 10 % split by window, 4 000 000 of 28 185 792 (3,6 / 0,4 M), seeds 1000–1004, validation loss 0,0460–0,0466 | §2.1, §2.2 | OK |
| 1.2 | −44 % pinball, −0,52 / −0,62 VMAF (GRU / TCN); calibration bins 6316 / 46 071 kbit/s (terciles of the session level), 95 158 decisions, 2 folds, P05 coverage 0,128 → 0,054 | §2.3, §2.4 | OK |
| 1.3–1.4 | 730 kbit/s (rung 3), 128 s paths, 7 segments = 14 s, jump ≤ 2, μ 40, κ 9,7, β_re 0,000529, β 0,000126, γ 2, b̄ 20 s, 600 s cap, 12 / 30 s targets, 2 s start, 0,36 s, 3 s fastSwitch distance, 76 / 50 segments | §3, §3.1 | OK |
| 1.4, (6) | 5902 → 8853 / 17 707 kbit/s, 6 s of the P50 path, k ≤ 8, weights (0,2; 0,3; 0,5), κ₁ = 0; P10/P30/P50 variant −1…−1,7 VMAF | §4, §2.4 | OK |
| 4, Table 4 | 116 200 positions; 1200 windows × 5; 4000 windows, 3625 records, 13 variants; 5139 records (2313 with slow, 2870 with normal windows); slow rule 1500 / 6000 kbit/s over 100 s; 20 000; 8030 of 200 000 (4,0 %); 70,7 Mbit/s; 89 % of slow development windows from 2022-01-01..14 (DEC L178) | §7 | OK |
| 6, (10)–(11) | B = 10 000, seed 19050; p = (1 + K)/(B + 1) | §5 | OK |
| 5, (7) | on-screen copy rule, 0,33 s | DEC 2026-11-05 02:00Z (L271–273) | OK |
