Browser e2e of the R19 kit on a 2-window SYNTHETIC draw (two constant traces from realdash14/tests/make_synth_draw19.py; not a draw, no real data), 2026-11-08:
`RD17_DATA=/tmp/r19synth_data R19_SYNTHETIC=1 R19_SYNTHETIC_SRC=<dir> R19_PLAY_S=20 sh pipeline/realdash14/r19_run.sh 0 1` -> 5 arms x 2 windows, all ok, ml tree_sha256 4c6f982e, blind rows with row_sha256, 227 s.
`r19_report.py --n 1 --expect 2` over these rows (git source replaced by the local files): verdict_input OK, 0 failures, row_sha256 2/2 verified, identity table matched. Files here: the rows and window logs of that run.
