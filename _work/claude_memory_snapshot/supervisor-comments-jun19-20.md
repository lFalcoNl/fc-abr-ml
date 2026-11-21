---
name: supervisor-comments-jun19-20
description: "The supervisor's 11 inline comments on the ABR paper (read from Google Doc прим_Makohon_ABR Jun19-20), to be fixed one by one."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
---

Supervisor's 11 comments on the Scopus ABR paper (Google Doc прим_Makohon_ABR, read from screenshots Jun23; comments dated Jun19-20). User directive: "Fix every her comment." Several are marked APPLIES TO THE WHOLE ARTICLE.

1. **Abstract "not nominal bitrate"** — do NOT use negation/contrast style in the abstract; phrase positively.
2. **Long abstract sentence** — split complex subordinate sentences into two. **APPLIES TO THE WHOLE ARTICLE.**
3. **"ten-scenario"** — explain how the scenarios differ from each other.
4. **Intro** — briefly and concisely summarise the expediency/justification of applying the proposed solution.
5. **"A large body of measurement work"** — add references that confirm this (cite the measurement studies; [8] Dobrian etc.).
6. **"eight-criterion"** — specify which exactly the eight criteria are.
7. **Inline formula `T̂_t = α·T_t + …`** — remove it (duplicates typeset Eq 1). Same for the inline argmax in BOLA prose.
8. **Formulas** — ALL formulas must be typeset in a proper formula editor AND every symbol used must be explained. **APPLIES TO ALL FORMULAS.** (Typesetting already done via formula_imgs LaTeX PNGs; verify every symbol is defined.)
9. **Section heading "Why Machine Learning Is the Preferred Solution"** — section titles must not be named in this informal/question style; use academic titles.
10. **§4 "The proposed controller"** — add an ARCHITECTURE DIAGRAM/scheme of the proposed controller (5-head LSTM + causal layer). MISSING figure.
11. **"44-dimensional"** — write out exactly what data is in the feature vector (enumerate the 44 features).

**How to apply:** all are edits to _work/scripts/build_papers.py (+ a new architecture-diagram figure for #10, + the 44-feature enumeration for #11). The Google Doc is the OLD pre-fix version (survival QoE, old title, 13.8 ms) — her comments predate the linear-QoE + de-staging + 4K rebuild in [[linear-qoe-isolated-reproducible]], so cross-check each against the current build. Chrome extension does NOT read Incognito windows (why live reading failed). After fixing, the user must re-upload the rebuilt docx to refresh the review.
