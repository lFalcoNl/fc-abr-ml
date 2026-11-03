#!/usr/bin/env python3
"""Tests of the released-code comparator arms (pipeline/r14/released14.py).

    python pipeline/r14/test_released14.py      (or python -m pytest pipeline/r14/test_released14.py)

* build integrity: puffer_adapter's stamp matches the vendored + shim files now, the CMake build compiles the vendored
  files in place (no copy, src/media-server not on the include path), and AFTER the build every vendored file is
  still byte-identical to third_party/manifest14.json;
* the adapter's own self-test decides on canned observations with all four algorithms;
* pass-through: for 2 000 random observations per registered arm, the arm's decision equals the answer of an
  independent raw adapter process fed the same messages (0 disagreements), i.e. the Python side returns the
  released code's rung verbatim;
* prohibited wrappers: a registered arm is a bare PufferArm: no StartupLowest / SendTimeBuffer / ``inner`` wrapper,
  no ``fetch_rule``; the simulator fetch for it never abandons;
* unit conversion: TCP fields round-trip with realplayer14/tcpinfo.fugu5; bytes / ms conversions.
"""
from __future__ import annotations

import json
import random
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import released14 as R  # noqa: E402
import vendor14  # noqa: E402


class FixedTCP:
    """A TCP source with per-chunk random (but fixed) fields, in ttp.py units (fugu13.TCPSource protocol)."""

    def __init__(self, seed: int) -> None:
        self.rng = random.Random(seed)
        self.v: dict[int, tuple[float, float, float, float, float]] = {}

    def observe(self, state: object) -> None:
        pass

    def at_send(self, k: int) -> tuple[float, float, float, float, float]:
        if k not in self.v:
            r = self.rng
            mr = r.uniform(0.005, 0.2)
            self.v[k] = (r.uniform(10, 2000), float(r.randint(10, 2000)), float(r.randint(0, 50)), mr, mr * r.uniform(1, 3))
        return self.v[k]


def _states(n: int, seed: int, n_rungs: int = 8):
    from abr.config import Config
    from abr.policy.base import State
    lad = Config().ladder
    rng = random.Random(seed)
    last = 0
    for k in range(1, n + 1):
        size = float(lad.real_sizes[last][(k - 1) % len(lad.real_sizes[last])])
        yield State(buffer_s=rng.uniform(0, 15), last_rung=last, throughput_kbps=1.0, throughput_history_kbps=(1.0,),
                    rtt_ms=50.0, lcb_kbps=1.0, playing=True, size_history_kbit=(size,),
                    download_history_s=(rng.choice([0.05, rng.uniform(0.1, 20)]),))
        last = rng.randrange(n_rungs)


def test_build_integrity() -> None:
    st = R.check_build()
    assert st["ttp"] is True
    assert vendor14.verify() == [], "vendored files changed by/after the build"
    cm = (R.SHIM / "CMakeLists.txt").read_text()
    assert "StanfordSNR/puffer@7694567162669c9067123bcf09c7f1a712f42e7e/src" in cm
    assert "media-server" not in cm.split("target_include_directories", 1)[1].split("\n")[0]
    for p in R.COMPILED:                       # every compiled upstream file is a manifest file
        assert R.PUFFER / p in vendor14.expected_files(json.loads(vendor14.MANIFEST.read_text())), p


def test_adapter_selftest() -> None:
    md = R.REPO / R.table()["comparators"]["fugu"]["params"]["model_dir"]["value"]
    r = subprocess.run([str(R.ADAPTER), "--selftest", str(md)], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and "SELFTEST OK (4 algorithms)" in r.stdout, r.stdout + r.stderr
    for a in ("linear_bba", "mpc", "robust_mpc", "puffer_ttp"):
        assert f"{a}:" in r.stdout


def test_pass_through() -> None:
    n_sess, per = 20, 100                      # 2 000 decisions per arm
    for name in R.registered():
        arm = R.build_released(name)
        raw = R.Adapter()
        bad = 0
        total = 0
        for s in range(n_sess):
            tcp = FixedTCP(1000 * s + 7)
            arm.bind(tcp, n_segments=per + 1)
            arm.reset()
            sent = []
            got = []
            for st in _states(per, s):
                k = arm.k + 1
                obs = R.observation_from_state(st, arm, k)
                got.append(arm.decide(st))
                sent.append(obs)
            sizes, ssim = R.media_table(arm.lad, arm.ssim_raw, per + 1)
            raw.call({"cmd": "new", "abr": arm.abr_name, "config": arm.abr_config, "timescale": R.TIMESCALE,
                      "vduration": arm.vduration, "formats": arm.formats, "sizes": sizes, "ssim": ssim})
            for g, obs in zip(got, sent):
                total += 1
                bad += int(raw.call(obs)["rung"] != g)
        raw.close()
        arm.close()
        assert total == n_sess * per and bad == 0, f"{name}: {bad} of {total} decisions differ from the adapter"


def test_no_prohibited_wrappers() -> None:
    from abr.config import Config
    from abr.eval.abandon import fetch_a1
    t = R.table()
    for name in R.registered():
        arm = R.build_released(name)
        assert type(arm) is R.PufferArm, type(arm)
        for attr in ("fetch_rule", "inner"):
            assert not hasattr(arm, attr), f"{name} has {attr}"
        assert "startup_lowest" not in arm.name and "sendbuf" not in arm.name
        c = t["comparators"][name]
        assert c["startup_wrapper"] is None and c["fetch_rule"].startswith("none")
        arm.close()
    src = Path(R.__file__).read_text()
    head = src.split("# ---------------------------------------------------------------------------------------------------- parity")[0]
    for bad in ("StartupLowest", "SendTimeBuffer", "SendBuffer", "fetch_a1(", "min(buf"):
        assert bad not in head, f"released14 arm code mentions {bad}"
    from abr.data.traces import Trace, TraceSample  # noqa: F401
    lad = Config().ladder

    class T:                                   # a collapsing link: A1 would abandon, fetch_none must not
        tick_s = 1.0
        samples = [type("S", (), {"bandwidth_kbps": 20000.0})()] * 2 + [type("S", (), {"bandwidth_kbps": 50.0})()] * 600
    sizes = [lad.bitrates_kbps[r] * lad.segment_duration_s for r in range(lad.n_rungs)]
    f = R.fetch_none(T, 0.0, 7, sizes, 0.05, 4.004, 3.0, True, False)
    assert not f.abandoned and f.rung == 7
    a = fetch_a1(T, 0.0, 7, sizes, 0.05, 4.004, 3.0, True, False)
    assert a.abandoned, "fixture should make A1 abandon"
    g = fetch_a1(T, 0.0, 0, sizes, 0.05, 4.004, 3.0, True, False)
    assert R.fetch_none(T, 0.0, 0, sizes, 0.05, 4.004, 3.0, True, False) == g


def test_unit_conversion() -> None:
    sys.path.insert(0, str(R.REPO / "realplayer14"))
    from tcpinfo import fugu5
    rng = random.Random(3)
    for _ in range(1000):
        t = {"cwnd": float(rng.randint(1, 5000)), "in_flight": float(rng.randint(0, 500)),
             "min_rtt_us": float(rng.randint(100, 10**6)), "rtt_us": float(rng.randint(100, 2 * 10**6)),
             "delivery_rate_Bps": float(rng.randint(0, 10**9))}
        assert R.tcp_ints(fugu5(t)) == [int(t["cwnd"]), int(t["in_flight"]), int(t["min_rtt_us"]), int(t["rtt_us"]),
                                        int(t["delivery_rate_Bps"])]
    st = next(_states(1, 0))
    arm = R.build_released("bba")
    arm.bind(FixedTCP(0), n_segments=10)
    obs = R.observation_from_state(st, arm, 1)
    assert obs["ack"]["size"] == round(st.size_history_kbit[-1] * 125)
    assert obs["ack"]["trans_time_ms"] == round(st.download_history_s[-1] * 1000)
    assert obs["decide"] == {"seg": 1, "buffer_s": st.buffer_s, "tcp": R.tcp_ints(arm.tcp.at_send(1))}
    arm.close()


if __name__ == "__main__":
    fails = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS {name}")
            except AssertionError as e:
                fails += 1
                print(f"FAIL {name}: {e}")
    print("OK" if not fails else f"{fails} FAILED")
    sys.exit(1 if fails else 0)
