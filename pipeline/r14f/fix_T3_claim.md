# Fix T3: claim14 and the comparator/metric helpers (all constants DRAFT, DRAFT stays True, nothing frozen)

## Changed files
- pipeline/claim14.py (rewritten around the old one; claim13.py/common.py untouched)
- pipeline/prereg14_check.py (claim constants, AnnAssign support, no hard-coded scratch path)
- pipeline/test_claim14.py (new, 19 tests)
- pipeline/from_findings14.py (only: TTP_MPC_LABEL, CONSERVATIVE_LABELS, CONS_ROSTER, P1203_SECONDARY, conservative_consistent,
  comparator_specs14, worst_played, tipping_k, inserted before FAMILIES; failure_row left to T2, no longer used by claim14)

## What claim14 now does
- comparators() / COMPARATORS: R13's six + ttp_mpc + cons_robustmpc_h8, cons_mpc_h8, cons_bola_bt12 (10); EXTRA_COMPARATORS lists the four.
  from_findings14.comparator_specs14() builds the ten specs. Harness COMPARATORS must equal claim14.COMPARATORS (T2).
- Primary tests: 9 per comparator (qoe_lin, 5 stall metrics superiority; startup_s, bitrate_mbps, ssim_db NI). PRIMARY_P1203 = None;
  alternatives 'sup' or ('ni', margin); 'r13' = parity mode (tests only). p1203, p1203_14, p1203_1080 are SECONDARY (CI, no pass/fail);
  final() reports them under both seeds in secondary_by_seed. Secondary metrics absent from the rows are skipped.
- NI_STALL = {rebuffer_s 0.02, rebuffer_ratio 0.0001, stall_count 0.01, longest_stall_s 0.02, stalled 0.005}: non-inferiority against
  the three cons_* comparators only; superiority elsewhere; QoE superiority everywhere. Docstring discloses they were set after D1.
- final(rows, seed, expected=RP_WINDOWS, failed=(), comparators, lost_machines=(), p1203) returns passed/of, sup_passed/sup_of,
  ni_passed/ni_of, decision, ci_level 0.95, excluded list, failure_table (per slot: windows, tries, classes; sunk_by), lost_machines.
  `failed` items are indices or rows {"i","name","tries"} (gate_r14 passes failed positionally as 4th arg: compatible; the old keyword
  `excluded=` is gone). expected must equal RP_WINDOWS unless lost_machines is given (then the rule's n).
- MAX_EXCLUDED = 30; MIN_ANALYSED = 4800; MACHINES = 50; LOST_MACHINE_RULE text; exclude_lost_machines(lost) (whole machines only, seed
  balance checked, n >= 4800).
- Sensitivity: impute_ml_worst (ML worst PLAYED value per metric, comparators at played mean), tipping_point (bisection: smallest k of
  such windows that flips each passing test, None if it survives max_k=MAX_EXCLUDED), final_sensitivity = imputed analysis + tipping point.
- Every test also carries p_signflip (cluster sign-flip randomisation, same clusters/seed, B=10000) next to the bootstrap p; not decisive.
- power_table(dev_score, set_name, arms, ns=(4900,6000,12000)): plug-in power, markdown in ["md"] to paste into the PREREG.
- Seeds 14050/14051, alpha 0.05, bootstrap = locked common.clustered_bootstrap B=10000.

## prereg14_check
New required section-8 keys, compared with the code: pool, primary_p1203 (none | sup | ni:<margin>), max_excluded, min_analysed,
ni_stall_<metric> x5. The real PREREG_R14.md has none of them yet (9 "no constant" lines) -> PATCH FOR THE PREREG WRITER (T4), paste into
the PREREG_CONSTANTS block after `candidate = ...`:
```
pool = fugu,bba,mpc,robustmpc,bola,pensieve_puffer,ttp_mpc,cons_robustmpc_h8,cons_mpc_h8,cons_bola_bt12
primary_p1203 = none
max_excluded = 30
min_analysed = 4800
ni_stall_rebuffer_s = 0.02
ni_stall_rebuffer_ratio = 0.0001
ni_stall_stall_count = 0.01
ni_stall_longest_stall_s = 0.02
ni_stall_stalled = 0.005
```
Verified on a scratch copy with the block added: no claim-constant problem; changing max_excluded to 25 gives
"constant max_excluded: PREREG says '25', code says '30'".

## Commands and output (run from /home/user/fc-abr-ml/pipeline)
- `python3 -m pytest test_claim14.py -q` -> `19 passed in 5.35s`
- `python3 claim14.py --self-test` -> 17 "ok" lines ending `claim14 self-test OK`
- `python3 prereg14_check.py --self-test` -> 14 "ok" lines ending `prereg14_check self-test OK`
  (info: 9 claim constants not yet in PREREG section 8; 25 open-marker lines)
- `python3 prereg14_check.py PREREG_R14.md` -> lists the open [[Dn]] markers and the 9 missing claim constants; exit 1 (expected in DRAFT)
- Before-state: test_claim14.py against the original claim14.py fails at collection:
  `ImportError: cannot import name 'CONS_COMPARATORS' from 'claim14'` (copy under the scratchpad r14f/T3/before).
- Locks before and after: `RP10.lock OK`, `S11.lock OK`, `R13.lock OK`.

## Open
- ruff is not installed, so no lint run.
- Margins/limits are DRAFT; the owner must fix them before the draw. Margin NI_STALL, MAX_EXCLUDED, MIN_ANALYSED are post-D1.
- T1/gate: gate must set the lost-machine deadline, call final(..., lost_machines=...) with expected = exclude_lost_machines(lost)["n"],
  and pass failed rows with their tries; the old `excluded=` keyword no longer exists. T2: failure_row is no longer used by claim14.
- Browser rows need p1203_14 / p1203_1080 in both ML and comparator slots to appear in the secondary report.
