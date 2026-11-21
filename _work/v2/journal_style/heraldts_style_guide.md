# Submission Style Guide — *Herald of Khmelnytskyi National University. Technical Sciences*

**Target journal:** Вісник Хмельницького національного університету. Серія: Технічні науки
**Home / OJS:** https://heraldts.khmnu.edu.ua/index.php/heraldts
**ISSN:** 2307-5732 · **DOI prefix:** 10.31891/2307-5732 · **Category Б** (Ukrainian professional list)
**Indexing:** Index Copernicus, Google Scholar, Crossref
**Our paper:** ML-based adaptive bitrate (ABR) video streaming in cloud environments
**Dissertation frame:** «Моделі та методи розгортання інформаційних сервісів в хмарних середовищах»
**Prepared:** 2026-07-15. Sources: journal guidelines + 3 recent English-language IT articles from Issue 3(365) 2026 (see `samples/`).

---

## (a) VERDICT

**1. Topic fit — YES, strong.** This is a broad Technical-Sciences journal (Category Б) that publishes a steady stream of computer-science / networking / ML papers. The current Issue 3(365) 2026 alone contains directly adjacent work: LSTM-based BGP anomaly classification, IoT/edge data-processing architectures, DRM security, a multi-tier proxy-server system with dynamic routing control, big-data processing in decentralized systems, and a collaborative-filtering recommender. Our ABR/ML-in-cloud paper is squarely in scope — arguably a better fit than several published items.

**2. Section / рубрика — there is NONE to choose.** The journal does **not** divide issues into named sections/rubrics. Articles are printed as a single continuous list (ordered roughly by author/УДК), all under the umbrella "Технічні науки / Technical Sciences." So there is no "Computer Science" section to target: you submit to the general Technical-Sciences stream. In OJS the submission "Section" dropdown, if present, will simply be "Статті / Articles." No action needed beyond selecting whatever default section OJS offers.

**3. English-only is NOT acceptable — a Ukrainian анотація is MANDATORY.** The journal accepts a paper **body** written in either Ukrainian **or** English, but **every** article carries **BOTH** a Ukrainian and an English abstract + keyword set, regardless of body language. All three English-body samples we examined print a full Ukrainian анотація + ключові слова alongside the English abstract. The author block (names, affiliation, title) is also given in **both** languages. So for our English manuscript we must add: a Ukrainian title, a Ukrainian анотація (translation of the abstract), Ukrainian ключові слова, and a Ukrainian author/affiliation line.
Source: https://heraldts.khmnu.edu.ua/index.php/heraldts/about/submissions

**Bottom line:** Good fit, no rubric to pick, English body is fine, but the paper is **not** submission-ready — it needs Ukrainian-language head-matter (title + extended анотація + keywords + author block), a УДК + JEL line, an ORCID/e-mail author block in the journal's exact order, section renames to the mandated 5-part structure, and a ДСТУ-8302-style reference list. Details below.

---

## (b) SUBMISSION-FORMAT CHECKLIST (every rule + source)

All rules from **https://heraldts.khmnu.edu.ua/index.php/heraldts/about/submissions** unless a sample article is cited. Sample articles are in `samples/` (Issue 3(365), 2026): `heraldts_2485_bgp_ml_en` (LSTM/BGP), `heraldts_2505_iot_arch_en` (IoT/edge), `heraldts_2670_collab_filtering_en` (recommender).

### Head-matter (in this exact order, verified against samples)
1. **DOI line**, top of page 1: `https://doi.org/10.31891/2307-5732-2026-<vol>-<vol>-<art#>` (assigned by editor; leave a placeholder).
2. **УДК** line (mandatory — "УДК – обов'язкове"). See §(c) for our recommended code.
3. **JEL classification** — the guideline text asks for JEL in the upper-left with УДК. *In practice none of the three IT samples printed a JEL code* (JEL is an economics scheme). Provide УДК; add JEL only if the editor requests it — a technical/IT paper has no natural JEL code.
4. **Author block, language 1** — for each author (max 4): SURNAME NAME in CAPS, then affiliation (full institution name), then `https://orcid.org/....` (mandatory for **all** authors), then `e-mail: ...`. ORCID + e-mail appear **once**, with the first-listed language block.
5. **Title, language 1** — ALL CAPS, centred, bold.
6. **Abstract, language 1** — one justified paragraph (see length rule below).
7. **Keywords, language 1** — line begins `Keywords:` / `Ключові слова:`, max 6.
8. **Author block, language 2** — SURNAME NAME (CAPS) + affiliation only (no ORCID/e-mail repeat).
9. **Title, language 2** — ALL CAPS.
10. **Abstract, language 2** + **Keywords, language 2**.
11. **Received / Accepted / Published block**, bilingual:
    `Стаття надійшла до редакції / Received <dd.mm.yyyy>`
    `Прийнята до друку / Accepted <dd.mm.yyyy>`
    `Опубліковано / Published <dd.mm.yyyy>` (dates filled by editor).
12. **CC-BY notice**: "This is an Open Access article distributed under the terms of the Creative Commons CC-BY 4.0".
13. **© line**: `© Surname Name, Surname Name` (authors).
14. Body begins.

> **Language order is flexible.** Samples do it both ways: the BGP and collab papers put the **Ukrainian** block first, the IoT paper put **English** first. Either is accepted as long as **both** are present. For a Ukrainian dissertation defence it is conventional (and safest) to put the **Ukrainian** block first.

### Abstract length & keywords
- **Extended abstract ≥ 1800 characters including spaces (~20 printed lines, ≈ 250–300 words).** Verbatim: *"розширена (понад 1800 знаків з пробілами – це близько 20 рядків)."* Our measured samples: English abstracts 1969 / 2121 chars (they satisfy it); the secondary-language abstract runs shorter (~980 chars) as a condensed translation. **Rule of thumb:** make the abstract in the **body language** (English, for us) the full ≥1800-char extended one; the Ukrainian анотація may be a somewhat shorter faithful translation.
- **Keywords: maximum 6**, comma-separated, both languages.

### Mandatory IMRaD sections (all five required)
Guideline wording ("Основний текст статті повинен містити"):
1. постановка проблеми у загальному вигляді та її зв'язок із важливими науковими/практичними завданнями
2. аналіз досліджень та публікацій
3. формулювання цілей статті
4. виклад основного матеріалу
5. висновки з даного дослідження і перспективи подальших розвідок

English-body papers render these as ordinary headings; **exact wording varies** across samples (all acceptable):
| Mandatory element | BGP sample | IoT sample | Collab sample |
|---|---|---|---|
| Problem statement | `Introduction` | `Problem statement` | `Introduction` + `Problem statement` |
| Analysis of prior work | `Related work` | `Analysis of recent studies and publications` | `Analysis of recent research and publications` |
| Objectives | `Formulation of the article's objectives` | `The aim of the work is …` (folded into text) | (stated in Problem statement) |
| Main material | `Presentation of main material` | (untitled, flows from aim) | (main body) |
| Conclusions | `Conclusions` | `Conclusions` | `Conclusions` |

Headings are **unnumbered**, left-aligned, bold (or bold-italic), sentence case. No "1. / 2." numbering on section heads.

### Formatting
| Parameter | Requirement |
|---|---|
| Font | **Times New Roman, 10 pt** |
| Line spacing | **1.3** |
| Page | A4 (210×297 mm), portrait |
| Margins | left 2.5 cm · right 1.5 cm · top 2.5 cm · bottom 2.5 cm |
| File format | MS **Word** (`.doc`/`.docx`, "Word 97-2003" compatible), **no macros** |
| Figures / charts / photos | inserted **inline in the text** (not floating), grouped as a single object |
| **Figure caption** | **below** the figure, centred: `Fig. N. Caption text` (samples: `Fig. 1. Workflow of the proposed …`). In-text reference: `… summarized in Fig. 1.` |
| **Table caption** | above the table (ДСТУ convention), `Table N – Caption` |
| Equations | **MS Equation** (built-in Word editor) **or MathType**. Number right-aligned in parentheses: `(1)`. In-text: "measures … (5)". |
| Units | **SI** mandatory |
| Errors | > 10 errors/page → returned for revision |

### Length
- **6–16 pages** inclusive of figures and tables (min 6, max 16).

### References — **ДСТУ 8302:2015 or APA**; DOI mandatory where assigned
- The IT samples all use **ДСТУ 8302** with the slash/double-slash form. Two patterns coexist in the printed list; either matches the samples:
  - **Author-led:** `1. Rekhter Y. A Border Gateway Protocol 4 (BGP-4) / Y. Rekhter, T. Li, S. Hares // RFC 4271. – RFC Editor. – January 2006. – DOI: https://doi.org/10.17487/RFC4271.`
  - **All-authors-first:** `4. Berkovsky S., Cantador I., Tikk D. Collaborative recommendations… / S. Berkovsky, I. Cantador, D. Tikk. – Singapore: World Scientific, 2019. – DOI: …`
- **Numbered by order of appearance**; in-text citation uses **square brackets** `[1]`, `[18-22]`, `[9], [10]`.
- **DOI must be printed** for every source that has one: `– DOI: https://doi.org/...`.
- **List heading:** `References` if the list is entirely Latin-script; `Література` if it contains Cyrillic entries.
- **Separate transliterated "References" list is required ONLY when the primary list (`Література`) contains Cyrillic (Ukrainian) sources** — you then repeat the whole list romanized (e.g., "Kuliahin A. I., Narozhnyi V. V. … Doslidzhennia metodiv …"), transliterating via http://ukrlit.org/transliteratsiia. **For an all-English reference list you need only ONE `References` list** (this is exactly what the BGP sample does).
- **Banned sources:** anything published in Russian (anywhere), or in any language if published in Russia or Belarus.

### Publication fee
- **125 UAH per A4 page** (formatted TNR 10 pt / 1.3 spacing) **+ 50 UAH** for DOI assignment. Verbatim: *"по 125 грн за 1 сторінку … + 50 грн за присвоєння DOI."* A 12-page article ≈ 1500 + 50 = **1550 UAH**.

### Documents to submit alongside the manuscript
1. Author declaration/statement (заява авторів).
2. Anti-plagiarism report (довідка про плагіат).
3. Signed peer review by a Doctor of Sciences in the field, naming the reviewer's institution (рецензія).
4. Author info sheet with contacts (відомості про авторів).
5. Payment receipt (квитанція).
- **Submission channel:** OJS website **or** e-mail **heraldts@khmnu.edu.ua**.

### Template
- **No downloadable .docx template is linked** on the submissions page. Build the file from the head-matter order and formatting table above; the samples in `samples/` are the de-facto template. (If the editor supplies one on acceptance, use it.)

---

## (c) CONCRETE RESTYLE PLAN for our manuscript

Starting point: generic Scopus/IEEE-style `.docx`, ~9k words, 15 figures, 14 equations, 20 refs.

### 1. ADD (new head-matter — currently missing)
- **УДК line.** Recommended primary: **`УДК 004.7:004.85`** (Computer networks : Machine learning) — mirrors the journal's composite-code style (cf. sample `004.65:004.75`) and captures both the networking/streaming and ML halves.
  - Alternatives, pick per emphasis: `004.738.5:004.85` (stress video-over-Internet), `004.032.26` (stress neural/LSTM model), or add `:004.75` for the cloud/distributed-deployment angle → `004.7:004.85:004.75`.
- **Bilingual title.** Keep the English title (ALL CAPS). Add a Ukrainian title, e.g. *«АДАПТИВНЕ ПОТОКОВЕ ПЕРЕДАВАННЯ ВІДЕО НА ОСНОВІ МАШИННОГО НАВЧАННЯ В ХМАРНИХ СЕРЕДОВИЩАХ»* (adjust to final English title).
- **Author block, journal order** — per author: `SURNAME Name` (CAPS) / full affiliation / `https://orcid.org/xxxx-xxxx-xxxx-xxxx` (register if none) / `e-mail:`. Provide the block in both Ukrainian and English (ORCID/e-mail once). Put the Ukrainian block first.
- **Ukrainian анотація** — full translation of the abstract; keep the **English** abstract as the extended ≥1800-char version.
- **Ключові слова** (Ukrainian) + **Keywords** (English), ≤6 each. Suggested: adaptive bitrate streaming, machine learning, QoE, cloud services, video delivery, LSTM / (адаптивне потокове відео, машинне навчання, QoE, хмарні сервіси, доставка відео, LSTM).
- **Received/Accepted/Published bilingual block, CC-BY line, © line** (editor fills dates).

### 2. RESTRUCTURE (section renames → journal's 5-part convention)
Map our current Scopus/IEEE sections onto the mandated headings (unnumbered, bold, sentence case). Recommended English wording (matches BGP sample, the closest analogue to our paper):
| Current (IEEE-style) | Rename to |
|---|---|
| Introduction / motivation | **Introduction** *(= постановка проблеми — must open by stating the problem and its link to practical tasks)* |
| Related work / background | **Analysis of recent research and publications** (or `Related work`) |
| (usually implicit) | **Formulation of the article's objectives** — add an explicit short paragraph + a numbered list of objectives (the BGP sample lists (1)–(4)) |
| Methods + System model + Experiments + Results + Discussion | **Presentation of main material** (this single heading covers our model, method, setup, and results; use bold sub-paragraph lead-ins if needed, not numbered subsections) |
| Conclusion | **Conclusions** — restate what was done, the headline quantitative result, and future-work perspective |

Keep our IMRaD content; this is mostly a **renaming + adding an explicit "objectives" block**, not a rewrite.

### 3. REFERENCES — convert 20 refs to ДСТУ 8302
- Reformat each of the 20 IEEE-numbered refs into the **author-led ДСTU form**: `N. Surname X. Title / X. Surname, Y. Surname // Source. – Year. – Vol. N, No M. – P. aa–bb. – DOI: https://doi.org/...`
- Keep numbering by order of appearance; keep in-text `[N]` brackets (already IEEE — no change needed there).
- **Print DOIs** for every ref that has one.
- Our refs are English-language → **single `References` list**, no transliterated duplicate needed.
- **Purge any Russian-published / Russian-language source** (replace with an equivalent) — hard requirement.
- Consider adding 1 citation to a prior *Herald* article to signal fit (the BGP sample cites the journal itself, ref [19]).

### 4. LENGTH — cut to fit 6–16 pages
- 9k words + 15 figures + 14 equations at TNR 10 pt / 1.3 spacing / A4 will run **well over 16 pages**. **This is the biggest structural risk.** Plan to compress toward ~12–14 pages:
  - **Figures 15 → ~8–10.** Merge multi-panel results; move redundant per-scenario plots to a single composite. Fee is per page, so this also lowers cost.
  - **Trim prose ~9k → ~6–7k words** by tightening Related-work and Results narration.
  - Equations (14) are fine to keep; they cost little space.
- Target: **≤ 16 pages**, ideally 12–14.

### 5. FIGURES / EQUATIONS — reformat to journal demands
- **Re-typeset all 14 equations in MS Equation or MathType** (not as images / not LaTeX). Number `(1)…(14)` right-aligned in parentheses; reference in text as "… (7)".
- **Figures inline, captions below, centred:** `Fig. N. <caption>`; in-text `Fig. N`. Convert any "Figure N:" (IEEE colon style) → `Fig. N.` (period). Ensure figures are embedded inline objects, legible at 10-pt body scale, and SI units on axes.
- **Tables:** caption **above**, `Table N – <caption>`.

### 6. FILE — deliver as MS Word
- Export to `.docx` (Word 97-2003 compatible), **no macros**, A4, margins 2.5/1.5/2.5/2.5 cm, TNR 10 pt, spacing 1.3. (Our current docx is likely Letter/other margins — reset page setup.)

---

## (d) VERBATIM PROSE EXCERPTS (journal register to match)

From `samples/heraldts_2485_bgp_ml_en.pdf` — an LSTM/ML networking paper, the closest register match to ours. These show the "meaningful text" style: plain, declarative, motivation-led, results stated with concrete numbers.

**1. How they OPEN the problem statement (Introduction):**
> "Interdomain routing is one of those Internet mechanisms that usually stays invisible – until it fails. The Border Gateway Protocol (BGP) is the de facto standard that connects autonomous systems and enables global reachability [1]. At the same time, BGP operates in an environment where configuration errors, unexpected routing dynamics, and deliberate attacks can all produce abnormal behavior."

*Register note:* opens with an accessible framing sentence, then immediately grounds it in a cited fact and names the practical stakes. Not a literature dump — a motivated problem.

**2. How they PRESENT results (main material):**
> "To ensure result stability, the classification pipeline (including feature extraction, model training, and sensitivity analysis) was repeated 3 times with different random seeds. The identified adverse features (avg_editdist and av_number_of_bits_in_prefix_ipv4) and performance improvements were consistent across runs, confirming the robustness of the refinement procedure."

*Register note:* results are stated with explicit method detail (repeats, seeds), named artefacts, and an honesty-forward claim about robustness — matches our multi-seed/held-out-seed reporting style well.

**3. How they CONCLUDE (Conclusions):**
> "In this study, a perturbation-based sensitivity approach was applied to improve recognition of degraded anomaly categories in BGP classification. … The results confirm that occlusion based analysis can be used not only to interpret model behavior but also to guide practical refinement of the feature set. … The approach operates independently of the specific feature representation and does not require architectural changes, which makes it suitable for integration into existing … pipelines."

*Register note:* Conclusions = (1) what was done, (2) what the results confirm, (3) why it generalizes / is deployable. Three moves, plain past/present tense, no hype.

**Bonus — results-oriented conclusion phrasing** (`samples/heraldts_2670_collab_filtering_en.pdf`):
> "The results of the study show that applying modifications … significantly improves the speed of calculations and the accuracy of recommendations. … Based on the experiments conducted, it can be concluded that the proposed methods work effectively on real data."

*Register note:* "The results of the study show that …" and "Based on the experiments conducted, it can be concluded that …" are house-style connective phrases worth reusing verbatim.

---

## Files saved (in `_work/v2/journal_style/`)
- `heraldts_style_guide.md` — this document.
- `samples/heraldts_2485_bgp_ml_en.pdf` (+`.txt`) — LSTM/BGP ML paper (primary register model).
- `samples/heraldts_2505_iot_arch_en.pdf` (+`.txt`) — IoT/edge architectures paper.
- `samples/heraldts_2670_collab_filtering_en.pdf` (+`.txt`) — recommender/collab-filtering paper (shows dual `Література`+`References` when Cyrillic sources are cited).

## Source URLs
- Author guidelines: https://heraldts.khmnu.edu.ua/index.php/heraldts/about/submissions ✓ fetched
- Current issue 3(365) 2026: https://heraldts.khmnu.edu.ua/index.php/heraldts/issue/current ✓ fetched
- Archive: https://heraldts.khmnu.edu.ua/index.php/heraldts/issue/archive ✓ fetched
- Sample article landing pages (Issue 3(365) 2026) — PDFs downloaded from OJS `article/view/...` galley links.

*No downloadable .docx template exists on the submissions page; none could be fetched. All target URLs were fetched successfully.*
