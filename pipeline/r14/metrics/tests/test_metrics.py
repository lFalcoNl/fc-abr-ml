import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cta2066
import p1203_inputs
import score_session
import yin_qoe


def seg(i, rung, nbytes, t):
    return {"t": t, "type": "segment_loaded", "index": i, "rung": rung, "bytes": nbytes, "media_duration_s": 4.0, "t_request_ms": t - 100}


def make():
    # play at 0, first frame 1000ms; stall 5000->7000 ms; switch 0->2; end at media 12 s (3 segs played, 4th fetched only)
    return [{"t": 0, "type": "play_request"}, {"t": 1000, "type": "first_frame"}, {"t": 1000, "type": "playing"},
            seg(0, 0, 100000, 900), seg(1, 0, 100000, 2000), {"t": 5000, "type": "waiting"}, {"t": 7000, "type": "playing"},
            {"t": 7100, "type": "quality_change", "from_rung": 0, "to_rung": 2}, seg(2, 2, 400000, 7000), seg(3, 2, 400000, 8000),
            {"t": 20000, "type": "session_end", "media_time_s": 12.0}]


def test_cta():
    m = cta2066.metrics(make(), [200, 400, 800])
    assert m["startup_time_s"] == 1.0
    assert m["stall_count"] == 1 and m["stall_duration_s"] == 2.0
    assert m["rebuffer_ratio"] == pytest.approx(2 / 14)
    assert m["delivered_bitrate_kbps"] == pytest.approx((100000 * 2 + 400000) * 8 / 12 / 1e3)   # seg 3 not played
    assert m["switch_count"] == 1 and m["switch_magnitude_rungs"] == 2 and m["switch_magnitude_kbps"] == 600


def test_open_stall_and_no_stall():
    log = make()[:-1] + [{"t": 9000, "type": "waiting"}, {"t": 20000, "type": "session_end", "media_time_s": 12.0}]
    assert cta2066.stalls(log)[-1] == (9.0, 11.0)
    assert cta2066.metrics([e for e in make() if e["type"] not in ("waiting",)])["stall_count"] == 0


def test_yin():
    assert yin_qoe.linear_qoe([1000, 3000], 0, 0, 1, 3000, 3000) == (4000 - 2000) / 2
    assert yin_qoe.yin_bitrate_qoe([1000], 1.0, 0.5) == 1000 - 3000 * 1.5
    assert yin_qoe.yin_vmaf_qoe([80, 90], 1.0, 0.0) == (170 - 10 - 100) / 2


def test_p1203_input():
    i = p1203_inputs.p1203_input(make())
    assert i["IGen"]["displaySize"] == "1920x1080" and i["I11"]["segments"] == []
    assert [s["bitrate"] for s in i["I13"]["segments"]] == [200, 200, 800]
    assert i["I13"]["segments"][0]["codec"] == "h264" and i["I13"]["segments"][0]["resolution"] == "416x174" and i["I13"]["segments"][2]["start"] == 8.0
    assert i["I23"]["stalling"] == [[0.0, 1.0], [4.0, 2.0]]       # startup at 0; stall after 4 s of media


def test_score():
    v = {"per_segment": {"0": [50.0] * 60, "2": [70.0] * 60}}
    m = score_session.score(make(), v)
    assert m["vmaf_mean"] == pytest.approx((50 + 50 + 70) / 3)
    assert m["yin_qoe_vmaf"] is not None and m["stall_count"] == 1


def test_all_ten_and_worst():
    v = {"per_segment": {"0": [50.0] * 60, "2": [70.0] * 60}}
    m = score_session.score(make(), v)
    for k in ("vmaf_mean", "p1203_o46", "rebuffer_ratio", "stall_count", "stall_duration_s", "startup_time_s",
              "delivered_bitrate_kbps", "switch_count", "yin_qoe_bitrate", "yin_qoe_vmaf"):
        assert k in m
    assert m["worst_stall_s"] == 2.0 and m["worst_segment_vmaf"] == 50.0 and m["worst_switch_step_rungs"] == 2
    assert m["worst_segment_bitrate_kbps"] == pytest.approx(200.0)


def test_real_table_and_primary():
    import json
    t = json.loads((Path(__file__).resolve().parents[2] / "media" / "vmaf_table.json").read_text())
    assert len(t["per_segment"]) == 8 and all(len(v) == 76 for v in t["per_segment"].values())
    means = [sum(v) / len(v) for _, v in sorted(t["per_segment"].items(), key=lambda kv: int(kv[0]))]
    assert all(0 <= x <= 100 for x in means) and means == sorted(means)   # VMAF rises with rung
    log = [{"t": 0, "type": "play_request"}, {"t": 500, "type": "first_frame"}, {"t": 500, "type": "playing"},
           {"t": 600, "type": "segment_loaded", "index": 0, "rung": 3, "bytes": t["sizes_bytes"]["3"][0], "media_duration_s": 2.0, "t_request_ms": 500},
           {"t": 3000, "type": "session_end", "media_time_s": 2.0}]
    m = score_session.score(log, t)
    assert m["primary"]["vmaf_mean"] == pytest.approx(t["per_segment"]["3"][0])
    assert m["primary"]["rebuffer_ratio"] == 0.0


def test_yin_nominal_ladder_rate_and_weights():
    """DECISIONS 17:20Z item 6: q = nominal ladder rate of the rung played, not the delivered bytes."""
    m = score_session.score(make())
    q = [145.0, 145.0, 730.0]                                     # rungs 0, 0, 2 of LADDER_KBPS (3 played)
    smooth = 730.0 - 145.0
    assert m["yin_qoe_bitrate"] == pytest.approx((sum(q) - smooth - 3000 * 2.0 - 3000 * 1.0) / 3)
    assert m["yin_qoe_bitrate_avoid_rebuffering"] == pytest.approx((sum(q) - smooth - 6000 * 2.0 - 6000 * 1.0) / 3)
    assert m["yin_qoe_bitrate_avoid_instability"] == pytest.approx((sum(q) - 3 * smooth - 3000 * 3.0) / 3)
    dl = [100000 * 8 / 4 / 1e3] * 2 + [400000 * 8 / 4 / 1e3]
    assert m["yin_qoe_bitrate_delivered"] == pytest.approx((sum(dl) - (dl[2] - dl[0]) - 9000) / 3)
    assert yin_qoe.WEIGHTS["avoid_rebuffering"] == (1.0, 6000.0, 6000.0)


def test_ssim_puffer_objective_and_bytes():
    s = {"ssim_db": {"0": [10.0] * 60, "2": [16.0] * 60}}
    log = make()
    log.insert(-1, seg(1, 2, 400000, 9000))                       # fastSwitch re-download of index 1 at rung 2
    m = score_session.score(log, ssim=s)
    sd = [10.0, 16.0, 16.0]
    assert m["ssim_db_mean"] == pytest.approx(14.0)
    assert m["ssim_db_abs_change"] == pytest.approx(6.0 / 2)
    assert m["ssim_db_switch_part"] == pytest.approx(6.0 / 2) and m["ssim_db_rungmix_part"] == 0.0   # rungs 0, 2, 2
    assert m["ssim_db_switch_part"] + m["ssim_db_rungmix_part"] == pytest.approx(m["ssim_db_abs_change"])
    assert m["puffer_objective"] == pytest.approx((sum(sd) - 1 * 6.0 - 20 * 2.0) / 3)   # stall 2 s; startup not in it
    assert m["total_bytes"] == 100000 * 2 + 400000 * 3 and m["redownload_bytes"] == 100000
    assert yin_qoe.PUFFER_SSIM_DIFF_COEFF == 1.0 and yin_qoe.PUFFER_REBUFFER_LENGTH_COEFF == 20.0
    assert score_session.score(make())["ssim_db_mean"] is None
    assert score_session.score(make())["ssim_db_switch_part"] is None


def test_ssim_switch_part_matches_w3_split():
    """R15 owner decision: switch part = W3 Stage 0 split() (claude/r14-w3 138f64b5 stage0.py, copied below as the
    reference); switch + rung-mix == ssim_db_abs_change on a session with same-rung content variation and switches."""
    def w3_split(rungs, ss):     # verbatim from pipeline/r14/w3/cand15/stage0.py (ss = ssim_table["ssim_db"])
        sd = [ss[str(r)][i] for i, r in enumerate(rungs)]
        n = len(sd) - 1
        mix = sum(abs(b - a) for (a, b), r0, r1 in zip(zip(sd, sd[1:]), rungs, rungs[1:]) if r0 == r1) / n
        sw = sum(abs(b - a) for (a, b), r0, r1 in zip(zip(sd, sd[1:]), rungs, rungs[1:]) if r0 != r1) / n
        return mix, sw
    ss = {"0": [10.0, 11.0, 9.5, 10.0, 12.0], "2": [16.0, 15.0, 17.5, 16.0, 15.5]}
    rungs = [0, 0, 2, 2, 0]
    log = [{"t": 0, "type": "play_request"}, {"t": 1000, "type": "first_frame"}, {"t": 1000, "type": "playing"}]
    log += [seg(i, r, 100000, 900 + 1000 * i) for i, r in enumerate(rungs)]
    log += [{"t": 30000, "type": "session_end", "media_time_s": 20.0}]
    m = score_session.score(log, ssim={"ssim_db": ss})
    mix, sw = w3_split(rungs, ss)
    assert (m["ssim_db_rungmix_part"], m["ssim_db_switch_part"]) == pytest.approx((mix, sw))
    assert sw == pytest.approx((6.5 + 4.0) / 4) and mix == pytest.approx((1.0 + 1.5) / 4)
    assert m["ssim_db_switch_part"] + m["ssim_db_rungmix_part"] == pytest.approx(m["ssim_db_abs_change"])
