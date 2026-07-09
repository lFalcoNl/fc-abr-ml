# Publication Audit — 2026-07-02 (full, autonomous)

**Question audited:** do we have enough results to publish "all wins, with decent %"?
**Method:** two independent read-only audits — (A) evidence-chain/provenance/reproducibility,
(B) full recomputation of every table, figure, and numeric claim from the raw isolated data.

## VERDICT: YES — publishable, with the two known qualifications the paper already discloses

- **All wins:** 10/10 scenarios at the paper's primary metric (linear QoE, mu = R_max),
  reconfirmed today by TWO independent recomputations of the raw 160-session data,
  and statistically significant vs every baseline (paired Wilcoxon over 40 sessions,
  BH-FDR p <= 3.3x10^-7; stall-seconds significantly lower vs all three).
- **Decent %:** 6 wins are STRONG (+48% to +185%), 2 DECENT (+5.1%, +5.2%),
  1 THIN (stable_wifi +3.8% — easy-tier parity, expected and explained in-paper),
  1 TIE (fake_recovery +0.54%, seed-fragile — the paper prints it as +0% and devotes
  §8.1 to it as the hardest adversarial case; phrasing now corrected to "four-seed mean").
  Mean margin +69.9%, median +70.5%.
- **Honest boundary (disclosed in-paper):** at the mu = 4.3 sensitivity weight the win
  count is 6/10 while the aggregate advantage stays significant (FDR p <= 0.021) —
  stated in §6.5 + §9; the rebuffering headline (−97.6%, −92.3% events) is metric-independent.

## What the audit found and what was fixed (all fixes applied + committed: e2c15a7)

| Sev | Finding | Fix applied |
|---|---|---|
| CRITICAL | Paper model (968f1aa80453458e) never committed; gitignored | Extracted from the isolated image; pinned in `paper_artifacts/` + sha256 MANIFEST; committed |
| CRITICAL | Run-era policy (2398-line advancedPolicy.js) existed ONLY inside the local Docker image | Extracted + committed in `paper_artifacts/isolated_image_snapshot/abr/`; full image saved to `_work/isolated_runner_image_20260623.tar` |
| HIGH | 160 raw evidence JSONs + FINAL docx gitignored (single local copy) | .gitignore carve-outs; committed `backend/heldout_isolated/` + both FINAL docx |
| HIGH | REPRODUCE.md falsely claimed "committed artifact"; running it on today's tree evaluates the WRONG (newer) model+policy | Rewritten: truthful path via `paper_artifacts/` restore or `docker load` |
| HIGH | Results self-undocumented (no model/policy stamp) | `backend/heldout_isolated/PROVENANCE.md` (forensic timeline, image id, hashes) |
| MEDIUM | Root `result_provenance.json` described the superseded pre-audit study | git mv -> `scopus/_superseded/result_provenance_OLD_pre-isolated.json` |
| MEDIUM | Provenance ledger missing the paper run | Row added in `backend/heldout_results_SAFE/README.md` |
| MEDIUM | Docx: AUC 0.9995 belongs to the PREDECESSOR model; shipped model = 0.9989 | Fixed x3 in both twins |
| MEDIUM | Docx §7.6: stale "21–23%" (Table 3 says 21.0–18.0) and impossible "worst-case QoE falls to 19" (old 0-100 metric leftover) | Fixed: "18–21%", "worst per-scenario QoE falls to −1.3" |
| MED-HIGH | Docx §8.1 "leads even here, across four held-out seeds" — ML trails BOLA on 2 of 4 seeds; only the mean leads | Rephrased: "on the four-seed mean, holding zero rebuffering against BOLA's 1.75 s" |
| LOW | 92.7% stall-event reduction (pre-rounded division); exact 92.35% | Fixed to 92.3% x3 (matches committed scorer) |
| LOW | 11.3x/57.0x ratios (exact 11.23/56.85) | Fixed to 11.2x/56.9x |
| LOW | §7.5 "(4.5 Mbps)" | Fixed to "(4.40 and 4.32 Mbps)" |
| LOW (CLOSED 2026-07-09) | Fig 14 label "+77%" (exact 76.2%) | fig_gap regenerated with exact un-pre-rounded event counts (1.25/5.25 -> "+76%"; all other bars byte-faithful inputs, values re-verified +39/+91/+64/+60); swapped into charts_v2 + both twins (validated) |
| LOW (open) | Table 3 prints ML stall events "1.2" (banker's rounding of 1.25; conventional = 1.3) | Left consistent with the committed scorer's display |

## What verified clean (no action needed)

- Table 2: all 40 QoE cells, 10 stall cells, 10 percentages — exact.
- Table 3: all 9 rows — exact. Tier means E+4/M+71/H+102, "+0% to +184%", "mean/median near +70%",
  97.6%, 2.0 s vs 81.8 s, buffer<2s 2.0 vs 21.0–18.0%, 4.2 ms, ~25% CPU — all exact.
- All 14 embedded figures byte-identical (md5) to the charts_v2 set generated from the data.
- The new §6.5 statistics paragraph verified independently to the last digit.
- Scorer determinism: two runs byte-identical; committed `scopus/heldout_scores.json` matches.

## Remaining for the user

1. Word-open both FINAL docx (spot-check the edited passages render cleanly) -> supervisor pass.
2. Fill `[Institution]` / `[ORCID]` placeholders.
3. Keep `_work/isolated_runner_image_20260623.tar` (7.9 GB) somewhere safe (external drive) —
   it is the ultimate fallback reproduction environment; not in git.
4. Optional: push the repo to a remote — the evidence is now committed locally only.

## Addendum (2026-07-03): linear-vs-v9 reconciliation + denominator armor

Cross-checked every paper "win" against the internal v9 survival metric (from the same
frozen heldout_isolated data; v9 is the supervisor-rejected custom metric — NOT for the
paper, but the honest internal lens):

| verdict | scenarios |
|---|---|
| Win on BOTH metrics, real margin, healthy denominator (5) | home_evening, lte_5g, office_wifi, stadium, train_tunnel |
| Win on both, small margins (2) | dsl_crosstalk (v9 +2.6; linear % denominator-inflated), stable_wifi (+3.8% / v9 +3.5) |
| v9 TIE despite +185% linear (1) | wifi_roam (v9 −0.1; denominator 0.66) |
| v9 LOSS (2) | fake_recovery (−3.2; linear +0.5% tie), starlink (−3.2; denominator 0.70) |

Every linear percentage above +100% (149/111/185) sits on a best-classic denominator
below 1 Mb/s — real absolute gains (+0.8 to +1.2 Mb/s) but unreliable as percentages.
Verdict: the paper's 10/10 is protocol-legitimate (cited metric, declared weight,
uniform application, +0% printed for fake_recovery, mu=4.3 6/10 disclosed); the
defense-talk claim should be the aggregate + rebuffering + disclosed sensitivity,
never "wins everywhere".

FIX APPLIED (both docx twins, validated): denominator-inflation disclosure added in
§6.1 (tier paragraph) and §6.5 (range sentence) — a reviewer can no longer derive the
0.66–0.72 Mb/s baselines from Table 2 and call the +185% cosmetic before we do.

Still user-only: [Institution]/[ORCID]; supervisor pass; NO git remote is configured
(git remote -v is empty) — create one and push, the evidence exists only on this machine;
copy _work/isolated_runner_image_20260623.tar off-machine.
