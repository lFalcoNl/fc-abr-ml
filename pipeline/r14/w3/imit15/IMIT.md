# L5 imitation of oracle B (imit15), development data only

Code: make_windows.py, label.py (sharded, resumable, append-only; labels go to $IMIT15_DATA = /home/user/imit15_data, NOT in the repo), feat.py (features, observation
tracker, numpy MLP; feature list documented in its docstring, D = 155), train.py (MLP 2x128, CE on the oracle rung, 2 folds by recording), dagger.py, report.py,
test_imit.py, make_test_models.py, time_cells.py.  Lever `imit` in cand15/candidate15.py (modes policy / prior), cells in cand15/variants15_l5.json.

Data: train6 positions 0-7999, 10000-29999 minus every recording of sel/conf/reserve_fresh.  Only 1120 train6 windows are slow (W4b rule), so 50/50 gives 2240 windows
(not 6000): groups by recording r0 (1126 windows: round-0 oracle states), d1 (547), d2 (567) (DAgger rounds, recording-disjoint from r0 and from each other), seed 15200 / 15201.
Oracle: B, lambda 40 and 80, H6, beam 4 (about 0.5-1.3 s per window, both lambdas: no sharding needed), decisions k = 1..49 (k = 0, the frozen first rung, is not labelled).
World of the labels: sim15 physics via sim_b with the PLAYER abandonment rule A1 (+physics v5), not the ML's learned abandonment rule.
Features come from the genuine State objects of the same session replayed through sim15._simulate15.

compact/compact_lam40.npz (14.7 MB, sha256 in the .sha256 file): float16 X (n,155), float16 J (n,8: oracle objective per rung), y, recording index, source;
all three sources (oracle states of r0, learner states of d1 and d2) of lambda 40.  The lambda-80 labels are regenerable (label.py) and are not committed.

Prior mode: planner score + w * log_softmax(net logits) (nats); blocked rungs stay -inf.  Policy mode: argmax of the logits, no other filter.
