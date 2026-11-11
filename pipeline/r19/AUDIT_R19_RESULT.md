# R19 independent audit: result (FINAL)

Status: **FINAL.** All 12 checks, the refuter on M1–M5 and a final critic have run.
- Interim session (another session): checks 2, 3, 4, 8 (see lf/main:pipeline/r19/AUDIT_R19_RESULT.md).
- This run: checks 1, 5, 6, 7, 9, 10, 11, 12, the refuter on M1–M5, the critic, and this synthesis.
- Nothing was unsealed. No verdict, unseal, browser or simulator run was re-executed. No sealed path was read. All reads were read-only from git refs.
- Some checks hit web limits: arxiv.org, usenix.org, science.lpnu.ua and mon.gov.ua were not reachable, so literature and venue facts come from search snippets. They are marked "confirm before use".

## 1. Does the PASS stand?

**Yes.** The browser and the simulator PASS both reproduce exactly from committed raw data with independent code. No leakage was found. No replay or reassignment was selected on outcome. There is **no blocker against the result**.

The *article* is not ready. It needs disclosures and wording fixes, several of them major: a startup artefact against RobustMPC and Fugu, missing registered report items, over-claims, an undisclosed AI-drafting role, and length.

| Check | State | Headline |
|---|---|---|
| 1 Browser recompute | DONE (this run) | **Reproduces exactly.** 120 branches, tips equal provenance.json. 6000/6000 windows, 5139 recordings. Max \|dz\| 3.6e-14 over the 10 primaries; NI lower95 within 2.7e-15. Min z 8.244 (Thr rebuffer). Tightest NI: BOLA stall_count, lower95 0.0656 vs margin 0.05. Still PASS without the replays (5881 windows, min z 8.27), in complete case (5969, min z 9.83), and under 5 other seeds (min z 8.11–8.28). |
| 2 Simulator recompute | DONE (interim) | Reproduces exactly. |
| 3 Protocol and timeline | DONE (interim) + critic | In order. Critic: the post-freeze kit diff 84f93b7b~1..fa87dddc does not touch r19_bar.py or analysis14. The three earlier markers are self-certified aborted or test runs. |
| 4 Bar and statistics | DONE (interim) + refuter | Legitimate as registered. M1 downgraded to minor, M2 and M3 stay major (corrected, see §2). |
| 5 Leakage | DONE (this run) | **No leak.** Seed-19 month order reproduced. Single draw blob (4991f865). Selection is the hash-order prefix plus is_slow (0 label mismatches). 0 recordings shared with draw18, dev, SEL, CONF or smoke lists. Forecaster months rest on the written record only (L1). |
| 6 Comparator fairness | DONE (this run) | Identity clean: dash.js 4.7.4 unmodified, identical buffer settings, all 120 arm orders, flat CPU. **Major F1:** the startup "gain" vs RobustMPC and Fugu is a harness artefact. F2 (fastSwitch asymmetry) is minor after verification. |
| 7 Operations | DONE (this run) | Replays are mechanical: **119 windows**, not ~94. No original outcome existed for them. No late rows. Single environment. Per-slice outliers all go against the ML. The "blind" completeness check computed metrics (OPS-1). |
| 8 Paper numbers | DONE (interim) | ~335 numbers, 0 mismatches. |
| 9 Format and venue | DONE (this run) | Not ready: AI drafting undisclosed, ~1.5–3x over length, figures out of order, private repo with no URL, placeholders. |
| 10 Algorithmic novelty | DONE (this run) | Incremental. Every component has close prior art. "Chance constraint" is an imprecise label. |
| 11 Methodological novelty | DONE (this run) | The protocol «вперше» is defensible only with a hedge. The cold-first-download «вперше» is not defensible. |
| 12 External validity | DONE (this run) | PASS holds for the stated setting. Single title, emulated single-flow link, ceiling in the normal stratum. The simulator–browser "agreement" is overstated. |
| Refuter M1–M5 | DONE | M1 minor; M2, M3, M4, M5 major (corrected). |
| Critic | DONE | C1: registered k=2 firing rate and achieved power are not reported (major). |

## 2. Findings by severity

### Blocker

None against the result. (Format F1, "AI drafting not disclosed", was a blocker in the original check. After verification it is **major**: the prompt asked to add a disclosure where the journal requires one, and the draft keeps a TODO at L15. It must still be fixed before submission.)

### Major

| id | Finding | Evidence | Effect on claim | Fix |
|---|---|---|---|---|
| F1 / EV1 | **Browser startup advantage vs RobustMPC (+0.141 s) and Fugu (+0.165 s) is a harness artefact.** Their first `/decide` is synchronous (arms.js postSync, async=false) and starts the Puffer adapter process (released14.PufferArm._new_session → Popen). | Medians of first_frame minus segment 0: Thr 9–11 ms, ML 30–33, RobustMPC 162–179, Fugu 192–219. Correlation with k=1 latency: 0.98–1.00, residual ~4.4 ms. Per window, the comparator–ML startup difference equals the k=1 latency difference within 0.4 ms. Simulator difference 0.000 [0,0]. The cause was known before the freeze (DECISIONS 2026-11-08 03:05, L1022-1023). Prereg L23 says "No fix A, no fix B". Paper Table 4 L171 shows "+10,0 % ↑ / +11,5 % ↑". | PASS unchanged (the NI cells pass at 0 in the simulator). The startup gain vs RobustMPC and Fugu is void. Yin and P.1203 gains vs them are inflated by about 2 % (estimate). The abstract does not claim this gain; L156 calls it descriptive. | Mark the cells "≈ (артефакт порту)" in Table 4 and L156. Give the k=1 latencies. Future runs: create the adapter at connect time. |
| M2 (corrected) | **Unreported tail losses.** Browser startup p99 −1.18 s [−1.88, −0.48] vs Thr is Holm-significant (p_holm 0.041). **vs BOLA, −1.10 s, it is NOT Holm-significant** (p_holm 0.076). p90 −34 ms vs both. **New:** stall_duration p99 vs BOLA −3.30 s [−5.32, −1.13], p 0.001 (excluded descriptive cell). | gate_ml.json gate.analysis.gate.violations (6 browser, 2 sim), secondary.tails, excluded_cells_descriptive. The R15 tail was already present in R18 (p99 −1.48 vs Thr). Prereg §3.3 requires the other 76 cells "in full with wins and losses". The paper reports only the favourable stall p90 (L217). | Bar unchanged. A registered-reporting deviation. L233 "сильні сторони: зупинки" is not true for the stall tail vs BOLA. | Add a tail table (startup and stall p90/p99/max per arm). Name all 6 browser and 2 sim old-gate violations. Say "p99 vs BOLA significant only without correction". |
| M3 (corrected) | **Natural-mix effects are small for quality and for Thr and BOLA, and one NI cell reverses.** | gate_ml.json natural_mix (slow share 0.04015). VMAF +0.31/+0.51/+0.50/+0.025. QoE +35.8/+57.3/+309/+168. Stalls +0.055/+0.036/+0.160/+0.360. vmaf_p5 vs Fugu **−0.346 [−0.426, −0.265]** (pooled +0.90). Bitrate vs Fugu −10.8 kbps. Startup vs Thr/BOLA −0.034 s. Normal stratum median capacity 70.7 Mbps against a 6 Mbps top rung. Prereg §10 registers a natural-mix column. | Bar unchanged. The headline percentages describe a 50/50 enriched mix. Gains vs RobustMPC and Fugu on stalls and QoE stay material. | Put a natural-mix row next to every headline. Drop "↑" for vmaf_p5 vs Fugu (L168). Say "gains are concentrated in constrained networks". |
| M4 (corrected) | **Missing disclosures in the article.** | (1) **119** replayed windows (595 sessions, 2.0 %), not ~94; 94 from r19-K and 25 from r19R-K. (2) Imputation rule: comparator timeouts imputed *best* (robustmpc 2, fugu 30), ml worst (3). The counts themselves are at L133. (3) Fugu port caveats (F4). (4) Excluded cells: BOLA rebuffer z 1.99 (CI includes 0), Fugu VMAF z 22.99. (5) Abstract omits the byte (+0.8 % vs BOLA) and bitrate (−0.5 % vs Fugu) losses. (6) No natural-mix figures; stall p99 loss. (7) R15 meets the bar on its own R18 data. (8) dash.js default abrDynamic not compared; DECISIONS L235 required this disclosure. Correction: the Fig. 8 input has a committed generator pinned by sha (minor). | Disclosure only. | Add the sentences in §3. |
| M5 (confirmed) | **Over-claims.** | L17/L56 cold-TCP «вперше встановлено»; L54 «вперше» without hedge; L37; L225 "напрям і величину" (startup 2.6x, vmaf_p5 vs Fugu sign flip); L286 "не перезапущено". **New:** stall count vs BOLA "+18,0 % ↑ значуще краще" (L164, L17, L156, L299), although prereg §3 says "Never claimed: stalls vs BOLA superiority". Startup "↑" vs RobustMPC/Fugu (prereg forbids "any startup superiority"). «Удосконалено» (L58) has no confirmatory support over R15. L301 "відтворюваним". | Wording only. No number changes. | §3 table. |
| C1 | **Registered k=2 trigger firing rate and achieved power are not reported.** | R19_PREREG.md L116 and L225. gate_ml.json, r19_verdict.json and CONF19_SIM.json have no trigger key; the only power key is ni_stall_vs_bola_power. The paper has no hit. | There is no confirmatory evidence that the R19n lever acted in the browser. With M1, the "improved over R15" claim is unsupported. | Compute both from the committed logs (descriptive, no unseal), commit them to r19-results, and report them. Otherwise disclose the deviation. |
| N2 (method) | **Cold-first-download evidence is one 40-window smoke run; the cause is asserted, not tested.** | BROWSER_SMOKE.md (7a3ca251): no tests, normal 1/15 (L74), while DECISIONS L1174 says 0/15. The "≈69 %" sim figure has no traceable source; the sim count for the same windows "was not computed" (L12). No warm-connection control. firstdl14 existed and was switched off on purpose (LEDGER 2026-11-04T03:20Z; startup_abandon.py L13). | Removes a novelty item. 12/40 = 12/40 stands as a descriptive count. | Rewrite as an observation with a likely cause (§3, §4). Use 1/15. |
| F4 (format) | **Data and code availability cannot be checked.** | L64 says "відкрито в репозиторії" with no URL. github.com and raw return 404; the API says private:true. 108 internal R-codes. "DECISIONS.md" is in the Table 8 caption. | L64 and conclusion 6 are false at submission. | Public frozen release with no sealed paths, Zenodo DOI, a "Доступність даних і коду" statement. |
| F1 (format) | **AI drafting not disclosed.** | All 4 commits under paper_uk/ by Claude. PROMPT L17 "no AI attribution in the byline"; L18 "add a disclosure line if [the journal] requires one". Draft L15 has a TODO that says "editing" only. LPNU policies (snippets): AI cannot be an author and must be disclosed. | Not a result issue. An integrity risk at submission. | Full declaration: tool, version, role (drafting, figures, number tracing), author's verification. The author substantially revises the text. |

### Minor

| id | Finding | Evidence | Effect | Fix |
|---|---|---|---|---|
| M1 (downgraded) | Margins set after R18 and dev numbers were known; R15 meets them. | cecfb15d 08:18:59Z precedes NI scores 66821d40 08:21:40Z. R15 on R18 data: NI MET (lower95 −0.022). R15 slot in the R19 sim: min z 11.00. Fixed before the R19 freeze and draw. Disclosed in prereg §9.5/9.8 and article L292. The 1.0 VMAF margin excluded all fix-A variants. | The R19n vs comparators test stands. R19 passes where R18 failed because of the bar change, not the arm (startup −0.068 vs −0.070 s). | State it plainly; drop the "improved" claim (M5). |
| F2 (fairness) | fastSwitch replacement asymmetry; the registered fastSwitch-off replicate was dropped; stall_in_replacement_s is computed but not reported. | 588 windows: replacements ML 1.03, Thr 9.41, BOLA 12.09, RMPC 14.44, Fugu 6.97. Overlap stall s: 0.013/0.130/0.109/0.529/0.479. Disclosed in prereg L112/L215 and partly at paper L101. | Wording; overlap is not causation. | Report per-arm counts and overlap; say "vs stock dash.js 4.7.4 defaults"; say the replicate was not run. |
| F3 | Objective and tuning asymmetry: Puffer RobustMPC and Fugu optimise SSIM-dB; the ML was tuned on this harness and these metrics. | mpc.cc/puffer.hh; DECISIONS 2026-11-04 16:00Z requires disclosure; paper L80-83 calls RobustMPC "harmonic mean with error correction". ML still wins puffer_objective 18.03 vs 16.82/16.47. | Wording. | Name the arms "Puffer RobustMPC (SSIM)" and "Puffer Fugu (TTP bbr-20220115-1)". Add one sentence on tuning. |
| F4 (fairness) | Fugu port caveats. | Once-per-segment bridge; no abandonment; 15 s internal buffer vs 12/30 s; TTP trained on 2022 in-situ; fetch time instead of send-to-ack; 30 timeouts all in slow windows, imputed best. Stall gap also in sim (2.979 vs 3.023). | Disclosure. | Short "comparator port" paragraph. |
| F5 / EV8 | Decision latency quoted from R15. | Paper L64 "25 мс p99". R19 browser: p50 24 ms, p99 74 ms, max 1.6 s over 354,090 decisions; synchronous XHR. | Wording. | Quote R19 figures; note it blocks the JS thread; deployment needs a server or a port. |
| OPS-1 | The "blind completeness check" computed all metrics (r19_report.py writes scores.jsonl.gz). | Paper L133 "до будь-якого обчислення показників". | Factual wording. Blindness rests on procedure. | §3 wording. |
| RB1 / OPS-2 | Replay count 119, not ~94 (DECISIONS 14:30; interim M4). Session count is 595 (RB1) or 594 (OPS-2); use 595 = 119 x 5. | Commit 3f17d40e "119 windows over 60 slices". | Wording. | Correct M4 and DECISIONS summary. |
| RB2 | Registered cross-draw tolerance 0.05 in z is below Monte Carlo noise at B 10000. | Prereg L224. SD of z over seeds 0.063 at the min-z cell; independent draw up to \|dz\| 0.72. | No effect on PASS; every boolean agrees. | Say the same draw matched exactly; do not claim the 0.05 cross-draw tolerance was met. |
| L1 | Forecaster training months (2021-07..2022-01) rest on the written record only. | train_r150_s0.json has no dates; bank and position list (sha e0bb9c35) not in any ref. DECISIONS L363, R14_RESULT L34. | No evidence of a leak. | Publish the train day list or a per-chunk day summary; state months in the paper. |
| L2 | Recording-level exclusion covers only draw18. | DRAW19.json exclusion_sources. 0 overlap with all committed lists (2,681 recordings). | None. | Disclose that disjointness from training is by month (years). |
| N1 (alg) | "Probabilistic constraint" label is imprecise: the code is a risk-weighted mean over P05/P20/P50 (0.5/0.3/0.2). | risk.py QuantilePaths.combine; DECISIONS L1395 (f6466ce9). Title, L45, L58, L93, Table 1 L83-85. | Wording; Table 1 overstates the contrast with Fugu. | §3 wording. |
| N4 (alg) | Missing SOTA citations and the abrDynamic disclosure. | 0 hits for SODA (SIGCOMM 2024), Comyco, GENET, NetLLM, MERINA, BOLA-E, Huang IMC 2012. Kairos, BayesMPC, Pensieve, OSCAR, Xatu are cited and "not compared" at L29. | Category B: add citations. Scopus: new round needed. | §6. |
| N5 (alg) | "No free parameters" understates selection. | cap_factor chosen from {1,1.5,2,3,inf} (PACKAGE.json); k=2 chosen after k=1 failed. | Wording. | §3. |
| N1/N3 (method) | Cold-start prior art inside and outside the project; protocol «вперше» needs a hedge and disclosure (in-repo registration only, public Puffer data, earlier looks R14/R15/R18). | See §4. Overlaps interim M5. | Wording. | §3, §4. |
| N4 (method) | NI guardrail practice exists in A/B testing. | Schultzberg et al. arXiv:2402.11609. | Wording, citation. | §4. |
| EV2 | The controller optimises the scorer's own per-segment VMAF table for the single test title. | media.json and vmaf_table.json sha256 c6f41c3b… | Disclosure; SSIM and P.1203 also favour R19n. | Disclose; give SSIM/P.1203 as checks. |
| EV5 | Emulation scope over-stated. | harness.py L106: delay = median RTT / 2, constant; 0.5 s drop-tail; no loss, no cross-traffic; local HTTP/1.1, no TLS/CDN. Paper L101 implies time-varying delay. | Wording. | §3. |
| EV7 | Simulator–browser agreement overstated. | Startup −0.026 vs −0.068 s; switch count vs Thr ratio 3.46; vmaf_p5 vs Fugu sign flip. | Supports the L225 fix. | §3. |
| EV3, EV4, EV6 (unconfirmed part), EV9, EV10 | Ceiling in the normal stratum; natural-mix losses; 100-s sessions from segment 0, no audio; one US TV population; metric validity (vmaf_v0.6.1, P.1203 mode 0, no MOS). | See check 12 digest. | Disclosure. | Add to §8 Обмеження. |
| C2 | Single look rests on three self-certified re-arms and four post-freeze kit commits. | Markers 485c56a7, 5fcd8d70, af84a055 before binding ad3a5f3a/94630b64. Kit diff touches no scoring. | Disclosure. | One sentence with the marker shas. |
| Format F2, F3, F5, F6, F7, F9, F10 | Length 58.3k characters, 16 figures, 8 tables (~21–23 LPNU pages); figures placed 16,2,1,3,5…15,4; 3 "[уточнити]"; 10 keywords; meta-refs [31]–[33] and outdated MON order 32/2018; 5/30 subject refs from 2020+, 0 Ukrainian; missing DOIs [4], [7], [16]; docx 3.2 MB; English abstract after References. | Check 9 digest. | Formatting. | §6. |
| Interim minors | Kept as in the interim file (84f93b7b row selection, re-arm chain, af84a055, header times, 09:20/10:40 reversal, "tightest cell" wrong, sim rows without timestamps, afe3fcdf reachability, scored sim rows location, small article items). | Interim §2. | — | — |

### Notes (no action needed on the claim)

RB3 torn 3-member gzip logs with readable-head recovery (explains the replays). RB4 window 4146: Fugu re-played inside a whole-window replay and failed again. RB5 imputation adds ~0.02 s to the startup gap; tightest NI is BOLA stall_count. L3 the seed-19 months were effectively known before the freeze; only headers were read. L4 DECISIONS says "RESTART 1"; DRAW19.json logs two restarts. L5 the sim manifests do not record the npz sha (the loader checks it). OPS-3 "never played" was operationalised as "no verified pair". OPS-4 slices 17 and 42 show low VMAF advantage (against the ML). F6 player.html comment says dash.js 5.2.1; the served file is 4.7.4. EV11 the gzip trailers are missing. F8/F11/F12/F13 venue notes (§6).

### Refuted

Algorithmic N3 ("fastSwitch not disclosed": paper L101 discloses it). EV1/F1 "abstract-level startup claim" (the abstract claims none). F2 "silent omission in prereg" (prereg L112 discloses it). M4 "timeout counts not disclosed" (L133 gives them). M4 "Fig. 8 not reproducible" (generator committed, sha pinned).

### Unconfirmed, not acted on

EV6 100-s session length and no audio (not re-verified by the verifier). The algorithmic N3 claim that no prior ABR paper picks fastSwitch per decision. The per-window correlations in EV1 (reproduced only in check 6). The Yin/P.1203 inflation of ~2 % (estimate). Slow-stratum stall-overlap figures (882 windows). Whether the GitHub remote was public at freeze time. Logs' authenticity beyond row_sha256. Per-window equality with the kit scorer (scores.jsonl.gz not committed). The 76 secondary cells and NI by stratum (not recomputed by anyone). The venue rules on official pages.

## 3. Exact wording fixes for the article (Ukrainian)

| Line | Current | Replace with |
|---|---|---|
| 2, 8 (title), 45, 58, 93 | «з імовірнісним обмеженням» / «штрафна форма імовірнісного обмеження» | «зі зваженими за ризиком квантильними сценаріями»; у п. 2: «цінність — зважене середнє за сценаріями P05/P20/P50 з вагами 0,5/0,3/0,2, що надає песимістичному сценарію більшу вагу, ніж його ймовірність»; [24] — лише як «ідею запозичено з» |
| 17, 56, 297 | «Вперше встановлено… систематично недооцінює… через «холодний» старт TCP» | «На 40 вікнах розробки показано, що правило розгону, налаштоване в симуляторі без моделі повільного старту TCP за першим завантаженням, у браузері майже не спрацьовує (1/40); перенесення перевірки на друге завантаження вирівняло частоту спрацювання (12/40 в обох середовищах). Ймовірна причина — повільний старт TCP; це узгоджується з відомими роботами [Huang 2012; Huang 2014; Yan 2020]». Перенести з «наукової новизни» до результатів. |
| 54 | «Вперше… застосовано попередньо зареєстрований протокол» | «Наскільки відомо автору, уперше в задачі ABR застосовано попередньо зафіксований (у git-репозиторії, з маніфестом хешів) протокол з одноразовим розпечатуванням невикористаних даних і єдиним критерієм, перевірений і в симуляторі, і в браузері; на відміну від рандомізованого експерименту Puffer [13], це емуляція, а не розгортання з реальними глядачами.» |
| 58 | «Удосконалено… додано правило розгону» | «Удосконалено прогнозне керування на квантильних сценаріях правилом розгону на старті сеансу, яке ухвалює рішення за другим («теплим») завантаженням, тимчасово зміщує ваги сценаріїв до медіанного і скасовує штраф першого перемикання. Порівняно з R15 ефект у симуляторі описовий (+0,7 % QoE, +0,06 VMAF).» |
| 60 | «Набуло подальшого розвитку…» | «Набуло подальшого розвитку перенесення схеми «перевага за первинними показниками + неменшовартісність за захисними показниками», поширеної в онлайн-експериментах [Schultzberg 2024], на оцінювання ABR; межі встановлено після попередніх раундів (розкрито в п. 7).» |
| 64 | «затримка рішення… 25 мс (99-й перцентиль)»; «відкрито в репозиторії проєкту» | «у браузерному прогоні R19 затримка рішення R19n — медіана 24 мс, 99-й перцентиль 74 мс (синхронний запит)»; «відкрито в репозиторії [URL, DOI Zenodo]» |
| 97 | «Вільних параметрів модуль не має: пороги успадковано…» | «Пороги (1,5; 3; 6000 кбіт/с) і k = 2 обрано на даних розробки серед варіантів R19g–R19m (п. 7); на закритих даних вони не налаштовувалися.» |
| 101 | «відтворює посекундну пропускну здатність… з її затримкою» | «відтворює посекундну пропускну здатність; затримка стала в межах вікна (половина медіанного RTT), черга drop-tail 0,5 с, без випадкових втрат і фонового трафіку; сервер — локальний HTTP/1.1 без TLS і CDN» |
| 133 | «до будь-якого обчислення показників, виконано сліпу перевірку повноти… 6000 із 6000 вікон мали перевірену пару» | «Після прогону виконано перевірку повноти; її інструмент також обчислював показники сеансів у неперевірений тимчасовий файл, але до розблокування читали і друкували лише лічильники. 119 вікон (2,0 %; 595 сеансів), у яких рядок записано, а журнал втрачено на межі 2-годинного завдання, повністю відтворено повторно за зареєстрованим правилом; для них не існувало жодного попереднього результату. Без цих вікон критерій також виконано (5881 вікно, мін. z 8,27). Тайм-аути порівнюваних алгоритмів заповнено найкращим значенням, R19n — найгіршим.» |
| 156, Table 4 L164 | «+18,0 % ↑ (значуще краще)» для кількості зупинок проти BOLA | «≈ (перевірка неменшовартісності виконана; перевагу протоколом не заявлено)» |
| 156, Table 4 L170-171 | «+10,0 % ↑ / +11,5 % ↑» запуск проти RobustMPC / Fugu | «≈ (артефакт: перше рішення цих сервісів триває 160–200 мс через запуск процесу; у симуляторі різниця 0,000 с)» |
| Table 4 L168 | «+1,1 % ↑» vmaf_p5 проти Fugu | «+1,1 % (за природною сумішшю −0,35, значуще; межу 1,0 не перетнуто)» |
| 225 | «симулятор правильно передбачає напрям і величину ефектів» | «напрями ефектів здебільшого збігаються (89/92), але величини для запуску, перемикань і обсягу даних відрізняються більш ніж удвічі, а для vmaf_p5 проти Fugu знак протилежний» |
| 233 | «сильні сторони: зупинки… плавність» | «сильні сторони: середня кількість і тривалість зупинок; слабкі: хвіст тривалості зупинок проти BOLA (p99 −3,30 с) і хвіст запуску (p99 −1,18 с проти ThroughputRule)» |
| 286 | «жоден не… перезапущено з іншим правилом» | «зміни правил після невдач розкрито (п. 7); дві перервані до обчислень спроби розпечатування задокументовано» |
| 37 | «у доступних публікаціях немає підтвердженої одночасної переваги…» | «нам не відомі публікації, що…»; «нам не відомі попередньо зареєстровані оцінювання ABR» |
| 301 | «робить порівняння… відтворюваним» | «робить порівняння перевірюваним за опублікованими артефактами» |
| 19, 386 | 10 ключових слів | 5–6, без слів із назви: «адаптивна потокова передача; DASH; якість сприйняття; VMAF; неменшовартісність; dash.js» |

Required additions:
- Bar change (interim wording, keep): «Після того як R15 не виконав зареєстрований критерій R18… сам R15 їм відповідає… За старим правилом R19n не проходить в обох середовищах.»
- Natural-mix row next to each headline (QoE +35,8/+57,3/+309/+168; зупинки +0,055/+0,036/+0,160/+0,360; VMAF +0,31/+0,51/+0,50/+0,025).
- Tail table; excluded cells (BOLA rebuffer z 1,99; Fugu VMAF z 22,99); byte and bitrate losses in the abstract.
- Comparators: «Puffer RobustMPC (ціль SSIM)», «Puffer Fugu (випущена модель TTP bbr-20220115-1)»; one sentence on tuning asymmetry; port paragraph (F4); fastSwitch replacement counts and stall overlap; «реплікацію з вимкненим fastSwitch не виконано»; «стандартну стратегію dash.js (Dynamic) не порівнювали; вона перемикається між ThroughputRule і BOLA, які порівняно безпосередньо».
- R19n uses the per-segment VMAF of the test title (EV2); scope of emulation, population, metric validity (EV5, EV9, EV10); 100-s sessions from segment 0.
- k=2 firing rate and achieved power (C1), or a deviation note.
- Cross-draw tolerance: the same draw matched exactly; other draws differ within Monte Carlo error.
- AI declaration «Декларація щодо використання генеративного ШІ»; funding and conflict-of-interest statements; author details.

## 4. Novelty

| Claim | Closest prior work | «вперше» defensible? | Recommended Ukrainian wording |
|---|---|---|---|
| Algorithmic (R19n controller) | Fugu (Yan et al., NSDI 2020): stochastic MPC with ΔSSIM penalty and stall price. Kairos (Zhong et al., NOSSDAV 2025, DOI 10.1145/3712678.3721886): quantile prediction plus MPC. BayesMPC (Kan et al., NOSSDAV 2021, DOI 10.1145/3458306.3458872). Calibrated regression (Kuleshov et al., ICML 2018). VMAF-aware ABR: Comyco (ACM MM 2019, DOI 10.1145/3343031.3351014). Start-up logic: BBA (SIGCOMM 2014, DOI 10.1145/2619239.2626296), BOLA-E (Spiteri et al., MMSys 2018, DOI 10.1145/3204949.3204953). | **No.** Incremental. Only the dash.js-faithful rollout with a per-decision fastSwitch action and the k=2 warm trigger look new, and only at engineering level (searches only). | «Поєднано відомі складові — калібрований квантильний прогноз пропускної здатності, MPC на зважених за ризиком сценаріях із моделлю програвача dash.js 4.7.4 (включно з вибором fastSwitch на кожному рішенні) та правило розгону за другим завантаженням — у контролер, що замінює правило dash.js.» Level: «удосконалено». |
| Pre-registered sealed protocol | Puffer RCT (Yan et al., NSDI 2020). NeurIPS 2020/2021 pre-registration workshops. Registered reports in SE (MSR since 2020; Ernst & Baldassarre, EMSE 28:55, 2023, DOI 10.1007/s10664-022-10277-5). Held-out practice (Recht et al., ICML 2019, PMLR 97:5389-5400). Nosek et al. 2018. No prior pre-registered ABR evaluation was found. | **Only with the hedge** «наскільки відомо автору», and with disclosure: in-repo registration only (no OSF or timestamp), public Puffer data sealed by discipline, earlier looks R14/R15/R18, bar change after R18. | See §3 line 54. |
| Cold-first-download finding | Huang et al., IMC 2012 ("Confused, Timid, and Unstable"); BBA 2014 start-up phase; CausalSim (Alomar et al., NSDI 2023); CellReplay (NSDI 2025); inside the project: firstdl14 (LEDGER 2026-11-04T03:20Z), DECISIONS L1095. | **No.** Known phenomenon. A self-inflicted simulator setting. The cause is untested. | See §3 lines 17, 56, 297. Move to results or practical lessons. |
| Non-inferiority evaluation | Industrial A/B testing with superiority plus NI guardrails and multiplicity (Schultzberg et al., arXiv:2402.11609; Spotify Confidence). CONSORT-NI (Piaggio et al., 2012). No ABR paper with formal NI margins was found. | Not «вперше». «Набуло подальшого розвитку» is acceptable with citations and the post-hoc margin disclosure. | See §3 line 60. |

Full texts of these papers were not opened (network-blocked); citations come from search indexes. Confirm before submission.

## 5. Go / no-go

**(a) Ukrainian category B article: GO after revision.** No result blocks it. Conditions, all required:
1. AI declaration added and the text substantially revised by the author.
2. All §3 wording fixes and additions, including the startup artefact, natural-mix row, tail table, 119 replays, imputation rule, bar change, comparator naming.
3. C1: k=2 firing rate and achieved power computed descriptively from committed logs, or the deviation disclosed.
4. Public frozen artifact with a DOI (no sealed paths); L64 cites it.
5. Shortened to ≤ 15 LPNU-template pages; figures renumbered; author block completed; references fixed.
6. Journal chosen and its line in the order No. 928 annex, AI policy and template confirmed on official pages.

**(b) Later Scopus version: NO-GO in the current form.** Conditions for go:
1. A new pre-registered round, registered externally (OSF) before the data, ideally as a registered report.
2. Added comparators: dash.js abrDynamic, Kairos, BayesMPC, SODA if feasible, one learned policy (Pensieve, GENET or Comyco).
3. Ablations: no ramp, k=1 vs k=2, equal scenario weights, fastSwitch action off; and the registered all-arms fastSwitch-off replicate.
4. Fixed harness: adapter created at connect time or async `/decide`.
5. More than one title and ladder (incl. a higher top rung); variable RTT, loss and cross-traffic or a cellular trace set.
6. Substantial new material beyond the Ukrainian paper, which is cited, with the overlap stated in the cover letter.

## 6. Remaining steps (ordered)

1. Correct the record: DECISIONS entry with 119 replays (595 sessions), startup p99 vs BOLA not Holm-significant, smoke normal 1/15, OPS-1 completeness wording; commit this file to lf/main:pipeline/r19/AUDIT_R19_RESULT.md.
2. Compute and commit descriptive k=2 firing rate (browser vs sim, by stratum, with CI) and achieved power at the §8 effects (C1). Also commit per-arm stall_in_replacement_s and replacement counts. No unseal needed.
3. Article fixes from §3 (wording, then additions), on claude/paper-uk-r19.
4. AI declaration (GAIDeT taxonomy: https://zenodo.org/records/16941301); funding, conflict-of-interest, author ORCID/e-mail/department.
5. Shortening plan (LPNU template, TNR 11, 1.1 spacing; now ~21–23 pages, target 14–15):
   - Figures 16 → 7 (keep 1, 2, 5, 7, 9, 10, 13): −3.5 to −4 pages.
   - Tables 8 → 5 (merge 4 and 5; Table 3 or Fig. 6, not both; Table 7 to text; Table 8 to 6 rows; hashes to repo): −1.5 pages.
   - Merge «Наукова новизна» and «Практичне значення» into Мета and Висновки: −0.4.
   - §7 Історія 4.4k → 1.5k characters: −0.6.
   - §5 9.5k → 6k characters, then add ~2k of mandatory disclosures: net +0.4.
   - Delete refs [31]–[33] and L307: −0.3.
   - Remove R-codes from §1–§4: −0.5.
   - Renumber figures by first mention; greyscale 300 dpi; docx under the journal limit.
6. References: delete [31]–[33]; add DOIs ([16] 10.1145/3458306.3458872; look up [4], [7]); add Huang IMC 2012, BOLA-E (10.1145/3204949.3204953), SODA (SIGCOMM 2024, 10.1145/3651890.3672260), Comyco, GENET (arXiv 2202.05940), NetLLM (10.1145/3651890.3672268), CellReplay (NSDI 2025), Schultzberg et al. (arXiv:2402.11609), Ernst & Baldassarre 2023; Ukrainian QoE work: Медвецький, Бешлей, Прислупський, ICTEE 2021, https://ena.lpnu.ua/handle/ntb/57485, and the 2025 dissertation (https://lpnu.ua/sites/default/files/2025/radaphd/32066/dis-medvetskyimb.pdf); verify metadata first. Switch to the journal's citation style.
7. Public artifact: frozen release without sealed paths, Zenodo DOI, "Доступність даних і коду".
8. Venue (confirm category in the order No. 928 annex: https://mon.gov.ua, file aktualnii-perelik-faxovix-vidan-ukrayini-1.pdf; confirm the author's specialty, F3/F7 vs G5):
   1. Український журнал інформаційних технологій (UJIT), https://science.lpnu.ua/ujit — F2–F7, 13–15 pages, free up to 15.
   2. Комп'ютерні системи та мережі (CSN), https://science.lpnu.ua/csn — F3/F5/F7/G7, 5–15 pages, greyscale.
   3. Вісник НУЛП «Інформаційні системи та мережі» (SISN), https://science.lpnu.ua/uk/sisn — 8–20 pages, if the cut stalls above 15.
   4. Інфокомунікаційні технології та електронна інженерія (ICTEE), https://science.lpnu.ua/ictee — only for G5/F6.
   5. Телекомунікаційні та інформаційні технології, http://tit.dut.edu.ua/index.php/telecommunication — docx ≤ 1.5 MB.
   6. Stretch / English: Радіоелектроніка, інформатика, управління, https://ric.zp.edu.ua (category A, WoS).
9. Scopus plan per §5(b); ask the journal before posting an arXiv preprint of the Ukrainian text.
10. Optional follow-up checks nobody ran: 76 secondary cells and NI by stratum; per-window scorer equality; remote visibility at freeze.
