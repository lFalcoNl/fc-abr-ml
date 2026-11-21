# V2 manuscript changelog — Makohon_ABR_HeraldKhNU_v2_20260715.docx

**Built:** 2026-07-15 · **Builder:** `_work/v2/build_v2_journal.py` (python-docx build →
native-OMML equation swap → automated number audit; rerun with
`.venv-ml/bin/python3 _work/v2/build_v2_journal.py`)
**Target journal:** Вісник Хмельницького національного університету. Серія: Технічні
науки (Herald of Khmelnytskyi National University. Technical Sciences), Category Б,
ISSN 2307-5732.
**Source text base:** `Makohon_ABR_Scopus-style_FINAL_20260617.docx` (canonical twin,
untouched — v2 is a fresh assembly, the FINAL_20260617 twins were not modified).

## What v2 is

The "fixed version with fully defensible results": the same controller, testbed and
methodology as the FINAL twins, but (a) every result number recomputed on the merged
**8-seed** frozen evidence (n = 80 paired sessions), (b) the two supervisor-flagged
methodology figures replaced with the publication-grade redesigns, (c) all 14 equations
typed as **native Word equation-editor objects (OMML)**, and (d) the whole manuscript
reformatted and restructured to the journal's mandatory Category-Б conventions.

## Evidence basis (results layer)

- Frozen read-only dataset `_work/eval_ext5_merged/` = isolated frozen run
  (seeds 8/29/47/61) + pre-registered extension (seeds 13/37/71/91, protocol
  `_work/ext_seed_protocol.md`): 10 scenarios × 8 seeds × 4 algorithms, 120-s sessions.
- Numbers pack: `_work/v2/v2_results_text.md`; statistics: `_work/v2/stats_8seed.txt`
  (generator `_work/v2/stats_8seed.py`); charts: `_work/v2/charts_8seed/`.
- Committed-scorer cross-check: ML wins 9/10 at μ = R_max | 7/10 at μ = 4.3 |
  rebuffering −95.3% | stall events −89.9%.

### Headline claims, v1 → v2

| Claim | v1 (4 seeds) | v2 (8 seeds) |
|---|---|---|
| Scenario wins, μ = R_max | 10/10 | **9/10** (Evening Congestion −4.0%, scenario-level p = 0.38 parity; ML stall-free there vs MPC 6.8 s) |
| Scenario wins, μ = 4.3 | 6/10 | **7/10** |
| Rebuffering reduction | 97.6% | **95.3%** (3.8 s vs classical mean 80.3 s) |
| Stall-event reduction | 92.3% (prose) | **89.9%** (1.6 vs 16.1) |
| Mean QoE ML / best classic | 4.24 / 3.05 | **4.16 / 3.05** (+36.5%) |
| Wilcoxon n | 40 | **80** (all adjusted p ≤ 4.2×10⁻¹¹ at μ = 16; 80/80 vs EWMA) |
| μ = 4.3 claim | significant everywhere | **decisive vs EWMA; parity-or-better vs RobustMPC/BOLA+tel** (mean-difference CI straddles zero — stated in the text) |
| Sub-1 Mb/s denominator list | Roam/Starlink/DSL | + **LTE/5G Handover (0.82)**; absolute gains +1.20/+1.01/+1.15/+1.15 Mb/s printed |
| ML stall column | ~all zero | six scenarios 0.13–1.00 s, suite 3.75 s (reported as measured) |

No "10 of 10" claim anywhere. The 4-seed protocol is mentioned once, as the
pre-registered baseline the extension confirmed (Evening-Congestion +5.2% → −14.9% →
pooled −4.0% is reported in full as a seed-sensitivity finding).

## Supervisor 21-comment resolution status

- The v2 text is assembled from the canonical twin, which already carried all 21
  dispositions (incl. the rewritten comment-#8 passage and the 14 "In Eq. N" symbol
  explanation paragraphs — all 14 are retained in v2, renumbered to the journal's
  "(N)" convention).
- **№9 (equations must be equation-editor objects):** now fully implemented — all 14
  equations are native OMML (`_work/v2/omml/equations.xml`, coefficient-audited in
  `_work/v2/omml/validation_report.md`), editable in Word, centred with right-aligned
  "(N)" numbers. The PNG equation images are gone.
- **№14 (detailed Visio-grade flowchart):** new `fig_flowchart_v2` (Fig. 2), the
  phase-banded per-second decision block-scheme faithful to the deployed code order.
- **№15 (architecture: feedback contour, role separation, sequence, detail):** new
  `fig_architecture_v2` (Fig. 1), five role lanes, numbered ①–⑥ cycle, bold closed
  feedback contour.

## Journal-format compliance (vs `_work/v2/journal_style/heraldts_style_guide.md`)

- [x] Head-matter order: DOI placeholder line → УДК 004.7:004.85 → Ukrainian author
  block (МАКОГОН ПАВЛО, [Установа], [Науковий ступінь / посада], ORCID placeholder,
  e-mail) → Ukrainian title (CAPS, bold, centred) → анотація → ключові слова →
  English author block (MAKOHON PAVLO, [Institution]) → English title (CAPS) →
  abstract → keywords → Received/Accepted/Published bilingual block → CC-BY 4.0
  notice → © line.
- [x] Ukrainian анотація: 2258 characters with spaces (≥1800 required); covers task,
  5-head LSTM + safety gates, testbed, 8-seed numbers, significance, honest limitation.
- [x] English abstract: 2071 characters with spaces (≥1800), 8-seed numbers.
- [x] Keywords ≤6 in both languages (6/6).
- [x] Mandatory 5-part structure, unnumbered bold left headings: Introduction /
  Analysis of recent research and publications / Formulation of the article's
  objectives (with numbered objectives (1)–(4)) / Presentation of the main material
  (bold-italic sub-headings inside) / Conclusions (+ References).
- [x] TNR 10 pt, line spacing 1.3, A4 portrait, margins 2.5/1.5/2.5/2.5 cm.
- [x] Figures inline, captions **below**, centred, `Fig. N.` style; 10 figures
  (fig_architecture_v2, fig_flowchart_v2 + 8 charts: qoe, improvement, aggregate,
  stall, frontier, gap, heatmap, efficiency — per-tier bar chart dropped as redundant
  per the build brief).
- [x] Tables: caption **above**, `Table N –` style; 4 tables (scenario suite,
  per-scenario 8-seed QoE, suite aggregates, multi-criterion comparison).
- [x] Equations: MS-equation-editor objects (OMML), numbers `(N)` right-aligned on the
  equation line; in-text references "(7)", "(10)" etc.
- [x] References: ДСТУ 8302 author-led form, numbered by order of first citation,
  square-bracket in-text `[N]`, DOI printed for every source that has one (11 of 15),
  single all-English `References` list (no transliteration list needed), no
  Russian-published sources.
- [x] Length: **15 A4 pages** (journal limit 6–16). Word 2019/365 opens and re-exports
  it cleanly; OOXML XSD validation passes; python-docx reopens it.
- [x] SI units; no macros; .docx.

### Known deviations from the build brief

1. **Page count 15, not 12–14.** Body prose was cut 9k → ~6.1k words; the remaining
   page floor is set by mandated non-prose content (10 figures, 4 tables, 14 display
   equations, Algorithm 1, two ≥1800-char abstracts, ДСТУ reference list ≈ 5+ pages).
   Cutting further would remove supervisor-mandated methodology or honesty content.
   15 pages is inside the journal's hard 16-page cap. Fee at 125 UAH/page + 50 UAH
   DOI ≈ **1925 UAH**.
2. **Body word count ~6.1k**, slightly under the 6.5–7k target band — deliberate, to
   contain the page count (see 1).
3. **15 references, not ~20.** The canonical twin contains exactly 15 references; all
   15 were converted. No new citations were invented.
4. **Eighth chart = fig_efficiency (not fig_qoe_tier).** The brief's own instruction
   "drop redundant per-tier bars" rules out fig_qoe_tier; the efficiency/latency chart
   supports the deployability argument in the comparison subsection.

## Remaining user-only items (before submission)

1. Replace `[Установа]` / `[Institution]` with the real affiliation (and adjust the
   УДК if the editor requests JEL).
2. Replace `https://orcid.org/[XXXX-XXXX-XXXX-XXXX]` with a real ORCID (register one
   if needed — mandatory for all authors).
3. Fill `[Науковий ступінь / посада]` (degree/position line).
4. Native-speaker proofread of the Ukrainian title, анотація and ключові слова.
5. DOI line, Accepted/Published dates: left as editor-assigned placeholders.
6. Submission pack (per guidelines): author declaration, anti-plagiarism report,
   signed review by a Doctor of Sciences, author info sheet, payment receipt
   (~1925 UAH). Submit via OJS or heraldts@khmnu.edu.ua.

## Verification performed at build time

- Automated number audit: all required 8-seed strings present (9 of 10 / 95.3 / 89.9 /
  4.16 / +1.80 / 4.2×10⁻¹¹ / p = 0.38 / 7 of 10 / seed lists / absolute-gain list,
  incl. Ukrainian comma forms), all stale 4-seed strings absent (10 of 10, 97.6, 92.3,
  4.24, 3.3×10⁻⁷, 81.8 s, forty sessions, old per-scenario percentages).
- Cross-reference audit: figure captions numbered 1–10 in order, every figure and
  table referenced in text, all 14 equation numbers cited.
- `validate.py` (OOXML XSD + integrity): **All validations PASSED**.
- Word (macOS) PDF export: 15 pages, equations render as native math, all figures and
  tables intact.

---

## Closure addendum (2026-07-15)

The changelog above certified the initial 10:03 build. The delivered
`Makohon_ABR_HeraldKhNU_v2_20260715.docx` received two further verified passes after it:

1. **Sentence-split pass** (commit `4be1d5c`) — split 5 long prose sentences flagged by
   the supervisor's "split complex sentences" comment (kept 3 formal enumerations).
2. **Audit-fix pass** (commit `37772b0`) — the 2 MAJOR + 16 minor findings of the
   document-quality audit: Fig. 8 caption metric labels corrected, Table 3 keep-together +
   4.35 rounding, table footnotes, repeated table headers, 3.75 s / Mb/s unification,
   28 true subscripts, and the 10-point Ukrainian polish (анотація grew to 2,403 chars).
3. **Full-audit consolidation pass** (2026-07-15) — from the four-part audit
   `_work/audit_full_20260715/`: "p ≤ 4.2×10⁻¹¹" → "4.3×10⁻¹¹" (the exact bound is
   4.2488×10⁻¹¹, so "≤4.2" was false), a clustering caveat sentence (scenario-level
   cluster-robust Wilcoxon still rejects, p ≤ 0.0039), the Fig. 8 comparator qualifier,
   and an "extended set" wording fix.

The **currently deployed** `.docx` is authoritative and reflects all three passes; every
audited number was re-verified intact after each. Independent re-verification of all
fixes: `_work/audit_full_20260715/D_manuscripts.md` (verdict: SUBMIT-READY, 0 blockers).
