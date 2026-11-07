# Ukrainian paper: FC-ABR v15 (internal R15) vs ThroughputRule, BOLA, RobustMPC and Fugu

Author: Макогон П. І. (sole author).

## Files

| File | What it is |
|---|---|
| `Makohon_ABR_R15_UA.docx` | The paper (Ukrainian, 15 A4 pages) |
| `NUMBERS_SOURCES.md` | Every number in the paper with its source file, commit and line |
| `make_figures.py` | Builds `figs/*.png` (plain black-and-white matplotlib, Ukrainian labels) from numbers copied from committed reports |
| `build_paper.py` | Builds the .docx on top of the author's LPNU paper as a template (same page setup, Times New Roman 11 pt, 1 cm first-line indent) |
| `figs/` | The 8 figures embedded in the paper |
| `inputs/` | The owner's two earlier papers (style and structure models) |

Rebuild: `python3 make_figures.py && python3 build_paper.py` (python-docx, matplotlib).

## Format models used

1. **Owner's LPNU paper** (`inputs/Makohon_ABR_UA_LPNU_20260919.docx`). It is the primary template: head-matter order
   (УДК, title, author, affiliation, ©, Анотація, Ключові слова, structured English Abstract, Keywords), the headings
   (Вступ, Постановка проблеми, Аналіз сучасних джерел інформації, Формулювання мети та задач, Основний матеріал,
   Результати та їх обговорення, Висновки та перспективи подальших досліджень, Література), "Таблиця N." captions above
   tables, "Рис. N." captions below figures, and the reference style. The page setup is copied: A4, margins
   L 1.8 / R 2.5 / T 2.0 / B 2.7 cm.
2. **Owner's supervisor draft** (`inputs/Makohon_ABR_DRAFT_for_supervisor_20260810.docx`, English). Used for the
   contribution framing and the honesty conventions (limitations section, per-environment claims).
3. **Published Ukrainian journal papers.** They are kept as text in this repository (`_work/v2/journal_style/samples/`),
   with the journal's style guide in `_work/v2/journal_style/heraldts_style_guide.md`. All three are from *Вісник
   Хмельницького національного університету. Серія: Технічні науки*, № 3 (365), 2026 (category Б):
   - Кирик М., Маруняк С., Рій А. Пояснювальний підхід на основі збурень для покласового аналізу чутливості ознак у
     задачі класифікації аномалій BGP. С. 480–487. https://doi.org/10.31891/2307-5732-2026-365-68 (ML for networking;
     Ukrainian head-matter, Introduction / Related work / Presentation of main material / Conclusions).
   - Бородій І., Осухівська Г. Порівняльний аналіз архітектур обробки IoT-даних для екологічного моніторингу на
     Raspberry Pi 5. С. 474–479. https://doi.org/10.31891/2307-5732-2026-365-67 (experimental comparison paper with
     measurement tables; Problem statement / main material / Conclusions).
   - Івохін Є., Шелякін Г. Модифікація методу колаборативної фільтрації типу item-based. С. 516–524.
     https://doi.org/10.31891/2307-5732-2026-365-73 (Ukrainian body; Вступ / Постановка задачі / Висновки / Література
     plus a transliterated References list).
4. **A topical Lviv Polytechnic paper, found by web search.** «Підвищення якості сприйняття відео в безпровідних
   програмно-конфігурованих мережах з використанням мультипідключення». *Інфокомунікаційні технології та електронна
   інженерія*, 2023, т. 3, № 2, с. 1–10. https://doi.org/10.23939/ictee2023.02.001 (page:
   https://science.lpnu.ua/uk/ictee/vsi-vypusky/volume-3-number-2-2023/pidvyshchennya-yakosti-spryynyattya-video-v-bezprovidnyh).
   Its title, journal, issue, pages and DOI were confirmed through search results. The authors could not be read,
   because science.lpnu.ua and doi.org are blocked in this session's network. For that reason it is used only as a
   topical format reference and is **not cited** in the paper.

The paper does not cite any Ukrainian journal paper. If the target journal expects Ukrainian sources, add them after
checking each one .

## Naming in the paper

The paper uses descriptive names instead of internal project labels. The controller is **FC-ABR v15** (internal R15);
the follow-up modifications are v16 and v17; the re-test is "повторна перевірка" (R18). The data sets are
"вибірка розробки" (SEL), "підтверджувальна вибірка" (CONF), "калібрувальна вибірка" (calib300) and "незалежна
вибірка" (reserve_fresh). The full mapping is at the top of `NUMBERS_SOURCES.md`.

## Structure (13 tables, 8 figures, 13 numbered formulas, 19 references)

Анотація → Abstract → Вступ → Постановка проблеми → Аналіз сучасних джерел → Мета і задачі → Основний матеріал:

- Controller: forecast and quantile loss, eq. 1; PIT calibration, eq. 2; scenario choice, eq. 3; trajectory value J,
  eq. 4.
- Comparators, Table 1. Data and the slow-window rule, eq. 5, Table 2.
- Video, player and test bench, with the software environment in Table 3.
- Metrics: QoE (eq. 6), rebuffer ratio (eq. 7), VMAF of the copy on screen (eq. 8).
- Statistical protocol: bootstrap z (eq. 9), Holm (eq. 10), Table 4.
- Implementation checks: frozen hashes, identity runs, parity, tests, blind rows.

→ Результати:

- Simulator: Tables 5–7, Figs. 1–3.
- Calibration sample: Table 8, Fig. 4b.
- Independent browser sample: Table 9, Fig. 4a, z scaling (eq. 11).
- Stall gap analysis (v16, v17): Table 10, Figs. 5–7.
- Earlier versions: Table 11.
- Re-test (R18, done): Bonferroni threshold (eq. 12), sample size (eq. 13), Tables 12-13, Fig. 8.
- Limitations.

→ Наукова новизна та практичне значення (4 points, each tied to a result in the paper) → Висновки → Література.

Each formula names its source: [11] quantile loss, [19] PIT calibration, [1] QoE, [16] CTA-2066, [17] VMAF,
[14] bootstrap, [13] Holm. The project-specific ones (eqs. 3–5, 11–13) are taken from the frozen configuration and the
registered protocols listed in `NUMBERS_SOURCES.md`.

## Honesty rules applied

- R15 is reported as having passed the simulator CONF (10/10, min z 7.93) and **failed** browser look 1 (9/10;
  Thr rebuffer z 0.33, N = 297).
- No win is claimed on the excluded cells. BOLA rebuffer and Fugu VMAF are reported descriptively; the Fugu VMAF
  result is a tie (z 0.00).
- R15's losses to Fugu on the secondary cells are reported: bitrate, VMAF p5 and SSIM.
- R16 and R17 are reported as negative.
- R18: all 10 primaries pass (browser min z 6.22, simulator min z 7.13) but the startup-time secondary gate fails, so R15 does not qualify. No claim on VMAF vs Fugu, stalls vs BOLA or startup time.
- calib300 and the R16 screen use burned data and are labelled as descriptive.
- No sealed or protected data was opened: no stagedata, holdout500, stageB500 or reserve_fresh rows, and no R18
  outcome rows. From reserve_fresh, only the published look report (GATE.md at dce73439) was read.

## Open placeholders (2)

1. `[[PENDING: заклад вищої освіти, місто, країна; ORCID; e-mail]]`: Ukrainian affiliation line.
2. `[[PENDING: institution, city, country; ORCID; e-mail]]`: English affiliation line.

The R18 placeholders are filled (2026-11-07, from `pipeline/r18/R18_RESULT.md` and DECISIONS). The paper now has
Table 12 (10 primaries: advantage, CI, browser z, simulator z, look-1 z), Table 13 (startup-time gate failures) and
Fig. 8 (z per test: simulator CONF, browser look 1, browser R18). The independent recompute of R18 (AGREE, DECISIONS 18:50Z) is stated in the limitations and conclusion 5.

## Notes for the author

- The target journal is not fixed. The format follows your LPNU paper (11 pt, its margins). For *Вісник ХНУ*, switch to
  TNR 10 pt with 1.3 spacing and margins 2.5 / 1.5 / 2.5 / 2.5 cm. That journal also needs ДСТУ 8302 references, a
  maximum of 6 keywords, and a bilingual author block (see the style guide above).
- Formulas are typed as text lines with real subscripts, not Word equation objects. Convert them to MS Equation if
  the journal requires it.
