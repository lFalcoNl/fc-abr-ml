# Supervisor requirements versus the current documents

Source of the requirements: the 21 Word comments inside
`scopus/report/прим_Makohon_ABR.docx` (11 July 2026), read directly from
`word/comments.xml`, plus the later directives recorded in
`_work/supervisor_directives_response_2026-08-01.md`.

Status below is this reviewer's, checked against the DOCX files that would be
submitted, not against the earlier response documents' own DONE marks.

| # | Requirement (verbatim, abridged) | UA article | EN article | Note |
|---|---|---|---|---|
| 1 | не використовуйте стиль заперечення в анотації | OK | OK | Both abstracts are affirmative. |
| 2 | складнопідрядні речення ділити на два, стосується усієї статті | OK | PARTIAL | UA worst sentence 62 words; EN still has 23 sentences over 60 words. |
| 3 | чим ці сценарії відрізняються | PARTIAL | PARTIAL | Scenario names and a one-line split into stable and disrupted. Neither states that all ten are parameter settings of one generator (M-01). |
| 4 | підсумовувати доцільність застосування | OK | OK | Practical-significance block in both. |
| 5 | посилання на роботи, які це підтверджують | OK | OK | 16 and 34 references, DOIs verified. |
| 6 | які саме критерії | OK | OK | Linear QoE stated with both weights. |
| 8 | без цього | OK | OK | Passage removed. |
| **9** | **усі формули набрані у редакторі; усі позначення пояснені, СТОСУЄТЬСЯ УСІХ ФОРМУЛ** | **FAIL** | OK | Formulas are native OMML in both. But the UA DOCX is **missing the one paragraph that defines `size(r,n)`, `seg`, `b_max`, `b0`, `bw_lcb`, `rtt_ub`** (B-03). The article to be submitted first opens its core section with an undefined formula. This is a direct failure of the comment, not a partial one. |
| 10 | пункти статті у такому стилі не називаються | OK | OK | Section titles conform to each venue. |
| 11 | де схема пропонованого контролера | OK | OK | Рис. 1 / Figure 1. |
| 12 | які саме дані є у векторі, розписати | PARTIAL | OK | EN Sec 3.11 lists the feature tiers. UA states the count and the channel names but not the per-tier composition. |
| **13** | **з якого джерела взято формулу** | PARTIAL | PARTIAL | The QoE formula is attributed to Yin/Pensieve. The buffer recursion and the certificate are presented as the authors' own, which is correct, but **Theorem 1's horizon argument is attributed to CQR coverage that the implementation does not provide** (B-01). |
| 14 | побудувати детальну блок-схему алгоритму у Visio | OK | OK | Delivered as an editable .pptx with native shapes, which the later directive accepted in place of Visio. |
| 15 | погана структура рисунка: нема зворотного контуру, розмежування ролей, деталізації | OK | OK | Figure 1 now separates training, selection and runtime; Figure 2 is the per-segment loop with four branch points. |
| 16 | як формується рішення про попереднє наповнення буфера, який горизонт, як визначається найвищий підтримуваний рівень | PARTIAL | PARTIAL | Horizon H = 5 and the certified-top rule are stated. The startup-fill decision is stated as phase-aware but **the certificate is inactive during startup** and neither article says so (M-02). |
| 17 | не обґрунтовано вибір цієї мережі | PARTIAL | PARTIAL | Scenario table given; the choice of a single synthetic generator over recorded traces is not justified, only listed as future work. |
| **18** | **нема функції втрат, вагових коефіцієнтів, нормалізації цільових величин, критерію зупинки навчання, кількості епох та решти параметрів** | **PARTIAL** | OK | EN Sec 3.11 gives the weighted objective, coefficients, label smoothing, epochs and validation selection. UA gives the pinball loss and tau levels only: **no coefficients, no epoch count, no stopping criterion, no target normalisation**. The comment says it applies to the article. |
| 19 | які буферні величини нормуються, як обробляються значення понад 15 с | FAIL | OK | EN describes normalisation. The UA DOCX contains no normalisation statement at all. |
| 20 | виміряна пропускна здатність залежить від браузера, транспорту, часу завантаження, буферизації, локального навантаження | OK | OK | This is the sim-to-real concern and both articles now carry it: UA Limitations, EN Sec 4.8 measures it. The supervisor raised this in July and Sec 4.8 is the direct answer. |
| 21 | фактична поведінка залежить від TCP, розмірів сегментів, часу запитів, планувальника, кешування, асинхронних подій | PARTIAL | PARTIAL | Transport timing is measured (Sec 4.8). **Segment size is not**: both the certificate and the simulator use nominal bitrate x duration while the papers claim real per-segment sizes (H-02). The supervisor named segment size explicitly; the papers answer the transport half and misstate the size half. |

## Later directives (2026-08-01)

| Directive | Status | Note |
|---|---|---|
| Two learned baselines with full mechanism descriptions before the first results table | OK | Pensieve and Comyco-style, both described in Sec 3.9 ahead of Table 2. Subject to B-02, which concerns a classical baseline, not these. |
| Exact environment versions for reproduction | OK | Table 1 pins 16 components; versions cross-checked against the appendix. |
| Real player screenshots and dashed-legend figures | OK | Verified by regeneration and by interface-string matching; Figures 3 and 11 are genuine captures. |
| UA and EN split | PARTIAL | The split is real, but see the ordering conflict below. |
| Scopus venue first | **CONFLICT** | The directive and the current cover letter say the English manuscript goes first and the Ukrainian will cite it. The instruction governing this audit says the Ukrainian article is submitted first. Those are incompatible, and the cover letter already discloses the opposite order to the editors. This must be resolved before either submission. |

## Summary

Of the 21 original comments, two are outright failures in the article that is
to be submitted first (9 and 19), four more are partial in that article (3, 12,
16, 18), and two are partial in both because the paper's answer does not match
the implementation (13 and 21). The English article satisfies 18, 19 and 12
where the Ukrainian does not, so the gaps are a consequence of compressing to
the Ukrainian venue's page limit rather than of the work being undone.
