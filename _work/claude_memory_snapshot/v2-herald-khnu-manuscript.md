---
name: v2-herald-khnu-manuscript
description: "Jul15 — v2 manuscript COMPLETE: Herald KhNU (Category-Б) journal format, 8-seed primary results (9/10, n=80), all 21 supervisor comments closed, self-audited (data LEGITIMATE, doc fixed). File: scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
---

**Jul-15 v2 MANUSCRIPT COMPLETE (commits c279c28..37772b0, git clean).** Target venue = **Herald of Khmelnytskyi National University. Technical Sciences** (heraldts.khmnu.edu.ua, Category-Б, ISSN 2307-5732, NOT Scopus — fills the dissertation publication requirement; Scopus goal stays with `_work/new_paper_draft.md`). The supervisor's 21 Ukrainian comments (both copies of прим_Makohon_ABR.docx, annotating the STALE June draft) were extracted, dispositioned (`_work/supervisor_comments_response_2026-07-11.md`) and ALL closed; his "equation editor"/"Visio" demands = this journal's requirements.

**The file: `scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx`** — 15 A4 pp, bilingual head-matter (УДК 004.7:004.85, анотація 2403 chars), 5 mandatory journal sections, 14 native OMML equations, 10 figures (2 redesigned methodology figs from paper-era code + 8 charts from 8-seed data), 4 tables, ДСТУ-8302 refs. Built by `_work/v2/build_v2_journal.py` (reproducible). FINAL_20260617 twins untouched = the 4-seed Scopus-track originals.

**v2 PRIMARY RESULTS = 8-seed (n=80), all recomputed from `_work/eval_ext5_merged` (=exact union of the two committed evidence dirs):** 9/10 wins at μ=R_max (home_evening −4% disclosed as near-parity, scenario p=0.38), mean QoE 4.16 vs 2.35/3.01/3.05, 80/80 vs EWMA p=2.4e-14, 70/80 vs MPC/BOLA p≈4.2e-11, rebuffering −95.3%, events −89.9%, μ=4.3: 7/10 "parity-or-better vs strongest classics, decisive vs EWMA" (Wilcoxon sig but mean-CI straddles zero vs MPC/BOLA).

**Jul-15 SELF-AUDIT (reports in `_work/v2/audit_*_2026-07-15.md`):** data = **LEGITIMATE-WITH-CAVEATS** — survived 8/8 hostile vectors (pre-registration provably precedes run; no cherry-pick window; scorer independently reimplemented; 320 unique sessions, fairness via identical trace_hash; zero train/eval trace overlap; stats reproduce; survives delivered-bitrate rescoring 9/10 p≤3.8e-08). Doc audit found 2 MAJOR (Fig.8 caption mislabeled bars, orphaned Table 3 header) + 16 minor incl. 10-pt Ukrainian polish — ALL fixed & re-render-verified (audit-fix pass 37772b0; 28 true subscripts, 4.35 rounding fix, footnotes, tblHeader).

**USER-ONLY remaining:** ORCID/degree/institution placeholders, native Ukrainian proofread, submission pack (declaration, plagiarism report, Doctor-of-Sciences review, payment ~1,925₴ + 50₴ DOI), Accepted/Published dates + DOI from editor, and STILL NO git remote (everything only on this Mac). Related: [[defensible-stats-result]], [[linear-qoe-isolated-reproducible]], [[scopus-publishing-goal]], [[dissertation-topic-and-reporting]].
