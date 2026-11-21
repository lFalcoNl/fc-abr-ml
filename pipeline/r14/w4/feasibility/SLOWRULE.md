# Slow rule and 50/50 power (DECISIONS 02:35Z), burned data only, W4b

Rule fixed (`draw14.SLOW_RULE`): on the first 100 s (the K = 50 horizon) of a window's per-second capacity series,
**slow iff min 8-s moving mean < 1500 kb/s or median < 6000 kb/s** (the owner's proposal, rule A).

Why A (`slowrule.py`, rp9 = 2024-07 burned, 3000 windows; W3 dev-train rows, k3 candidate, ML = seed i mod 5):

| rule | rp9 slow share | hash-order quarters | dev rows slow / normal | perfect-ML-rebuffer joint N (9 tests) |
|---|---|---|---|---|
| A m8<1500 or med<6000 | 0.0467 (95% CI ~0.039-0.054) | 0.048 0.056 0.045 0.037 | 158 / 142 | 1000 |
| B med<6000 | 0.0427 | 0.044 0.053 0.040 0.033 | 158 / 142 | 1000 |
| C m8<1500 | 0.0227 | 0.017 0.027 0.020 0.027 | 17 / 169 | none (too few slow dev rows) |
| D m8<3000 or med<6000 | 0.0587 | 0.060 0.064 0.063 0.048 | 162 / 138 | 1000 |
| E m8<1000 or med<4000 | 0.0343 | 0.033 0.036 0.035 0.033 | 115 / 154 | 500 |

A = B on the dev rows. A also catches short outages (deep 8-s dips) in otherwise fast windows, which is where stalls
start. It is simple and stable across quarters, and it is the stated proposal. D and E change nothing material.

Power on the 50/50 mix (power14 stratified, joint, Holm, 2000 sims, rule A):
- **Perfect-ML bound** (ML never stalls; rebuffer advantage = the comparator's own rebuffer ratio): every rebuffer test
  has power 1.00 at 6000, and the 9 computable tests reach joint >= 0.9 at **N = 1000**.
- **Actual k3:** joint 0.00 at 2000/4000/6000. Rebuffer vs BOLA and RobustMPC: ML worse (power 0); vs ThroughputRule 0.15.
- **12-test joint:** 0.00 even with the perfect-ML rebuffer bound, because Fugu VMAF has power 0. Fugu here is a proxy
  (W3 released_l14 Fugu, a different simulator, 100-segment metrics; no simulator Fugu rows exist yet), where Fugu's
  VMAF beats k3. The other 11 tests are at 1.00 in that bound.

So enrichment makes the rebuffer tests powerable at N <= 1000-1500; what blocks the joint is the candidate (rebuffer vs
BOLA/RobustMPC, VMAF vs Fugu), not N. The final N comes from power14 on the stage-B / confirm browser rows of the passing
candidate (`--mix slow=0.5,normal=0.5`).
