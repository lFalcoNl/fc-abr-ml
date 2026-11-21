# Highlights (Elsevier/Scopus style)

Five bullet points, each ≤ 85 characters including spaces (Elsevier limit).
All figures verified against the canonical docx and the 2026-07-02 audit.

1. Wins 10/10 scenarios on cited linear QoE, Wilcoxon BH-FDR p<=3.3e-7 vs all three
2. Cross-layer congestion precursor and calibrated stall-risk head (AUC 0.9989)
3. Rebuffering cut 97.6% (2.0 s vs 81.8 s classical mean); stall events down 92.3%
4. Fully causal in-browser ONNX inference at 4.2 ms per decision, client-side only
5. Reproducible: isolated Docker eval, pinned ONNX model, deterministic QoE scorer

Character counts (verified): (1) 80, (2) 76, (3) 79, (4) 79, (5) 79 — all within the 85-char limit.

---

## Alternates (swap in if a venue prefers different emphasis)

- Mean QoE 4.2 vs 2.3/3.0/3.0 for EWMA, RobustMPC and BOLA production baselines  (77)
- Anticipates capacity cliffs from telemetry precursors instead of reacting late  (78)
- Buffer under 2 s only 2.0% of time vs 18-21% for predictive baselines  (69)
- Sensitivity disclosed: 6/10 wins at mu=4.3, aggregate still significant p<=0.021  (80)

## Usage notes

- Elsevier venues (Computer Networks, JNCA, Signal Processing: Image Communication)
  require 3–5 highlights, ≤85 chars each, submitted as a separate file — use the five above.
- IEEE venues do not use highlights; ACM TOMM does not either. Springer MTAP does not
  require them. Keep this file for the Elsevier submissions only.
- If the venue's form rejects "<=" or unicode, spell out: "p up to 3.3e-7 (FDR-corrected)".
