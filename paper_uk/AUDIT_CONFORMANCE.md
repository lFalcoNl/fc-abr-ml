# Audit conformance (AUDIT_R19_RESULT.md, section 5(a) and findings) – final text stattia_fcabr_uk_final.*

Reader-facing name of the controller: FC-ABR. Section names below are those of the final article.

| Condition / finding | Status | Where in the article |
|---|---|---|
| GO 1 AI declaration | Removed by owner decision: the journal does not require a statement on generative AI use; the paragraph and the AI_TOOL fill are deleted | – |
| GO 2 §3 fixes | Done | Start-up artefact: §7 (paragraph on the 12 checks) + Table 6 caption; natural mix: last columns of Tables 4, 6, 7, §7 «Вибірка навмисно містить…», abstract; worst-session losses: §7 «Втрати видно з табл. 7…» (as text, the table was cut); replays and imputation: fill DISCLOSE_RUN2 (§6), Table 2; margin change: §6 second paragraph, abstract, limitation 6, conclusion 4; comparator naming: Table 1; port caveats: fill FUGU_CAVEAT (limitation 4); fastSwitch: fill FS (§7), limitation 5; Dynamic not compared, emulation scope: limitations 1, 2, 4; violations of the old rule (6 browser, 2 simulator): §7 «Втрати…»; simulator vs browser: §7 «У браузері й симуляторі…» |
| GO 3 ramp-rule firing rate, achieved power | Done | fill C1 (§7); §7 first paragraph (1,00 і 0,85) and the paragraph on the 12 checks (0,94) |
| GO 4 public artefact with DOI | Open ([ПОТРІБНІ ДАНІ]) | «Доступність даних і коду» |
| GO 5 length, figure renumbering | Done against the owner's limit of 20 pages: 18 pages (A4, Times New Roman 12 pt, single spacing, 2 cm margins; tables 9–10 pt, reference lists 10 pt), measured on the PDF made from the .docx by LibreOffice. 7 figures and 7 tables, numbered in order of first mention. The audit's own figure (≤ 15 pages of the LPNU template, 11 pt, 1.1 spacing) is not the measure used | whole text |
| GO 6 journal choice | Open | – |
| M1 margins set after the preliminary experiment | Done | abstract, §6 second paragraph, limitation 6, conclusion 4 |
| M2 worst-session losses with Holm status | Done | §7 «Втрати видно з табл. 7…» (1,18 с with Holm, 1,10 с without, stalls 3,30 с [−5,32; −1,13]) |
| M3 vmaf_p5 vs Fugu reversal | Done | §7 «Вибірка навмисно містить…», Table 6 last row, Table 7 |
| M4 excluded cells, byte / bitrate losses | Done | §6 first paragraph, §7 «Втрати…», Table 7, abstract |
| M5 over-claims | Done | hedged «Наскільки відомо автору, уперше»; §7 paragraph on the previous version («але не над попередньою версією»); conclusion 4 |
| F3 comparator defaults / objective | Done | limitation 4 |
| F5 latency | Done; count 356 844 (all FC-ABR decisions in 5997 finished sessions, committed descriptive_r19.json) vs the audit's 354 090, whose subset is not named and is not reproducible from committed data | fill LAT («Практичне значення») |
| N1, N5, RB2, L1, OPS-1, C2 | Done | title, text after formula (4), fill DISCLOSE_RUN2, §4 |
| Wording rules (no z-term, no «99-й перцентиль», no long dash, no internal experiment labels) | Done; h «запас надійності» in formula (8), Table 3 and the header of Table 4; the only label left is «r19n» in the code-availability paragraph | formula (8), §5, Tables 3 and 4 |
| Strengths first (owner decision) | Done | abstract, §7 order, conclusions 1–3; limits once in §7 «Втрати…» and conclusion 4 |
