# Tiebreak rp13risk-3 (RobustMPC stall-count/share margins, "~1 in 5 chance of failing")

Verdict: DOES NOT HOLD as stated (holds=false), severity low. The numbers reproduce; the erosion/mechanism/fix and the 0.80 do not.
Only look.json files, committed .out/.json/.py of r14, PREREG md and code were read; no sealed rows opened.

## What reproduces (python3 -I on the committed look files)
- test13 seed_13050 robustmpc stall_count mean: diff 0.0126, CI [0.0040,0.0213], p 0.0030; s3 0.0093 p 0.0313 (CI crosses 0); stalled 0.0137.
- confirm13 stall_count 0.0212, stalled 0.0172.
- RP10 look2 real stall_count 0.0090 CI [0.0020,0.0160] p 0.0006 (sim_not_registered 0.0125); RP9 look3 real 0.0080 p 0.0003.
- rp13risk_gap_v5.json robustmpc|stall_count: browser 0.0080, v5_unit 0.0097, shift -0.0017, se_shift 0.0028 (z -0.6).
- rp13risk_risk.out: robustmpc stall_count mu_proj 0.0100, SE6000 0.0024, tau 0.0060, P_nov 0.995, P 0.807.
So both verifiers are right on the arithmetic; the dispute is interpretation.

## Where the finding is wrong or overstated
1. "Erosion": RP9 shift -0.0017 with se 0.0028 is z=-0.6 (rp13risk_gap_v5.out). RP10's -0.0035 is browser minus the harness's v4 column
   (audit_rp13risk.md:122), which the audit's own item 5.6 calls the wrong physics. Not evidence of an erosion.
2. Mechanism "ML stalled share grows 2.4-3.1x vs RobustMPC 1.4-1.7x": v4 ratios. Against v5 (rp13risk_gap_v5.out): ML stalled real 0.0090 / v5 unit
   0.0083 = 1.08; RobustMPC 0.0177/0.0177 = 1.00. The proposed fix target ("not grow 2.4-3.1x") is mis-aimed; the test ("within 1.3x") is already met on
   the one week measured. The audit's own multiplicative model gives browser margin 0.011-0.012, z 4.6-5.1 (audit_rp13risk.md:134-137) and says the
   thinness is "mainly because of the week, not the browser" - which contradicts the 0.80 headline.
3. The 0.80 is driven by tau=0.006 = SD of three week values (0.0126, 0.0212, 0.0097) that carry sampling SEs of about 0.0044/0.0049/0.0030
   (from CI widths). Inverse-variance Q = 4.0 on 2 df (p ~0.13); DerSimonian-Laird tau = 0.004 (3 weeks). tau 0.006 therefore double counts sampling noise.
4. Same-candidate direct browser evidence exists: RP10 used r11c (PREREG_RP10.md:1) and got 0.0090 on 4000 windows (SE ~0.0029); the finding builds mu
   from the simulator instead. (RP10 is upward biased by early stopping per the statistics audit, so I do not lean on it.)

## My re-derivation of P(pass) (pass iff margin > 1.645*SE6000 = 0.0039; SE6000 0.0024; script in this session's python3 -I heredoc)
Predictive SD = sqrt(0.0024^2 + se_shift^2 + tau^2 + SE(mu)^2), shift -0.0026+-0.0028 (the audit's own):
- test13 alone as mu (0.0126, SE 0.0044), tau 0: 0.854; tau 0.004: 0.806; tau 0.006: 0.767.
- pooled 3 weeks mu 0.0128 (SE 0.0022), tau 0: 0.926; tau 0.004: 0.855; tau 0.006: 0.801.
- pooled 2 sim weeks 0.0164, tau 0.004: 0.94.
- stress shift -0.005 (2x the audit's): 0.70-0.88 depending on tau/mu.
- Direct browser (RP10 0.0090 +-0.0029, minus 0.001 for early-stop bias, tau 0.004): about 0.80; without the bias haircut 0.82-0.91.
Central estimate about 0.85-0.90 (risk about 10-15%); defensible range 0.70-0.95. The headline "0.80 / one in five" sits at the pessimistic end,
and 0.65 (weakest seed as truth) double counts seed noise because RP13 mixes the five seeds across windows (PREREG_RP10/R13 seed i mod 5).

## Residual true part
Stall count/share vs RobustMPC is still the thinnest stall family (RP9 p 0.0003, RP10 p 0.0006 look2, test13 s3 p 0.031) and a 10-15% risk of one
failing registered test is real, but it is a disclosed-range risk estimate, not a defect, and no RP13 action exists. More windows (9000: SE 0.0020)
is a valid but generic R14 lever. Severity low; not "high".

Not verified: no browser data for RP13 exist; per-week SEs of RP9-v5 (0.0030) is my approximation from the browser SE 0.0022 and shift se 0.0028.
