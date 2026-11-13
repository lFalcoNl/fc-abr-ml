#!/usr/bin/env python3
"""Decision worker of one lane (a Unix socket), for the dash.js harness.

    python realdash14/decider14.py --socket /tmp/rd14_decider0.sock

Same JSON-lines protocol as ``realplayer13/decider.py`` (first line ``{"policy", "sid"}``; then /decide and /progress calls
that the dash.js custom rules forward). Policies:
- ``robustmpc`` / ``fugu``: Puffer's released code (pin 7694567) behind the C++ I/O-only shim (``released14.build_released``);
  Fugu reads TCP_INFO from the segment server (``control.RealTCP``); no abandonment (as published);
- ``ml_s<k>``: the ML candidate (``control.MeasuredSession``: planner + learned abandon rule) in the Python decision service.
  (The in-browser ONNX build of the same model is the ``ml_onnx`` arm; this service is its offline reference.)
- ``bba``: unused placeholder for the native dash.js arms (they never call the service).
- ``pensieve`` (R20): Pensieve's released actor network and decision rule (hongzimao/pensieve @1120bb17), retrained on this ladder
  (pipeline/r14/pensieve20, r20_work/pensieve/PENSIEVE_PORT.md); no abandonment (as the Puffer arms); one warm-up forward pass
  when the session is created, i.e. before the player page starts the clock.
Every /progress answer carries the abandon trigger's probability (per-second logging for the ML arm).
"""
from __future__ import annotations

import argparse
import json
import re
import os
import socket
import sys
import threading
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "realplayer13"))
sys.path.insert(0, str(ROOT / "third_party" / "itu_p1203"))        # vendored P.1203 (p4.py needs it at import)
sys.path.insert(0, str(ROOT / "pipeline" / "r14"))

from control import Download, MeasuredSession, RealTCP  # noqa: E402
from decider import answer  # noqa: E402  (realplayer13/decider.py, unchanged)
answer_orig = answer

def _wrap_adapter_log() -> None:
    """RD14_ADAPTER_MSGLOG=DIR: log every message sent to the C++ shim and its reply (parity debugging; no effect on decisions)."""
    d = os.environ.get("RD14_ADAPTER_MSGLOG")
    if not d:
        return
    import released14
    Path(d).mkdir(parents=True, exist_ok=True)
    orig = released14.Adapter.call

    def call(self, msg):
        r = orig(self, msg)
        with open(Path(d) / f"adapter_{os.getpid()}_{id(self)}.jsonl", "a") as fh:
            fh.write(json.dumps({"msg": {k: v for k, v in msg.items() if k not in ("sizes", "ssim")}, "reply": r}) + "\n")
        return r
    released14.Adapter.call = call


W3_SIM = ROOT / "pipeline" / "r14" / "w3" / "sim14"
CAND = os.environ.get("RD14_CANDIDATE", "sw15")           # the frozen ML candidate (W3): sw15 (supersedes q4, n2); pinned by SHARED
VARIANT = W3_SIM / "frozen" / f"{CAND}_variant.json"
SHARED = W3_SIM / "frozen" / f"r14_shared_{CAND}.json"


def abandon_from_spec(spec: dict, policy: Any) -> Any:
    """``control.make_abandon`` for a spec dict (the frozen candidate's): the learned11 trigger of abr.eval.abandon11, one per seed."""
    from abr.eval.abandon11 import Learned11
    from abr.policy.stallnet import StallNet
    rule, args = spec["abandon"]
    if rule != "learned11" or "refetch_frac" in spec:
        raise ValueError(f"unsupported abandon rule in the frozen spec: {rule}")
    ts, margin, fill, guard, min_k, smk, persist = args
    return Learned11(policy, StallNet(str(ROOT / spec["abandon_net"])), float(spec["abandon_threshold"]) * ts, margin, fill, guard, min_k, smk, int(persist))


class CandidateSession(MeasuredSession):
    """The ML arm on the R14 media: W3's candidate14.build() (frozen variant, R14 ladder, hash-checked models and code) with the same
    MeasuredSession bookkeeping as every arm. Asserts that the candidate's ladder (2.0 s, 8 rungs, sizes) is exactly media_spec.json."""

    def __init__(self, name: str, sid: str = "") -> None:
        os.environ.setdefault("LADDER14_BASE", str(ROOT))
        sys.path.insert(0, str(W3_SIM))
        import candidate14
        from abr.config import Config
        from abr.eval.simulator import PlayerState
        from abr.policy.lcb import ConformalLCB
        from p4 import sim_config
        cand = candidate14.build(name, str(VARIANT), str(SHARED))
        spec = media_spec()
        assert spec is not None, "the candidate runs on the R14 media only (RD14_MEDIA_SPEC)"
        lad = Config().ladder
        assert lad.n_rungs == 8 and abs(lad.segment_duration_s - spec["segment_duration_s"]) < 1e-9 and lad.segment_duration_s == 2.0
        for r in range(8):
            for k in range(spec["n_segments"]):
                assert abs(lad.real_sizes[r][k] - spec["sizes_bytes"][r][k] * 8 / 1000) < 1e-6, (r, k)
        self.cand, self.ladder = cand, lad
        self.window = sim_config(True).feature.window
        self.policy = cand.policy
        self.abandon = candidate14.stepwise_abandon(cand)              # the step-function form of the candidate's own rule (W3, as realplayer13/control.make_abandon)
        self.ps = PlayerState(lcb=ConformalLCB(sim_config(True).policy.step_delta))
        self.policy.reset()
        self.first_rung = cand.decide_first()                          # q4 picks its own first segment (ML design choice); the comparators keep theirs
        self.meta = {"candidate_sha256": cand.frozen["sha256"], "variant_sha256": cand.frozen["variant_sha256"], "variant_id": cand.frozen["variant_id"],
                     "spec_key": cand.key, "first_rung": self.first_rung, "ladder_kbps": list(lad.bitrates_kbps), "segment_s": lad.segment_duration_s,
                     "buffer_cap_s": lad.buffer_cap_s, "startup_buffer_s": lad.startup_buffer_s,
                     "sizes_sha256": cand.frozen["media"]["real_sizes_sha256"], "abr_v2_src_tree_sha256": cand.frozen["abr_v2_src_tree_sha256"]}


RELEASED = ("robustmpc", "fugu")
N_SEGMENTS = 60
LOG_LOCK = threading.Lock()
LOG: Path | None = None
_NO_R20 = object()
ACCEL: dict = {}                                            # fcabr_accel record (module sha256, numba version) when RD14_FCABR_ACCEL=1


class LoggedTCP(RealTCP):
    """RealTCP that remembers every reading it hands to the algorithm (logged with the decision, replayed in the parity test)."""

    def __init__(self, sid: str) -> None:
        super().__init__(sid)
        self.calls: list[list[Any]] = []

    def at_send(self, k: int) -> Any:
        v = super().at_send(k)
        self.calls.append([k, list(v)])
        return v


class ReleasedSession(MeasuredSession):
    """MeasuredSession's bookkeeping with Puffer's released algorithm as the policy (no abandonment)."""

    def __init__(self, name: str, sid: str = "") -> None:
        from abr.config import Config
        from abr.eval.simulator import PlayerState
        from abr.policy.lcb import ConformalLCB
        from p4 import sim_config
        import released14
        sc = sim_config(True)
        self.ladder = Config().ladder
        self.window = sc.feature.window
        spec = media_spec()
        if spec is None:
            self.policy = released14.build_released(name)
        else:                                          # the R14 media: ladder, sizes and SSIM from media_spec.json
            from dataclasses import replace
            released14.verify_vendor()
            c = released14.table()["comparators"][name]
            cfg = dict(c["abr_config"])
            if "model_dir" in cfg:
                cfg["model_dir"] = str(ROOT / cfg["model_dir"])
            lad = replace(self.ladder, bitrates_kbps=tuple(round(b) for b in spec["bitrates_kbps"]),
                          segment_duration_s=spec["segment_duration_s"],
                          real_sizes=tuple(tuple(x * 8 / 1000 for x in row) for row in spec["sizes_bytes"]))
            self.ladder = lad
            self.policy = released14.PufferArm(name, c["abr_name"], cfg, lad, spec["ssim"],
                                               [list(map(int, r.split("x"))) for r in spec["resolutions"]])
        self.abandon = None
        self.ps = PlayerState(lcb=ConformalLCB(sc.policy.step_delta))
        self.policy.reset()
        self.policy.bind(LoggedTCP(sid), (spec or {}).get("n_segments", N_SEGMENTS))


PENSIEVE = ("pensieve",)
_PENSIEVE_MOD: Any = None


class PensieveSession(MeasuredSession):
    """MeasuredSession's bookkeeping with Pensieve as the policy (svc arm like RobustMPC / Fugu: no abandonment, one decision per new
    segment, dash.js's start rung at segment 0). The policy keeps the released rolling state; ``decide`` reads last_rung, buffer_s and the
    last download's size and fetch time from the MeasuredSession state (the same physics-v4 State the simulator builds)."""

    def __init__(self, name: str, sid: str = "") -> None:
        global _PENSIEVE_MOD
        from abr.config import Config
        from abr.eval.simulator import PlayerState
        from abr.policy.lcb import ConformalLCB
        from p4 import sim_config
        if _PENSIEVE_MOD is None:
            sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "pensieve20"))
            import pensieve20
            _PENSIEVE_MOD = pensieve20
        sc = sim_config(True)
        self.window = sc.feature.window
        spec = media_spec()
        if spec is None:
            raise RuntimeError("pensieve runs on the R14 media only (RD14_MEDIA_SPEC)")
        from dataclasses import replace
        self.ladder = replace(Config().ladder, segment_duration_s=spec["segment_duration_s"],
                              real_sizes=tuple(tuple(x * 8 / 1000 for x in row) for row in spec["sizes_bytes"]))
        n_video = int(os.environ.get("RD14_PENSIEVE_N", "50"))      # video length the policy was trained for (sim14.K = 50 segments of play)
        self.policy = _PENSIEVE_MOD.PensievePolicy([list(r) for r in self.ladder.real_sizes], n_video)
        self.abandon = None
        self.ps = PlayerState(lcb=ConformalLCB(sc.policy.step_delta))
        self.policy.reset()
        self.meta = {"arm": "pensieve", "weights_sha256": json.loads(_PENSIEVE_MOD.META.read_text())["actor_npz_sha256"], "n_video": n_video}

    def warmup(self) -> None:
        """Warm-up before the clock: one throw-away forward pass; the session state and its RNG are untouched."""
        t0 = time.perf_counter()
        self.policy.warmup()
        self.meta["warmup_ms"] = round((time.perf_counter() - t0) * 1000, 3)


def media_spec() -> dict | None:
    p = os.environ.get("RD14_MEDIA_SPEC")
    return json.loads(Path(p).read_text()) if p else None


def _decide_with_first(self, buffer_s: float, playing: bool) -> int:
    """MeasuredSession.decide with the candidate's own first rung at segment 0 (everything else unchanged)."""
    from abr.eval.simulator import build_state, sizes_ahead
    self.ps.buffer_s, self.ps.playing = buffer_s, playing
    if self.ps.segment_index == 0:
        rung = max(0, min(self.ladder.n_rungs - 1, int(self.first_rung)))
    else:
        st = build_state(self.ps, None, self.window, None, "v4", self.ladder)
        rung = max(0, min(self.ladder.n_rungs - 1, int(self.policy.decide(st))))
    row = sizes_ahead(self.ps, self.ladder, 1)[0]
    self._request = (rung, [row[r] for r in range(self.ladder.n_rungs)], playing)
    return rung


CandidateSession.decide = _decide_with_first


ML_POLICY = re.compile(r"^ml(?:_([A-Za-z0-9]+))?_s(\d+)$")        # ml_s<k> (the default config) or ml_<label>_s<k> (R17: one ML config per slot, RD14_ML_CONFIGS)


def fcabr_config_for(name: str) -> tuple[str, int]:
    """(config / variant name, seed) of an ML policy name. ml_s<k> -> RD14_FCABR_CONFIG; ml_<label>_s<k> -> RD14_ML_CONFIGS[label] (JSON label -> config name); an unknown label is an error."""
    m = ML_POLICY.match(name)
    if not m: raise RuntimeError(f"not an ML policy name: {name}")
    label, k = m.group(1), int(m.group(2))
    if label is None:
        return Path(os.environ["RD14_FCABR_CONFIG"]).name.removesuffix(".json") if os.environ["RD14_FCABR_CONFIG"].endswith(".json") else os.environ["RD14_FCABR_CONFIG"], k
    table = json.loads(os.environ.get("RD14_ML_CONFIGS", "{}"))
    if label not in table: raise RuntimeError(f"ML slot label {label!r} has no config in RD14_ML_CONFIGS {sorted(table)}")
    return table[label], k


def fcabr_session(name: str) -> Any:
    """The ML arm = W6's fcabr (DeciderSession) at an EXPLICIT config (RD14_FCABR_CONFIG for ml_s<k>, RD14_ML_CONFIGS[label] for ml_<label>_s<k>); refuses to start unless the frozen BASE verifies
    (fcabr.frozen.verify() == []), and puts the identity tree hash into the session meta (-> logs, rows). RD14_FCABR_ALLOW_UNFROZEN=1 is for dev/selfcheck only."""
    sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "fcabr"))
    from fcabr.adapters import DeciderSession
    from fcabr.frozen import manifest, verify
    from fcabr.variants import named
    cname, seed = fcabr_config_for(name)                    # a bare config / variant name (variants resolve through fcabr/variants/named.py)
    unfrozen_ok = os.environ.get("RD14_FCABR_ALLOW_UNFROZEN") == "1"
    r = named.resolve(cname)
    base = cname if r is None else r[0].load_variant(r[1]).base      # a variant is an overlay on a frozen base: the BASE must verify; the variant's own identity hash is logged
    if not unfrozen_ok:
        bad = verify(base)
        if bad:
            raise RuntimeError(f"fcabr tree differs from the frozen manifest of {base}: {bad[:5]}")
    ds = DeciderSession(named.build_named(seed, cname))
    ds.meta = {**dict(getattr(ds, "meta", None) or {}), "config": cname, "tree_sha256": named.tree_sha256(cname) if r is not None else manifest(cname)["tree_sha256"],
               "frozen_verified": not unfrozen_ok, "base": base, "variant": r is not None}
    return ds


def make_session(policy: str, sid: str) -> MeasuredSession:
    if ML_POLICY.match(policy):
        if os.environ.get("RD14_ML") != "fcabr" or not (os.environ.get("RD14_FCABR_CONFIG") or os.environ.get("RD14_ML_CONFIGS")):
            raise RuntimeError("ml_s*: RD14_ML=fcabr and an explicit RD14_FCABR_CONFIG are required (source pipeline/realdash14/ml_env.sh); there is no fallback candidate")
        return fcabr_session(policy)                               # W6 fcabr, frozen-verified, same wire protocol
    if policy in RELEASED:
        return ReleasedSession(policy, sid)
    if policy in PENSIEVE:
        return PensieveSession(policy, sid)                        # R20 Pensieve arm
    if policy.startswith("ml_s") and media_spec() is not None:
        return CandidateSession(policy, sid)                       # R14 media: W3's frozen candidate on the R14 ladder
    return MeasuredSession(policy, sid)                            # old media only: old-ladder r11c, UNCALIBRATED


class _WarmupTCP:
    """TCP_INFO stub of the warm-up session only (no segment-server call, nothing logged): a fixed reading."""
    calls: list = []

    def observe(self, state: Any) -> None:
        pass

    def at_send(self, k: int) -> Any:
        return (100.0, 10.0, 0.04, 0.05, 100.0)


WARMUP_BODY = {"path": "/decide", "k": 1, "buffer_s": 2.0, "playing": False,
               "last": {"rung": 0, "bytes": 36300, "fetch_s": 0.5, "final_s": 0.45, "ttfb_s": 0.05, "abandoned": False}}


def warmup_session(policy: str, ms: Any, sid: str) -> dict:
    """R20 harness warm-up (RD14_WARMUP=1; R19 audit major finding: the first synchronous decision of RobustMPC / Fugu started the adapter process
    inside measured start-up). Arm-neutral, before the player page is opened (session.py waits for the handshake reply before it starts Chromium):
    a THROWAWAY session of the same policy is built and makes one dummy decision (WARMUP_BODY: segment 0 downloaded, k = 1), which loads every lazy
    import, model and code path. For the released arms the throwaway's already started puffer_adapter process is handed to the real session; the real
    session still sends its own "new" command at its first decision (a fresh WebSocketClient, Channel and algorithm: adapter.cc cmd_new), so its
    decisions are those of a cold session. The real session object is never called here. Returns timings for the row (ms)."""
    t0 = time.perf_counter()
    tw = make_session(policy, f"warmup-{sid}")
    t1 = time.perf_counter()
    released = policy in RELEASED
    if released:
        tw.policy.bind(_WarmupTCP(), tw.policy.n_segments)
    answer(tw, dict(WARMUP_BODY, last=dict(WARMUP_BODY["last"])))
    t2 = time.perf_counter()
    if released and getattr(tw.policy, "_adapter", None) is not None and getattr(ms.policy, "_adapter", None) is None:
        ms.policy._adapter, tw.policy._adapter = tw.policy._adapter, None
    if hasattr(tw.policy, "close"):
        try:
            tw.policy.close()
        except Exception:  # noqa: BLE001
            pass
    del tw
    return {"policy": policy, "build_ms": round(1000 * (t1 - t0), 2), "decide_ms": round(1000 * (t2 - t1), 2),
            "total_ms": round(1000 * (time.perf_counter() - t0), 2), "adapter_handed_over": bool(released and getattr(ms.policy, "_adapter", None) is not None),
            "decider_nice": os.nice(0), "fcabr_accel": ACCEL or None}


def handle(conn: socket.socket) -> None:
    with conn, conn.makefile("rw") as f:
        first = json.loads(f.readline())
        ms = make_session(first["policy"], first.get("sid", ""))
        warm = warmup_session(first["policy"], ms, first.get("sid", "")) if os.environ.get("RD14_WARMUP") == "1" else None
        probs: list[float] = []
        meta_sent = False
        if ms.abandon is not None:
            net, orig = ms.abandon.net, ms.abandon.net.prob

            def prob(x: Any) -> Any:
                p = orig(x)
                probs.append(float(p[0]))
                return p
            net.prob = prob
        if callable(getattr(ms, "warmup", None)):                        # R20: warm-up decision before the clock (sessions that define it; Pensieve)
            ms.warmup()
        f.write((json.dumps({"warmup": warm}) if warm is not None else "{}") + "\n")      # without RD14_WARMUP the handshake reply is "{}" as before
        f.flush()
        for line in f:
            body = json.loads(line)
            n0 = len(probs)
            t0 = time.time()
            r20_risk = getattr(getattr(ms, "policy", None), "risk", None)
            if body["path"] == "/decide" and hasattr(r20_risk, "a_last"):        # R20 pilot diagnostics only (fcabr.variants.r20.BufRisk.a_last is never read by the controller)
                r20_risk.a_last = None
            try:
                reply = answer(ms, body)
            except Exception:
                import traceback
                print(f"DECIDER ERROR sid={first.get('sid')} k={body.get('k')} policy_k={getattr(ms.policy, 'k', None)} seg_index={getattr(getattr(ms, 'ps', None), 'segment_index', None)}", file=sys.stderr, flush=True)
                traceback.print_exc()
                raise
            tcp_log = getattr(getattr(ms.policy, "tcp", None), "calls", None)
            if tcp_log is not None and body["path"] == "/decide":
                reply_tcp = list(tcp_log)
                tcp_log.clear()
            else:
                reply_tcp = None
            if body["path"] == "/decide" and not meta_sent and hasattr(ms, "meta"):      # first /decide of the session (dash.js starts segment 0 without asking the rule, so k=0 never comes)
                reply["meta"] = ms.meta
                meta_sent = True
            if body["path"] == "/decide" and hasattr(ms, "fast_switch"):         # R15 N3 (fcabr): this decision's dash.js fastSwitch setting (HANDOFF_W1); ML arm only
                reply["fast_switch"] = bool(ms.fast_switch)
            if body["path"] == "/decide":                                        # R20 pilot: blend factor a of the R20 buffer-aware weights (None = rule not in force); only controllers
                r20 = getattr(r20_risk, "a_last", _NO_R20)              # with fcabr.variants.r20.BufRisk have it, so R19n's reply is unchanged
                if r20 is not _NO_R20:
                    reply["r20_a"] = r20
            if body["path"] == "/progress":
                reply["prob"] = probs[-1] if len(probs) > n0 else None
            if LOG is not None:
                with LOG_LOCK, open(LOG, "a") as fh:
                    fh.write(json.dumps({"sid": first.get("sid"), "policy": first["policy"], "t": t0, "dt": time.time() - t0,
                                         "tcp": reply_tcp, **body, **reply}) + "\n")
            f.write(json.dumps(reply) + "\n")
            f.flush()


def main() -> None:
    import sealed_guard
    sealed_guard.assert_absent()
    global LOG
    ap = argparse.ArgumentParser()
    ap.add_argument("--socket", required=True)
    a = ap.parse_args()
    if os.environ.get("RD14_CHECKLOG"):
        Path(os.environ["RD14_CHECKLOG"]).mkdir(parents=True, exist_ok=True)
        LOG = Path(os.environ["RD14_CHECKLOG"]) / f"decisions_{os.getpid()}.jsonl"
    import torch
    torch.set_num_threads(1)
    if os.environ.get("RD14_DECIDER_NICE"):                 # R20 latency fix (pilot 2 S5): run the decision service (and the puffer_adapter it starts, which
        try:                                                # inherits the priority) ahead of Chromium / mahimahi on a busy runner; one inter-op thread.
            torch.set_num_interop_threads(1)                # Scheduling only: no decision input or code path changes (identity: tests/test_r20_warmup.py).
        except RuntimeError:
            pass
        try:
            os.nice(int(os.environ["RD14_DECIDER_NICE"]))
        except (PermissionError, OSError, ValueError) as e:
            print(f"decider nice not applied: {e}", file=sys.stderr, flush=True)
    from control import make_policy
    if os.environ.get("RD14_FCABR_ACCEL") == "1":           # R20 latency fix: compiled bit-identical batch-search transfer kernel for every ML arm (fcabr_accel.py);
        sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "fcabr"))  # the frozen tree's files are unchanged; refuses to install unless it matches on a check batch
        import fcabr_accel
        ACCEL.update(fcabr_accel.install())
    _wrap_adapter_log()
    make_policy("ml_s0")                                   # load the checkpoints once, up front
    if os.path.exists(a.socket):
        os.unlink(a.socket)
    srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    srv.bind(a.socket)
    os.chmod(a.socket, 0o777)
    srv.listen(4)
    print("ready", flush=True)
    while True:
        conn, _ = srv.accept()
        threading.Thread(target=handle, args=(conn,), daemon=True).start()


if __name__ == "__main__":
    main()
