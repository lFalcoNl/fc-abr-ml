# Verification (lens: reproduce) of audit "6. The planner's contribution"

All commands read-only on /home/user/fc-abr; scratch copy of the smoke rows in
/tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/verify_planner/.

## planner-1 HOLDS (medium)
- LEDGER.jsonl:336 quoted text reproduced (seed 0 trigger, 0.24, fallback 5, dev6 1500 windows, r9.py ablation).
- r9.py:242 `if a.cmd == "ablation":` present; r9._one (r9.py:~140-152) has no `penalized`; r10.py:76 "r9.play under physics v5" is the separate v5 path; r13.py:63 uses penalized. specs13.py:6 "Every comparator plays with the player's rule A1" present.
- `ls pipeline/p10_runs p11_runs p13_runs`: no ablation directory; only p9_runs/abl9i (and grep of *.py for Tracked/_trig: only r9.py, r11_trigeval.py).
- Recomputed means from p9_runs/abl9i/dev6_0_1500.jsonl (1500 rows): ttp_mpc6_trig qoe 12.3100, rebuffer 0.5361, stalled 1.07%; ttp_mpc_trig 12.2969/2.00%; mpc 12.0262/2.67%; robustmpc 11.3586/0.47%; bola 11.4695/0.53%; pensieve 11.8703/2.40%. r9i seeds (p9_runs/r9i/dev6): qoe 12.319-12.326, stalled 0.87-0.93%. All match LEDGER:337.
- target_r9i_vs_trig_dev6.json: summed pass flags = 193/288. vs ttp_mpc6_trig (mean unit): qoe_lin +0.0128 p 0.0325, rebuffer_s +0.0007 p 0.332, stalled +0.0016 p 0.155 (all as claimed).
- FINAL_REPORT_2026.md:101-106 attributes "most of the win" to in-download progress/abandonment (the ablation is the only cited evidence). Not verified: that the share under v5/r11c/P.1203/SSIM is different (no data exists, which is the finding).

## planner-2 HOLDS (medium)
- p9_runs/fb_p0_a1/screen_dev6.json: passed 31 of 48; ttp_mpc qoe_lin diff -0.00118 p 0.564 (also ttp_mpc6 +0.0071 p 0.108). LEDGER:286 "(A1: 31 of 4..." consistent.
- TEST_LOOKS.jsonl:21 PREREG8C confirm8 165/192 PASS false; :23 PREREG8D test8 133/137 PASS false. PREREG9.md:168 quote present.
- Smoke rows (pipeline/r14/planner_runs_dry/rp9, 20 windows, 22 arms) re-scored with `planner_ablation.py score --dry --arms all --out <scratch>`: planner_a1 - ttpmpc_a1 QoE -0.0081 [-0.0353,+0.0118] p 0.731; full_ml - ttpmpc_trig QoE +0.0122 [-0.0257,+0.0580] p 0.293; stall metrics 0.0000 for both. Independent numpy means of the 5-seed averages: same (-0.0081, +0.0122, ml-ttpA1 +0.171). Shapley shares: QoE (0.0122-0.0081)/2/0.171 = 0.012; P.1203 (0.0035-0.0048)/2/0.0184 = -0.035. Matches 0.01 / 0.00 / -0.03.
- Small discrepancy: the auditor says 13 windows without abandonment; I count 15 windows where abandons==0 in all 22 arms, and 14 of 20 windows have identical rows in all 22 arms (window 300 differs without abandons). Magnitude unchanged; the qualitative claim (identical rows when nobody abandons) holds.
- Caveat: smoke test is 20 windows, so the "planner adds nothing" conclusion rests mainly on dev6 v4 evidence; the finding labels it descriptive.

## planner-3 HOLDS (medium)
- realplayer13/control.py:58-65 `_spec` (pool names or "<candidate>:ml_s<k>" via cand13.specs), :74 `def make_abandon`, :78-79 `if "abandon" not in spec: return None`. cand13 bases: p13_specs only cand_r13a.json with "base": "r11c". player.html:148 `d.rule === "ml" ? ...`.
- policy._hist needed: eval/abandon9.py:223 `h = policy._hist`, abandon10.py:31; abandon_rt.Learned/Learned11 call session_context(self.policy); r9.Tracked (r9.py:80-98) provides _hist for comparators. rcabr9.py:114 `self._hist = History()`.
- LEDGER.jsonl:387 "ML 0 stalls", :389 "ML no stalls", :391 "no stalls for either ML" present.
- realplayer11/runs/r11c_pilot.jsonl: 293 rows; real stalled 3.41%, abandons 1.031/window; sim stalled 1.71%, 0.471 (claimed 3.4% / 1.03 vs 1.7% / 0.47). r10b_extra.indices.json: 160 entries. r11c_pilot.log:881 "293 windows, 7696 s this run".
- The proposed 241-window/10.5 h plan is a design; not reproducible, judgement.

## planner-4 HOLDS (low)
- AUDIT_PROMPT_R14.md:24 "the triggers `pipeline/p10_models/abandon10_s*.pt`" (wrong). r11.py ml_specs -> r10.ml_specs(..., "c") ; r10.py:112-113 maps net_tag "10" to p10_models/abandon10_s, else p9_models/abandon9{tag}_s. Ran `cand13.specs('r11c')` from abr_v2: all five ml_s{k} abandon_net = pipeline/p9_models/abandon9c_s{k}.pt. R13.lock:107-111 and RP10.lock:107-111 hash abandon9c_s0..4.pt (abandon10 files exist in p10_models/ but are not in the candidate; LEDGER:351 r10c uses abandon10, PARTB8_REPORT.md:752 r10c = r10b + v5-trained trigger). Note: the claim "r10c rejected" rests on PARTB8:752 table (285/288 vs r10b?) - taken from the report, not independently judged.

## planner-5 HOLDS (low)
- LEDGER.jsonl:385 file "pipeline/p13_runs/rp9/score_r11c.json (local)", :387 "realplayer13/runs/r11c_pool.jsonl (local)". `git ls-files pipeline/p13_runs` -> draw_r13.json, rp13_ops, s13_dry, sealed_confirm13, sealed_test13 only (plus untracked sealed_rp13 on disk, not opened). pipeline/p13_runs/rp9 and realplayer13/runs do not exist; `find / -name score_r11c.json -o -name r11c_pool.jsonl` found nothing.
