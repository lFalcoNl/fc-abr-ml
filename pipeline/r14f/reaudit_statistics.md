# R14 re-audit: statistics (statistics-1..8 plus new findings)

Date: 2026-11-03. Branch `claude/r14-fable`. Reviewer: independent re-audit (area: statistics).
Only open data and committed test summaries were read: code, `TEST_LOOKS.jsonl`, `LEDGER.jsonl`, `p11_runs/sealed_rp10/look{1,2}.json`,
`p13_runs/sealed_test13/look.json`, `r14/results_from_findings/full/score.txt` (D1, rp9 simulator), the names column of
`datasets/puffer/windows6_rp9.npz`. No row of any registered look was opened (that includes `p9_runs/sealed_rp9/rows_look3.jsonl`, which
the Opus audit used; I did not open it). Nothing was edited except this note. Scratch: none needed beyond inline commands.

Commands run (all short; outputs quoted in the findings):
- `sed -n 495,625p pipeline/AUDIT_R14.md`; `cat -n pipeline/r14/claim14.py`; `sed -n 225,250p pipeline/common.py`
- `sed -n 365,510p pipeline/r14/from_findings14.py`; `sed -n 80,140p,476,512p pipeline/r14/gate_r14.py`; `pipeline/r14/realplayer14/play.py`
- `python3 -c "import gate_r14 as g; g.protocol_problems(50,3000,6000)"` (and other M)
- owner-rule balance computation with `from_findings14.owner14` (M=50, 6000 windows, 2 segments, machine drop-outs)
- RP13-2 seed counts from the index rule (`i%60` owner, `i%5` seed, excluded machines {7,8,51..59})
- own Monte Carlo of RP10's early stop (200,000 runs per theta, seed 20261103)
- `common.clustered_bootstrap` timing/memory on 6000 synthetic windows; row-chunked `default_rng.integers` stream check
- `claim14.py --self-test` (OK); `pytest -q realplayer14/tests/test_play14.py` (7 passed); `lock_rp10/lock_s11/lock_r13 check` (all OK)
- NI margin/SE from `sealed_test13/look.json` and `sealed_rp10/look2.json` (summaries)
- plug-in power at 4900/6000/12000 windows from the D1 p-values (`score.txt`)
- `claim14.impute_ml_worst` on 600 synthetic rows (shift per imputed window)

---

## Existing findings

### statistics-1: early-stopping bias in RP10's reported margins
**Status: needs_registration. Severity for R14: low.**
Evidence: `look1.json` robustmpc rebuffer_s `diff +0.01805 p 0.09239`, real 43/48 passed; `look2.json` `diff +0.03481 p 0.00250 ci [0.00582, 0.06912]`, 48/48.
My own MC (SE implied 0.0124 at 4000; looks 2000/4000/6000; OBF z for 0.00068/0.01609/0.04518): E[est|stop at look 2] = 0.0308 at
theta 0, 0.0347 at theta 0.0235, 0.0384 at theta 0.0348; fixed 6000-window power 0.751 at theta 0.0235 vs 0.964 at 0.0348. Reproduces the
audit (corrected theta ~0.0235). Reports still carry no caveat: `grep -ci 'early-stop|early stop|bias'` = 0 in `FINAL_REPORT_2026.md`,
`PARTB8_REPORT.md`, `abr_v2/FINAL_REPORT.md`; `FINAL_REPORT_2026.md:88` still quotes "+0.035 s, p 0.0025". The R14 design part is
addressed: PREREG_R14 D9 (line 28) "one fixed-size look each; no interim"; the caveat is only a `[[D12]]` placeholder (line 125).
Recommendation: fill D12 limits with the RP10 caveat and the corrected value; never size R14 from RP10 margins (use test13 / D1).

### statistics-2: percentile bootstrap p is the most favourable variant on thin stall tests
**Status: needs_registration. Severity: low.**
Evidence: unchanged statistic `common.py:242` `p_sup = (1 + int(np.sum(means <= 0.0))) / (BOOT + 1)`; claim14 imports it (`claim14.py:43`);
PREREG_R14 D8 (lines 27, 78) keeps it and names no co-reported reference test; `grep -n 'sign' gate_r14.py claim14.py` finds no
sign-flip/t co-report (only `final_sensitivity` for failures). Re-derivation without sealed rows (synthetic zero-inflated stall diffs,
1500 windows, B=10000, 10 near-boundary reps): median basic/percentile p ratio 1.18, sign-flip/percentile 1.05, 1 of 10 reps passes
percentile but not basic. Direction confirmed; the audit's 2.4-2.6x magnitude depends on RP9 rows and is not re-verified here.
Recommendation: PREREG_R14 names a co-reported, non-decisive robustness table (cluster sign-flip + cluster-robust t via
`statistics_sensitivity.py`) and wires it into `gate_r14 final` output.

### statistics-3: abandoned S11 missing from the record
**Status: still_true. Severity: low.**
Evidence: `TEST_LOOKS.jsonl` has 40 lines; `open_looks(TEST_LOOKS)` -> `['s11', 'rp13']`; line 35 is S11 `logged` with no `abandoned`
line; `LEDGER.jsonl:382` has `"event": "abandoned", "prereg": "PREREG_S11"`; prepared line
`r14/results_from_findings/TEST_LOOKS_append_s11.jsonl` not appended; `grep -c S11` = 0 in the three reports. R14 is not blocked:
`gate_r14._ledger_abandoned` (lines 157-185) only matches `prereg == PREREG_R14`.
Recommendation: coordinator appends the abandoned line; the R14 report's registration table lists S11 (week 2024-08 burned).

### statistics-4: non-inferiority tests add almost no evidence; counts overstate
**Status: still_true. Severity: low (rises to medium if D2's P.1203 NI override is adopted, see F-statistics-8).**
Evidence: test13 look.json (seed 13050, 360/360): margin/SE 6.3-102 for every NI test, and startup vs fugu/mpc/robustmpc/bola is
`diff -0.0000 ci [-0.0000,+0.0000]` (identically zero); closest NI is ssim_db vs BBA `diff -0.1455 ci [-0.1557,-0.1355] margin 0.2000`.
RP10 browser look2: startup NI CI half-width ~0.006 vs margin 0.25 (~45 SE); bitrate vs ttp_mpc `-0.0467 ci [-0.0606,-0.0318] margin
0.2762`. All NI p at the floor 0.00010. `claim14.final` still reports a single `passed`/`of` (`claim14.py:117-120`), no split.
Recommendation: claim14/report count "k superiority + j NI" separately; state the SSIM-vs-BBA loss as a loss within margin.

### statistics-5: bootstrap resolution and interval labels
**Status: still_true (needs_registration for B). Severity: low.**
Evidence: `common.py:36 BOOT = 10000`; `common.py` is in 15 lock files (`grep -c common.py pipeline/*.lock` >= 1 for PREREG..R13, RP9,
RP10, S11), so B cannot be changed there; PREREG_R14 D8 (line 27, 78) keeps 10,000, contradicting the audit's own fix (100,000).
Fixed part: `claim14.format_p` (`claim14.py:179-181`) prints "p < 0.00010" (self-test ok). Not fixed: `report_lines`
(`claim14.py:189`) prints "CI" with no level; `PARTB8_REPORT.md` still has 3 "95% CI" labels. MC SE of a p near 0.05:
sqrt(.05*.95/1e4) = 0.0022 (B=1e4) vs 0.00069 (B=1e5). Cost measured: one `clustered_bootstrap` on 6000 windows / 3192 clusters takes
2.7 s, max RSS 0.53 GB at B=1e4; the `pick` matrix alone is B x clusters x 8 B, so B=1e5 needs ~5 GB per call unless chunked.
A row-chunked `default_rng(seed).integers` gives the identical stream (`row-chunked stream identical: True`), so a chunked R14
function reproduces B=1e4 results exactly.
Recommendation: decide B in D8 explicitly. If 100,000: a new chunked function in claim14 (not common.py), its equality to
`common.clustered_bootstrap` at B=1e4 in the self-test, and the final run only after machine 0 has stopped playing (owner layout:
coordinator plays machine 0). Print the CI level on every line.

### statistics-6: ML seed confounded with machine
**Status: fixed (in code); see F-statistics-1 for the gate check that rejects the owner's layout.**
Severity: low.
Evidence: `gate_r14.py:378-379` `owner(i) = ff.owner14(i, MACHINES, N_SEEDS)` = `(i // 5) % M` (`from_findings14.py:411-414`).
Computed for the owner's layout M=50, 6000 windows, PUSH_EVERY 3000: loads 120..120 on 50 machines; machine x seed counts 24..24
(250 cells); per segment loads 60..60 and machine x seed 12..12 in both segments. Old rule `i % 50`: 1 seed per machine. Window order is
hash order of window names (`puffer6.py:49,75`, `puffer._order_key` sha256), so blocks of 5 consecutive indices are not one recording.
Recommendation: none beyond F-statistics-1.

### statistics-7: per-window metrics in worker logs
**Status: fixed. Severity: low.**
Evidence: `realplayer14/play.py:152-153` prints only "window i lane l: played (n retries)" / "FAILED after retries";
`tests/test_play14.py:110-115` asserts no qoe/rebuf text; `pytest -q tests/test_play14.py` -> `7 passed`. `RP14_WORKER.md:110-112`
forbids inspecting anything under `sealed_rp14` and allows only `interruptions.log`, `cleanup.log`, `heartbeat`. (The only metric print
in `realplayer14/harness.py:282` is the sanity-trace command, not the sealed run.)

### statistics-8: no rule for repeated window failure
**Status: needs_registration. Severity: medium.**
Evidence: `realplayer14/play.py:52` `RETRIES = 3  # TODO(D11)`; failed window -> row `{"failed": true, "failure": {"error": ...},
"retries": 4}` (`play.py:72-73`); `claim14.py:60 MAX_EXCLUDED = None` and `claim14.py:112-113` raise "windows failed but PREREG_R14 D11
(MAX_EXCLUDED) is not set" on any failure; `gate_r14.py:496-499` turns that into "nothing scored" exit 3; PREREG_R14 line 106 is a
`[[D11]]` placeholder. So with D11 unset a single failed window blocks the R14 analysis exactly as RP13 was blocked. The live log line
naming the failed slot is not wired: `play.py:68` calls `run_window_with_retry(...)` without `log=`; successful windows keep `tries`
(slot, class) in the row, but a failed window keeps only the last error string (earlier attempts' slots are dropped).
Recommendation: D11 must state N (retries), MAX_EXCLUDED, the primary rule and the sensitivity (see F-statistics-3/4); keep every
attempt's (slot, class) in the failed row.

---

## New findings

### F-statistics-1: the drafted gate rejects the owner's R14 layout (M=50, PUSH_EVERY=3000); PREREG D10 text is stale
**Status: still_true. Severity: medium.**
Evidence: `gate_r14.protocol_problems(50, 3000, 6000)` ->
`['MACHINES 50 does not divide 120: ...', 'PUSH_EVERY 3000 != 50 x MACHINES (2500): segments are not 50 windows per machine']`;
`(50, 2500)` also fails ("RP_WINDOWS 6000 is not a multiple of PUSH_EVERY 2500"); `(12, 600)` and `(60, 3000)` -> `[]`.
Cause: `gate_r14.py:83-84,93 SEGMENT = 50`, `:124-127` hard-code 50-window segments; `PIPELINE_R14.md:42,45` and PREREG_R14 D10
(line 29) / section 5 (lines 100-104) say M = 12, `PUSH_EVERY = 50 M`, "the coordinating session plays nothing". The owner layout
(M=50, 2 x 60, coordinator plays machine 0) is statistically sound (statistics-6 computation) but contradicts all three.
Recommendation: D10 states M=50, SEGMENT=60, PUSH_EVERY=3000, coordinator = machine 0; change the check to
`RP_WINDOWS % (M*SEGMENT) == 0 and SEGMENT % 5 == 0` (plus the seed-coverage check) before the lock; `log-rp` records these values.

### F-statistics-2: no pre-registered rule for machines that never finish (RP13-2 situation)
**Status: needs_registration. Severity: medium.**
Evidence: `gate_r14.py:488-491` scores nothing until all 6000 windows exist; only a post-hoc amendment can stop (RP13 needed
`AMENDMENT_RP13_2.md`: 4900 of 6000, machines 7, 8, 51..59). Under the R14 owner rule a machine-level exclusion keeps exact seed
balance (computed): drop {7} -> 5880, seeds 1176 x 5; drop {7,8} -> 5760, 1152 x 5; drop 10 machines -> 4800, 960 x 5; 10 machines
losing segment 2 -> 1080 x 5. Under RP13's `i % 60` the same kind of stop gave 1100/1000/900/900/1000.
Recommendation: register an outcome-blind stopping rule now (deadline or capacity trigger decided from counts only; excluded set =
whole machines or whole segments; minimum analysed n, e.g. >= 4800; analysis on the remaining windows with the same tests).
This turns a likely amendment into a registered branch.

### F-statistics-3: the D11 worst-case sensitivity is degenerate (one failure fails it)
**Status: still_true. Severity: low.**
Evidence: `from_findings14.failure_row` (`from_findings14.py:437-446`) sets `rebuffer_s = longest_stall_s = timeout_s = 1200`,
`qoe_lin = 0.2 - 16*1200/49`; `claim14.impute_ml_worst` keeps the worse of that and the worst played value. On 600 synthetic rows:
imputed ML `rebuffer_s 1200.0, qoe_lin -391.637`; shift of the ML mean per failed window at n=6000: rebuffer +0.1999 s, QoE -0.0669.
RP10's browser margin vs RobustMPC was +0.0348 s (`look2.json`), so a single failed window flips every rebuffer/longest-stall
sensitivity test: the sensitivity cannot discriminate between 1 and MAX_EXCLUDED failures.
Recommendation: replace by a tipping-point report (the number of ML-worst imputations that flips each test) or impute the ML slot with
its worst played value on that comparator's window distribution (not 1200 s, which exceeds the 240-s trace window, `puffer.py:29`).

### F-statistics-4: excluding a failed window from all slots favours the slot that failed
**Status: needs_registration. Severity: medium.**
Evidence: primary D11 rule (`claim14.py:101-107`, PREREG D11 default line 30): a window that fails RETRIES+1 times leaves every slot.
Replays are deterministic on the same trace, lane and order (`from_findings14.py:479-484`), so a policy-induced failure (e.g. classes
`init_fetch`, `timeout`, `no_result`, `from_findings14.py:467-470`) recurs and removes exactly the windows where that policy did worst.
The quiet watchdog is not outcome-driven (`realplayer14/session.py:5-7`: page pings every 5 s), but the 1200-s hard timeout and fetch
errors can be. The failed row does not keep which slot failed on earlier attempts (`play.py:72-73`), so the slot distribution of
failures cannot be audited later.
Recommendation: register (a) the failing slot per attempt in the row, (b) a disclosure table of failures by slot, (c) a rule that if
the ML slot accounts for more than its share (e.g. > 1/(k+1) of failures and >= 3), the tipping-point result is reported next to the
decision in the abstract; keep MAX_EXCLUDED small (RP10 had 35 lane restarts over 4000 windows, audit 3.8; number of windows that would
fail 4 times is not known).

### F-statistics-5: D3/D7 defaults make the registered R14 claim fail on development evidence
**Status: needs_registration. Severity: high.**
Evidence: D1 (`score.txt`, rp9 1500 windows, ML = 5-seed mean): under the D7 default input (1080p display, study ladder) the ML loses
P.1203 with p near 1: vs a1_bba `p1203_1080 -0.066 p1.000`, a1_bola `-0.015 p1.000`, a1_pensieve_puffer `-0.013 p0.965`, a1_mpc
`-0.004 p0.783`, a1_ttp_mpc `-0.017 p1.000`, cons_robustmpc_h8 `-0.027 p1.000`, cons_mpc_h8 `-0.019 p1.000`; with the registered R13
input (column `p1203`) the ML wins vs BBA (4.2461 vs 4.2075 seed means). D3 default "beats both" adds cons_robustmpc_h8, where
stall tests are near-boundary even for the 5-seed mean (`rebuffer_s +0.011 p0.051`, `stall_count +0.002 p0.260`, `stalled +0.002
p0.243`) and the per-seed units required by the simulator IU rule (`claim14.sim_target`, units mean + s0..s4) tie: stall_count
cons_robustmpc_h8 0.0167 = ml_s0 0.0167 = ml_s3 0.0167; stalled cons 0.0113 = ml_s3 0.0113. A superiority test on a tie has p ~0.5,
so confirm14 (1500) would fail with near certainty before the browser leg. (Simulator evidence; browser not verified.)
Recommendation: before the lock, decide the claim structure with this evidence on the table: either (i) keep R13's P.1203 input as
primary and the D7 input as a co-reported secondary, or (ii) register P.1203 on the D7 input as non-inferiority/secondary vs all
comparators, and (iii) for the stall-conservative settings register a Pareto/descriptive statement rather than superiority. State in
PREREG_R14 that the choice was made after seeing D1 (development data), so it is not a hidden forking path.

### F-statistics-6: power of the single 6000-window look and of the 3-look chain
**Status: needs_registration. Severity: medium.**
Evidence: plug-in power (true effect = D1 observed effect, SE scaled by sqrt(1500/n); optimistic: no shrinkage, 5-seed mean has less
noise than the browser's single-seed slot) at 4900 / 6000 / 12000 windows:
dj_robustmpc rebuffer_s (p1500 0.188) 0.48/0.55/0.80; stall_count (0.100) 0.75/0.82/0.98; longest (0.222) 0.40/0.45/0.70; stalled
(0.153) 0.58/0.66/0.89; dj_bola rebuffer_s (0.251) 0.33/0.38/0.60; cons_robustmpc_h8 rebuffer_s (0.051) 0.91/0.95/1.00, stall_count
(0.260) 0.31/0.36/0.57; cons_bola_bt12 stalled (0.120) 0.68/0.76/0.95. If any of these comparators is primary, joint power against it
is at most the smallest component (0.36-0.45 at 6000) and about the product (~0.13 for the four dj_robustmpc stall tests) if
independent. The IU chain confirm14 -> test14 -> rp14 multiplies further (three looks each at 0.8 give 0.51). Tests the ML loses
(F-statistics-5) have power ~0 at any n.
Recommendation: PREREG_R14 carries a power table per primary test (from D1/D3/D4 dev rows) and says which comparators are primary; do
not make dash.js-rule arms primary at 6000 (D4 default keeps them secondary: keep it). If a near-tie comparator must be primary,
6000 is under-powered; 12000 or a narrower primary family is the alternative.

### F-statistics-7: RP13-2 reweights the ML-slot estimand; per-seed browser statements stay confounded
**Status: needs_registration (disclosure in RP13/R14 report). Severity: low.**
Evidence: index rule reproduces the amendment: n 4900, seeds `[(0,1100),(1,1000),(2,900),(3,900),(4,1000)]`, machines per seed
11/10/9/9/10 (`AMENDMENT_RP13_2.md:16`; `claim13.py:34 RP_ANALYSED = 4900`). Weights 0.2245/0.2041/0.1837/0.1837/0.2041 (half-L1 0.0327).
The pooled ML slot estimates this mixture, not the equal 5-seed mixture; within-window pairing cancels machine main effects but
machine x policy interactions remain aliased with seed. Bound of the estimand shift = 0.0327 x (range of seed means): with D1 seed
means as proxy, rebuffer_s shift +9.1e-05 (bound 2.3e-4), stall_count +4.6e-05 (1.3e-4), p1203 -6.9e-05 (1.2e-4): negligible against
the margins. SE grows by sqrt(6000/4900) = 1.107. The browser claim is about a randomly drawn seed, not one deployable model.
Recommendation: RP13 report states the realised seed weights and that per-seed browser numbers are machine-confounded; R14 wording:
"the ML (a uniform mixture of 5 trained seeds)".

### F-statistics-8: a P.1203 NI margin against TTP-MPC would be chosen after seeing the development gap
**Status: needs_registration. Severity: low.**
Evidence: `claim14.py:50-52` example `{("ttp_mpc", "p1203"): (0.0, 0.05)}`; PREREG D2 (line 21) "non-inferiority with the margin written
in section 3" (not yet written). D1: ML minus a1_ttp_mpc `p1203 +0.006 p0.080`, `p1203_1080 -0.017 p1.000`. Any margin above ~0.02
passes on D1; the margin would be the only binding NI test (statistics-4).
Recommendation: justify the margin from an external quantity (e.g. a published P.1203/MOS just-noticeable difference) and state that
it was set after D1; report the superiority p alongside.

---

## Not verified
- The 2.4-2.6x basic/percentile ratio and 5-14% disagreement rates of statistics-2 (needs RP9 registered rows; I did not open them).
- Browser behaviour of P.1203 (1080p input) and stall tests vs stall-conservative / dash.js arms: all power numbers are simulator
  plug-in estimates from D1; D3/D4 browser data do not exist here.
- How many windows would fail RETRIES+1 = 4 times in the R14 harness (no R14 pilot failure counts read).
- Number of recording clusters in a 6000-window rp14 week (rp9 has only 3000 windows: 2309 clusters); the 5 GB estimate at B=1e5
  assumes ~3000-4000 clusters.
- Whether `realplayer14/control.py` resolves trig:/a1: arms (outside this area).
- RP13's final result (not on this branch; not fetched).

## Decision proposals for PREREG_R14
1. D10: M = 50, SEGMENT = 60, PUSH_EVERY = 3000, owner `(i // 5) % 50`, coordinator plays machine 0 and runs `final` only after its own
   shard is done; fix `gate_r14.protocol_problems` to `RP_WINDOWS % (M*SEGMENT) == 0 and SEGMENT % 5 == 0` (evidence: F-statistics-1,
   balance 120/machine, 24 per seed per machine, 12 per seed per segment).
2. Register an outcome-blind machine/segment drop-out rule with a minimum analysed n (F-statistics-2: seed balance survives any
   machine-level exclusion under the owner rule).
3. D11: N = 3 retries, small MAX_EXCLUDED, per-attempt failing slot stored, failure table by slot, tipping-point sensitivity instead of
   the 1200-s imputation (F-statistics-3/4, statistics-8).
4. D7/D3/D2: decide the P.1203 input and the role of stall-conservative comparators with D1 on the table, and say so; do not register
   superiority tests the ML loses with p ~1 on development data unless reporting the loss is the intent (F-statistics-5, -8).
5. Power table per primary test in PREREG_R14 from development rows; keep dash.js-rule arms secondary at 6000 (F-statistics-6).
6. D8: state B explicitly; if 100,000, a chunked R14 bootstrap checked equal to `common.clustered_bootstrap` at 10,000; CI level on
   every line; co-report cluster sign-flip and cluster-robust t as non-decisive (statistics-2, -5).
7. D12 limits: RP10 early-stop caveat with corrected ~0.0235 s; superiority and NI counted separately; S11 listed as abandoned;
   RP13-2 seed weights and machine confounding of per-seed browser numbers (statistics-1, -3, -4, F-statistics-7).
