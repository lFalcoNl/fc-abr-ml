# Adversarial Quality Audit — Makohon_ABR_HeraldKhNU_v2_20260715.docx

**Date:** 2026-07-15
**Auditor role:** journal technical editor + native-level Ukrainian proofreader
**Target:** `scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx`
**Reference rules:** `_work/v2/journal_style/heraldts_style_guide.md` + rendered samples in `_work/v2/journal_style/samples/`
**Render:** exported via installed Microsoft Word (AppleScript) → `_work/v2/audit_render.pdf`, **15 pages**, inspected page by page at 150 dpi (zooms at 400 dpi).

---

## VERDICT: **READY-AFTER-MINOR-FIXES**

One genuine content error (Fig. 8 caption, MAJOR) and one layout break (orphaned Table 3 header, MAJOR) must be fixed; everything else is minor polish. No BLOCKER-class defects. The document is structurally journal-compliant: correct head-matter order, all 5 mandated sections, A4 with exact 2.5/1.5/2.5/2.5 cm margins, TNR 10 pt body at 1.3 spacing, native OMML equations (1)–(14) with right-aligned numbers, captions below figures / titles above tables, ДСТУ-8302 references with DOIs, 15 pages (limit 6–16), both abstracts > 1800 chars, ≤ 6 keywords per language, no macros, no Russian/banned sources, no duplicated paragraphs, all cross-references and printed numbers internally consistent (up to rounding-display nits listed below).

---

## 1. RENDER — page-by-page notes (audit_render.pdf)

| Page | Content | Findings |
|---|---|---|
| 1 | DOI line, УДК, укр. author block (ORCID/e-mail), укр. CAPS title, укр. анотація, ключові слова; EN author block, EN CAPS title, EN abstract begins | Clean. Placeholders as intended. |
| 2 | EN abstract end, Keywords, Received/Accepted/Published, CC-BY, ©, Introduction, Analysis heading | Clean. Received filled 15.07.2026 (dd.mm.yyyy ✓). |
| 3 | Eqs (1)(2)(3) native math, numbers right-aligned | Clean. Plain-text `Q_t`, `r_k` underscores in prose (F-08). |
| 4 | Objectives heading, Main-material heading, Fig. 1 + caption below | Fig. 1 inner text small (~5–6 pt at print scale) (F-07). |
| 5 | Eqs (4)–(8), two subsection lead-ins | Clean. |
| 6 | Eqs (9)–(12), Algorithm 1 (Consolas 7.5 pt) | Eq (12) wraps to a 2nd line awkwardly (F-12). Only ~15 % of the text area unused at bottom — acceptable, no blank-half-page problem. |
| 7 | Fig. 2 + long caption, Training methodology | Fig. 2 inner text very small (F-07). Verified at 400 dpi: figure says "causal telemetry" — **not** a typo (false alarm at low res). |
| 8 | Eqs (13)(14), Evaluation protocol, Table 1 title + start | Clean. |
| 9 | Table 1 continuation, Results, Table 2 title + start | Table 1 continues WITHOUT repeated header row (F-05). |
| 10 | Table 2 continuation + suite row, Figs 3 & 4 + captions, Table 3 title + header row **alone at page bottom** | Orphaned Table 3 header (F-02). Table 2 continuation also lacks header repeat (F-05). |
| 11 | Table 3 body, Fig. 5, Fig. 6, stats paragraph | Clean; all stats internally consistent. |
| 12 | Fig. 7, Fig. 8, μ=4.3 sensitivity, Comparison heading | **Fig. 8 caption labels scrambled** (F-01). |
| 13 | Table 4, Fig. 9 (heatmap), Fig. 10, Mechanism analysis | Clean. |
| 14 | Fake-recovery & Evening-Congestion paragraphs, Scope and limitations, Conclusions | Clean; house-style phrases ("The results of the study show…", "Based on the experiments conducted…") present. |
| 15 | Conclusions end, References 1–15 | Clean. Final page ~49 % empty — normal for a last page. |

Global render checks: no figure overflows margins (max figure width 14.2 cm vs 17.0 cm text width); all 10 figures are **inline** (0 floating anchors); every caption sits on the same page as its figure; all 14 equations are native OMML (no placeholder boxes); fonts are TNR + Consolas (algorithm listing only); no widow/orphan section headings; no broken pagination other than F-02.

---

## 2. Journal-compliance checklist (rule → status)

| # | Rule (style guide) | Status |
|---|---|---|
| 1 | DOI line top of p.1 `10.31891/2307-5732-…` | ✓ present with intended editor placeholder |
| 2 | УДК mandatory | ✓ `УДК 004.7:004.85` (recommended code) |
| 3 | JEL | correctly omitted (none of the IT samples print one) |
| 4 | Author block lang-1: SURNAME NAME caps / affiliation / ORCID / e-mail | ✓ order correct; Установа+ступінь+ORCID are intended placeholders |
| 5 | Title lang-1 ALL CAPS centred bold | ✓ |
| 6 | Abstract lang-1 one justified paragraph | ✓ (italic, justified, single paragraph) |
| 7 | Keywords lang-1 ≤ 6 | ✓ exactly 6 |
| 8 | Author block lang-2 (caps + affiliation only) | ✓ MAKOHON PAVLO + [Institution], no ORCID repeat |
| 9 | Title lang-2 ALL CAPS | ✓ (note F-11: "QOE-AWARE") |
| 10 | Abstract + keywords lang-2 | ✓ exactly 6 keywords |
| 11 | Received/Accepted/Published bilingual block | ✓ Received filled 15.07.2026; Accepted/Published `[dd.mm.yyyy]` intended |
| 12 | CC-BY 4.0 notice | ✓ verbatim |
| 13 | © Surname Name | ✓ `© Макогон Павло` |
| 14 | Ukrainian анотація ≥ 1800 chars w/ spaces | ✓ **2258 chars** (measured from XML); EN abstract 2071 chars — both exceed |
| 15 | 5 mandatory sections | ✓ exact wording: Introduction / Analysis of recent research and publications / Formulation of the article's objectives / Presentation of the main material / Conclusions — unnumbered, bold, left-aligned |
| 16 | TNR 10 pt | ✓ body sz=20 half-pt; abstracts 9 pt, captions 9.5 pt, tables 8–8.5 pt, algorithm 7.5 pt Consolas — smaller-in-tables matches sample practice |
| 17 | Line spacing 1.3 | ✓ body w:line=312; single-spacing only in tables/captions/algorithm |
| 18 | A4 portrait | ✓ pgSz 11906×16838 |
| 19 | Margins 2.5/1.5/2.5/2.5 cm | ✓ exact (1417/850/1417/1417 twips) |
| 20 | .docx, no macros | ✓ no vbaProject, OOXML |
| 21 | Figures inline, grouped single objects | ✓ 10 inline PNG drawings |
| 22 | Figure captions below, centred, `Fig. N.` | ✓ all 10 |
| 23 | Table titles above, `Table N – Caption` | ✓ all 4 numbered tables |
| 24 | Equations MS Equation/MathType, `(N)` right | ✓ 14 native OMML zones, numbers right via 2-col layout tables |
| 25 | SI units | ✓ (Mb/s, s, ms, %) — see F-09 on Mb/s vs Mbps mixing |
| 26 | 6–16 pages | ✓ 15 pages (fee ≈ 15×125+50 = 1925 UAH) |
| 27 | References ДСТУ 8302, author-led, `– DOI:` | ✓ all 15 refs author-led form; DOIs printed for all that have one (7, 11, 12, 14, 15 legitimately have none) |
| 28 | `[N]` in-text, numbered by first appearance | ✓ order verified 1→15 strictly sequential; every ref cited, every citation resolves |
| 29 | Single `References` heading (all-Latin list) | ✓ |
| 30 | No Russian / RU-BY-published sources | ✓ (ACM, IEEE, USENIX, MIT Press, ITU, arXiv, GitHub) |

---

## 3. Findings with severity

### MAJOR

- **F-01 — Fig. 8 caption mislabels four of five bars.** Caption (p.12) reads "(+36% QoE, +80% worst-case QoE, +68% buffer stability, +57% fewer stall seconds, +60% fewer stall events)". The chart itself (verified at 400 dpi) shows: +36 % mean QoE, **+80 % less rebuffering (stall time)**, **+68 % fewer stall events**, **+57 % buffer stability (time < 2 s)**, **+60 % bandwidth efficiency (QoE per Mbps)**. "Worst-case QoE" appears nowhere in the chart. A reviewer matching caption to bars will catch this immediately. Fix the caption to mirror the bar labels.
- **F-02 — Table 3 header orphaned.** The title "Table 3 – Suite-aggregate performance metrics…" plus the dark header row are the last elements on p.10, while the entire body starts on p.11. Insert a keep-with-next / page-break so title+header+first row stay together.

### MINOR

- **F-03 — Rounding-consistency of printed percentages.** Percentages are computed on unrounded means but tables print 2-decimal means, so a reader recomputing from the printed values gets slightly different numbers: headline +36.5 % (4.16/3.05 → 36.4 %), stall events −89.9 % (1.6/16.1 → 90.1 %), Starlink +143.7 % (1.72/0.70 → 145.7 %), Wi-Fi Roam +180.9 % (1.87/0.67 → 179.1 %), LTE/5G +139.3 % (1.97/0.82 → 140.2 %), Stadium +63.4 % (3.54/2.16 → 63.9 %). None flips a conclusion. Suggested one-line fix: footnote under Tables 2–3 "percentages are computed on unrounded per-seed means".
- **F-04 — 3.75 s vs 3.8 s dual precision.** Table 2 suite row and §Scope print ML total stall as 3.75 s; Table 3 and the abstracts print 3.8 s. Same number, two precisions — pick one (or footnote).
- **F-05 — Multi-page tables lack repeated header rows.** Table 1 (p.8→9) and Table 2 (p.9→10) continue on the next page with no header repeat or "Continuation" note. In Word: table properties → "Repeat as header row at the top of each page".
- **F-06 — Held-out-seed terminology in the анотація: «прихованих сідів».** "Прихований" = concealed; held-out is better rendered «відкладених (held-out) сідів». Also consider glossing «сід» once: «сід (фіксоване початкове значення генератора)».
- **F-07 — In-figure text size in Fig. 1 and Fig. 2 (~5–6 pt at print scale).** Legible on screen when zoomed, borderline in A4 print. If the editor complains, split Fig. 2 or enlarge to full text width (17 cm).
- **F-08 — Plain-text underscores in prose.** Symbol-explanation paragraphs (and both abstracts) print `Q_t`, `R_max`, `x_t,i`, `P_t`, `τ_r`, `Â_t`, `κ_t`, `μ = R_max` as literal underscore text while the displayed equations use proper subscripts. Convert in-prose symbols to real sub/superscripts (or at least in the two abstracts, which are the journal's shop window).
- **F-09 — Mb/s vs Mbps mixed.** QoE values use "Mb/s", delivered bitrate uses "Mbps" (Table 3, Fig. 10, body). Unify (Mb/s is the more SI-ish form already used for the ladder).
- **F-10 — Ukrainian stylistic/terminology polish (анотація is grammatically correct; these are register upgrades):**
  1. «тренд часу обігу» (RTT) → «тренд часу кругового проходження (RTT)» — «час обігу» reads as monetary circulation.
  2. «обмежені виміряною ємністю каналу» → «…виміряною пропускною здатністю каналу» — unify with «пропускною здатністю» used earlier in the same sentence chain; «ємність каналу» is a calque of "capacity".
  3. «Модель виконується причинно у браузері» → «Модель працює в каузальному режимі в браузері…» — and unify «причинний»/«каузальний» (both are used; pick one, «каузальний» matches «каузальний шар безпеки»).
  4. «споживає 44 причинні ознаки» → «отримує на вхід 44 причинні ознаки» — «споживає ознаки» is a calque of "consumes features".
  5. «який мінімізує ризик зупинок безпосередньо» → «який безпосередньо мінімізує ризик зупинок» (word order).
  6. «Чесно зафіксовано обмеження» → «Відкрито зазначено обмеження» — «чесно» is informal for academic register.
  7. «за 4,56 мс на рішення повністю на клієнті» → «витрачаючи 4,56 мс на ухвалення рішення, повністю на боці клієнта».
  8. «статистично нерозрізненний паритет» → «статистично значуща різниця відсутня» (safer, standard collocation).
  9. «Усі числа отримано детермінованим ізольованим прогоном» → «Усі числові результати отримано детермінованим ізольованим запуском» («прогін» is colloquial).
  10. Optional: «якість досвіду (QoE)» is acceptable and used in UA literature; «якість сприйняття (QoE)» is the slightly more established variant — keep as is if used consistently (it is).
  None of these is an error; > 10 errors/page return-threshold is nowhere near being hit.

### COSMETIC

- **F-11 — "QOE-AWARE" in the English CAPS title.** Stored as literal caps, so QoE lost its mixed case; Ukrainian title correctly keeps «QoE-ОРІЄНТОВАНОГО». Consider "QoE-AWARE".
- **F-12 — Eq. (12) wraps to a second line** ("← a* + 1" dangles). Shorten the condition or reduce to two stacked lines deliberately.
- **F-13 — Table colour styling.** Dark navy header fills with white text, pink hard-tier shading, red accent percentages — the journal's printed tables (all 3 samples) are plain black-on-white with bold headers. Information survives grayscale, so this is tolerable, but expect the typesetter to flatten it.
- **F-14 — Straight apostrophe (U+0027) in Ukrainian text** («п'ятьма», «зобов'язань») instead of typographic ' (U+2019/U+02BC).
- **F-15 — Submission layout vs printed look (informational).** In the printed samples the author block, ORCID, e-mail and section headings are **centred**, and the Received-block sits left with the CC-BY logo right; our submission has the author block left-aligned and headings left-aligned (which follows the submissions-page wording "left-aligned, bold"). The journal's typesetter imposes the final look; no action required.
- **F-16 — Caption bolding depth.** Sample bolds the entire figure caption; ours bolds only "Fig. N." with regular caption text. Both patterns appear across issues; no action required.

### Placeholders inventory (all INTENDED — must be filled before actual submission)

1. DOI suffix: `[to be assigned by the editor]` (p.1)
2. `[Установа]` (p.1, Ukrainian author block)
3. `[Науковий ступінь / посада]` (p.1)
4. ORCID: `https://orcid.org/[XXXX-XXXX-XXXX-XXXX]` (p.1)
5. `[Institution]` (p.2? — English author block, p.1 bottom)
6. `Accepted [dd.mm.yyyy]` (p.2)
7. `Published [dd.mm.yyyy]` (p.2)

No unintended placeholders, no TODO/TBD/lorem remnants found anywhere in the XML text.

---

## 4. Cross-consistency verification (all pass unless noted)

- **9 of 10**: abstract (укр+англ), Introduction, Results, Table 2 suite row ("9/10 win"), Table 4 ("Scenarios won: 9"), Fig. 4 caption, Conclusions — consistent everywhere.
- **4.16 / 2.35 / 3.01 / 3.05**: abstracts (4,16/2,35/3,01/3,05), Results body, Table 3, Table 4, Conclusions — consistent. (Fig. 5 rounds to 4.2/2.4/3.0/3.0 — fine.)
- **+36.5 %**: abstract, Results, Conclusions — consistent; see F-03 for printed-rounding nit.
- **95.3 %**: abstracts, Results (80.3→3.8 s), Scope, Conclusions, Fig. 6 caption ("95%") — consistent; 3.8/80.3 = 95.27 % ✓.
- **89.9 %**: abstracts, Results, Conclusions — consistent; see F-03.
- **p ≤ 4.2×10⁻¹¹**: abstracts, stats paragraph (2.4×10⁻¹⁴ / 4.2×10⁻¹¹ / 4.2×10⁻¹¹), Conclusions — consistent (max of the three adjusted p's ✓).
- **n = 80**: abstracts, Introduction (80 paired sessions), stats paragraph, Conclusions ✓; 10 scenarios × 8 seeds ✓.
- **0.9989 AUC**: p.3 (ML motivation) and p.12 (Table-4 discussion) ✓ identical.
- **4.56 ms**: abstracts, Table 3, Table 4, Fig. 10 discussion, Conclusions ✓.
- **p = 0.38** (Evening Congestion): abstract, p.14 ✓; −4.0 % pooled = 6.03 vs 6.28 ✓; EWMA 3.08, BOLA+tel 6.11 ✓; stall-free on all 8 seeds claim consistent with Table 2 (0.00 s) ✓.
- **Tier means**: E +4.2 / M +80.2 / H +111.5 (body) = Table 2 suite row ✓; medium mean (4.4+139.3+180.9−4.0)/4 = 80.15 ✓; hard mean (155.9+63.4+143.7+83.0)/4 = 111.5 ✓.
- **Absolute gains** +1.20/+1.01/+1.15/+1.15 Mb/s vs Table 2 differences ✓ (±0.01 rounding).
- **Figures/tables all referenced**: Fig. 1–10 each referenced in text before or on the figure's page; Tables 1–4 all referenced ✓.
- **Equations (1)–(14)**: sequential, each one referenced in prose ("In (N)…" or functional reference) ✓.
- **Citations [1]–[15]**: first-appearance order strictly increasing; all 15 refs cited; no citation without a ref ✓. (Bracket tensor/interval notation `[1, 10, 44]`, `[0, 1]`, `[0..7]` co-exists with citations — a picky reader may stumble; context disambiguates.)
- **UK spelling** consistent throughout body (optimisation, normalise, penalise, behaviour, favourable, analysed); the only "-ize"/-or forms are inside two cited paper titles (Krishnan "behavior", Schulman "optimization") — correct as published titles.
- **No duplicated paragraphs** from assembly (checked all paragraphs > 100 chars).

---

## 5. Side-by-side vs journal sample (heraldts_2485_bgp_ml_en.pdf)

Matches: head-matter order (DOI → УДК → UA block → UA title → анотація → ключові слова → EN block → EN title → abstract → keywords → dates/CC-BY/©), CAPS bold centred titles, italic justified abstracts, bold-italic «Ключові слова:»/`Keywords:` lead-ins, unnumbered bold section headings, `Fig. N.` captions below figures, `(N)` right-aligned equation numbers, `[N]` citations, ДСТУ references with ` / ` and ` – DOI:` furniture, 8-pt-ish table text.

Deviations (all cosmetic / typesetter-level): sample centres the author block and headings while ours are left-aligned (the submissions page itself says left-aligned — journal centring happens at typesetting); sample's Received-block sits left with CC-BY logo graphic right, ours is right-aligned text with a CC-BY sentence; sample table headers are plain white with black borders vs our navy-filled headers (F-13); sample prints "Table 1" right-aligned above a separate centred bold title, ours uses the also-sanctioned "Table N – Title" single line; sample bolds full figure captions (F-16). Nothing here should trigger a desk reject; the two MAJOR items above are the only things an editor would bounce back.

---

## Bottom line

**READY-AFTER-MINOR-FIXES.** Fix before submission:
1. Rewrite Fig. 8 caption to match its bars (F-01).
2. Keep Table 3 title+header with its body (F-02).
3. (Recommended) repeat header rows on split Tables 1–2 (F-05), add the "unrounded means" footnote (F-03), unify 3.75/3.8 s (F-04) and Mb/s vs Mbps (F-09), apply the Ukrainian polish list (F-06, F-10), fill the 7 intended placeholders, and re-export.
