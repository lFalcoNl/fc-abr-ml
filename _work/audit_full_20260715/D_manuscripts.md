# D. Manuscripts — final-state quality audit (2026-07-15)

**Auditor role:** journal technical editor (independent re-verification; no docx was modified).
**Scope:** the three deliverables in `scopus/final_versions/`:

| Doc | File | Size / mtime | Rendered |
|---|---|---|---|
| **V2** | `Makohon_ABR_HeraldKhNU_v2_20260715.docx` | 2 185 035 B, Jul 15 15:45 | `_work/audit_full_20260715/v2_render.pdf` — **15 pages**, every page inspected |
| **SCOPUS twin** | `Makohon_ABR_Scopus-style_FINAL_20260617.docx` | 1 684 330 B, Jul 11 12:12 | `_work/audit_full_20260715/scopus_twin_render.pdf` — **27 pages**, targeted pages inspected |
| **IEEE twin** | `Makohon_ABR_IEEE-style_FINAL_20260617.docx` | 1 684 287 B, Jul 11 12:12 | not rendered (body text verified byte-equivalent to Scopus twin except head line; media byte-identical) |

**Method:** unpack → `merge_runs` → full `w:t`/`m:t` text extraction and XML structure checks on scratchpad copies; Fig. 8 bar values independently **recomputed from the frozen 8-seed dataset** (`_work/v2/paper_data_8seed.json`) using the exact formulas in `_work/v2/build_paper_charts_8seed.py`; PDF export via installed Microsoft Word (AppleScript, read-only open of scratchpad copies, closed without saving); rasterized at 130 dpi via pymupdf; OOXML XSD validation via the docx-skill `validate.py`.

**Provenance note (informational):** the delivered V2 `document.xml` is *not* byte-identical to the committed fix-pass output (`_work/v2/fix_pass/unpacked/word/document.xml`, 403 kB vs 255 kB) — the file was re-saved by Word after the fix pass (XML normalization, run merging). Every fix below was therefore verified **in the delivered file itself**, not inferred from the commit. Nothing was lost in the resave.

**Verdicts up front**

- **V2: all 19 claimed fixes independently CONFIRMED in the current file (37/37 automated checks + render checks PASS). SUBMIT-READY** after the 7 intended user-only placeholder fills. No blocking defect found.
- **Twins: the Jul-11 edits (commit c279c28) are correctly in place and did not disturb anything.** Known modernization gap unchanged: 14 equations are still PNG images (supervisor #9), flowchart still 2-diamond matplotlib (supervisor #14). Two new minor render findings (orphan headings p. 8; Figure 14 at 150 dpi).

---

## 1. V2 post-fix verification (commit 37772b0, 19 fixes) — every check, with evidence

### 1.1 F-01 (MAJOR) — Fig. 8 caption vs chart bars — **PASS, verified three ways**

1. **Recomputed from frozen data** (`paper_data_8seed.json`, exact `grand[a]["exact"]` values, formulas identical to `build_paper_charts_8seed.py` lines 196–201):
   - mean QoE +36.47 % → label **+36 %**
   - less rebuffering (stall time) +80.31 % → **+80 %**
   - fewer stall events +67.50 % → **+68 %**
   - buffer stability (time < 2 s) +56.70 % → **+57 %**
   - bandwidth efficiency (QoE per Mb/s vs MPC/BOLA) +60.02 % → **+60 %**
2. **Embedded image is the authoritative chart:** V2 `media/image8.png` (the 8th figure) is **md5-identical** to `_work/v2/charts_8seed/fig_gap.png` (`9831b776…`).
3. **Caption text in the delivered file (render p. 12):** "…(+36% mean QoE, +80% less rebuffering, +68% fewer stall events, +57% better buffer stability, +60% higher bandwidth efficiency)" — values **and metric-to-value assignment and top-to-bottom bar order all match**. Old scrambled caption ("+80% worst-case QoE…") absent (0 occurrences).

### 1.2 F-02 (MAJOR) — Table 3 keep-together — **PASS**

- Title paragraph of Table 3 carries `<w:keepNext/>`; header row carries `<w:trPr><w:tblHeader/></w:trPr>` + `keepNext` on all 5 header-cell paragraphs.
- Render: Table 3 now opens **intact at the top of p. 11** (title + header + all 9 body rows on one page). The p. 10-bottom orphaned header of the pre-fix audit is gone.

### 1.3 Data-audit fix — Table 3 BOLA bitrate 4.34 → 4.35 — **PASS**

- `4.35` ×2 (Table 3 cell + body sentence "…4.38 and 4.35 for RobustMPC and BOLA+tel"); `4.34` ×0 anywhere.

### 1.4 F-03 — footnotes under Tables 2 and 3 — **PASS**

- "Note: percentages and per-scenario deltas are computed on unrounded per-seed means; recomputing them from the printed two-decimal values may therefore differ by a point or two." — present **exactly twice**, rendered in small italics directly under Table 2 (p. 10) and Table 3 (p. 11).

### 1.5 F-05 — `tblHeader` repeats on all 4 tables — **PASS**

- `<w:tblHeader/>` count = **4** (one per data table; the other 14 `w:tbl` are the borderless one-row OMML equation-number layout tables, correctly untouched).
- Per-table structure check: Table 1 (keepNext title ✓, tblHeader ✓, 4 header paras keepNext), Table 2 (✓/✓/8), Table 3 (✓/✓/5), Table 4 (✓/✓/5). Total keepNext = 26 (4 titles + 22 header cells) — exactly what the fix script logged.
- Render: Table 1 continuation (p. 9) and Table 2 continuation (p. 10) now **repeat the dark header row** — the pre-fix F-05 defect is gone. Table 4 fits on a single page (p. 13).

### 1.6 F-04 — 3.75 s unification — **PASS**

- `3.75` ×6 in English text (EN abstract, Results body "3.75 s, a 95.3% reduction", Table 2 suite row "3.75 s", Table 3 cell, Table 4 cell, Scope "3.75 s across the suite"); `3,75 с` ×1 (UA abstract).
- Zero standalone `3.8` / `3,8` tokens anywhere (regex over full text); no `>3.8<` table cell remains. 3.75/80.3 = 95.33 % — the printed "95.3 %" stays arithmetically consistent.

### 1.7 F-09 — Mb/s unification — **PASS (text layer), residual inside chart PNGs (LOW, new observation)**

- `Mbps` in `w:t` runs: **0**. `Mbps` in OMML `m:t`: **0** (Eq. 8 prints "(Mb/s)"). `Mb/s` ×13 in text + ×1 in OMML.
- Fixed labels verified: Table 3 row "Mean delivered bitrate, Mb/s", Table 4 "Mean linear QoE (Mb/s)", "QoE per Mb/s ↑", Fig. 10 caption "QoE per delivered Mb/s", body "3.71 Mb/s", "QoE per delivered Mb/s (1.12…"
- **Residual:** "Mbps" still exists **inside three chart images** (not text): Fig. 7 x-axis "Mean delivered bitrate (Mbps)", Fig. 8 y-tick "(QoE per Mbps vs MPC/BOLA)", Fig. 10 left-panel title "QoE efficiency (QoE per Mbps, ↑)". Fixing requires regenerating the PNGs (`build_paper_charts_8seed.py` `LABEL`/axis strings) and re-embedding — cosmetic, reviewers rarely flag units inside figures when the caption is correct, but it is the one place the unification is incomplete.

### 1.8 F-08 — 28 true subscripts — **PASS**

- `<w:vertAlign w:val="subscript"/>` count = **exactly 28**, matching the fix script's 13 anchored runs (1+1+1+2+3+5+1+3+3+4+2+1+1).
- Zero literal underscore tokens remain (`R_max`, `Q_t`, `x_t,i`, `P_stall`, `τ_r`, `κ_t`, `Â_t`, … — all 19 patterns scanned: 0 hits).
- Render: subscripts confirmed visually on pp. 1 (μ = R\_max in UA abstract), 3 (Qₜ, rₖ), 5 (xₜ,ᵢ sᵢ hₜ Pₜ Δcongₜ τᵣ τₜ collapseₜ Rₙ Tₙ), 6 (P\_stall, r\_mid, a\*\_prev, b\_max), 8 (κₜ, Âₜ), 9/11 (R\_max in Table 2 title and stats paragraph).

### 1.9 F-11 — QoE-AWARE in EN caps title — **PASS**

- `QOE-AWARE` ×0; `QoE-AWARE` ×1 ("…FOR QoE-AWARE 4K ULTRA-HIGH-DEFINITION…", render p. 1). Ukrainian title kept «QoE-ОРІЄНТОВАНОГО» ✓.

### 1.10 F-06 + F-10 — 10-point Ukrainian polish — **ALL 10 PASS** (each ×1, old wording ×0)

| # | Check | Status |
|---|---|---|
| F-06 | «по вісім **відкладених (held-out) сідів** (фіксованих початкових значень генератора)» — «прихованих» gone | PASS |
| F-10.1 | «тренд часу **кругового проходження (RTT)**» — «часу обігу» gone | PASS |
| F-10.2 | «обмежені виміряною **пропускною здатністю** каналу» — «ємністю» gone | PASS |
| F-10.3 | «Модель працює в **каузальному режимі** в браузері» | PASS |
| F-10.4 | «**отримує на вхід** 44 **каузальні** ознаки» — «споживає…причинні» gone | PASS |
| F-10.5 | «який **безпосередньо мінімізує** ризик зупинок» (word order) | PASS |
| F-10.6 | «**Відкрито зазначено** обмеження» — «Чесно зафіксовано» gone | PASS |
| F-10.7 | «**витрачаючи 4,56 мс на ухвалення рішення, повністю на боці клієнта**» | PASS |
| F-10.8 | «**статистично значуща різниця відсутня**» — «нерозрізненний паритет» gone | PASS |
| F-10.9 | «Усі **числові результати** отримано … ізольованим **запуском**» — «прогоном» gone | PASS |

- Unification check: «каузальн-» ×3, «причинн-» ×0 (no residual «причин*» tokens at all — the calque is fully purged).
- UA abstract length after polish ≈ 2 400 chars with spaces (was 2 258) — still ≥ 1 800 ✓; UA keywords still 6 ✓.

### 1.11 F-14 — typographic apostrophes — **PASS**

- «п’ятьма», «зобов’язань» use U+2019; **zero** ASCII apostrophes between Cyrillic letters anywhere in the document.

### 1.12 V2 render — page-by-page (all 15 pages inspected at 130 dpi)

| Page | Content | Verdict |
|---|---|---|
| 1 | DOI line, УДК 004.7:004.85, UA author block + placeholders, UA CAPS title (QoE- mixed case ✓), UA анотація (3,75 с ✓, 89,9 % ✓, all polish items visible), ключові слова, EN block, EN CAPS title (QoE-AWARE ✓), EN abstract start | clean |
| 2 | EN abstract end (95.3 % / 3.75 s / 80.3 s ✓), Keywords, Received **15.07.2026** / Accepted `[dd.mm.yyyy]` / Published `[dd.mm.yyyy]`, CC-BY, ©, Introduction, Analysis heading | clean |
| 3 | Eqs (1)–(3) native OMML, right-aligned (N); Qₜ/rₖ true subscripts in prose; AUC 0.9989 | clean |
| 4 | Objectives (1)–(4), Main-material heading, Fig. 1 + caption below | clean (in-figure text small — known accepted F-07) |
| 5 | Eqs (4)–(8), symbol paragraphs with true subscripts | clean |
| 6 | Eqs (9)–(12), Algorithm 1 | Eq. (12) still wraps to a 2nd line ("← a\* + 1") — known deferred F-12, cosmetic |
| 7 | Fig. 2 flowchart + caption, Training methodology | clean |
| 8 | Eqs (13)(14), Evaluation protocol, Table 1 start | clean |
| 9 | Table 1 continuation **with repeated header** ✓, Results, Table 2 start | clean |
| 10 | Table 2 continuation **with repeated header** ✓ + suite row (9/10 win, 3.75 s), **footnote** ✓, Figs 3–4 | one row ("Wi-Fi Roam (Cong. AP)") splits across the p.9→10 boundary leaving a near-empty fragment line — see NEW-1 |
| 11 | **Table 3 intact** (title+header+body together) ✓ with 4.35 ✓ 3.75 ✓ Mb/s labels ✓ + **footnote** ✓, Figs 5–6, stats ¶ | clean |
| 12 | Fig. 7, **Fig. 8 + corrected caption** ✓, μ=4.3 sensitivity ¶ | "Mbps" visible inside Fig. 7/8 PNGs (see 1.7) |
| 13 | Table 4 (single page; 3.75 ✓), Figs 9–10, mechanism analysis | clean |
| 14 | Hardest cases, Scope & limitations, Conclusions start | clean |
| 15 | Conclusions end, References 1–15 (ДСТУ, DOIs) | clean; no orphan headings anywhere in the render |

### 1.13 Independent validations re-run on the delivered V2

- `validate.py` (OOXML XSD + integrity): **All validations PASSED** (420 paragraphs).
- 14 `m:oMathPara` / 14 `m:oMath` native equation zones ✓ (no equation images left).
- Figure captions numbered Fig. 1–10 in strict order ✓; table titles Table 1–4 ✓.
- All 10 figures effective resolution **333–746 dpi** (min: image10/fig_efficiency 333 dpi) — all comfortably ≥ 200 dpi.

---

## 2. Twins final state (post c279c28, Jul-11)

### 2.1 The Jul-11 edits — verified in both twins

| Check | SCOPUS | IEEE |
|---|---|---|
| **#8 rewrite** present: "The controller wins 10 of 10 scenarios; the suite's hardest adversarial case is won by the narrowest margin and is analysed in Section 8.1." | PASS (render p. 2, closes the four-contributions ¶ of §1) | PASS (text) |
| Old "We are explicit about scope…" absent | PASS | PASS |
| **4 symbol-explanation paragraphs** present & correctly positioned | PASS — after Eq. (5) covering Eqs. 4–5 (render p. 5), after Eq. (6) (p. 6), after Eq. (10) covering Eqs. 9–10 (p. 7), after Eq. (12) covering Eqs. 11–12 (p. 7); same body style as the pre-existing ones | PASS (text, same anchors) |
| All 14 equations now explained | PASS — "In Eq(s). N" paragraphs cover 1, 2, 3, 4, 5, 6, 7+8 (combined "In Eqs. 7 and 8"), 9, 10, 11, 12, 13, 14 | PASS |
| **Audited numbers intact** | "10 of 10" ×9, 97.6 ×4, 92.3 ×3, 0.9989 ×3, 81.8 ×2 | identical counts |
| Stale values absent | 0.9995 ×0, "nine of ten" ×0, "9 of 10" ×0 | identical |
| **8-seed robustness sentence in §9** | PASS (render p. 26): "A further pre-registered robustness run, evaluating the four reserved held-out seeds 13, 37, 71 and 91 post hoc in the identical frozen container, confirms nine of the ten scenario wins at eight seeds per scenario, with the fake-recovery margin widening to +4% and the mu = 4.3 sensitivity win count rising to 7 of 10; the evening-congestion ramp … reverses to −4% … while the rebuffering reduction remains −95.3%." | PASS (text) |

Twin-vs-twin diff: body text **character-identical** except the Scopus twin's extra head line "https://doi.org/to-be-assigned UDC 004.77:004.85:004.738.5" (intended style difference); all 29 media files byte-identical.

### 2.2 Equations & modernization gap — confirmed

- **14 equation PNGs** in each twin (images 1–3, 5–13, 15–16; wide-short rasters at 220–324 dpi effective), laid out with "(N)" numbers 1–14 — count confirmed = 14. `m:oMath` count = **0**.
- This remains the twins' main gap vs V2 (supervisor **#9**): V2 has all 14 as native OMML; the twins would need the same conversion (est. 2–4 h per the Jul-11 response doc) if they are ever submitted to a venue that requires editable equations.
- Second remaining supervisor item (**#14**): the twins' Figure 2 flowchart (render p. 8) is still the matplotlib version with **2** decision diamonds (stall-risk veto drawn as a process block; danger clamp absent). V2 already carries the redesigned 4-gate flowchart.

### 2.3 New minor findings in the twins (not previously recorded)

- **NEW-2 (LOW): orphan headings, Scopus twin p. 8.** "5. Machine-Learning Methodology" and "5.1 Model architecture" are the last two lines of the page; body starts on p. 9. One `keepNext` on those heading paragraphs fixes it. (IEEE twin paginates ~identically minus one head line; likely the same or shifted by a line.)
- **NEW-3 (LOW): Figure 14 at 150 dpi effective.** `image28.png` = 840×400 px shown at 5.60×2.55 in (byte-identical to `scopus/final_versions/charts_v2/fig_gap.png`, saved at matplotlib's default 100 dpi). It is the only figure below 200 dpi in any of the three documents (next lowest: image26 at 205 dpi). Its caption carries no percentages, so there is no caption/bar mismatch to inherit from V2's F-01 — but if the twins are ever refreshed, re-export this chart at `dpi=200+`.
- **NEW-4 (LOW, pre-existing): two strict-XSD nits, both twins, both present already in the pre-Jul-11 file** (verified by validating the `c279c28^` version from git — the Jul-11 edit introduced no new errors):
  1. `word/document.xml`: `tblBorders` appears **after** `tblLook` inside `tblPr` in the 14 equation-layout tables (schema order violation; Word tolerates and renders it fine — the twin opened and exported cleanly in Word today).
  2. `word/settings.xml`: `<w:zoom w:val="bestFit"/>` lacks the `percent` attribute strict libxml requires. Cosmetic; disappears on any Word re-save.

---

## 3. Placeholder inventory (fill-before-submission list)

Bracketed tokens in Algorithm 1 pseudocode (`W[t-9..t]`, `L[0..7]`, `stallRisk[r]`, …), `[Electronic resource]` in ДСТУ references, and citation brackets are **not** placeholders; the list below is exhaustive after filtering those.

### V2 (`Makohon_ABR_HeraldKhNU_v2_20260715.docx`) — 7 items

| # | Placeholder | Location |
|---|---|---|
| 1 | `https://doi.org/10.31891/2307-5732-[to be assigned by the editor]` | p. 1, line 1 (editor-assigned — leave as is unless editor instructs) |
| 2 | `[Установа]` | p. 1, Ukrainian author block, line after МАКОГОН ПАВЛО |
| 3 | `[Науковий ступінь / посада]` | p. 1, Ukrainian author block, next line |
| 4 | `https://orcid.org/[XXXX-XXXX-XXXX-XXXX]` | p. 1, Ukrainian author block (**ORCID is mandatory for this journal** — register one if needed) |
| 5 | `[Institution]` | p. 1 bottom, English author block under MAKOHON PAVLO |
| 6 | `Прийнята до друку / Accepted [dd.mm.yyyy]` | p. 2, dates block (editor-assigned) |
| 7 | `Опубліковано / Published [dd.mm.yyyy]` | p. 2, dates block (editor-assigned) |

(Received is already filled: 15.07.2026 ✓. No TODO/TBD/lorem remnants anywhere.)

### SCOPUS twin — 3 items, all on p. 1 byline

| # | Placeholder | Location |
|---|---|---|
| 1 | `[Institution]` | p. 1, "…Department of Information Systems and Technologies / [Institution] · [ORCID] · paulmakohon@icloud.com" |
| 2 | `[ORCID]` | same line |
| 3 | `https://doi.org/to-be-assigned` | p. 1, DOI+UDC line under the byline |

### IEEE twin — 2 items, p. 1 byline

| # | Placeholder | Location |
|---|---|---|
| 1 | `[Institution]` | p. 1 byline |
| 2 | `[ORCID]` | p. 1 byline |

---

## 4. Front-facing polish (all three documents)

- **Spell-scan (English):** all text tokens checked against the system dictionary + a domain whitelist. After removing extraction artifacts (table-cell concatenations like "ScenarioTierEWMARobustMPCBOLA", heading joins like "IntroductionVideo") and proper names/venues (Sitaraman, Sinopoli, Winstein, HotDASH, ICNP, …), **zero genuine misspellings** in any of the three documents. The lone US spelling "behavior" (all three docs) sits inside the Krishnan & Sitaraman **cited paper title** — correct as published; body text is uniformly British (behaviour ×3 in V2, ×11 in each twin; optimisation/normalise/penalise/favourable consistent).
- **Double spaces:** 0 outside the Algorithm 1 listing (whose column-alignment spaces are intentional) in all three docs.
- **Dashes:** V2 — en-dash ×49 (ДСТУ reference furniture "– DOI:", numeric ranges, "Table N –"), em-dash ×1 (UA abstract clause dash «подій зупинки — на 89,9 %», correct Ukrainian typography), spaced hyphens ×0, doubled hyphens ×0. Twins — en-dash ×21, em-dash ×0, spaced/doubled hyphens ×0. **Consistent everywhere; no action.**
- **Orphan headings in renders:** V2 — none (all 15 pages). Scopus twin — one instance (§5 + §5.1 at bottom of p. 8, NEW-2).
- **Figure resolution (EMU display extent vs PNG pixels):**
  - V2: 10/10 figures ≥ 333 dpi (min fig_efficiency 333, max fig_architecture 746). **PASS.**
  - Twins: 28/29 drawings ≥ 205 dpi (equation PNGs 220–324 dpi; figures 205–306 dpi); the single exception is **Figure 14 = 150 dpi** (NEW-3).
- **Typographic apostrophes:** V2 clean (see 1.11). Twins: body English uses straight apostrophes consistently (house style there — acceptable; only V2 targeted Ukrainian typographic apostrophes).

---

## 5. Submission-readiness scorecards

### V2 — Herald KhNU (Вісник ХНУ, Технічні науки, Category Б)

| Aspect | Score |
|---|---|
| **Format compliance** | **30/30 (100 %)** of the style-guide checklist re-verified where the fix pass touched it (head-matter order, 5-section structure, TNR 10 pt / 1.3, A4 margins, inline figures + captions below, table titles above + repeated headers, 14 native OMML with right-aligned (N), ДСТУ references with DOIs, 15 pp within 6–16, abstracts ≥ 1800 chars, ≤ 6 keywords, no macros); XSD **PASS** |
| **Blocking items** | **0 technical.** User-only: fill placeholders 2–5 of §3 (ORCID + affiliation + degree line); native-speaker proofread of the UA head-matter (recommended); assemble the submission pack (declaration, anti-plagiarism report, Doctor-of-Sciences review, author info sheet, ~1925 UAH fee) |
| **Nice-to-haves (would not block review)** | (a) regenerate 3 charts so in-image "Mbps" → "Mb/s" (Figs 7, 8, 10) and re-embed; (b) `cantSplit` on Table 2 rows to stop the Wi-Fi-Roam row splitting across pp. 9–10 (NEW-1, LOW); (c) two-line layout for Eq. (12) (deferred F-12); (d) enlarge inner text of Figs 1–2 if the editor complains (deferred F-07); (e) expect the typesetter to flatten the navy/pink table colours (deferred F-13) |

### SCOPUS twin — journal-style master (canonical text)

| Aspect | Score |
|---|---|
| **Format compliance** | ~**85 %** as a generic Scopus-journal single-column submission: complete IMRaD-style structure, numbered sections 1–10, 15 figures + 5 tables all captioned and referenced, IEEE-style bracketed references. Deductions: 14 equations as PNG (supervisor #9 — many editorial systems require editable equations), flowchart not to supervisor #14 spec |
| **Blocking items (if actually submitted)** | (a) equation-editor conversion of the 14 PNG equations; (b) placeholders [Institution]/[ORCID]/DOI; (c) venue-specific reformatting as required |
| **Nice-to-haves** | keepNext on §5/§5.1 headings (p. 8 orphans); Figure 14 re-export ≥ 200 dpi; literal `Q_t`/`R_max`-style underscores in prose → true subscripts (V2 already has this; twins do not); the two pre-existing strict-XSD nits vanish on any Word re-save; 7 long enumeration sentences (supervisor #2 residual, optional) |

### IEEE twin

| Aspect | Score |
|---|---|
| **Format compliance** | Same content state as the Scopus twin (body text identical minus the DOI/UDC line). Note: it is "IEEE-style" in citation/heading conventions only — single-column layout, **not** IEEEtran two-column camera-ready; an actual IEEE submission would need template re-flow |
| **Blocking items** | identical to Scopus twin (minus DOI line): PNG equations, [Institution]/[ORCID] |
| **Nice-to-haves** | identical to Scopus twin |

---

## 6. Severity-ranked findings (complete list)

**BLOCKER — none.**

**MAJOR — none open.** (Both pre-fix MAJORs, F-01 Fig. 8 caption and F-02 Table 3 orphaned header, verified fixed in the delivered V2.)

**MINOR**

1. **NEW-2** Scopus twin: §5 / §5.1 headings orphaned at the bottom of p. 8 (twins only; V2 clean).
2. **NEW-3** Twins' Figure 14 embedded at 150 dpi effective (only sub-200-dpi image across all three docs).
3. **Twins' modernization gap (known, tracked):** 14 PNG equations (supervisor #9) + 2-diamond flowchart (supervisor #14) — already resolved in V2, still open in the twins.

**LOW / COSMETIC**

4. **V2 residual of F-09:** "Mbps" survives inside the Fig. 7 / Fig. 8 / Fig. 10 PNGs (text layer is 100 % Mb/s); fix = regenerate charts.
5. **NEW-1** V2 Table 2: "Wi-Fi Roam (Cong. AP)" row splits across pp. 9–10 (no `cantSplit`); a one-line fragment row tops p. 10.
6. **Deferred-by-design V2 cosmetics confirmed still present (accepted at fix time):** Eq. (12) second-line wrap (F-12); small in-figure text in Figs 1–2 (F-07); coloured table headers vs the journal's plain print style (F-13).
7. **NEW-4** Twins: two pre-existing strict-XSD nits (`tblBorders` ordering in the 14 equation tables; `w:zoom` missing `percent`) — pre-date Jul-11, harmless in Word, auto-heal on re-save.
8. Twins' prose uses literal `x_i`-style underscores for symbols (V2 converted these to true subscripts; twins never had that pass).

**PASSES (for the record):** all 19 committed V2 fixes (F-01, T3 4.35 ×2 sites, F-04 ×5 sites, F-09 ×5 text sites, F-11, F-10 ×9 + F-06, F-14 ×2, F-08 28 subscripts / 13 runs, F-02/F-05 4 tables, F-03 2 footnotes); V2 XSD; V2 15-page render; twins' #8 rewrite ×2; twins' 4 symbol paragraphs ×2 with correct placement; twins' 5 audited numbers + 3 stale-value absences ×2; twins' §9 8-seed sentence ×2; twins' 14-PNG-equation count ×2; twin-media parity; spell-scan ×3; double-space scan ×3; dash consistency ×3; V2 figure DPI 10/10; UA/EN abstract lengths and keyword counts.
