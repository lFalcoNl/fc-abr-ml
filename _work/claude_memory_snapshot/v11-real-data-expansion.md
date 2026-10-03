---
name: v11-real-data-expansion
description: Oct 3 2026 staged (not trained) expanded real split: full Norway + Irish 5G; eval frozen; feasibility read = low odds of beating Pensieve
metadata:
  type: project
---
Oct 3 2026: more-real-data path STAGED, no retrain (commits b504d98, 69ac21c, 6c806db).
- Added: 71 new Norway HSDPA logs (Simula, citation-only terms, not redistributed) + 21 UCC Irish 5G file-download sessions (GPL-3.0; streaming sessions excluded as app-limited). Belgium was already complete (byte-identical zip). Lumos5G = user-only (IEEE DataPort login). FCC MBA rejected (hourly per-test averages, not a time series; fcc.gov blocks scripts).
- Switch ABR_REAL_SPLIT=expanded (controller drivers + baselines with BASELINE_CONTROLLER_SPLIT=1): 420 train / 77 val real windows (was 90/16). Eval 43 windows frozen in abr_v2/evidence/data_v11/eval_manifest.json, pinned by tests/unit/test_real_split_v11.py.
- Feasibility (abr_v2/FEASIBILITY_V11.md): more data lifts fade AUC only UP TO the throughput-level baseline at per-second scale; 5G blips hurt the per-second label. One fragile lead: segment-scale healthy collapses at K=3, AUC 0.966 vs 0.855 (9 events, 3 recordings). Odds of beating Pensieve: low to moderate; of +10%: low.
**Why:** user asked for prep only while deciding v11 vs locking result.
**How to apply:** before any v11 launch, commit V11_SELECTION_RULE.md; train stall signal on segment-scale labels; retrain baselines on same split. See [[win-10pct-before-publishing]], [[v8-heldout-verdict-corrected-metric]].
