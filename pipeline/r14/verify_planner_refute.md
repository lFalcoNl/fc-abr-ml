# Verify (refute lens): audit of "6. The planner's contribution"

All reads on /home/user/fc-abr (read only). Nothing sealed opened. Commands: grep/sed, python3 reading
p9_runs/abl9i, p9_runs/r9i, p9_runs/fb_p0_a1, realplayer11/runs/r11c_pilot.jsonl, TEST_LOOKS.jsonl, LEDGER.jsonl.

## planner-1 (holds, severity lowered medium -> low)
- Re-derived p9_runs/abl9i/dev6_0_1500.jsonl (1500 windows): TTP-MPC6+trigger qoe 12.3100, rebuffer 0.5361, stalled 1.07%;
  TTP-MPC+trigger 12.2969 / 2.00%; RobustMPC+trigger 11.3586 / 0.47%; r9i ml_s0-4 qoe 12.3190-12.3260, stalled 0.87-0.93%.
  target_r9i_vs_trig_dev6.json: 193/288. All as claimed.
- r9.py:242 `if a.cmd == "ablation":`; `grep penalized r9.py` -> none (v4); r13.py:63 has penalized (v5); specs13.py:6 "Every
  comparator plays with the player's rule A1". No trigger arm in p10_runs/comps_f0.5 (arms ttp_mpc..pensieve_puffer only),
  p11_runs/t15_rp9, p13_runs. So the gap is real.
- Counter-evidence: the repository does NOT present the ablation as r11c's. FINAL_REPORT_2026.md:103 "In PREREG9's disclosed
  ablation, ..."; PARTB8_REPORT.md:684-689 "most of PREREG9's win comes from the abandonment rule"; PREREG9.md:166-171 scopes
  the claim to the whole system and says it does not say whether comparators would match with the trigger. Residual weakness:
  FINAL_REPORT_2026.md:105 "Most of the win comes from using in-download progress" is unscoped as to r9i/v4/dev6. The
  registered PASSes are system-level, so impact is on one descriptive sentence. Low.

## planner-2 (does NOT hold, severity low)
- The registered claim and the report already say "system": FINAL_REPORT_2026.md:103 "The ML is a system: planner plus its
  own abandonment rule"; PREREG9.md:162-167 "the ML as a whole system ... What it does not cover: whether the planner alone,
  under A1, beats them". `grep -n planner FINAL_REPORT_2026.md` -> lines 13 and 103-106 only; none credits the planner with
  the win. The proposed "fix" wording is already in the repository, and the "test" (no sentence attributes win to planner)
  already passes.
- The evidence is selectively stated. (a) "TTP-MPC given the ML's rule ties every stall metric" is true only for TTP-MPC6.
  Against TTP-MPC+trigger the same target json (mean unit) is a full PASS for the ML: qoe +0.0260 p 0.0005, rebuffer +0.0077
  p 0.029, stall_count +0.0108 p 0.0004, longest +0.0081 p 0.0012, stalled +0.0109 p 0.0001 (stalled 2.00% vs 0.9%).
  (b) fb_p0_a1/screen_dev6.json (planner alone under A1, 31/48): vs ttp_mpc QoE -0.0012 p 0.564 BUT rebuffer +0.0399 p 0.0012,
  stall_count +0.052 p 0.0001, longest +0.030 p 0.0084, stalled +0.032 p 0.0001 all PASS. So the planner alone does reduce
  stalls vs TTP-MPC; "planner share of stalls ~0" is not supported (it ties only the stall-tuned TTP-MPC6, which left the
  pool in R13, specs13.py:5-6). (c) The 20-window smoke test has 1 stalled window; its Shapley shares (0.01, 0.00)
  are noise (planner_ablation_smoke.out:358-371) and cannot be cited as evidence.
  (d) The auditor's own v5 numbers (ML +0.06/+0.07 QoE over TTP-MPC under A1) contradict "the planner's value is not
  losing QoE".
- PREREG8C/8D FAIL (TEST_LOOKS.jsonl:21,23: 165/192, 133/137) verified, but those are final8c, a different candidate.

## planner-3 (holds as a statement of fact, severity low)
- control.py:58-65 `_spec` accepts pool names or "<cand>:ml_s<k>"; control.py:74-79 `make_abandon` returns None unless
  "abandon" in spec; pilot13.py flags (--ml, --ml2, --slots) offer no trigger/A1 variants; policy._hist needed
  (abandon9.py:223, abandon10.py:31). player.html:148 generic. So no browser ablation can run today.
- r11c_pilot.jsonl re-derived (293 windows): real qoe 11.058 rebuffer 0.127 stalled 3.41% abandons 1.031; sim 11.845 / 0.085 /
  1.71% / 0.471. r10b_extra.indices.json 160 entries. LEDGER:387,389,391 quotes as claimed.
- But this is an unperformed optional experiment plus a specification, not a defect; the brief only asked to design/run a
  small pilot. No registered claim depends on it. Low.

## planner-4 (holds, low)
- AUDIT_PROMPT_R14.md:24 names p10_models/abandon10_s*.pt. r10.py:112-113 gives abandon9c for net_tag "c"; r11.py:68 passes
  "c". Ran cand13.specs('r11c') from abr_v2 -> all five abandon_net = pipeline/p9_models/abandon9c_s{k}.pt. grep abandon10_s in
  R13.lock/RP10.lock -> no hits. Brief error only; no code or lock affected.

## planner-5 (holds, low)
- LEDGER.jsonl:385 file "pipeline/p13_runs/rp9/score_r11c.json (local)", :387 "realplayer13/runs/r11c_pool.jsonl (local)".
  `git ls-files pipeline/p13_runs` -> draw_r13.json, rp13_ops, s13_dry, sealed_confirm13, sealed_test13; ls p13_runs shows no rp9;
  realplayer13/runs absent. Disclosed by the "(local)" tag, and regenerable (pipeline/r13_runs/dev_rp9.sh runs r13.py play rp9).
  Development data, not a registered result. Low.
