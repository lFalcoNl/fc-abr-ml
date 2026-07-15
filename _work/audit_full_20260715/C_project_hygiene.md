# Audit C — Project/Repo Hygiene + Cross-Document Consistency
**Date:** 2026-07-15 · **Role:** hostile project auditor · **Scope:** git hygiene, document contradiction sweep, quarantine integrity, project tree, validators, risk register.
**Repo:** `/Users/makohon/Desktop/PHD/AdaptiveMLStreaming` @ `37772b0` (main, clean tree).

---

## VERDICT

**Repo hygiene: GOOD. Evidence chain: INTACT AND VERIFIED. Documentation layer: STALE AT THE TOP — the three "which paper is canonical" pointers (root `README.md`, `scopus/README.md`, `scopus/final_versions/DRAFT_STATUS.md`) all still crown the FINAL_20260617 twins and do not mention the v2 Herald manuscript at all.** No fabrication leakage from quarantine into active docs was found. Two claims in active docs are now factually wrong (byte-exact scorer reproduction; the `_superseded/README.md` description of the twins' metric). The dominant existential risk remains unchanged since the 2026-07-02 audit flagged it: **no git remote — the entire evidence chain exists on one laptop.**

---

## SEVERITY-RANKED FINDINGS

### HIGH

**H1 — No git remote; single-machine, single-disk project. (CONFIRMED)**
`git remote -v` → empty. The 919 tracked files (paper docx ×3, 322 evidence JSONs, pinned model+policy in `paper_artifacts/`, all statistics and build scripts) exist only in `/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/.git` on this Mac. A disk failure erases the publication evidence, the manuscripts, and the audit trail simultaneously. The 2026-07-02 audit already listed this as "user-only" (`_work/publication_audit_2026-07-02.md:57,83-85`) — **13 days later it is still open.** The pack is only 31.6 MiB; pushing is a 1-minute job.
*Remediation:* create a private remote (GitHub/GitLab/institutional), `git push -u origin main && git push origin backup/pre-restore-20260708`. Run `git gc` first (see L1).

**H2 — DRAFT_STATUS.md does not mention the v2 Herald manuscript. (EXPLICIT CHECK: FAIL)**
`scopus/final_versions/DRAFT_STATUS.md:1-6` ("STATUS (updated 2026-07-08)") declares CANONICAL = the two `FINAL_20260617` twins, "submission-ready, supervisor-review pending". `Makohon_ABR_HeraldKhNU_v2_20260715.docx` sits **in the same directory**, is 4 commits newer, embodies the supervisor-mandated OMML equations + redesigned figures + 8-seed defensible results, and is the actual submission target — yet the status file that exists precisely to disambiguate this directory does not contain the string "v2" or "Herald" anywhere. A reviewer or the supervisor following DRAFT_STATUS opens the wrong docx.
*Remediation:* rewrite DRAFT_STATUS: v2 Herald = submission candidate (journal, 8-seed 9/10 basis, remaining user-only items), FINAL_20260617 twins = frozen v1 twins (4-seed 10/10, superseded as submission vehicle, retained as the pre-registered-protocol record), then the historical section.

**H3 — Root README and scopus/README point to the wrong paper with superseded headline numbers.**
- `README.md:8-18` "## The paper (canonical)" → `Makohon_ABR_Scopus-style_FINAL_20260617.docx` (+ IEEE twin), headline "10/10 scenario wins … −97.6% rebuffering … −92.3% stall events … p ≤ 3.3×10⁻⁷" — these are exactly the strings the v2 build's own number audit classifies as **stale** (`V2_CHANGELOG.md:129-132`: "all stale 4-seed strings absent (10 of 10, 97.6, 92.3, 4.24, 3.3×10⁻⁷ …)").
- `scopus/README.md:3-13` same twin-canonical claim + same 4-seed numbers; `scopus/README.md:35-37` "Submission blockers: fill [Institution]/[ORCID] **in both twins**" — the actual submission blockers now live in the v2 docx (V2_CHANGELOG "Remaining user-only items" 1-6, incl. degree line, Ukrainian proofread, fee, submission pack).
- Neither file mentions Herald KhNU, the 8-seed evidence, or the v2 docx.
The numbers are not *false* (they correctly describe the twins), but as the repo's front doors they now direct anyone — supervisor, reviewer, future-you — to a superseded manuscript and a win-count (10/10) that the newer, larger evidence set revised to 9/10. In a hostile read this looks like keeping the better number on the marquee.
*Remediation:* one edit each — "Canonical for submission: `Makohon_ABR_HeraldKhNU_v2_20260715.docx` (Herald KhNU, 8-seed n=80: 9/10 at μ=R_max, −95.3% rebuffering, −89.9% stall events, p ≤ 4.2×10⁻¹¹); v1 twins retained as the pre-registered 4-seed record."

**H4 — 7.5 GB paper-image tarball exists only on this same disk.**
`_work/isolated_runner_image_20260623.tar` (7.5 G, mode `-rw-------`, Jul 2) is the only bit-exact copy of the Docker image (id `01fa487ab9ba`) that produced *both* the frozen 4-seed evidence and the pre-registered extension. It is gitignored (correctly — too big) and has never left the machine. `paper_artifacts/` pins model+policy, but the *full environment* (browser, node, exact deps) exists only in this tar. Both prior audits ordered an off-machine copy (`publication_audit_2026-07-02.md:55-56,85`).
*Remediation:* copy to an external drive/cloud, store its sha256 beside it, note the location in `backend/heldout_isolated/PROVENANCE.md`.

### MEDIUM

**M1 — "Must reproduce `scopus/heldout_scores.json` exactly" is now byte-false. (VERIFIED BY RE-RUN)**
I ran `.venv-ml/bin/python3 scripts/score_linear_qoe.py backend/heldout_isolated --json …` and diffed: the output **differs** from the committed snapshot — the HEAD scorer (modified in `f7354f9`, 2026-07-08, "auto-detected scorer baselines") adds two top-level keys (`"classics"`, `"ml"`) and orders per-scenario algorithm blocks differently. I verified **every numeric value is identical** (structural compare ignoring key order: `VALUE-IDENTICAL: True`; the 2026-07-15 data-legitimacy audit independently reconfirmed all cells). But `README.md:48` ("must reproduce `scopus/heldout_scores.json` exactly (deterministic)") and `scopus/README.md:17-18` ("must match exactly") promise byte-identity. A third party running the advertised check sees a diff on their first command and may conclude the evidence was tampered with.
*Remediation (pick one):* (a) regenerate the snapshot with the HEAD scorer and commit with a message explaining serialization-only change; or (b) soften both sentences to "must match numerically (key order/metadata may differ; scorer gained a roster header in f7354f9)".

**M2 — `scopus/_superseded/README.md` misdescribes the canonical twins' metric.**
Its "What to use instead" section says the FINAL_20260617 twins "recompute every number from a single named computation (`scripts/paper_metrics.py`) … over the stored `qoe_0_100_v9_survival` metric." That description fits the retired 2026-06-10 remediation docx, **not** the twins — the twins use the cited **linear QoE** (Yin/Mao) computed by `scripts/score_linear_qoe.py` over `backend/heldout_isolated`. v9-survival is precisely the supervisor-**rejected** custom metric; a hostile reviewer reading this file would conclude the canonical papers are built on it.
*Remediation:* correct the paragraph (linear QoE, score_linear_qoe.py, heldout_isolated) and add the v2 Herald docx as the current submission target.

**M3 — V2_CHANGELOG.md describes the 10:03 build; the shipped docx was modified twice afterwards.**
`V2_CHANGELOG.md` last touched at `04203f3` (2026-07-15 10:03). The tracked docx then changed in `4be1d5c` (10:25, comment-№2 sentence splits) and `37772b0` (15:46, audit-fix pass: Fig. 8 caption, Table 3 keep-together, tblHeader repeats, 3.75 s + Mb/s unification, 28 subscripts, Ukrainian polish). None of that is in the changelog; its "Verification performed at build time" section certifies a superseded binary. Internal nit: line 37 says "3.8 s" while line 43 says "suite 3.75 s" (the docx itself was unified to 3.75 s). Similarly, `_work/v2/audit_document_quality_2026-07-15.md` still reads "READY-AFTER-MINOR-FIXES" with F-01/F-02 open — no closure annotation says the fixes landed in `37772b0`.
*Remediation:* append a "2026-07-15 post-build passes" section to V2_CHANGELOG (or a CLOSED note at the top of the doc-quality audit) listing 4be1d5c + 37772b0 changes; fix the 3.8/3.75 nit.

**M4 — `docs/scopus_claims.md` is a stale publication-claims doc living in the active docs tree.**
It names `backend/final_results` as "the intended evidence source", a 5-algorithm roster (`throughput_basic, buffer_basic, ewma_throughput, hybrid_buffer_throughput, advanced_full`), and seeds `42,7,123,999` (docs/scopus_claims.md:12,25,98,108,122) — all pre-dating the entire heldout_isolated chain and the fair 4-algo roster. Same-era roster strings also in `docs/runbook.md:108,209` and `docs/ml_pipeline.md:16` (defensible as *platform* docs, but unlabeled). Nothing marks these as historical.
*Remediation:* move `docs/scopus_claims.md` to `archive/methodology_superseded/` (or banner it "SUPERSEDED — see REPRODUCE.md + scopus/README.md"); add a one-line "roster shown is the research platform's, not the paper's" note to runbook/ml_pipeline.

**M5 — "Primary claims remain the 4-seed protocol" statements are now ambiguous.**
`REPRODUCE.md:104` and `backend/heldout_isolated_ext/PROVENANCE.md:17-19` both state the paper's PRIMARY claims remain the pre-declared 4-seed protocol, extension "disclosed in Section 9 of both FINAL twins". True for the twins when written; the v2 Herald manuscript's primary results **are** the 8-seed merge. Neither file names v2. `REPRODUCE.md:3-5` also cites only the twins' title.
*Remediation:* one sentence in each: "The v2 Herald manuscript (2026-07-15) promotes the merged 8-seed evidence (9/10, n=80) to its primary results; the 4-seed protocol remains the pre-registered baseline."

**M6 — Supervisor comment #7 (`w:id` 6) is empty and unresolved with the supervisor.**
`_work/supervisor_comments_response_2026-07-11.md` row 7: comment body empty in `comments.xml`, anchored on the same scope sentence as #8, disposed "N/A — no action possible". Defensible, but the supervisor may believe they made a point there. Also note `scopus/report/прим_Makohon_ABR.docx` (the annotated review itself) is **untracked** (`*.docx` ignore, no carve-out) — the only record of the 21 comments is one local file + the response doc's transcription.
*Remediation:* ask the supervisor what #7 was meant to say; add a carve-out for `scopus/report/прим_Makohon_ABR.docx` (and the filled annual-report docx) or copy them off-machine.

### LOW

**L1 — Loose-object bloat in .git.** `git count-objects -vH`: 8,529 loose objects, **478.6 MiB loose** vs 31.6 MiB packed (20 packs); `.git` = 511 MB. Byproduct of the docx/evidence commit cycles; `git fsck` shows only normal dangling blobs. *Remediation:* `git gc` (expect .git → ~40-50 MB), then push (H1).
**L2 — Empty leftover dir** `_work/eval_step2b_complete/` (0 entries). Delete. (`_work/audit_full_20260715/` is this audit's output dir.)
**L3 — Four unpacked-docx trees are tracked** (`_work/v2/figs/twin_ro/` 47 files, `_work/v2/omml/twin_ro/` 46, `_work/v2/fix_pass/unpacked/`, `_work/v2/split_fix/unpacked/` — the last two committed in 37772b0) plus 3 historical versions of the 2.18 MB v2 docx and 5 of the twins. Deliberate build/provenance state, and the pack stays at 31.6 MiB — acceptable; noted so nobody "cleans it up" thinking it's junk, and so nobody edits `unpacked/` copies expecting the docx to change.
**L4 — `scopus/final_versions/charts_v2/` (16 canonical v1 figures) is untracked** (gitignored) although `scopus/README.md:19` calls it byte-verified figure evidence. Regenerable from tracked `_work/scripts/build_paper_charts.py` + tracked evidence, and the figures live embedded in the tracked docx — LOW. (The v2 figure sets ARE tracked: 64 files under `_work/v2/charts_8seed/` + `_work/v2/figs/`.)
**L5 — `_work/eval_ext5_merged/` (v2's declared frozen evidence base, 320 JSONs) is untracked** (`_work/eval_*/` ignore). It is a pure union of two fully tracked dirs (`backend/heldout_isolated` + `_ext`), byte-verified by the data-legitimacy audit — acceptable, but V2_CHANGELOG could say "reconstructable as the union of the two tracked dirs".
**L6 — `_work/submission_kit/`** (cover_letter, journal_shortlist, …) targets the old Scopus-journal route, superseded by Herald KhNU. Risk of grabbing the wrong cover letter at submission time. Banner or move.
**L7 — `.gitignore` header says "~20 GB on disk"; actual ≈ 30.6 GB** (working tree) + 0.5 GB .git. Trivial doc rot.
**L8 — `archive/` has no top-level README** (unlike `_attic/README.md` and `scopus/_superseded/README.md`); its six subdirs are self-explanatory but unindexed, and only its `*.md` files are tracked.
**L9 — `ml/dataset_manifest.json` + `ml/model_metadata.json`** are the two largest tracked blobs (6.77/6.75 MB, plus older 0.66 MB versions). Legitimate manifests; just the top of the size list.

---

## SECTION 1 — GIT (all checks)

| Check | Result |
|---|---|
| `git status` | **PASS** — clean, nothing to commit, no untracked non-ignored files |
| Branch | `main`; one extra branch `backup/pre-restore-20260708` (pre-professionalization snapshot; diff vs main = 532 files, −3.1 M lines — the archived heavy state; keep) |
| Stash | empty |
| `git remote -v` | **empty — no remote (H1)** |
| Log coherence (all 20 commits) | **PASS** — coherent single narrative: `5cffd30` audit baseline (Jun 25) → `6d540ab` quarantine fabricated drafts → `e2c15a7`/`12c4e03` evidence pinning + disclosure (Jul 2-6) → `da0778e…d4c359f` research stack + professionalization (Jul 8) → `6d2740b` Scopus package → `8067828` supervisor pass → `46c8ad2` **pre-registration BEFORE** `366773d` extension evidence (Jul 9, 03:32 vs 09:43 — order verified) → `c279c28` 21-comment disposition → `e1e4c05` 8-seed results layer (Jul 11) → `74224b3…37772b0` v2 chain (Jul 15). Timestamps monotone; no force-push scars; commit messages match content (spot-checked 37772b0, 4be1d5c file lists) |
| `git fsck` | dangling blobs only (normal) |
| Object stats | 8,529 loose / 478.6 MiB; 971 in-pack / 31.6 MiB / 20 packs (**L1** — needs `gc`) |
| Top blobs | 6.77 MB ml manifests (L9); docx versions 1.68–2.19 MB ×~11; 1.43 MB pinned ONNX; 1.0 MB figs — **no accidental giant binaries** |
| Tracked junk | **PASS** — no `.DS_Store`, no `*.bak/*~/*.orig` tracked; no dead symlinks anywhere |
| Tracked file count | 919 |

### .gitignore carve-outs (each verified against `git ls-files`)

| Carve-out | Expected | Tracked | Verdict |
|---|---|---|---|
| `!backend/heldout_isolated/**` | 160 JSON + PROVENANCE.md | **161** | PASS |
| `!backend/heldout_isolated_ext/**` | 160 JSON + PROVENANCE.md | **161** | PASS |
| `!paper_artifacts/**` | model+policy snapshot + MANIFEST | **30** | PASS (sha256 `shasum -c MANIFEST.sha256`: **0 failures**) |
| `!…Scopus-style_FINAL_20260617.docx` | 1 | 1 | PASS |
| `!…IEEE-style_FINAL_20260617.docx` | 1 | 1 | PASS |
| `!…HeraldKhNU_v2_20260715.docx` | 1 | 1 | PASS (HEAD blob = working file, 2,185,035 B) |
| `heldout_results_SAFE`: README-only by design | 1 | 1 | PASS |
| `scopus/heldout_scores.json` | 1 | 1 | PASS |

Ignore-rule logic (parent-dir ignore + `!dir/` + `!dir/**` pattern) works as intended — proven by the tracked counts. Defense-in-depth sections (results/models/venvs/media) all still effective: working tree ~30.6 GB, tracked set 919 files.

---

## SECTION 2 — DOCUMENT CONTRADICTION SWEEP (claims cross-matrix)

Docs read in full: root `README.md`, `REPRODUCE.md`, `scopus/README.md`, `scopus/final_versions/{DRAFT_STATUS,V2_CHANGELOG,AUDIT_REPORT,ML_IMPROVEMENT_PLAN}.md`, `backend/heldout_isolated{,_ext}/PROVENANCE.md`, `backend/heldout_results_SAFE/README.md`, `_work/publication_audit_2026-07-02.md` (+ 2026-07-03 addendum §), `_work/supervisor_comments_response_2026-07-11.md`, `_work/supervisor_review_2026-07-09.md`, `_work/v2/journal_style/heraldts_style_guide.md`, `_work/v2/audit_{data_legitimacy,document_quality}_2026-07-15.md`, `scopus/_superseded/README.md`, `_attic/README.md`, `docs/scopus_claims.md`, `_work/paper_results_summary.md`.

| Claim axis | Consistent? | Detail |
|---|---|---|
| **Which paper is canonical** | **NO — 3-way stale (H2/H3)** | README.md:10, scopus/README.md:5-6, DRAFT_STATUS.md:3-6 → twins; V2_CHANGELOG + commit history + supervisor mandate → v2 Herald. No active doc outside `final_versions/V2_CHANGELOG.md` even names the v2 file. |
| **Which model produced the numbers** | YES | `968f1aa80453458e` everywhere (README:25, REPRODUCE:71,92, PROVENANCE:25-27, DRAFT_STATUS:9, scopus/README:9); AUC 0.9989 consistently (0.99889 raw in PROVENANCE — fine); 0.9995 correctly attributed to the predecessor only in historical/audit contexts. v2 reuses the same frozen evidence → same model. PASS. |
| **Which policy** | YES | run-era 2398-line advancedPolicy (sha `e35300af…`) pinned; every doc that mentions reproduction warns tree HEAD carries the newer policy/model (README:32-34, REPRODUCE:70-78, PROVENANCE:33-35). PASS. |
| **Seed sets** | YES | Train {42,7,123,999}; primary held-out {8,29,47,61}; pre-registered extension {13,37,71,91}; the abandoned pre-registration {64,96,160,224} in `scopus/work/EVAL_PROTOCOL.md` is **self-disclosed** at scopus/README.md:31-33. PASS. |
| **Win counts** | QUALIFIED | 10/10 (4-seed, μ=R_max) vs 9/10 (8-seed) vs 6/10→7/10 (μ=4.3) are all mutually consistent *when tagged with their evidence set* — but README/scopus README print only the 4-seed 10/10 (H3), and REPRODUCE:104 correctly gives the 8-seed 9/10. No doc claims 10/10 on 8 seeds. PASS on integrity, FAIL on currency. |
| **Metric** | YES | Linear QoE (Yin μ=R_max primary, μ=4.3 sensitivity) in every active paper doc; v9-survival appears only as (a) internal validator objective, (b) historical AUDIT_REPORT (bannered), (c) the 2026-07-03 reconciliation addendum — all correctly framed. **Except M2**: `_superseded/README.md` wrongly says the twins use v9-survival. |
| **Rebuffering/stall headline** | QUALIFIED | −97.6%/−92.3% (4-seed docs) vs −95.3%/−89.9% (8-seed docs) — consistent per evidence set; same currency problem as win counts. V2_CHANGELOG internal 3.8 vs 3.75 s nit (M3). |
| **Evidence locations** | YES | heldout_isolated (frozen, 161 tracked) / heldout_isolated_ext (161 tracked) / eval_ext5_merged (untracked union, L5) / paper_artifacts (30 tracked, sha-verified) — all pointers resolve; PROVENANCE cross-references check out. |
| **Reproduction path** | QUALIFIED | REPRODUCE.md is truthful and detailed (restore paper_artifacts or docker load; tree HEAD ≠ paper config) — but the advertised final check "must match exactly" fails at byte level (M1), and the doc predates v2 (M5). |
| **Supervisor comment status** | YES | 21 comments: 16 already addressed, #2 residual closed by `4be1d5c`, #8/#9-text fixed + committed `c279c28` (the response doc's "NOT committed" line was true at writing, superseded same day by the commit), #9-equations + #14 closed by v2 (OMML + fig_flowchart_v2 per V2_CHANGELOG:55-63), #7 empty (M6). No contradiction. |

**Stale/contradictory sentences, exhaustive list with locations:**
1. `README.md:8-10` — "The paper (canonical) … FINAL_20260617" (H3)
2. `README.md:13-18` — 4-seed headline block presented as *the* headline (H3)
3. `README.md:48` — "must reproduce … exactly" (M1)
4. `scopus/README.md:3-6` — "Canonical papers" = twins (H3)
5. `scopus/README.md:9-13` — 10/10 / 97.6 / 92.3 as the repo's asserted claims (H3)
6. `scopus/README.md:17-18` — "must match exactly" (M1)
7. `scopus/README.md:35-37` — submission blockers scoped to the twins (H3)
8. `scopus/final_versions/DRAFT_STATUS.md` — entire file; no v2 (H2)
9. `scopus/_superseded/README.md` §"What to use instead" — wrong metric/pipeline attribution to the twins (M2)
10. `REPRODUCE.md:3-5` — names only the twins' paper title (M5)
11. `REPRODUCE.md:104` — "paper's primary claims remain the … 4-seed protocol" (M5)
12. `backend/heldout_isolated_ext/PROVENANCE.md:17-19` — same 4-seed-primary + "Section 9 of both FINAL twins" (M5)
13. `scopus/final_versions/V2_CHANGELOG.md:37 vs 43` — 3.8 s vs 3.75 s (M3)
14. `scopus/final_versions/V2_CHANGELOG.md` §Verification — certifies the pre-fix-pass binary (M3)
15. `docs/scopus_claims.md:10-13,25,98,108,122` — old evidence dir/roster/seeds (M4)
16. `docs/runbook.md:108,209`, `docs/ml_pipeline.md:16` — old roster, unlabeled (M4, minor)
17. `_work/v2/audit_document_quality_2026-07-15.md:12` — "READY-AFTER-MINOR-FIXES" with no closure note post-37772b0 (M3)
18. `.gitignore:6` — "~20 GB on disk" (L7)

---

## SECTION 3 — QUARANTINE INTEGRITY

| Check | Result |
|---|---|
| `scopus/_superseded/` separation | **PASS** — README states DO NOT SUBMIT, names the fabricated numbers (+33.0%, +176%, p=0.0024, "QoE v10") and why; fabrication-era drafts (`final_scopus_paper.md`, `scopus_draft_paper.md`, `june6_generation/`, `docx_superseded/`, old `result_provenance` json) all inside. One defect: its "use instead" pointer is wrong about the twins' metric (**M2**) and pre-v2. |
| `_attic/` separation | **PASS** — README (2026-06-15) inventories all 15 subdirs; states nothing is read by the active pipeline. 9.2 GB, fully gitignored. |
| `archive/` separation | **PASS with nit** — six clearly-named subdirs (drafts incl. the audited PUBLICATION_DRAFT_v1/v2, handoffs, methodology_superseded, ml_debug, paper_v1 reports, scripts_superseded); only `*.md` tracked per .gitignore. Nit: no top-level README (L8). |
| Historical files inside `final_versions/` | **PASS** — `AUDIT_REPORT.md` carries an explicit "**SUPERSEDED (2026-07-08)**" banner (line 1); `ML_IMPROVEMENT_PLAN.md` has no banner but is labelled historical by DRAFT_STATUS (which itself is stale → fix with H2). Old figure dirs (`charts/`, `figs_scoped/`, `formula_imgs/`, `_formula_imgs/`) are untracked+ignored, DRAFT_STATUS labels them earlier generations. |
| Stale-number leakage into active docs | **PASS** — grep over README/REPRODUCE/scopus README/final_versions md/PROVENANCE/docs for `0.9995` → 0 hits outside historical-context docs (supervisor response describing the OLD reviewed draft; AUDIT_REPORT bannered); `nine of ten` → 0; v9-survival `37.35`-style scores → 0 in active docs; fabricated-era strings (+176%, p=0.0024, QoE v10) → only inside `_superseded/README.md` as the indictment itself. |
| Reviewer confusion risk in `final_versions/` | **FAIL → H2** — three docx, correct one distinguishable only by filename date + V2_CHANGELOG; the designated disambiguator (DRAFT_STATUS) points at the wrong two. |
| Supervisor-reviewed stale draft | PASS — `scopus/report/прим_Makohon_ABR.docx` clearly identified as the annotated **stale** 2026-06-17 draft in the response doc (but untracked, M6). |

---

## SECTION 4 — PROJECT TREE

| Check | Result |
|---|---|
| Root entry count | **19** visible entries (+ .git/.claude/.DS_Store/.gitignore/.dockerignore) — tidy; no stray scripts/logs/temp files at root (pattern scan for `*.tmp/*~/*.bak/*.orig/.#*` depth-2: **0 hits**) |
| Disk usage | _attic 9.2G · _work 8.6G (7.5G = image tar) · backend 7.1G · ml 3.4G · .venv-ml 1.3G · scopus 281M · frontend 215M · .git 511M ≈ **31 GB total** |
| `_work/` organization | Acceptable-with-notes: 54 entries; heavy items are ignored eval/model dirs. Candidates to archive/delete: `_work/synth_partial_dead` (16M, name says dead), `_work/eval_step2b_complete` (empty, L2), superseded `model_*` dirs (~14 of them, each ≤11M — keep `model_7of10_regimeaware` + `model_backup_9of10`, rest are attic candidates), `_work/submission_kit` (L6). Nothing dangerous. |
| `_work/v2/` scratch | `fix_pass/`, `split_fix/`, `figs/twin_ro/`, `omml/twin_ro/` = four unpacked docx copies (dup media PNGs) + intermediates (`_v2_stage1.docx`, `v2_fix.docx`, `audit_render.pdf`, zoom PNGs). Deliberate build provenance; tracked subset noted in L3. OK. |
| Dead symlinks | **0** |
| Huge untracked dirs | All by design (gitignored result/model/media dirs); no orphan giants outside the ignore map |
| node_modules | present in `backend/` + `backend/experiments/` (ignored, needed by validators — they ran); `frontend/` has none (static public tree — expected) |
| `.venv-ml` | intact — Python 3.11.15, numpy works (scorer ran); `ml/requirements.txt` tracked for rebuild; `.venv-makepub` (13M) also present |
| Code untouched by paper work | **PASS (verified)** — `git diff 6d2740b..HEAD -- frontend/ backend/experiments/ ml/ scripts/` = **empty** (covers the last 11 commits, i.e. the whole supervisor/extension/v2 era). Per-commit scan confirms: only docx, `_work/v2/**`, `_work/` docs, evidence JSONs, and figure generators changed. The paper campaign never touched runtime code. |
| Working docx = HEAD docx | PASS (clean status; v2 blob 2,185,035 B matches) |

---

## SECTION 5 — VALIDATORS (all executed non-Docker unless noted)

| Validator | Command | Result |
|---|---|---|
| QoE sanity | `node scripts/validate_qoe_sanity.js` | **PASS** (monotone quality/stall table, objective `qoe_0_100_v9_survival` — internal metric, correct for code sanity) |
| Frontend model contract | `node scripts/validate_frontend_model_contract.js` | **PASS** — "matches abr_lstm_v8, window=10, features=54". Note: validates the **current research model** in the tree (54 features), not the 44-feature paper model — consistent with the documented tree-vs-paper split, but don't mistake it for a paper-artifact check. |
| Feature parity JS↔Py | `node scripts/test_feature_parity.mjs` | **PASS** (max normalized diff 1.113×10⁻⁷ ≤ 1e-3) |
| Result-file schema on frozen evidence | `node scripts/validate_result_files.js backend/heldout_isolated` | **PASS** — 160/160 rows OK |
| Telemetry contract on frozen evidence | `node scripts/validate_realtime_telemetry_contract.js` | **PASS** — "realtime telemetry is research-eligible" (160 rows) |
| Scorer determinism vs committed snapshot | `score_linear_qoe.py backend/heldout_isolated` + diff | **VALUES PASS / BYTES FAIL** → finding **M1** |
| paper_artifacts integrity | `shasum -a 256 -c MANIFEST.sha256` | **PASS** — 0 mismatches |
| Not run (heavier / need env or Docker) | `scripts/run_all_tests.sh` (bundles the above + Py/JS QoE alignment; runnable native), `validate_ml_pipeline.py`, `validate_publication_evidence.js` (expects the **old** roster env vars — see M4), `check_*_gates.js`, `standard_qoe_crosscheck.py`, `docker_test_entrypoint.sh` | inventoried; `run_all_tests.sh` is the recommended one-shot |

---

## SECTION 6 — RISK REGISTER (single points of failure, with remediation)

| # | Risk | Impact | Remediation (concrete) |
|---|---|---|---|
| R1 | **No git remote** (H1) | Total loss of paper+evidence on disk failure | `git gc` → create private remote → `git push -u origin main; git push origin backup/pre-restore-20260708`. ~32 MiB. Do today. |
| R2 | **7.5G image tar only local** (H4) | Loss of the only bit-exact reproduction environment | Copy `_work/isolated_runner_image_20260623.tar` + sha256 to external drive/cloud; record location in PROVENANCE. |
| R3 | **ORCID placeholder** in v2 docx | Submission rejected — ORCID mandatory for all authors (style guide §b.4) | Register at orcid.org (~10 min); replace `[XXXX-XXXX-XXXX-XXXX]`. |
| R4 | **[Установа]/[Institution] + degree/position placeholders** | Same | Fill in both language blocks of v2. |
| R5 | **Supervisor comment #7 empty** (M6) | Unaddressed reviewer intent resurfaces at defense | Ask supervisor what #7 was meant to say (anchor: the §1 scope sentence, same as #8). |
| R6 | **Publication fee** ≈ 1925 UAH (125/page × 15 + 50 DOI) | Submission stalls | Budget; payment receipt is part of the submission pack. |
| R7 | **Ukrainian head-matter not native-proofread** | Category-Б desk edit / bad impression | Native-speaker pass over title, анотація, ключові слова (V2_CHANGELOG user-item 4). |
| R8 | **Submission pack incomplete** | Cannot submit | Author declaration, anti-plagiarism report, signed review by a Doctor of Sciences, author info sheet, receipt → OJS or heraldts@khmnu.edu.ua. |
| R9 | **Supervisor's annotated docx + annual-report docx untracked** (M6) | Loss of the official comment record / admin docs | Carve out `scopus/report/*.docx` in .gitignore or copy off-machine. |
| R10 | **Stale canonical pointers** (H2/H3) | Supervisor/reviewer reads the wrong paper & numbers | Apply the three doc edits before sharing the repo with anyone. |
| R11 | **Byte-exact repro claim fails** (M1) | Third party distrusts the evidence on first command | Fix per M1 before any external hand-off. |
| R12 | **Single human SPOF: placeholders/DOI/dates editor-assigned** | None now; do not fake — leave as placeholders until editor assigns | Already correct behavior; keep. |
| R13 | `.venv-ml`/node_modules machine-local | Minor — rebuildable (`ml/requirements.txt`, `package-lock.json` ×2 tracked) | Nothing needed beyond R1. |
| R14 | `charts_v2/` + `eval_ext5_merged/` untracked (L4/L5) | Minor — regenerable/reconstructable from tracked inputs | Optional: track charts_v2 (16 PNGs) for zero-step figure provenance. |

---

## FULL CHECK LOG (including passes)

1. git status clean — PASS. 2. no remote — CONFIRMED (H1). 3. 20-commit log coherent, pre-registration ordering verified — PASS. 4. no large stray blobs; pack 31.6 MiB — PASS; loose-object bloat — L1. 5. all 8 .gitignore carve-outs individually verified tracked — PASS. 6. paper_artifacts sha256 manifest — PASS (0 fail). 7. scorer value-determinism vs snapshot — PASS; byte-identity — FAIL (M1). 8. 20+ docs read; canonical-pointer staleness — H2/H3; metric misattribution — M2; changelog currency — M3; stale claims doc — M4; 4-seed-primary ambiguity — M5. 9. stale-number leakage greps (0.9995 / nine-of-ten / 37.35 / fabricated-era strings) into active docs — PASS (0 hits). 10. quarantine READMEs present & accurate (one defect M2) — PASS. 11. AUDIT_REPORT superseded banner — PASS. 12. root tree 19 entries, no temp/backup strays, no dead symlinks, no tracked .DS_Store — PASS. 13. `_work` inventory — 2 junk candidates (L2, synth_partial_dead), submission_kit stale (L6). 14. code-path purity over the entire supervisor/v2 era (`git diff 6d2740b..HEAD` on code dirs empty) — PASS. 15. validators: qoe_sanity, model_contract, feature_parity, result_files, telemetry_contract — all PASS. 16. .venv-ml operational (py3.11.15) — PASS. 17. node_modules present where needed — PASS. 18. supervisor 21-comment disposition internally consistent; #7 empty — M6. 19. v2 self-audits present, data audit LEGITIMATE-WITH-CAVEATS, doc audit fixes landed in 37772b0 but not annotated — M3. 20. fee/page math in V2_CHANGELOG consistent with style guide (125 UAH/page, 15 pp, +50 DOI) — PASS.
