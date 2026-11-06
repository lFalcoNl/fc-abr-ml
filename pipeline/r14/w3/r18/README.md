# R18 W3 code — PRE-FREEZE, NOT REGISTERED, NOT RUN

Pushed at the coordinator's request (21:23Z) so the work survives a coordinator handoff. These files are **not** the registered
R18 draw/CONF code until a freeze commit names them; **no draw, no download, no row** exists. Prereg: `pipeline/r18/R18_PREREG.md`
(main ef454716, DRAFT; handoff main c7c06322 `pipeline/r18/HANDOFF_R18.md`).

## draw18.py (§3 draw; parameterised copy of r17/draw17.py)

    python3 -I pipeline/r14/w3/r18/draw18.py --check                       # exclusion set + d1 report only (no download)
    python3 -I pipeline/r14/w3/r18/draw18.py --go [--also STEP0_LIST.json]   # THE single draw (R15_MAIN=/home/user/fc-abr)

- **Guard:** refuses unless `--go` AND `pipeline/r14/w3/r18/FROZEN` exists (written by the coordinator only, after the freeze);
  refuses if `r18/draw/DRAW18.json` exists (one draw).
- **Pool:** the 10 complete Option A months (2022-05 08 10 12, 2023-04 06, 2024-02 03 09 11); asserted outside every used month.
- **Parameters as coded:** SEED 18; first week (days 01–07) per month; `KEEP_M = 20000` = first 20,000 windows of the week in hash
  order (puffer6 heap rule), while every window of the week is classified on the fly (full-week eligible slow/normal counts recorded);
  slow = `draw14.is_slow` (draw14.py from origin/main, sha256 checked against HASHES14 426a8a1d); per month the first `PER_SLOW = 200`
  eligible slow + first `PER_NORMAL = 200` eligible normal in hash order, cross-checked against `draw14.enrich_select` (n = 400).
- **One per recording: NOT applied** (recordings are not de-duplicated, as SEL/CONF/reserve_fresh; the analysis is recording-clustered).
  Eligibility is by recording: any window whose recording is in the exclusion set is skipped.
- **Shortfall (§3):** a month with < 200 eligible slow gives all it has (+ 200 normal); the missing slow windows come, in the seeded
  month order (`Random(18).shuffle`), from the other months' first weeks (next slow after their own 200, hash order), then their full
  months (days 08..end, set `r18_YYYY-MMx`). Still short -> exit without writing a draw.
- **Disjointness:** recording exclusion = R17 G11 sources (windows*.npz on the dev box, cand15/devweek14/browser14 lists, CONF union,
  W1 realdash14/lists incl. d1 index-only lists resolved via their parent npz) + `--also` (R17 Step 0 list); 28,202 recordings at
  `--check`; asserted zero overlap with the draw.
- **Output (r18/draw/):** `draw18.json` (i, set, pos, name, stratum, seed = i % 5, month), `draw18_windows.npz` (set, pos, names,
  cap, rtt; float64 [4000, 240]), `draw18_windows.sha256`, `DRAW18.json` (order, per-month counts, shortfall log, sources, shas).
  Analysis order = sort by (seeded month order, hash pos), then `Random("18:enrich").shuffle`; i = 0..3999. N = 4000, 2000 slow asserted.
- **Synthetic test (scratch, not committed):** `stream` monkeypatched with synthetic windows (3000/month, one month at 3% slow),
  real draw14 (sha-checked), FROZEN in a scratch dir: 4000 windows, 2000 slow; the short month (102 slow) was filled with 98 slow from
  the next month in seeded order; the enrich_select cross-check held for every full month.

## conf_r18.py (§5 simulator CONF; parameterised gate14/conf_r15.py)

    python3 -I pipeline/r14/w3/r18/conf_r18.py lists               # copy r18/draw/draw18.json + sha into cand15/lists (sha checked)
    python3 -I pipeline/r14/w3/r18/conf_r18.py rows none_j0 [K/N]   # BINDING rows (plain sim15) -> cand15/runs/m/conf_r18_none_j0
    python3 -I pipeline/r14/w3/r18/conf_r18.py rows final_j0 [K/N]  # descriptive (also final_j2)
    python3 -I pipeline/r14/w3/r18/conf_r18.py count                # row counts only
    python3 -I pipeline/r14/w3/r18/conf_r18.py score --unblocked    # SEALED until "R18 verdict unblocked"

- **Binding evaluator = `none_j0` = conf_r15 literally** (run_screen2, no fidelity profile, one run, imod; coordinator 21:17Z);
  final members 0+2 descriptive. Score: score_gate14 `--expect-n 4000 --b 10000`, analysis14 asserted 19fbb188; bar = gate_holds AND
  z >= 4 on all 10 primaries.
- **Arms:** ML = run_screen2 `cand15/variants15_n3cb3.json` (N3c-B3) @ R15-0 (`progF/lc/models/r150`, rq_map), K 76; Thr + RobustMPC =
  `comparators_thr_rmpc.json`; BOLA = `comparators_bola.json --bola-fix`; Fugu = released Fugu mode c via `r16/run_fugu_c.py`.
  Window npz via the runner-mode loader (`R15_SELNPZ`, default r18/draw/draw18_windows.npz, override `R18_NPZ`).
- **Sim ML = frozen fcabr b92fedba (evidence):** LEDGER 2026-11-06T04:02:26Z (audit 7a585c0b §5.1): fcabr fast_sel at the frozen config
  `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch` reproduces the W3 R15 CONF rows 600/600 (st_sha256
  04574ca9) and the N3c-B3 held-out rows 4800/4800 (st_sha256 baf4d2aa), 0 abandons — `gate14/results/fast_sel_audit/`
  (FAST_CONF_SUMMARY.json, FAST_SEL_HO_SUMMARY.json). Also every R16 fcabr runner preflight: the plain R15 config through the fcabr
  tree = committed W3 SEL rows (sel_s2d) bit for bit on 8 windows.
- **Compute:** comparators ~15 min per profile locally (4 cores); ML ~3.3 h per profile at 4 shards (runner or dev box).
