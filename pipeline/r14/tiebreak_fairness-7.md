# Tiebreak fairness-7 (Pensieve-Puffer provenance)

Verdict: holds = true, severity = low (naming/disclosure issue; the strength claim is partly overstated).

Reproduced (commands run read-only from /home/user/fc-abr):
- pipeline/pensieve4_train.py:2 "Retrain Pensieve on Puffer TRAIN under physics v4"; :26 TRAIN, VAL = range(0, 9000), range(9000, 9500).
- abr_v2/src/abr/training/pensieve_rl.py: updates 5000, episodes_per_update 4; grep "abandon" in it returns nothing, so no A1 in training.
- pipeline/AUDIT_2026-10-20.md:101-116 (A4) lists pensieve_rl.py:81,:100 as rolled out without abandon=True; evaluation applies A1 since PREREG4.
- pipeline/puffer.py:43 SPLITS3 train = _days("2022-01-01", 14).
- pipeline/p8_runs/comparators8.json: "pensieve": "p4", rule "max pooled linear QoE on dev-select-6 positions 0..1499".
- abr/policy/pensieve.py:1 docstring says "faithful re-implementation trained IN THIS substrate"; the name "Pensieve-Puffer" is only in the reports.
- R13_DESIGN.md:20: "Pensieve-Puffer stays (the PREREG4 checkpoint trained on Puffer traces): ... the one Puffer itself deployed" -- the last clause suggests identity with Puffer's deployed Pensieve; it is not.

Re-derived dev6 (python over p8_runs/tune8*/dev6_0_1500.jsonl, 1500 windows, rows repeated across files):
- pensieve_p4: qoe 11.825, rebuffer 0.95 s, stall_count 0.577, stalled share 10.2%
- pensieve8 s0-s4 (A1-trained retrains): qoe 11.10-11.42, stalled 17.7-21.9%, stall_count 1.18-1.72
- mpc h3 mu32: qoe 12.039, stall_count 0.303, stalled 11.9%

So the A1-trained retrain was already tried (5 seeds), was worse, and the rule kept the stronger checkpoint. The residual untried arm is a v5 retrain with A1 and a larger budget.

Not reproduced: "stalls 2-4x more in every look". PARTB8_REPORT.md:648 (test9) Pensieve stall_count 0.274 vs MPC 0.131 (2.1x), rebuffer_s 0.250 vs 0.108 (2.3x), but stalled-window share 6.07% is BELOW MPC's 6.87%; on dev6 stall_count is 1.9x MPC and stalled share is below MPC. Only count/seconds metrics show 2x; the share does not. Pensieve is the worst comparator on rebuffer seconds and count, not on stalled share.

Assessment: the provenance facts hold and the label overstates (not "Puffer's Pensieve"; a 20,000-episode A2C re-implementation, v4 physics, no A1, never saw a sealed week). Most of this is already disclosed (PREREG4.md:83, AUDIT A4/A6, PARTB8_REPORT.md:88-104, pensieve.py:1). It does not bias in the ML's favor beyond what the study already tried to mitigate. Fix: reword R13_DESIGN.md:20 and the paper to "Pensieve re-implementation (A2C, trained on Puffer 2022-01 windows, physics v4)" and drop "the one Puffer itself deployed"; state the stall claim by metric. Not verified: the paper text itself (no paper file inspected for the label).
