# Tiebreak operations-3 (segment barrier)

Verdict: holds = true, severity = low.

Mechanism (confirmed): realplayer13/play.py:117-118 `for proc in lanes: proc.join()`; play() is called per segment
(gate_r13.py:325-329, gate_rp10.py:221-225). Lanes pull from a shared queue, so only the last round of a segment is short.

Numbers (python, 8 lanes, 25 min/window assumed from AMENDMENT_RP13_1.md "about 25 minutes per window per lane"; not verified against logs):
- RP13 as amended (gate_r13.py:56-57 MACHINES=60, PUSH_EVERY=3000): 100 windows/worker, 2 segments of 50 = 6*8+2 -> 7 rounds each = 14 rounds
  vs 13 without a barrier (ceil(100/8)). Wall loss 1 round = ~25 min (~7% of ~5.8 h). Idle lane time ~38 min (the claim's figure is lane time, not wall).
- RP10: gate_rp10.py:49 PUSH_EVERY=250 (git log -S: only value ever, added in 46b2d30) -> 25 windows/machine/segment, 24 segments (looks 2000/4000/6000 are
  multiples of 250, gate_rp10.py:221). Not 50 / 12 segments. Loss to look 2 (16 segments): 64 vs 50 rounds = 14 rounds = ~5.8 h; over all 24: 96 vs 75 = 8.75 h.
- The claim's "3.8 h per machine over 12 segments" (84 vs 75 rounds = 3.75 h) matches PREREG_R13's original design (10 machines, PUSH_EVERY=500, gate_r13.py at ece3bff:56-57),
  which never ran. So the RP10 attribution and figure are wrong; the mechanism is right.

Severity: pure wall-clock loss, no validity impact; RP13 gate is locked and the test is live (cannot change). Already listed as a known operational
loss in AUDIT_PROMPT_R14.md:47 ("segment tails idling 7 of 8 lanes"). Fix suggestion (segment multiple of lanes) is valid for future gates. Medium overstated -> low.
