---
name: supervisor-round2-fixes
description: Jul31 supervisor comments on the v2.1 papers + the fix plan and status
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
  modified: 2026-07-31T16:00:56.695Z
---

Jul31 supervisor review of the v2.1 papers, five directives:
1. Comparison must include TWO intelligent (learned) controllers, each with a DETAILED functional description before the comparison. Status: Pensieve (trained, in roster) + Comyco-style imitation baseline (implemented abr_v2/src/abr/training/comyco_il.py: unconstrained true-future instant-solver expert + DAgger, PensieveNet encoder so paradigms differ, not features; best-of-3 on val; training launched). After training: frozen re-eval + detailed descriptions of BOTH in both papers.
2. Exact reproduction parameters (browser/OS/library versions). DONE (commit 0069fa2): Paper A 4.1 environment paragraph: macOS 15.7.7 (24G720), i5-8500B/16GB/no-GPU, CPython 3.11.15, torch 2.2.2, onnx 1.16.2, ort 1.18.1, numpy 1.26.4, scipy 1.17.1; frozen image: Debian 12, Chromium 148.0.7778.215, Node 20.19.2 (host 22.11.0), HLS.js 1.6.15, Puppeteer 24.40.0, Docker 29.2.1. Still to mirror into Paper B (UA).
3. Screenshots of the real HLS.js player + research stages; ALL figures readable at 100%; NO AI-generated imagery; fig.1 legend must use dashed line styles. Status: fig_mu_sweep.png (dashed/dotted/dash-dot + markers, 300dpi) + fig_roster.png (hatched bars) DONE from frozen evidence; real player screenshots via testbed Puppeteer in progress (backend server on :4000 via .claude/launch.json, stream verified PLAYING). Figures must then be EMBEDDED in the .docx (md_to_docx.py needs image support).
4. Language split confirmed correct (UA for category-B, EN for Scopus).
5. PRIORITY: Scopus paper FIRST, target journal = International Journal of Computing (computingonline.net). Guidelines fetched -> _work/scopus/IJC_SUBMISSION_CHECKLIST.md: min 6-8 pages no max (long OK), min 25 refs (have 34), NEEDS at submission: <=90-char title variant, 150-175-word abstract variant, <=10 keywords, EPS figures, Word+PDF copies. Category-B papers are barely reviewed, so Scopus gets the effort.

**Why:** these are the acceptance conditions for both venues; the supervisor explicitly deprioritized the UA paper.

ALL FIVE DIRECTIVES DELIVERED + FINALIZED (commits 0069fa2, 232eea8, 9ae6a41, a77c5ce). FINAL PACKAGE: Table 3c carries comyco column (mu-sweep re-scored over 7-controller sessions); EPS exports of all figures; PDF supplementary copies of both papers (chromium print pipeline via backend puppeteer); IJC submission kit READY-TO-PASTE (84-char title, 165-word abstract, 9 keywords); DELIVERABLES_V21_INDEX.md maps everything; 87 tests green, zero dashes. 7-CONTROLLER FINAL ROSTER (frozen, n=80): fcabr_full 4.466 > pensieve 4.041 > robustmpc 3.818 > safe 3.284 > ewma 1.999 > **comyco -2.075** > bola -12.617. FC-ABR sig best vs ALL SIX at mu=16 (comyco +6.541 p<1e-4, 59/80). COMYCO = THE THESIS IN ONE NUMBER: unconstrained clairvoyant-imitator delivers the HIGHEST bitrate in roster (7.95 Mbps) + 2645s rebuffering (competitive 4.482 at mu=4.3 = its published mild-stall setting); since FC-ABR trains by the SAME imitation paradigm confined to the certificate, +6.541 = direct controlled measurement of the certificate's contribution. Comyco convergence: best-of-3 val -1.709 (seeds within 1 QoE), 12-round extension did NOT improve (-2.269) = paradigm plateau, budget fair. Both papers: detailed functional descriptions of BOTH learned controllers BEFORE comparison (EN 5.5 + UA 7.4), tables/figures updated, both .docx re-rendered w/ embedded figures (3+1 verified). Player screenshot = real running testbed capture (2x DPI, unmodified). Remaining USER-ONLY: IJC submission variants (90-char title candidate + 170-word abstract in checklist), affiliation/ORCID, EPS/PDF exports, git push.
