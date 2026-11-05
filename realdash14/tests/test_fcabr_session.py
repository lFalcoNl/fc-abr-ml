"""FcabrSession (decider14) adds no logic: the /decide and /progress answers through the decider's wire handler are identical to fcabr's own BrowserSession."""
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "realplayer13"), str(ROOT / "abr_v2" / "src"), str(ROOT / "pipeline"), str(ROOT / "pipeline" / "r14" / "fcabr")]
os.environ.setdefault("RD14_ML", "fcabr")
import decider14 as D  # noqa: E402
from fcabr import Controller  # noqa: E402
from fcabr.adapters import BrowserSession  # noqa: E402


def drive(session_like, wire):
    """The same synthetic session through either surface; returns the list of rungs and abandon answers."""
    out = []
    buf = 2.0
    for k in range(0, 40):
        last = None if k == 0 else {"rung": out[-1][0] if out else 2, "bytes": 90000 + 4000 * (k % 7), "fetch_s": 0.6 + 0.03 * (k % 5), "final_s": 0.5 + 0.02 * (k % 5),
                                    "ttfb_s": 0.06, "abandoned": False}
        if wire:
            rep = D.answer(session_like, {"path": "/decide", "k": k, "buffer_s": buf, "playing": k > 0, "last": last})
            rung = rep["rung"]
            chk = rep["check"]
        else:
            if last:
                session_like.record(last["rung"], last["bytes"] * 8 / 1000.0, last["fetch_s"], last["final_s"], last["ttfb_s"])
            rung = session_like.decide(buf, k > 0)
            chk = session_like.checking
        ab = []
        if chk:
            for sec in (1.0, 2.0):
                if wire:
                    ab.append(D.answer(session_like, {"path": "/progress", "sec": sec, "got_kbit": 700.0 * sec, "ttfb_s": 0.06, "buffer_s": buf})["abandon"])
                else:
                    ab.append(bool(session_like.check(sec, 700.0 * sec, 0.06, buf)))
        out.append((rung, tuple(ab)))
        buf = min(12.0, max(0.5, buf + 0.4 * ((k % 3) - 0.9)))
    return out


def test_wire_equals_browsersession_and_latency():
    a = drive(D.FcabrSession("ml_s2"), True)
    ctl = Controller.build(seed=2)
    b = drive(BrowserSession(ctl), False)
    assert a == b
    ms = D.FcabrSession("ml_s2")
    lat = []
    buf = 2.0
    for k in range(1, 40):
        t = time.perf_counter()
        D.answer(ms, {"path": "/decide", "k": k, "buffer_s": buf, "playing": True,
                      "last": {"rung": 3, "bytes": 100000, "fetch_s": 0.6, "final_s": 0.5, "ttfb_s": 0.06, "abandoned": False}})
        lat.append((time.perf_counter() - t) * 1000)
    lat.sort()
    assert lat[int(0.99 * (len(lat) - 1))] < 50.0, lat[-3:]
