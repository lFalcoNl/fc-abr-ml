# I. Чернетка vs Herald v2 — derivation, coverage, register

**Source of truth:** `scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx` (REAL Word render: **16 pp**; 14 eq.; 10 fig.; 4 tables) — **not modified by this pass**.
**Aligned:** `scopus/report/Makohon_Opys_proektu_CHERNETKA_20260716.docx` ← `_work/v2/uk_draft/chernetka.md` ← `build_uk_chernetka.py`.
**Method:** full text of both extracted with `python3` + `zipfile` + regex (`w:t` **and** `m:t` nodes, so OMML math is captured), then claim-by-claim diff.

---

## STEP 1 — CONSISTENCY

### 1a. Verified AGREEING (no edit needed)

Every one of these article values was found in the чернетка with the identical value:

| Block | Article claims verified present and equal in чернетка |
|---|---|
| Architecture | 44 features; **all 9 group counts** (9/8/4/5/4/4/3/3/4, sum = 44, checked arithmetically); `[1, 10, 44]`; 2×LSTM(128); additive attention; dropout 0,18; 5 heads; 8-rung ladder 0,2/0,4/0,8/1,5/3/6/10/16; precursor weights 0,7/0,25/0,25/0,2; decision blend 0,80/0,20 |
| Gates | stall-risk veto (eq. 10), volatility over-commit cap (eq. 11), capture climb (eq. 12) — all three with matching conditions (cRate > 0,2; b < 10; P_stall > 0,15; r_mid = L[5]; capCap ≥ 2·a*_prev; b ≥ 0,5·b_max; Δcong < 0,10; ≥ 2 ticks) |
| Training | 100 800 ticks; 840 rollouts; 21 teachers; 10 profiles; seeds {7, 42, 123, 999}; 40 oracle episodes; epoch 66 of ≤ 70; patience 35; AdamW 8×10⁻⁵ + decay 2×10⁻⁵; batch 1024; coefficients 0,28 / 0,26 / 4,60 / 2,50; actor 2,55 + 0,12; clip ε = 0,16; BCE pos-weight 3,0; GAE 0,99 / 0,97; scales 15 с / 4 с / 6 / 4 с + clamp to 1; 18000 кбіт/с; 1200 мс |
| Testbed | isolated container, no host mounts, HLS.js, deterministic per-second traces, wall-clock real-time lock, 10 scenarios (all 10 tiers + conditions + challenges match Table 1) |
| Metric | linear QoE; μ = R_max; μ = 4,3 sensitivity; Yin/Pensieve origin + ITU-T P.1203 (named in plain words, zero `[N]`) |
| Results | **all 40 cells of article Table 2** (10 scenarios × 4 controllers) byte-equal; 9/10; 4,16 vs 2,35/3,01/3,05; −95,3 %; 3,75 с vs 80,3 с; −89,9 %; 4,56 мс; n = 80; 80/80; 70/80; p ≤ 4,3×10⁻¹¹; 7/10 at μ = 4,3; evening −4,0 % p = 0,38; tier means +4,2 / +80,2 / +111,5; μ=4,3 aggregate 4,19/4,11/4,11/2,54; scenario-level p ≤ 0,0039 |
| Honesty | AUC 0,9989 stated as **discrimination, not calibration** (чернетка is *more* explicit than the article: it names the missing reliability diagrams / Brier / ECE); denominator inflation on the 4 scenarios < 1 Мбіт/с with the article's absolute gains (+1,20 / +1,01 / +1,15 / +1,15); metric dependence; novelty framed as **combination + causal deployment, not a first** |

### 1b. MISMATCHES FOUND → FIXED in the чернетка

| # | Where | Article (truth) | Чернетка said | Action |
|---|---|---|---|---|
| M1 | §8.3 | Article renders **16 pp** (grew at `37e`/`b6bc744`/`9dc4c7f`; it was 15 pp only at `04203f3`) | «обсяг **15 сторінок** A4» | → «**16 сторінок** A4 … рівно на верхній межі» (+ the consequence: any addition now needs an equal cut) |
| M2 | §8.3 | Measured now: UA abstract **2 411** chars, EN **2 076** | «2 403 і 2 071 знак» (stale; the Jul-15 audit had measured 2258/2071) | → «2 411 і 2 076 знаків» |
| M3 | §1.2 | «cloud/хмарний» occurs **12×**, in title, abstract, keywords, introduction, **objectives** and conclusions; **zero** in method/results (load-bearing part **TRUE**, verified section-by-section) | «**11 разів**, усі в назві, анотації, вступі та висновках» (count wrong; «формулювання мети» + «ключові слова» omitted) | → 12×, full section list, and the negative extended to «аналізі літератури, методі, описі стенда чи результатах» |
| M4 | §5.2 Table | Article Table 3 prints **3.75** | table cell printed «**3,8**» (чернетка's own prose said 3,75 → internally inconsistent) | → «3,75» |
| M5 | §4.1 | comment-21 fix names **asynchronous event handling**, network scheduling and the player's **eviction** logic among the confounders | all three absent | → added «планування задач **і мережевих запитів** … та його **асинхронної обробки подій** … логіки буферизації **та витіснення**» |
| M6 | §4.2 vs §5.3 | «telemetry-blind cliff» = blind **to a throughput-only controller**; these are the ML's biggest wins (+139,3 / +155,9 / +83,0 %) | §4.2 called them «**Сліпі до телеметрії** обриви» (reads as "no precursor exists") while §5.3 said «перевага **не виникає** там, де провал **телеметрично сліпий**» — a flat **self-contradiction** against the чернетка's own table | → class renamed «**Обриви, невидимі без телеметрії**» (3 table cells + prose); §5.3 restated as «перевага не виникає там, де провал **не має передвісника в телеметрії**» |

**No case was found where the чернетка was right and the article wrong.** The article was not touched (`git status` on `scopus/final_versions/` clean).

---

## STEP 2 — COVERAGE («все описує»)

Article content that the чернетка did **not** cover, now added:

| # | Article source | Added to чернетка |
|---|---|---|
| C1 | «Analysis…» final ¶ — *the argument for ML as the solution class* (contribution (i)) | §1.1 «**Чому машинне навчання, а не досконаліша евристика**»: the four structural properties (high-dimensional 44 heterogeneous features / partially observed / non-stationary / directly supervised risk target), AUC 0,9989 vs a static threshold, one model over the full regime distribution vs per-subset hand bias, fitted parameters vs manual rule maintenance, «виключають подальше доналаштування фіксованої евристики», **bounded by the чернетка's own §6.3 negative result** so it does not overclaim |
| C2 | «A final risk-gated danger clamp…» (Algorithm 1, line 12) | §2.4 **Затискання за небезпекою** now carries its mechanism (thin buffer + deteriorating throughput → lower-middle rung); «Троє воріт несуть механізм» → «**Четверо**» |
| C3 | Results ¶ + Fig. 7 — quality/stability plane | §5.2 «**Площина «якість проти стабільності»**»: EWMA in the low-bitrate/low-stall corner (**5,1×** more rebuffering), RobustMPC/BOLA+tel in the high-bitrate/high-stall corner (**30 і 29×**), ML alone in the favourable region because anticipation decouples the two axes |
| C4 | Table 4 rows absent from the чернетка | 3 rows added to the §5.2 aggregate table: **Найгірша посценарійна QoE** (−0,05 / −0,96 / −0,88 / **1,72**), **Використання міжрівневої телеметрії** (немає / немає / часткове / повне), **Виграно сценаріїв** (0 / 1 / 0 / **9**) + the "raises the floor, not only the average" reading |
| C5 | Fig. 8 caption | §5.2 per-metric gaps to the strongest classic: **+36 % / +80 % / +68 % / +57 %**, efficiency **+60 %** vs RobustMPC/BOLA+tel and **+13,6 %** vs EWMA |
| C6 | «Mechanism analysis and the hardest cases» | §5.3 mechanism now attributed per class with the article's numbers (cliffs +139,3 / +155,9 / +83,0; traps +180,9 / +143,7; sustained contention +63,4 via the capture climb) |
| C7 | fake-recovery ¶ (the suite's most adversarial case) | §5.3 new ¶: leads BOLA+tel **2,16 vs 2,07 (+4,4 %)** at 0,87 s residual; declines the burst **and** distinguishes the genuinely safe windows after it; evidence the advantage is the mechanism, not a favourable scenario |
| C8 | Table 2/3 «Note: … computed on unrounded per-seed means» | §5.2: «Відсотки й посценарійні дельти обчислено на незаокруглених посідових середніх…» |

**Deliberately not carried over:** the article's «Data and code availability» sentence about the artifact not being publicly hosted / available on request (publication admin, excluded by the "no admin content" constraint; the *technical* pinning — model `968f1aa80453458e`, sha256 manifest, isolated rebuild — is fully covered in §2.5 and §7). The baselines' own equations (1)-(3) stay prose-only: origins are named in plain words as required, and the 9-equation OMML budget is spent on the proposed method.

---

## STEP 3 — «без зайвих слів» + FORMAL REGISTER

### Filler cut (carried no fact, mechanism or decision)

- §2.1 «Саме це робить систему замкненою, а не розімкненим передбачувачем.» (restates the sentence before it)
- §2.3 «а не смаком»; «обрано знизу, від достатності, а не зверху, від ємності» (rhetoric)
- §1.2 the three-clause gloss of the aim's own wording (kept only the acceptance criterion)
- §3.1 «Майбутнє каже моделі, що було б правильно, але ніколи не ухвалює рішення під час прогону» (restatement)
- §4.3 «раннє заперечення … закрито конструктивно, а не риторично»; «Перший доданок складає… третій штраф за плавність» (restates the «Тут …» symbol list directly above); «вибір ваг більше не є ступенем свободи автора» + the headline clause (said again in §6.2)
- §5.1 «(ідентичний хеш траси у всіх 80/80 комірках)» (proved in full in §7)
- §5.2 «Два уточнення, без яких ці числа були б перебільшенням.»; «і обидва числа наводяться поруч»
- §6 intro: the meta announcement of the «пробували → вийшло → чому → висновок» scheme
- §6.2 «Залежність від метрики» result restated §5.3's numbers → now cross-references §5.3
- §2.4 «(є запас, можна ризикнути)», «(телеметрія псується, ризикувати не можна)»; «Ворота гейтовані ризиком, тому на чистому каналі не спрацьовують» (restates the layer invariant)
- §8.2 first ¶ and second ¶ restated each other → merged

### Informal → formal (register pass)

| Found | Replaced with |
|---|---|
| `→` in §6 scheme, gate-order table cells (26 arrows), «надзобов'язання → спорожнення → паніка», «0,837 → 0,804 → 0,747», «зупинки 1 → 3 с», «дропаут 0,18 → 0,30» | semicolons / «потім» / «з … до …»; the gate table's sequencing moved into the lead-in sentence («у межах кожного кроку ворота виконуються в наведеній послідовності»). **Zero `→` remain** |
| «**Пробували** / **Вийшло** / **Чому** / **Висновок**» (×10) | «*Експеримент.* / *Результат.* / *Причина.* / *Висновок.*» — formal labelled sentences, all 11 negative results kept |
| «я намагався спростувати цей набір даних і зазнав невдачі за кожним вектором» | impersonal: «витримано 8/8 ворожих векторів» |
| «аудит йому не довіряв» | «його виходи не бралися на віру» |
| «Жива перевірка витягла» | «Перевірка на живому образі вилучила» |
| «Атака «…» б'є в…» / «…відбита» | «Заперечення «…» спрямоване на…» / «…знято» |
| «бій із солом'яним опудалом» | «порівняння з навмисно ослабленим суперником» |
| «бітрейт не «фармиться»» | «доставлений бітрейт не знецінюється зупинками» |
| «політика не піддається на наживку» | «політика не підвищує щабель» |
| «актор був «зголоднілий»» | «частка актора була пригнічена допоміжними головами» |
| «конкуренція за CPU **морить** безголовий програвач» | «…**позбавляє** безголовий програвач обчислювального ресурсу» |
| «класичні методи **їдуть** на високому щаблі», «**в'їхати** в реальний колапс», «модель почала **їхати** на 10+ Мбіт/с» | «утримують високий щабель», «увійти в реальний колапс», «почала утримувати 10+ Мбіт/с» |
| «голова **скотилася** в середнє», «втрата **марнувала** хорошу мітку» | «голова **збіглася до середнього**», «втрата не давала змоги її використати» |
| «усі 6 **провалилися**», «класичні методи на них **провалювалися**» | «усі 6 **виявилися невдалими**», «**зазнавали невдачі**» |
| «просто в обрив», «просто програють буферизований вміст» | «безпосередньо в обрив», «буферизований вміст відтворюється крізь нього» |
| «по суті є моделлю ризику» | «є за призначенням моделлю ризику» |
| «насправді виконує поточний код дерева» | «фактично виконує поточний код дерева» |
| «Найчесніша характеристика роботи належить аудитові» | «Підсумкова характеристика за результатами аудиту» |
| «наукова вітрина», «Урок прямий», «і це справжня знахідка» | cut |
| ALL-CAPS verdicts «**ЛЕГІТИМНО**», «**ВІДТВОРЮВАНО**» | lower-case bold «легітимно», «відтворювано» (no emphasis by capitals) |
| Anglicisms: «рантайм-підйом», «рантайм-щит», «чекпойнт» ×2, «скорер», «датасет» ×2, «закомічений/комітований» ×5, «тіків» ×2, «дропаут» | «підйом під час виконання», «щит часу виконання», «контрольна точка», «скрипт оцінювання», «набір даних», «зафіксований у сховищі», «тактів», «dropout». Kept as identifiers: ONNX, LSTM, HLS.js, AdamW, PPO, BCE, GAE, sha256, `smooth_l1`, the policy's SENSE/INFER/… phase names (column relabelled «**Крок у коді політики**» so the caps read as code identifiers, not emphasis), and «сід» (the article itself uses «сід» with a gloss) |
| Scare quotes for irony/colloquialism: «чого модель хоче», «в середньому», «переспостерігати», «ізольований» прогін, «запобіжники роблять роботу»/«модель робить роботу», «бачить» цей обрив, `L[0…7]` | formalised («розподіл переваг моделі за щаблями», «посесійно повною, а не лише усередненою», «повторно спостерегти», «номінально ізольований», «перенести функцію передбачення з рукописних запобіжників у саму модель», «Горизонт передбачення цього обриву», `L[0..7]` = the article's own notation) |

Kept: «тобто» in all 18 places — each introduces a definition («тобто n = 80 парних порівнянь», «тобто нижче за випадкове вгадування»), which is standard scientific Ukrainian, not filler.

---

## LAYOUT DECISION (reported, not silent)

The coverage additions (C1-C8, ≈ 520 words) pushed the REAL Word render from 19 to **21 pp** against a hard max of 20. Prose compression recovered ≈ 145 words but not two pages — the previous pass had already removed the filler, so there was no further ≈ 450 words to cut without losing a number, a mechanism, or one of the eleven negative results.

Resolution: **body `line_spacing` 1.25 → 1.15** in `build_uk_chernetka.py` (documented in-file). 1.15 is what this document's own headings already use; every font size, margin, figure width and table size is unchanged, and no content was lost. Result: **19 pp**, inside the 15-19 band.

---

## VERIFICATION (all on the built .docx, extracted from `word/document.xml`)

| Check | Result |
|---|---|
| REAL Word render (Word quit first) | **19 pages** (band 15-19, hard max 20) |
| `validate.py` (OOXML XSD) | **All validations PASSED**, 448 paragraphs |
| em dash U+2014 / en dash U+2013 | **0 / 0** |
| arrow U+2192 `→` | **0** |
| exclamation `!` / question `?` / ellipsis `…` | **0 / 0 / 0** |
| informal labels «Пробували»/«Вийшло» | **0** |
| `[N]` citation markers | **0 non-ladder** (6 hits, all `L[0]`, `L[3]`, `L[5]`, `L[7]`) |
| bibliography | **none** |
| TOC | **no field at all** (`w:fldChar` count = 0) |
| Ukrainian-clean ы/э/ъ/ё | **0** |
| RU/BY tokens | **0** |
| ORCID / оплата / git | **0** |
| `938952` / `8694` / `843696` | **absent** |
| native OMML equations | **9** `m:oMathPara`, **0** equation PNGs |
| symbol explanations | **9** «Тут …» blocks (one per equation) |
| negative results | **11** (10 in §6 with Експеримент/Результат/Причина/Висновок + rejected own QoE metric in §4.3) |
| article Table 2 | **all 10 rows / 40 cells** present and equal |
| feature groups | all 9 counts equal, **sum = 44** |
| word count | **8 577** words (docx body) |
| article file | **untouched** (`git status` clean on `scopus/final_versions/`) |
| 50-page `Rozgornutyi` draft | **untouched** |

Not committed, per instruction.
