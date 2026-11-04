"""Pure tests of sim15/onscreen.py (no simulator).  python3 -I test_onscreen.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import onscreen as OS  # noqa: E402

PH = [(1.0, 0.0), (5.0, 4.0), (8.0, 4.0)]      # starts at wall 1, plays to pos 4 at wall 5, stalls 5..8, then plays (slope 1)
n = 0


def eq(a, b, tol=1e-9):
    global n
    n += 1
    assert abs(a - b) < tol, (a, b)


def same(sh, want):
    global n
    n += 1
    assert set(sh) == set(want) and all(abs(sh[k] - want[k]) < 1e-9 for k in want), (sh, want)


# playhead
eq(OS.playhead_pos(PH, 0.0), 0.0); eq(OS.playhead_pos(PH, 3.0), 2.0); eq(OS.playhead_pos(PH, 6.5), 4.0); eq(OS.playhead_pos(PH, 8.0), 4.0); eq(OS.playhead_pos(PH, 10.0), 6.0)
# one copy, arrived before the segment: the whole segment
same(OS.onscreen_shares([[(3, 0.5)]], PH)[0], {3: 2.0})
# replacement mid-display (segment 0 is on screen 1..3 wall): arrives at wall 2.0 = pos 1.0 -> original covers 1 s, the replacement 1 s
same(OS.onscreen_shares([[(1, 0.5), (4, 2.0)]], PH)[0], {1: 1.0, 4: 1.0})
# replacement after the segment finished displaying (wall 3.5 > 3.0): counts for nothing
same(OS.onscreen_shares([[(1, 0.5), (4, 3.5)]], PH)[0], {1: 2.0})
# replacement exactly at the end, and exactly at the start
same(OS.onscreen_shares([[(1, 0.5), (4, 3.0)]], PH)[0], {1: 2.0})
same(OS.onscreen_shares([[(1, 0.5), (4, 1.0)]], PH)[0], {4: 2.0})
# replacement before display start but after the first copy: wins whole segment
same(OS.onscreen_shares([[(1, 0.1), (4, 0.4)]], PH)[0], {4: 2.0})
# a stall: segment 2 is shown at positions 4..6; copies arriving during the stall (wall 5..8) are on screen from pos 4 (all of segment 2)
same(OS.onscreen_shares([[], [], [(0, 4.0), (5, 6.0)]], PH)[2], {5: 2.0})
# the stall hits mid-segment: segment 1 (pos 2..4) ends exactly at the stall start; segment 2 starts at the stall: arrival at wall 9 -> pos 5 -> half
same(OS.onscreen_shares([[], [], [(0, 4.0), (5, 9.0)]], PH)[2], {0: 1.0, 5: 1.0})
# stall inside a segment (position 5 frozen if stalled mid-segment): playhead stops at pos 3 from wall 4 to 6
ph2 = [(0.0, 0.0), (3.0, 3.0), (6.0, 3.0)]
same(OS.onscreen_shares([[], [(1, 0.0), (6, 5.0)]], ph2)[1], {1: 1.0, 6: 1.0})          # replacement lands in the stall at pos 3: remaining 1 s
same(OS.onscreen_shares([[], [(1, 0.0), (6, 6.5)]], ph2)[1], {1: 1.5, 6: 0.5})          # after the stall ends (wall 6): pos(6.5) = 3.5 -> 0.5 s left
same(OS.onscreen_shares([[], [(1, 0.0), (6, 7.0)]], ph2)[1], {1: 2.0})                  # pos(7) = 4 = segment end: nothing
# arrival order, not list order, decides; ties keep list order
same(OS.onscreen_shares([[(6, 2.0), (1, 0.5)]], PH)[0], {1: 1.0, 6: 1.0})
same(OS.onscreen_shares([[(1, 0.9), (6, 0.9)]], PH)[0], {6: 2.0})
# nothing arrived before the display started: the gap is reported under None
sh = OS.onscreen_shares([[(2, 2.0)]], PH)[0]
same(sh, {None: 1.0, 2: 1.0})
# shares always sum to the segment
for cs in ([(1, 0.1)], [(1, 0.1), (2, 2.2), (3, 2.7)], [(1, 0.1), (2, 9.0)]):
    eq(sum(OS.onscreen_shares([cs], PH)[0].values()), 2.0)
# dominant, timeline, single-rung rules
sh = {1: 0.5, 4: 1.5}; assert OS.dominant(sh) == 4; assert OS.dominant({1: 1.0, 4: 1.0}) == 1
assert OS.timeline([{1: 2.0}, {1: 0.5, 4: 1.5}, {4: 2.0}, {2: 2.0}]) == [(1, 2.5), (4, 3.5), (2, 2.0)]
assert OS.last_download([[(1, 0.5), (4, 3.5)], [(2, 1.0)]]) == [4, 2]
assert OS.strict_in_time([[(1, 0.5), (4, 3.5)], [(2, 1.0)]], PH) == [1, 2]
assert OS.strict_in_time([[(1, 0.5), (4, 2.0)]], PH) == [1]          # arrived at pos 1 > start 0: not strictly in time
print(f"test_onscreen: {n} checks OK")
assert OS.strict_in_time([[(0, 0.5)], [(0, 0.5)], [(0, 4.0), (5, 6.0)]], PH)[2] == 0           # arrives in the stall at the segment start: not 'present when the playhead reaches it'
eq(OS.wall_reach(PH, 4.0), 5.0); eq(OS.wall_reach(PH, 5.0), 9.0); eq(OS.wall_reach(PH, 0.0), 1.0)
print("test_onscreen strict/wall: OK")
