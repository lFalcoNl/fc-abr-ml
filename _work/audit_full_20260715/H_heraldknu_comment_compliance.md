# H — Herald KhNU: supervisor-comment compliance + detail re-verification

**Audited file:** `scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx`
**Audited as it stands now** (re-extracted from the live file; prior `_extracted_*.txt` in this folder were stale — dated 01:47 against a file last written 12:41). Prior reports were **not** trusted; every row below was re-derived from the current XML.
**Comments source:** `scopus/report/прим_Makohon_ABR.docx` → `word/comments.xml`, w:id 0–20 (21 comments), extracted verbatim with their `commentRangeStart/End` anchors.
**Date:** 2026-07-16

## Verdict

- **(a) Describes the project in detail — YES.** Reimplementable from the text alone; every element on the completeness checklist is present.
- **(b) All 21 supervisor comments fixed — YES (20 already satisfied; 1 genuine gap found and fixed).**

Comment 21 ("асинхронних подій") had **zero** coverage in the delivered file — 5 of the 6 factors the supervisor enumerated were named, "asynchronous events" was not. Fixed with a minimal in-style edit (below). Everything else was already compliant.

## Numbering note

The task's 1-based numbering maps to `w:id` as N−1 for comments 1–19 (task #7 = the empty `w:id=6` ✓). The **last two are transposed**: task #20 = `w:id=20` (throughput/browser/transport) and task #21 = `w:id=19` (TCP/segment/async). Both anchor to the same measurement-validity sentence and both are addressed by the same paragraph, so the transposition is cosmetic. Labels below follow the task.

## The 21 rows

| # | w:id | Comment (UA, verbatim) | Verdict | Evidence in the CURRENT file |
|---|------|------------------------|---------|------------------------------|
| 1 | 0 | «у анотації не використовуйте стиль заперечення як тут» (anchor: `not nominal bitrate,`) | **SATISFIED** | Anchored phrase **gone** (0 hits). EN abstract opens affirmatively: *"Playback continuity is the dominant driver of perceived quality in HTTP adaptive streaming: a single multi-second rebuffering stall outweighs the perceived-quality gain of a long run of higher-bitrate segments."* UA: *«де вирішальним чинником сприйнятої якості є неперервність відтворення»*. |
| 2 | 1 | «складно підрядні речення краще ділити на 2 – СТОСУЄТЬСЯ УСІЄЇ СТАТТІ» (anchor: the 60-word *"This paper argues that … structurally insufficient … and that …"*) | **SATISFIED** | Anchored sentence **gone** (`structurally insufficient` = 0 hits). Objective test: **14 sentences ≥55 words, all enumerative** — 12 auto-detected (`(i)/(ii)`, `(1)/(2)`, colon-lists); the 2 borderline are lists, not subordinate chains: ¶0079 is the mandated `In (7) and (8), …` semicolon symbol-definition list, ¶0203 is a main clause + two parenthetical stat lists. **No subordinate-clause chains remain.** |
| 3 | 2 | «чим ці сценарії відрізняються» (anchor: `ten-scenario`) | **SATISFIED** | **Table 1 – "The ten evaluation scenarios and how they differ"**, with a per-scenario **"Distinguishing challenge"** column (throughput trap / telemetry-blind cliff / congestion ramp / sanity check). Framed by ¶0136: *"The ten scenarios (Table 1) are not interchangeable load levels: each reproduces a distinct real-world failure mode, and the distinguishing axis across the suite is whether the capacity change can be anticipated from a cross-layer precursor or only from throughput itself."* |
| 4 | 3 | «Коротко і по суті підсумовувати доцільність застосування пропонованого рішення» | **SATISFIED** | ¶0024, one concise 42-word paragraph: *"The practical case is direct: the controller runs entirely in the client at a few milliseconds per decision, needs no server-side inference and no change to the existing cloud delivery infrastructure, and converts the same bandwidth into measurably more stall-free 4K video."* |
| 5 | 4 | «Посилання на роботи, які це підтверджують» (anchor: `A large body of measurement work`) | **SATISFIED** | ¶0021: *"…rebuffering, is the single largest determinant of viewer engagement and abandonment, outweighing absolute bitrate by a wide margin **[1], [2]**."* [1] Dobrian, SIGCOMM 2011; [2] Krishnan & Sitaraman, IMC 2012 — both measurement studies, exactly on the claim. |
| 6 | 5 | «які саме критерії» (anchor: `eight-criterion`) | **SATISFIED** | Vague label `eight-criterion` **removed** (0 hits) → "multi-criterion". **Table 4** now *names* every criterion as a row: Forecasting principle · Capacity anticipation · Mean linear QoE · Total rebuffering · Worst-case scenario QoE · Compute/decision · Cross-layer telemetry use · Scenarios won (of 10). |
| 7 | 6 | *(empty comment)* | **NO ACTION** | Empty in `comments.xml`; nothing requested. |
| 8 | 7 | «без цього» (anchor: *"We are explicit about scope: nine of ten scenarios are won, and the tenth is reported and explained rather than hidden."*) | **SATISFIED** | Sentence **deleted** (`nine of ten scenarios are won` = 0 hits). The self-referential meta-framing the supervisor struck is gone; the underlying scope fact survives plainly in ¶0022 without it. |
| 9 | 8 | «усі формули мають бути набрані у відповідному редакторі, усі позначення… мають бути пояснені — СТОСУЄТЬСЯ УСІХ ФОРМУЛ» | **SATISFIED** | **14/14 display equations in `m:oMathPara`** (native Word equation editor); `oMath`=14, `oMathPara`=14; **zero** plain-text formulas (the anchored ASCII `_t = α·T_t + …` is gone). All numbered (1)–(14). **All 14 have symbol explanations** in the `In (N), …` form: (1)¶0032 · (2)¶0038 · (3)¶0044 · (4)+(5)¶0063 · (6)¶0069 · (7)+(8)¶0080 · (9)+(10)¶0091 · (11)+(12)¶0101 · (13)+(14)¶0133. |
| 10 | 9 | «пункти статті у такому стилі не називаються» (anchor: `3. Why Machine Learning Is the Preferred Solution`) | **SATISFIED** | 0 hits for `Why …`/rhetorical titles. All 16 headings nominal, on the KhNU template: Introduction · Analysis of recent research and publications · Formulation of the article's objectives · Presentation of the main material · The proposed controller · Quality-of-experience objective · Decision rule and causal safety layer · Training methodology · Evaluation protocol, measurement validity and reproducibility · Results · Comparison with alternative decision methods · Mechanism analysis and the hardest cases · Scope and limitations · Conclusions · Data and code availability · References. |
| 11 | 10 | «де схема пропонованого контролера» (anchor: `The proposed controller`) | **SATISFIED** | **Fig. 1** (`media/image1.png`), cited at ¶0051: *"Fig. 1 shows the closed control loop from per-second telemetry to the selected rung on the 4K ladder."* Verified by rendering the image. |
| 12 | 11 | «які саме дані є у тому векторі – розписати» (anchor: `44-dimensional`) | **SATISFIED** | ¶0123 spells out all **nine groups summing exactly to 44**: throughput/capacity (9) · buffer/playback (8) · latency (4) · cross-layer congestion (5: queue delay, jitter, packet loss, cross-traffic share, queue-pressure index) · stall history (4) · switching/player events (4) · derived risk (3) · QoE feedback (3) · client resource/timing (4). **9+8+4+5+4+4+3+3+4 = 44 ✓** (arithmetic checked). |
| 13 | 12 | «З якого джерела взято формулу ?» | **SATISFIED** | QoE source stated ¶0071: *"the linear QoE of **Yin et al. [5]**, also used by **Mao et al. [6]** and aligned with the **ITU-T P.1203** perceptual standard **[16]**"*; reiterated ¶0080. Every borrowed formula is now attributed: (2) *"adopted from Spiteri et al. [3]"*, (3) *"adopted from Yin et al. [5]"*, (14) *"adopted from Schulman et al. [17]"*. |
| 14 | 13 | «побудувати детальну блок-схему алгоритму у visio» (anchor: Algorithm 1) | **SATISFIED** | **Fig. 2** (`media/image2.png`) — verified by rendering: a true flowchart with **9 labelled phases** (Sense · Infer · Candidate · Capture&Hold · Safety gates · Pacing · Anti-oscillation · Risk caps · Act), decision **diamonds with yes/no branches**, off-page connectors **A/B**, feedback contour, and a legend. Algorithm 1 pseudocode retained alongside. |
| 15 | 14 | «погана структура рисунка: нема чіткого відображення зворотного контуру керування, розмежування ролей компонентів; бракує деталізації та більш чіткої послідовності дій» | **SATISFIED** | **Fig. 1 rebuilt** and verified visually against all four demands: **(i) roles** — 5 delineated swimlanes (PLAYER/BROWSER · TELEMETRY & FEATURE BUILDER · LSTM VALUE MODEL (ONNX, in-browser) · POLICY: SAFETY-&-CAPTURE LAYER · CLOUD/CDN ORIGIN); **(ii) feedback contour** — a bold blue contour labelled *"FEEDBACK — the fetched segment's measured download updates buffer & throughput → the next 1 s decision tick (closed per-segment control loop)"*, plus a legend entry distinguishing data flow / control flow / feedback contour; **(iii) sequence** — numbered circles **1→2→3→4→5→6**; **(iv) detail** — 44 features by group, Eq. refs, 5 heads, 8-rung ladder with resolutions. |
| 16 | 15 | «як формується рішення про попереднє наповнення буфера, який горизонт прогнозування застосовується, яким чином визначити найвищий рівень, який канал здатний підтримувати» | **SATISFIED** | **(a) Pre-buffering:** ¶0134 — *"expert oracle [19] that holds the highest sustainable rung and **pre-buffers ahead of foreseeable drops**, so the policy inherits building reserve **before, not after**, a capacity cliff forms"*; Fig. 2 panic-floor gate: *"arm the window-entry hold (pre-buffer, then release at the measured need)"*. **(b) Horizon:** ¶0122 — *"an **eight-second-ahead** forecast of throughput, buffer, RTT and queue pressure"*; input window = *"the **ten most recent** one-second observations"*. **(c) Highest sustainable rung:** `capCap ← capacityCappedRung(throughput,q,j,loss,X)` (Alg. 1 line 7), Eq. (12) capture climb, *"emits a rung that **never exceeds the measured-capacity envelope**"*, final `clamp(a*, L[0], capCap)` (Alg. 1 line 13). |
| 17 | 16 | «не обгрунутовано вибір цієї мережі» (anchor: `five-head network`) | **SATISFIED** | ¶0122 justifies the architecture per-component: *"The architecture matches the structure of the problem: the latent link state (about to fade, recover or hold) must be inferred from a short history, which is the role of the recurrent LSTM, and additive attention lets a sharp recent change dominate a stale one. The five heads are deliberate."* — then justifies each head, closing with *"Hidden size 128, two layers, dropout 0.18 and the ten-step window are the smallest configuration that fits the expert behaviour without over-fitting the validation split."* ¶0046 separately justifies ML as the **solution class** (high-dimensional, partially observed, non-stationary, supervised risk target). |
| 18 | 17 | «нема функції втрат, вагових коефіцієнтів, способу нормалізації цільових величин; критерій зупинки навчання; кількість епох і решти параметрів» | **SATISFIED** | **Loss:** Eq. (13) composite + Eq. (14) PPO clipped surrogate. **Weights:** 0.28 critic · 0.26 predictor · 4.60 action-value · 2.50 stall-risk; actor = 2.55 supervised + 0.12 policy-gradient; stall-risk positive-class weight 3.0; annealed entropy β. **Target normalisation:** *"stall-risk targets are the realised expected-rebuffering fraction in [0, 1]"*; advantages *"standardised within each mini-batch"*; inputs via Eq. (4). **Stopping criterion:** *"early stopping halts training when the validation QoE does not improve for **35 consecutive epochs**, and the best validation checkpoint is retained."* **Epochs:** *"up to **70 epochs**"*; reported model = *"the **epoch-66** checkpoint selected on validation loss"*. **Other params:** AdamW, lr 8×10⁻⁵, weight decay 2×10⁻⁵, mini-batch 1024, GAE γ=0.99/λ=0.97, clip ε=0.16, Huber for critic/predictor/action-value. |
| 19 | 18 | «які саме буферні величини нормуються, як обробляються значення, що перевищують 15 с» (anchor: *"buffer-related quantities expressed on a unified 15-second scale"*) | **SATISFIED** | The vague anchored phrasing is gone. ¶0123 now **names each buffer quantity with its own scale**: *"15 s for **buffer occupancy**, 4 s for **buffer rate-of-change**, 6 for the **buffer-to-download ratio**"*. **>15 s handling:** Eq. (4) `x̃ = clip(x/s, −c, +c)` + *"Each feature is scaled by a fixed per-feature constant and **clamped to a bounded range** (4)"* + *"**Outliers are bounded by the scale-and-clamp step**, so a single anomalous tick cannot dominate the input"* — i.e. a buffer above 15 s normalises >1 and is clipped at the bound. *(Minor, non-blocking: the clamp bound `c` is defined as a symbol but never given a numeric value — see Observations.)* |
| 20 | 20 | «виміряна пропускна здатність залежить не лише від заданої мережевої траси, а й від реалізації браузера, транспортного протоколу, часу завантаження сегментів, буферизації та локального навантаження і т.д.» | **SATISFIED** | ¶0153 opens the *"Evaluation protocol, measurement validity and reproducibility"* section by conceding exactly this: *"Observed throughput and buffer behaviour are **not a direct read-out of the nominal link rate**: they are the joint result of the transport protocol's congestion control and retransmission behaviour (TCP), the browser's task and network scheduling …, segment sizes, request timing, caching, the player's buffering and eviction logic, and the local computational load."* All 5 named factors covered (browser ✓ transport ✓ segment timing ✓ buffering ✓ local load ✓), plus the epistemic consequence: *"reported values are treated as the central tendency of the closed-loop system, and conclusions are drawn only from differences large relative to the run-to-run variation."* |
| 21 | 19 | «фактична поведінка залежить від TCP, розміру сегментів, часу запитів, браузерного планувальника, кешування та асинхронних подій» | **SATISFIED — after fix** (was the one genuine gap) | Same ¶0153. Coverage now **6/6**: TCP ✓ · segment sizes ✓ · request timing ✓ · browser scheduler ✓ · caching ✓ · **asynchronous events ✓ (added)**. Final text: *"…the browser's task and network scheduling **and its asynchronous event handling**, segment sizes, request timing, caching, the player's buffering and eviction logic, and the local computational load."* |

## The gap found, and the fix

**Gap (comment 21).** The supervisor enumerated six confounders. The delivered file named five; `grep -i asynchron` returned **0 hits** across the whole document. Substantively adjacent ("the browser's task and network scheduling" implies the event loop), but the comment's whole point is the enumeration, so a reader checking it off would find one item missing.

**Fix.** One asserted-count (`assert n == 1`) replace in the single `w:t` run holding the sentence:

- before: `the browser's task and network scheduling, segment sizes, request timing, caching,`
- after: `the browser's task and network scheduling and its asynchronous event handling, segment sizes, request timing, caching,`

+5 words, existing comma-list style, no structural change. Pre-edit backup kept at `scratchpad/BACKUP_v2_before_async_fix.docx`. Pipeline: `unpack.py` → asserted replace → `pack.py` → `validate.py`. **Not committed.**

## Detail / completeness verdict — PASS

Method is reimplementable from the text alone. Every checklist element present:

| Element | Present | Where |
|---|---|---|
| 44 features by 9 groups | ✓ (sums to 44) | ¶0123 |
| 5 heads | ✓ | ¶0054, ¶0122, Fig. 1 |
| LSTM + attention | ✓ (2-layer, hidden 128, dropout 0.18, 10-step window) | ¶0054, ¶0122, Eq. (5) |
| 8-rung 4K ladder | ✓ (0.2/0.4/0.8/1.5/3/6/10/16 Mb/s → 144p–2160p) | ¶0136, Fig. 1 |
| Decision rule | ✓ | Eq. (9)+(10), ¶0082, Alg. 1 |
| Every safety gate | ✓ (stall-risk veto · over-commit cap · capture climb · danger clamp · capacity clamp · start-up guard · pacing · anti-oscillation) | Eq. (10)–(12), ¶0092, Alg. 1, Fig. 2 |
| Full training recipe (all loss coefficients + epochs + early stop) | ✓ | Eq. (13)+(14), ¶0124, ¶0134 |
| Testbed | ✓ (browser-in-the-loop, real HLS.js, wall-clock lock, container) | ¶0136, ¶0154 |
| Protocol | ✓ (seeds 8/29/47/61 frozen + 13/37/71/91 pre-registered; 8 seeds × 10 scenarios = 80 paired) | ¶0152 |
| Metric with source | ✓ (linear QoE, Yin [5] / Mao [6] / ITU-T P.1203 [16]) | ¶0071, Eq. (7)+(8) |
| Limitations | ✓ (5 numbered items incl. non-independence + scenario-level n=10 test) | ¶0229 |
| Measurement validity | ✓ | ¶0153 |
| Data-availability statement | ✓ (model `968f1aa80453458e`, sha256 manifest, on-request + archive on acceptance) | ¶0234 |

**Corpus provenance (run-era) — CONFIRMED.** ¶0134 reads: *"the corpus that trained the evaluated model comprises **100800** per-second decision ticks drawn from **840** teacher-rollout episodes of 120 decisions each: 21 teacher policies over the ten trace profiles at the four training seeds **7, 42, 123 and 999**, of which 40 episodes are offline-optimal dynamic-programming oracle rollouts. … the reported model is the **epoch-66** checkpoint selected on validation loss."* Arithmetic checks: 840 × 120 = 100 800 ✓. Superseded figures **938952 / 938,952 / 8694 / 843696 / 843,696 / 95256 — all 0 hits ✓**.

## Verification results (all on the FINAL file, post-fix)

| Check | Result |
|---|---|
| `validate.py` | **All validations PASSED** |
| Number audit | `9 of 10`=7 ✓ · **`10 of 10`=0 ✓** · `95.3`=6 ✓ · `89.9`=4 ✓ · `4.16`=6 ✓ · `2.35`=6 ✓ · `3.01`=5 ✓ · `3.05`=6 ✓ · `4.3×10⁻¹¹`=5 ✓ · `0.9989`=2 ✓ · `n = 80`=2 ✓ · `3.75`=7 ✓ |
| Reference integrity | **21 refs; 21 cited; first-citation order = 1…21 strictly sequential; 0 uncited; 0 dangling** ✓ |
| Equation editor | `oMathPara`=**14**, `oMath`=**14**, plain-text formulas=0; all 14 symbol-explained ✓ |
| Ukrainian-clean | Russia/Belarus/росси/беларус/москв = **0** ✓ |
| Comment-2 test | 14 sentences ≥55 words, **all enumerative**; 0 subordinate-clause chains ✓ |
| **Real Word page count** | **16 pages — at the ≤16 journal cap** ✓ (unchanged by the fix: pre-edit backup also 16) |

### Page-count caveat worth recording

The first Word render reported **21 pages** and its AppleEvent **timed out**. This was a **false alarm from a contaminated Word session** — an unrelated document (`Makohon_Opys_proektu_CHERNETKA_20260716.docx`) was open in Word, and the PDF's page tree came back `/Count [8, 8, 5, 21]`: the article's 16 pages plus a stray 5-page node. After `quit saving no` and a clean relaunch the same file renders `/Count [8, 8, 16]` = **16 pages**, confirmed independently by `pypdf` (`len(reader.pages)` = 16; page 1 = the УДК/title page, page 16 = references). Controls agree: pre-edit backup = 16, no-op unpack→pack round-trip = 16.

**Lesson for future renders: close other documents in Word first, and treat a timed-out AppleEvent render as invalid.**

## Observations (non-blocking, no action taken)

1. **Clamp bound `c` has no numeric value.** Eq. (4) uses `clip(x/s, −c, +c)` and ¶0063 explains *"c is the clamp bound"* — so comment 9 (explain every symbol) is satisfied — but no number is given. Reimplementation would need the released artifact for the exact bound. Left as-is: not requested by any comment, and adding a number would assert a value not otherwise stated in the text.
2. **Comments 20/21 transposed** relative to strict `w:id`+1 (see Numbering note). Cosmetic only; both are satisfied.
3. **16 pages is exactly at the cap** — any future addition risks a 17th page. The async fix consumed no page budget.
