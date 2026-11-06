"""FcabrSession (decider14) adds no logic: the /decide and /progress answers through the decider's wire handler are identical to fcabr's own BrowserSession."""
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "realplayer13"), str(ROOT / "abr_v2" / "src"), str(ROOT / "pipeline"), str(ROOT / "pipeline" / "r14" / "fcabr")]
os.environ["RD14_ML"] = "fcabr"
os.environ["RD14_FCABR_CONFIG"] = str(ROOT / "pipeline/r14/fcabr/fcabr/configs/srch_abm_rqbins1_never_j2_k76.json")
os.environ["RD14_FCABR_ALLOW_UNFROZEN"] = "1"          # the tests run before any freeze manifest exists; the frozen path is tested below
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
    a = drive(D.make_session("ml_s2", "t"), True)
    ctl = Controller.build(seed=2, config=os.environ["RD14_FCABR_CONFIG"])
    b = drive(BrowserSession(ctl), False)
    assert a == b
    ms = D.make_session("ml_s2", "t")
    lat = []
    buf = 2.0
    for k in range(1, 40):
        t = time.perf_counter()
        D.answer(ms, {"path": "/decide", "k": k, "buffer_s": buf, "playing": True,
                      "last": {"rung": 3, "bytes": 100000, "fetch_s": 0.6, "final_s": 0.5, "ttfb_s": 0.06, "abandoned": False}})
        lat.append((time.perf_counter() - t) * 1000)
    lat.sort()
    assert lat[int(0.99 * (len(lat) - 1))] < 50.0, lat[-3:]


def test_handle_loop_over_a_socket():
    """The decider's own per-connection loop (handle) with an FcabrSession: /decide and /progress over a socket pair, as the browser sends them."""
    import json
    import socket
    import threading
    a, b = socket.socketpair()
    th = threading.Thread(target=D.handle, args=(b,), daemon=True)
    th.start()
    f = a.makefile("rw")
    f.write(json.dumps({"policy": "ml_s2", "sid": "t"}) + "\n"); f.flush(); f.readline()
    def call(body):
        f.write(json.dumps(body) + "\n"); f.flush()
        return json.loads(f.readline())
    r0 = call({"path": "/decide", "k": 0, "buffer_s": 0.0, "playing": False, "last": None})
    assert r0["rung"] in range(8) and "meta" in r0
    r1 = call({"path": "/decide", "k": 1, "buffer_s": 2.0, "playing": True, "last": {"rung": r0["rung"], "bytes": 90000, "fetch_s": 0.5, "final_s": 0.4, "ttfb_s": 0.06, "abandoned": False}})
    assert r1["rung"] in range(8)
    if r1["check"]:
        p = call({"path": "/progress", "sec": 1.0, "got_kbit": 600.0, "ttfb_s": 0.06, "buffer_s": 2.0})
        assert p["abandon"] in (True, False) and "prob" in p
    a.close()
    th.join(timeout=5)


def test_no_fallback_and_frozen_required(monkeypatch):
    import pytest
    monkeypatch.delenv("RD14_ML")
    with pytest.raises(RuntimeError):
        D.make_session("ml_s0", "t")                       # no silent candidate14 fallback
    monkeypatch.setenv("RD14_ML", "fcabr")
    monkeypatch.delenv("RD14_FCABR_CONFIG")
    with pytest.raises(RuntimeError):
        D.make_session("ml_s0", "t")                       # config must be explicit
    monkeypatch.setenv("RD14_FCABR_CONFIG", os.environ.get("RD14_FCABR_CONFIG", str(ROOT / "pipeline/r14/fcabr/fcabr/configs/srch_abm_rqbins1_never_j2_k76.json")))
    monkeypatch.delenv("RD14_FCABR_ALLOW_UNFROZEN")
    with pytest.raises(Exception):
        D.make_session("ml_s0", "t")                       # no frozen manifest in the repo yet: verify() must stop the decider


def test_meta_carries_tree_hash():
    ms = D.make_session("ml_s1", "t")
    assert len(ms.meta["tree_sha256"]) == 64 and ms.meta["frozen_verified"] is False


def test_gate_refuses_rows_without_tree_hash(tmp_path):
    import importlib.util, json
    spec = importlib.util.spec_from_file_location("gate14", ROOT / "pipeline/realdash14/launch/gate14.py")
    G = importlib.util.module_from_spec(spec); sys.modules["gate14"] = G; spec.loader.exec_module(G)
    good = {"i": 1, "arms": {"ml": {"tree_sha256": "a" * 64}, "fugu": {}}}
    f = tmp_path / "r.jsonl"
    f.write_text(json.dumps(good) + "\n"); G.check_rows_tree(f)
    f.write_text(json.dumps({"i": 2, "arms": {"ml": {"tree_sha256": None}}}) + "\n")
    import pytest
    with pytest.raises(G.Refuse):
        G.check_rows_tree(f)
    f.write_text(json.dumps(good) + "\n" + json.dumps({"i": 3, "arms": {"ml": {"tree_sha256": "b" * 64}}}) + "\n")
    with pytest.raises(G.Refuse):
        G.check_rows_tree(f)


def test_fast_switch_in_decide_reply(monkeypatch):
    """handle() adds this decision's fastSwitch setting to the /decide reply when the session has one (fcabr N3), and nothing otherwise."""
    import json, socket, threading
    from types import SimpleNamespace

    class Stub:
        rule = "ml"; checking = False
        def __init__(self, fs):
            self.ps = SimpleNamespace(segment_index=0); self.policy = SimpleNamespace(k=None); self.abandon = None; self.meta = {}
            if fs is not None:
                self.fast_switch = fs
        def record(self, d): pass
        def decide(self, b, p): return 3
    for fs, expect in ((False, False), (True, True), (None, "absent")):
        monkeypatch.setattr(D, "make_session", lambda policy, sid, _fs=fs: Stub(_fs))
        a, b = socket.socketpair()
        th = threading.Thread(target=D.handle, args=(b,), daemon=True); th.start()
        f = a.makefile("rw"); f.write(json.dumps({"policy": "ml_s0", "sid": "t"}) + "\n"); f.flush(); f.readline()
        f.write(json.dumps({"path": "/decide", "k": 1, "buffer_s": 2.0, "playing": True, "last": None}) + "\n"); f.flush()
        r = json.loads(f.readline())
        assert (r.get("fast_switch", "absent")) == expect, (fs, r)
        a.close(); th.join(timeout=5)


def test_meta_on_first_decide_even_when_k0_never_comes():
    """dash.js starts segment 0 without consulting the rule: the session meta (tree hash) must come with the FIRST /decide, whatever its k."""
    import json, socket, threading
    a, b = socket.socketpair()
    th = threading.Thread(target=D.handle, args=(b,), daemon=True); th.start()
    f = a.makefile("rw"); f.write(json.dumps({"policy": "ml_s2", "sid": "t"}) + "\n"); f.flush(); f.readline()
    f.write(json.dumps({"path": "/decide", "k": 1, "buffer_s": 2.0, "playing": True,
                        "last": {"rung": 2, "bytes": 90000, "fetch_s": 0.5, "final_s": 0.4, "ttfb_s": 0.06, "abandoned": False}}) + "\n"); f.flush()
    r1 = json.loads(f.readline())
    assert len(r1["meta"]["tree_sha256"]) == 64
    f.write(json.dumps({"path": "/decide", "k": 2, "buffer_s": 3.0, "playing": True,
                        "last": {"rung": r1["rung"], "bytes": 90000, "fetch_s": 0.5, "final_s": 0.4, "ttfb_s": 0.06, "abandoned": False}}) + "\n"); f.flush()
    assert "meta" not in json.loads(f.readline())
    a.close(); th.join(timeout=5)


def test_variant_names_resolve_with_identity_hash(monkeypatch):
    """R16 screen: a bare variant name builds the variant controller, verifies the frozen BASE, and logs the variant's identity hash (not the base tree hash)."""
    import sys
    sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "fcabr"))
    from fcabr.variants import named
    base = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
    for nm in (base, base + "_bm0.3", base + "_bro0.0188", base + "_rfB4_m0.2"):
        monkeypatch.setenv("RD14_FCABR_CONFIG", nm)
        monkeypatch.delenv("RD14_FCABR_ALLOW_UNFROZEN", raising=False)
        ds = D.fcabr_session("ml_s0")
        assert ds.meta["config"] == nm and ds.meta["frozen_verified"] is True and ds.meta["base"] == base
        assert ds.meta["tree_sha256"] == named.tree_sha256(nm)
        assert ds.meta["variant"] == (nm != base)
    assert named.tree_sha256(base + "_bm0.3") != named.tree_sha256(base)
