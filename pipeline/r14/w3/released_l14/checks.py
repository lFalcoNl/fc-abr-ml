"""Checks (a) selftest (b) determinism + SSIM inputs on 3 windows + buffer clamp (c) 20-window sanity.
    nice -n 19 python3 -I checks.py [a|b|c|all]
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "round1"))
sys.path.insert(0, str(HERE))
import r1common as C  # noqa: E402
import released_l14 as R  # noqa: E402
L = R.L


def a() -> None:
    import released14 as rel
    print("ssim roundtrip max |db err|:", R.selfcheck_ssim())
    o = subprocess.run([sys.executable, "-I", str(rel.HERE / "released14.py"), "selftest"], capture_output=True, text=True, timeout=600)
    print("released14 selftest rc", o.returncode); print(o.stdout[-1500:], o.stderr[-300:])


def _decisions(pol, rule, w, tcp):
    log = []
    orig = pol._adapter.call if pol._adapter else None
    r = R.play_window(pol, rule, w, tcp)
    return r


def b() -> None:
    C.init()
    db, idx = R.ssim_tables()
    for i in (0, 2, 4):
        w = C.window("rp9", i)
        for arm in R.ARMS:
            outs = []
            for rep in range(2):
                pol, rule = R.build_released_l14(arm)
                seen = []
                pol.reset()
                ad = None
                orig_call = None

                import released14 as rel
                real_call = rel.Adapter.call

                def spy(self, msg, _s=seen, _rc=real_call):
                    _s.append(msg)
                    return _rc(self, msg)
                rel.Adapter.call = spy
                try:
                    r = R.play_window(pol, rule, w, C._W["tcp"])
                finally:
                    rel.Adapter.call = real_call
                outs.append((list(r["session"].rungs), seen))
                pol.close()
            same = outs[0][0] == outs[1][0]
            new = [m for m in outs[0][1] if m.get("cmd") == "new"][0]
            nk = len(new["ssim"])
            ok_tab = all(abs(new["ssim"][k][r_] - idx[r_][k % L.N_SEG]) < 1e-15 for k in range(nk) for r_ in range(L.N_RUNGS))
            ok_db = max(abs(R._cpp_ssim_db(new["ssim"][k][r_]) - db[r_][k % L.N_SEG]) for k in range(nk) for r_ in range(L.N_RUNGS))
            ok_sz = all(new["sizes"][k][r_] == round(L.SIZES_KBIT[r_][k % L.N_SEG] * 1000 / 8) for k in range(nk) for r_ in range(L.N_RUNGS))
            steps = [m for m in outs[0][1] if m.get("cmd") == "step"]
            ack_ok = all(abs(m["ack"]["ssim"] - idx[m["ack"]["rung"]][(m["decide"]["seg"] - 1) % L.N_SEG]) < 1e-15 for m in steps)
            maxbuf = max(m["decide"]["buffer_s"] for m in steps)
            print(f"win {i} {arm}: deterministic={same} n_rungs={len(outs[0][0])} table_ssim_ok={ok_tab} db_err={ok_db:.1e} "
                  f"sizes_ok={ok_sz} ack_ssim_ok={ack_ok} vdur={new['vduration']} nseg={nk} max_buf_fed={maxbuf:.1f}")
    # clamp: decisions at buffer 15 == 20 == 30 == 40 (fresh session per buffer; 3 TCP/throughput states)
    for arm in R.ARMS:
        pol, rule = R.build_released_l14(arm)
        pol.bind(None, 100)
        res = {}
        for tt, sz in ((300, 60000), (700, 270000), (1500, 600000)):
            for buf in (12.0, 14.9, 15.0, 20.0, 30.0, 40.0):
                pol.reset()
                pol._new_session()
                a = pol._adapter
                tcp = [20, 10, 20000, 30000, 600000]
                a.call({"cmd": "step", "ack": {"rung": 0, "ssim": idx[0][0], "size": 36000, "trans_time_ms": 400, "tcp": tcp},
                        "decide": {"seg": 1, "buffer_s": 3.0, "tcp": tcp}})
                res.setdefault((tt, sz), {})[buf] = a.call({"cmd": "step", "ack": {"rung": 3, "ssim": idx[3][1], "size": sz,
                    "trans_time_ms": tt, "tcp": tcp}, "decide": {"seg": 2, "buffer_s": buf, "tcp": tcp}})["rung"]
        print("clamp", arm, {k: v for k, v in res.items()}, "ALL_SAME_ABOVE_15:", all(len({v[b] for b in (15.0, 20.0, 30.0, 40.0)}) == 1 for v in res.values()))
        pol.close()


def c() -> None:
    C.init()
    import statistics as S
    tc = C._W["tcp"]
    pos = list(range(0, 40, 2))
    for arm in R.ARMS:
        pol, rule = R.build_released_l14(arm)
        ms = [R.play_window(pol, rule, C.window("rp9", i), tc)["m"] for i in pos]
        mean = {k: round(S.fmean(m[k] for m in ms if m[k] is not None), 3) for k in ms[0] if ms[0][k] is not None}
        print(arm, len(ms), {k: mean[k] for k in ("yin_qoe", "rebuffer_ratio", "vmaf_mean", "stall_count", "startup_s", "bitrate_kbps", "switches", "p1203") if k in mean})
        pol.close()


if __name__ == "__main__":
    for x in (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != "all" else "abc"):
        {"a": a, "b": b, "c": c}[x]()
