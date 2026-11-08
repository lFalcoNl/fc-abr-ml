"""R19 browser port: fix A slot selection (session.fix_a_arm) and the page code's switches."""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))


def test_fix_a_slots(monkeypatch):
    import session
    monkeypatch.delenv("RD14_FIXA_SLOTS", raising=False)
    assert not session.fix_a_arm("svc:ml_s0")                                  # default: R15 / R18 behaviour
    monkeypatch.setenv("RD14_FIXA_SLOTS", "ml")
    assert session.fix_a_arm("svc:ml_s3") and not session.fix_a_arm("svc:ml_r15_s3")
    assert not session.fix_a_arm("svc:robustmpc") and not session.fix_a_arm("dashjs_bola")
    monkeypatch.setenv("RD14_FIXA_SLOTS", "ml_x,ml")
    assert session.fix_a_arm("svc:ml_x_s1") and session.fix_a_arm("svc:ml_s1")


def test_page_switches_present():
    js = (HERE / "arms.js").read_text()
    html = (HERE / "player.html").read_text()
    for needle in ("cfg.fix_a", "cfg.b1 !== false", "AbandonRequestsRule", "FCABR.firstFrame", "extra.sync", "clearScheduleTimer", "FcabrCaptureRule"):
        assert needle in js, needle
    for needle in ("first_frame_md", "presentationTime", "FCABR.firstFrame"):
        assert needle in html, needle
