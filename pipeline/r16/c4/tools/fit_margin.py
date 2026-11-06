#!/usr/bin/env python3
"""R16 C4: fix the refill margin m from calib300 half A only (rule registered in LEDGER_C4 before use):
over A-half slow ML decisions (frozen R15 replay, identical to logged), playing, k >= 4, chosen rung >= 1, buffer < B = 4 s,
x = delivered throughput of that decision's own request / the forecast P20 (2 s mean capacity) it acted on;
m = 1 / Q20(x) - 1, rounded to 0.05, so that the P20 forecast scaled by 1/(1+m) is exceeded 20% of the time on A.
Also reports the same on half B (no use) and the firing preview (decision-level only, no outcomes)."""
import json, sys, statistics as st
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import characterise as C
