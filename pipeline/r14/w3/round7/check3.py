"""3-window check of simulator v2: startup_s == first segment's download time (incl. rtt); playing from segment 2 (buffer 2.0 s); first rung 2 for dash.js, 0 otherwise."""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import arms7  # noqa: E402
import sim7  # noqa: E402

sim7.init()
C = sim7.C
smp = json.loads(C.SAMPLE.read_text())
cells = [tuple(c) for c in smp["hard"][:3]]
A = arms7.by_id()
lines = ["| window | arm | rung 0 | startup_s | download_s[0] | buffer before seg 1 (s) | playing at seg 1 | seg-1 rung |", "|---|---|---|---|---|---|---|---|"]
ok = True
for s_, i in cells:
    w = C.window(s_, i)
    for a in ("dashjs_bola", "dashjs_throughput", "released_robustmpc", "released_fugu", "k3", "k3_nodp", "n2"):
        s = sim7.session(A[a], 0, w)
        good = abs(s.startup_s - s.download_s[0]) < 1e-9 and abs(s.buffer_before_s[1] - 2.0) < 1e-9 and s.rungs[0] == (2 if a.startswith("dashjs") else 0)
        ok &= good
        lines.append(f"| {s_}:{i} | {a} | {s.rungs[0]} | {s.startup_s:.3f} | {s.download_s[0]:.3f} | {s.buffer_before_s[1]:.2f} | {'yes' if s.buffer_before_s[1] >= 2.0 else 'no'} | {s.rungs[1]} |{'' if good else ' FAIL'}")
lines.append(f"\nALL CHECKS PASS: {ok}")
(HERE / "CHECK3.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
