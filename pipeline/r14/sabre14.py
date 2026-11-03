#!/usr/bin/env python3
"""R14: Sabre (UMass-LIDS/sabre, the BOLA authors' simulator) as a released-code BOLA comparator, behind an I/O-only adapter.

The decision code is third_party/sabre@<commit>/src/sabre.py, unmodified (sha256 checked against third_party/manifest_sabre14.json
before it is executed). Sabre is a script that keeps its player state in module globals; ``load_sabre`` exec's the file into a
private module (one per arm instance, no bytecode written) and this adapter only WRITES those globals (buffer level, segment
list, the throughput/latency Sabre's own Ewma class computes from the downloads) and READS the (quality, delay) / abandon answers
of Sabre's own abr object. No decision, parameter or threshold of ours enters; see comparator_defaults_sabre14.json for every
value with its source line.

Protocol (abr_v2/src/abr/policy/base.py:35-52 ``Policy``: name, reset(), decide(State) -> rung; pipeline/r13.py:63 plays a
policy through ``use(penalized(getattr(pol, "fetch_rule", None) or abandon.fetch_a1, fill))`` so ``fetch_rule`` (fetch_a1's
signature, abr/eval/abandon9.py:FetchRule, returning abandon.Fetch) is the hook for the controller's own abandonment).  Sabre's
own abandonment (BolaEnh.check_abandon, sabre.py:926) is polled by ``fetch_rule`` at Sabre's own cadence (NetworkModel.download,
sabre.py:373-440: after >= 12000 bits and >= 50 ms); the main loop's re-decision after an abandonment (sabre.py:1411-1420) and the
``abr.report_download`` / throughput-history calls (1448, 1458-1475) are reproduced there.  With no fetch_rule installed
(plain ``simulate`` under rule A1) the arm still decides, ingesting the last download from the State ("shadow" use).

    python pipeline/r14/sabre14.py parity --split rp9 --n 20      # descriptive smoke (LEDGER R14F-dev-sabre-parity)
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import math
import sys
import types
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
DEFAULTS = REPO / "pipeline" / "comparator_defaults_sabre14.json"
MANIFEST = REPO / "third_party" / "manifest_sabre14.json"
OUT = HERE / "results_sabre14"
MAX_DOWNLOAD_S = 600.0            # the simulator's per-segment cap (abr/eval/abandon.py MAX_DOWNLOAD_S); Sabre has none


def _sabre_path() -> Path:
    m = json.loads(MANIFEST.read_text())
    return REPO / m["dir"] / "src" / "sabre.py"


def load_sabre() -> types.ModuleType:
    """A private instance of the pinned sabre.py (hash-checked, exec'd, never imported from disk, no .pyc)."""
    m = json.loads(MANIFEST.read_text())
    want = next(f["sha256"] for f in m["files"] if f["path"] == "src/sabre.py")
    p = _sabre_path()
    b = p.read_bytes()
    if hashlib.sha256(b).hexdigest() != want:
        raise RuntimeError(f"{p} differs from {MANIFEST.name}: refusing to run modified Sabre code")
    mod = types.ModuleType("sabre_pinned")
    mod.__file__ = str(p)
    exec(compile(b.decode(), str(p), "exec"), mod.__dict__)          # noqa: S102  (the vendored, hash-checked file)
    return mod


class SabreArm:
    """Sabre's abr (``abr_name``) + its Ewma throughput history, as a Policy of the simulator."""

    def __init__(self, ladder: Any, defaults: dict[str, Any], name: str) -> None:
        self.ladder = ladder
        self.p = {k: v["value"] for k, v in defaults["params"].items()}
        self.abr_name = self.p["abr"]
        self._name = name
        self.fetch_rule = self._fetch                     # picked up by pipeline/r13.py:63
        self.reset()

    @property
    def name(self) -> str:
        return self._name

    # ------------------------------------------------------------------ session
    def reset(self) -> None:
        S = self.S = load_sabre()
        seg = float(self.ladder.segment_duration_s) * 1000.0                      # ms (Sabre's unit)
        rates = [float(b) for b in self.ladder.bitrates_kbps]
        off = 0 - math.log(rates[0])                                              # sabre.py:1309
        S.manifest = S.ManifestInfo(segment_time=seg, bitrates=rates, utilities=[math.log(b) + off for b in rates],
                                    segments=[])
        S.verbose = False
        S.buffer_contents, S.buffer_fcc = [], 0
        S.max_buffer_size = self.p["max_buffer_s"] * 1000
        cfg = {"buffer_size": self.p["max_buffer_s"] * 1000, "gp": self.p["gamma_p"], "abr_osc": self.p["abr_osc"],
               "abr_basic": self.p["abr_basic"], "no_ibr": self.p["no_insufficient_buffer_rule"]}    # sabre.py:1339-1343
        cls = S.abr_list[self.abr_name]
        cls.use_abr_o, cls.use_abr_u = self.p["abr_osc"], not self.p["abr_osc"]                       # sabre.py:1344-1346
        with contextlib.redirect_stdout(io.StringIO()):                          # BolaEnh.__init__ prints its buffer (sabre.py:755)
            self.abr = cls(cfg)
        self.hist = S.average_list[self.p["moving_average"]]({"window_size": [3], "half_life": self.p["half_life_s"]})
        self._seg = 0
        self._delay_ms = 0.0
        self._hooked = False
        self.n_abandon = 0
        self.n_decide = 0

    def _set_buffer(self, level_ms: float) -> None:
        seg = self.S.manifest.segment_time
        n = int(math.ceil(max(0.0, level_ms) / seg))
        self.S.buffer_contents = [0] * n
        self.S.buffer_fcc = n * seg - max(0.0, level_ms)

    def _ingest(self, quality: int, size_bits: float, time_ms: float, ttfb_ms: float, level_ms: float) -> None:
        """report_download + throughput push for a completed (not abandoned) download (sabre.py:1448, 1458-1475)."""
        S = self.S
        self._set_buffer(level_ms)
        dm = S.DownloadProgress(index=self._seg, quality=quality, size=size_bits, downloaded=size_bits, time=time_ms,
                                time_to_first_bit=ttfb_ms, abandon_to_quality=None)
        self.abr.report_download(dm, False)
        dt = time_ms - ttfb_ms
        self.hist.push(dt, size_bits / dt, ttfb_ms)

    # ------------------------------------------------------------------ Policy
    def decide(self, state: Any) -> int:
        if not state.size_history_kbit:
            raise ValueError("SabreArm needs physics v4 (observed size / download-time history)")
        if not self._hooked:                                                     # last download not seen by fetch_rule
            self._ingest(state.last_rung, state.size_history_kbit[-1] * 1000.0, state.download_history_s[-1] * 1000.0,
                         state.rtt_ms, state.buffer_s * 1000.0)
        self._hooked = False
        self._set_buffer(state.buffer_s * 1000.0)
        q, delay = self.abr.get_quality_delay(self._seg)
        self._delay_ms = float(delay)
        self.n_decide += 1
        return int(q)

    # ------------------------------------------------------------------ Sabre's own abandonment
    def _fetch(self, trace: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float,
               playing: bool, wrap: bool) -> Any:
        from abr.eval.abandon import Fetch, _deliver
        S = self.S
        cap_ms = float(self.ladder.buffer_cap_s) * 1000.0
        seg_ms = S.manifest.segment_time
        ttfb = rtt_s * 1000.0
        buf = buffer_s * 1000.0
        delay_ms, self._delay_ms = self._delay_ms, 0.0
        t = t0 + delay_ms / 1000.0                                               # Sabre: deplete_buffer(delay); network.delay(delay)
        if playing:
            buf = max(0.0, buf - delay_ms)
        wasted_to, abandoned, capped = t, False, False
        while True:
            size = float(sizes[rung])
            bits = size * 1000.0
            end, _, cap_hit = _deliver(trace, t, size, rtt_s, wrap)
            dl_buf = buf
            first, t_cur, got = True, t + rtt_s, 0.0
            ab = None
            while t - t0 < MAX_DOWNLOAD_S:                                       # NetworkModel.download polling (sabre.py:394-436)
                step = max(0.0, 0.05 - rtt_s) if first else 0.05
                nxt = max(t_cur + step, _deliver(trace, t, min(size, got + 12.0), rtt_s, wrap)[0])
                if nxt >= end - 1e-12:
                    break
                _, got, _ = _deliver(trace, t, size, rtt_s, wrap, stop_at=nxt)
                first, t_cur = False, nxt
                el_ms = (nxt - t) * 1000.0
                lvl = max(0.0, dl_buf - el_ms) if playing else dl_buf
                dp = S.DownloadProgress(index=self._seg, quality=rung, size=bits, downloaded=got * 1000.0, time=el_ms,
                                        time_to_first_bit=ttfb, abandon_to_quality=None)
                ab = self.abr.check_abandon(dp, lvl)
                if ab is not None:
                    break
            if ab is None:
                break
            # abandoned: the time is spent, nothing is added to the buffer, Sabre re-decides (typo, see the defaults json)
            self.n_abandon += 1
            abandoned = True
            el_ms = (t_cur - t) * 1000.0
            if playing:
                buf = max(0.0, buf - el_ms)
            self._set_buffer(buf)
            self.abr.report_download(S.DownloadProgress(index=self._seg, quality=rung, size=bits, downloaded=got * 1000.0,
                                                        time=el_ms, time_to_first_bit=ttfb, abandon_to_quality=ab), False)
            t = t_cur
            q, d = self.abr.get_quality_delay(self._seg)
            rung = max(0, min(len(sizes) - 1, int(q)))
            if d > 0:
                t += d / 1000.0
                if playing:
                    buf = max(0.0, buf - d)
            wasted_to = t
        capped = cap_hit
        el_ms = (end - t) * 1000.0
        lvl_after = min(cap_ms, (max(0.0, buf - el_ms) if playing else buf) + seg_ms)       # the simulator's buffer update
        self._ingest(rung, bits, el_ms, ttfb, lvl_after)
        self._hooked = True
        self._seg += 1
        return Fetch(rung, end - t0, end - t, abandoned, wasted_to - t0 if abandoned else 0.0, capped)


def build_sabre(name: str, ladder: Any = None) -> SabreArm:
    """``sabre_<variant>`` from comparator_defaults_sabre14.json (the registered arm is ``sabre_bolae``, Sabre's CLI default)."""
    d = json.loads(DEFAULTS.read_text())
    variant = name.removeprefix("sabre_")
    if variant != d["params"]["abr"]["value"]:
        raise ValueError(f"only Sabre's default variant {d['params']['abr']['value']!r} is configured, not {variant!r}")
    if ladder is None:
        sys.path.insert(0, str(REPO / "abr_v2" / "src"))
        from abr.config import Config
        ladder = Config().ladder
    return SabreArm(ladder, d, name)


# ====================================================================================================== parity (descriptive)
class Shadow:
    """Plays ``main`` and asks a hook-less SabreArm what it would pick at every state main saw (same observations)."""

    def __init__(self, main: Any, sab: SabreArm) -> None:
        self.main, self.sab = main, sab
        self.pairs: list[tuple[int, int]] = []
        self.name = main.name

    def reset(self) -> None:
        self.main.reset()
        self.sab.reset()
        self.pairs = []

    def decide(self, state: Any) -> int:
        a = self.main.decide(state)
        self.sab._hooked = False
        self.pairs.append((a, self.sab.decide(state)))
        self.sab._seg += 1
        return a


def parity(split: str, n: int) -> None:
    sys.path.insert(0, str(HERE))
    import planner_ablation as pa  # noqa: F401  (sets the repository paths)
    import exp_comparator_hardening as ex
    import comparator14 as ch
    import numpy as np
    import specs8
    from p4 import metrics4, sim_config

    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    if split != "rp9":
        raise SystemExit("parity runs on the development split rp9 only")
    ex.quiet()
    lad = Config().ladder
    h = n // 2
    pos = sorted(set(ex.spread(0, 3000, h) + ex.spread_hard(0, 3000, n - h)))
    while len(pos) < n:                                                           # collisions between the two picks
        pos = sorted(set(pos + [p + 1 for p in pos]))[:n]
    wins = ex.fast_windows(pos)
    bola = ch.build14(specs8.comparators()["bola"])
    sab = build_sabre("sabre_bolae", lad)
    shadow = Shadow(bola, build_sabre("sabre_bolae", lad))
    rows = []
    for w, p in zip(wins, pos, strict=True):
        with use(penalized(abandon.fetch_a1, 0.5)):
            s_b = simulate(shadow, w, lad, sim_config(True))
        sab.reset()
        with use(penalized(sab.fetch_rule, 0.5)):
            s_s = simulate(sab, w, lad, sim_config(True))
        pr = shadow.pairs
        rows.append({"pos": p, "name": w.name, "n_dec": len(pr), "disagree": sum(a != b for a, b in pr),
                     "mean_abs_rung_diff": float(np.mean([abs(a - b) for a, b in pr])),
                     "bola": {k: metrics4(s_b)[k] for k in ("qoe_lin", "rebuffer_s", "stall_count", "bitrate_mbps", "abandons")},
                     "sabre": {k: metrics4(s_s)[k] for k in ("qoe_lin", "rebuffer_s", "stall_count", "bitrate_mbps", "abandons")},
                     "sabre_n_decisions": len(s_s.rungs), "sabre_abandons_own": sab.n_abandon,
                     "sabre_rungs": list(s_s.rungs), "bola_rungs": list(s_b.rungs)})
        print(f"[parity] {p}: {rows[-1]['disagree']}/{rows[-1]['n_dec']} differ; sabre abandons {sab.n_abandon}", flush=True)
    OUT.mkdir(exist_ok=True)
    (OUT / "parity_rp9.json").write_text(json.dumps(rows, indent=1))
    nd, dis = sum(r["n_dec"] for r in rows), sum(r["disagree"] for r in rows)

    def mean(arm: str, k: str) -> float:
        return float(np.mean([r[arm][k] for r in rows]))
    L = ["# Sabre BOLA-E parity smoke on rp9 (descriptive; LEDGER R14F-dev-sabre-parity, no acceptance rule)", "",
         f"Pin: UMass-LIDS/sabre@{json.loads(MANIFEST.read_text())['commit']} (default variant bolae, defaults in "
         "pipeline/comparator_defaults_sabre14.json). Windows (rp9 positions): " + ", ".join(map(str, pos)) +
         f" ({h} spread over 0..3000, {n - h} from the hardest capacity ranks 3-40%; not representative).", "",
         f"- windows completed: {len(rows)} of {n}; Sabre's own sessions: decisions per window "
         f"{np.mean([r['sabre_n_decisions'] for r in rows]):.1f} (mean), Sabre-initiated abandonments "
         f"{sum(r['sabre_abandons_own'] for r in rows)} in total over {len(rows)} windows;",
         f"- shadow disagreement (our BOLA port plays, Sabre BOLA-E sees the same states): {dis} of {nd} decisions = "
         f"{1000 * dis / nd:.1f} per 1000; mean |rung difference| {np.mean([r['mean_abs_rung_diff'] for r in rows]):.2f};", "",
         "| arm (own sessions, A1 absent: our BOLA under rule A1, Sabre under its own abandonment) | qoe_lin | rebuffer_s | "
         "stall_count | bitrate_mbps | abandons |", "|---|---|---|---|---|---|"]
    for arm, lab in (("bola", "our BOLA port (comparators8)"), ("sabre", "Sabre BOLA-E (vendored)")):
        L.append(f"| {lab} | " + " | ".join(f"{mean(arm, k):.3f}" for k in ("qoe_lin", "rebuffer_s", "stall_count", "bitrate_mbps", "abandons")) + " |")
    L += ["", "Per window: `results_sabre14/parity_rp9.json` (rungs of both arms, disagreement counts). Nothing here selects a Sabre "
          "parameter; the vendored arm is registered if and only if it is in the margin run by 2026-11-04 06:00Z."]
    (OUT / "parity_rp9.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    pp = sp.add_parser("parity")
    pp.add_argument("--split", default="rp9")
    pp.add_argument("--n", type=int, default=20)
    a = ap.parse_args()
    parity(a.split, a.n)
