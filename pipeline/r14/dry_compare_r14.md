# dry_compare_r14: zero-difference comparison of `gate_r14.py dry` (gap-fill 2026-11-03)

Status: **drafted and verified as listed below**. `PIPELINE_R14.md` was not edited (this agent may write only `pipeline/r14/`);
the coordinator pastes the three blocks at the end into sections 10.9, 9 and 2.4.

## What was added
- `r14/dry_compare_r14.py` (new). `python3 dry_compare_r14.py DRY DEV [--tol 0] [--allow-partial] [--json OUT] [--show N]`.
  Compares every (window i, label, metric) present on both sides as exact floats (NaN = NaN), plus the window name. Prints
  labels, windows, values compared, the first differences, labels with no development rows, development rows not in the dry
  output. Exit 0 only if values were compared, 0 differences, 0 name mismatches, 0 one-sided metrics and (without
  `--allow-partial`) every dry row has a development row. Exit 1 on failure, 2 on a missing path.
  DEV formats: gate rows (`{"i","name","m":{label:{metric:v}}}`, e.g. R13's `p13_runs/s13_dry/rows.jsonl`) or a directory of
  `r13.play` files `<label>.jsonl` (`{"i","name","m":{metric:v}}`); `r11c_ml_s0` matches the gate label `ml_s0` when the
  suffix match is unique.
- `r14/gate_r14.py`: `dry [N] --compare DEV [--allow-partial]` runs the dry look into `$GATE_DRY_OUT` and then the
  comparison (exit non-zero on any difference). `dry` without `--compare` is unchanged.

## Caveat that matters for checklist 14
The development rows of R13's check (`p13_runs/rp9/<label>.jsonl`, `r13.py play rp9`) are **not on disk** (no `p13_runs/rp9` in
`/home/user/fc-abr` or `/home/user/fc-abr-ml`; not verified in git history, `git log --all -- pipeline/p13_runs/rp9` printed
nothing). The only 40-window reference is R13's own committed gate output `pipeline/p13_runs/s13_dry/rows.jsonl` (commit
`e7d7fc9`), so a 40-window "dry vs development" comparison today is dry vs R13's dry. Run `r13.py play rp9 pool|ml` on a
machine with capacity to regenerate true development rows before the freeze (more than 20 windows: not done here).

## Verification (all commands run 2026-11-03, `PYTHONDONTWRITEBYTECODE=1`)
1. `python3 -I dry_compare_r14.py --self-test` -> 16 `ok`, `dry_compare self-test OK (16 checks)` (identical rows; 1e-12 change
   found; tol; NaN; missing label; extra dev row; name mismatch; one-sided metric; empty input; label map incl. ambiguity;
   file round trip; planted file difference exit 1; missing path exit 2).
2. Real run, 20 windows: `cd /home/user/fc-abr/abr_v2 && FCABR_REPO=/home/user/fc-abr GATE_DRY_OUT=<empty scratch> WORKERS=4
   python3 /home/user/fc-abr-r14/pipeline/r14/gate_r14.py dry 20 --compare /home/user/fc-abr/pipeline/p13_runs/s13_dry/rows.jsonl
   --allow-partial` -> `{"dry_rp9_20": true, "passed": 153, "of": 360, "second_seed_passed": 153}` then
   `dry_compare: 4400 values compared over 20 windows and 11 labels, 0 differences`, `dry_compare OK: 0 differences`, exit 0
   (4400 = 20 windows x 11 labels x 20 metrics; the other 220 R13 rows are windows 20-39, not played; the 20-window cap is the
   owner's limit on runs in main).
3. Same gate rows against `r14/results_real_trigger/dry/sim/rp9` (per-controller files, windows 6, 9, 16): `120 values compared
   over 3 windows and 2 labels (bba, robustmpc), 0 differences`. The `r11c_ml_s*`/`r14rt_ml_s*` files were NOT compared: both
   end in `_ml_s<k>`, so the suffix match is ambiguous and the tool reports them as uncompared.
4. Planted difference: R13 rows copied with `fugu` `qoe_lin` of window 7 changed by +1e-9 -> `1 differences`, `DIFF window 7 fugu
   qoe_lin: dry 5.2428009843567 dev 5.2428009853567`, exit 1.
5. `gate_r14.py --self-test` (documented invocation, repo found from the worktree) -> `gate_r14 self-test OK`. (With
   `FCABR_REPO=/home/user/fc-abr` it fails `lock_r14.py is found`, because `lock_r14.py` lives in `r14/`, not on main; unrelated
   to this change.)
Main was only read (`git -C /home/user/fc-abr status --short` printed nothing).
**Not verified:** the full 40 windows (cap 20); a comparison against true development rows (absent); behaviour after the files move
to `pipeline/` (`gate_r14.py` imports `dry_compare_r14` from its own directory, which `sys.path` already includes).

## Text for PIPELINE_R14.md
Section 10.9 table row: `| dry_compare_r14.py | python3 -I dry_compare_r14.py --self-test; gate_r14.py dry 20 --compare p13_runs/s13_dry/rows.jsonl --allow-partial | 16 ok; 4400 values, 0 differences on 20 windows vs R13's committed dry rows (the development rows p13_runs/rp9 are not on disk); a planted 1e-9 change is found, exit 1 |`

Section 9, row stage 1 "gate": replace "`dry` zero-difference comparison with development rows (section 2.4) is not implemented" by
"regenerate true development rows (`r13.py play rp9`) for the 40-window comparison; `dry --compare` exists (`dry_compare_r14.py`, 16 checks)"; add `dry_compare_r14.py` to the "new in pipeline/r14" cell and to the files that move (section 0.3) and to `lock_r14.py`'s list.

Section 2.4 / checklist 14: the command becomes `cd abr_v2 && python ../pipeline/gate_r14.py dry 40 --compare <dev rows>` and passes when it prints `dry_compare OK: 0 differences`.
