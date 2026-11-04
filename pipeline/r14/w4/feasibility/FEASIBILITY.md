# R14 power feasibility from W3 dev-train rows (rounds 1-3), W4b

Input: branch claude/r14-w3 @ origin, pipeline/r14/w3/round{1,2,3}/runs (K=50 metrics `m50`), selected candidates
g8 / h2 / k3, ML row of window i = seed i mod 5; comparators from round1/runs (dashjs_throughput, dashjs_bola,
robustmpc_vq). No Fugu arm in these rows, so only 9 of the 12 tests are computable (Fugu tests: n/a). One window per
cluster (even rp9/RP13 positions). Per-test power: normal approximation, one-sided, at alpha/12 (Bonferroni = the
Holm first step, conservative) and at 0.05. Joint: power14.Pop simulation, Holm over the 9, 2000 sims.
The perfect-ML bound for rebuffer ratio uses ML advantage = the comparator's own rebuffer ratio.

The dev-train sample is stratified: 159 of 300 windows have median capacity < 6 Mb/s (only 9 of the 150 'all'
stratum; 4.2% of rp9). Pooled-300 numbers therefore over-state the rebuffer signal. `mix.py` reweights to a hard-link
share of 4.2% (rp9-like) and 10%.

Result (k3, 4.2% hard share): QoE and VMAF tests powered at N <= 400; all 3 rebuffer tests unpowerable (k3 is worse
than BOLA and RobustMPC); even a never-stalling ML reaches only 0.33-0.40 power at N=6000, alpha/12 (N90 16k-19k).
At 10% hard share the perfect-ML bound is 0.78-0.85 at 6000 (N90 6.8k-8.0k). Joint power of the 9: 0.00 at 2000/4000/6000
for every candidate and mixture (best: h2 at 10% hard, 0.17 at 6000). Run: `python3 feas.py W3DIR feas.json`, `python3 mix.py W3DIR mix.json`.
