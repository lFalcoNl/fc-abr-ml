"""candidate14: ONE builder for the ML arm, used by the v3 simulator (sim14) and by W1's browser decider.

    import candidate14
    cand = candidate14.build("ml_s2", "frozen/n2_variant.json")      # or build(spec_dict, variant_dict_or_path[, frozen_config])
    cand.reset()                                                      # start of a session
    rung = cand.decide(state)                                         # state: abr.policy.base.State (physics-v4 fields), see state_from_json
    cand.fetch_rule                                                   # the candidate's abandonment rule (None: player rule A1)

``spec``                a seed spec (the dict ``variant["specs"]["ml_s<i>"]``) or its key ("ml_s2", or the int 2). It must equal one of the
                        frozen variant's specs: the candidate cannot differ from the frozen file.
``frozen_variant_json`` a round-N variant entry (the format of round4/grid_v2.json's variants[], e.g. id n2: id, overrides, variant,
                        specs, sha256), as a path or a dict. Its canonical sha256 must be the one the shared frozen config records.
``frozen_config``       the single shared, hash-pinned file ``frozen/<name>.json`` (default FROZEN_DEFAULT): its own sha256 (over the
                        canonical JSON without the "sha256" field) is checked on load; it pins the ladder/media/physics constants
                        (ladder14 numbers, 12 s / 30 s buffer targets, startup buffer 2.0 s), sha256 of every model file the
                        variant's specs read, of the code that builds and runs the policy (abr_v2/src tree + the build modules) and
                        of the variant file. ``build`` refuses (RuntimeError) on any mismatch.

Environment: ``ladder14.paths()`` puts the code base (LADDER14_BASE, default /home/user/fc-abr-fable: abr_v2/src, pipeline, the model
files) on sys.path and ``ladder14.install(startup_buffer_s=frozen startup)`` makes Config().ladder the R14 ladder; both are done
by build(). Regenerate a frozen file with:  python3 -I candidate14.py freeze <variant.json> <name> [--id n2]
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
for _p in (W3 / "ladder14", W3 / "round1", W3 / "round3", W3 / "round4", W3 / "round5", W3 / "round6"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
import ladder14 as L  # noqa: E402

L.paths()
FROZEN_DEFAULT = HERE / "frozen" / "r14_shared_n2.json"
# build/run modules whose bytes are pinned (relative to a root: "W3" = pipeline/r14/w3, "BASE" = the code base worktree)
CODE_FILES = [("W3", "ladder14/ladder14.py"), ("W3", "ladder14/vmaf_table.json"), ("W3", "round1/r1common.py"),
              ("W3", "round1/variants.py"), ("W3", "round3/r3common.py"), ("W3", "round3/variants3.py"),
              ("W3", "round4/r4common.py"), ("BASE", "pipeline/specs13.py"), ("BASE", "pipeline/r11.py"), ("BASE", "pipeline/r10.py")]
# extra pins when the variant needs the round-5/6 build path (variant key stall_p0 / conf_g): build_path "r6" in the frozen config
CODE_FILES_R6 = [("W3", "round5/r5common.py"), ("W3", "round6/r6common.py")]
R6_KEYS = ("stall_p0", "conf_g")
NON_POLICY_KEYS = ("chunk0",)      # frozen variant keys the policy builder never sees (chunk0 is exposed by Candidate.first_rung)
MODEL_KEYS = ("net_path", "ttp_net", "stall_net", "abandon_net")


def canon(o: Any) -> str:
    return json.dumps(o, sort_keys=True, separators=(",", ":"))


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _root(r: str) -> Path:
    return W3 if r == "W3" else L.BASE


def src_tree_sha256() -> str:
    """sha256 over `sha256sum` lines of every abr_v2/src .py file (sorted, relative), no __pycache__."""
    base = L.BASE / "abr_v2" / "src"
    lines = "".join(f"{sha(p.read_bytes())}  ./{p.relative_to(base)}\n" for p in sorted(base.rglob("*.py")) if "__pycache__" not in p.parts)
    return sha(lines.encode())


def config_sha(cfg: dict[str, Any]) -> str:
    return sha(canon({k: v for k, v in cfg.items() if k != "sha256"}).encode())


def load_frozen(path: str | Path | None = None) -> dict[str, Any]:
    p = Path(path) if path else FROZEN_DEFAULT
    cfg = json.loads(p.read_text())
    if cfg.get("sha256") != config_sha(cfg):
        raise RuntimeError(f"{p}: recorded sha256 {cfg.get('sha256')} != computed {config_sha(cfg)}")
    return cfg


def load_variant(v: str | Path | dict[str, Any]) -> dict[str, Any]:
    return v if isinstance(v, dict) else json.loads(Path(v).read_text())


def variant_sha(v: dict[str, Any]) -> str:
    return sha(canon(v).encode())


def model_paths(specs: dict[str, Any]) -> list[str]:
    return sorted({s[k] for s in specs.values() for k in MODEL_KEYS if k in s})


def _media_block(chunk0_rung: int = 0) -> dict[str, Any]:
    return {"vmaf_table_sha256": L.TABLE_SHA256, "bitrates_kbps": list(L.BITRATES_KBPS), "segment_s": L.SEG_S, "n_rungs": L.N_RUNGS,
            "n_segments": L.N_SEG, "real_sizes_sha256": sha(canon(L.SIZES_KBIT).encode()),
            "buffer_target_s": L.BUFFER_TARGET_S, "top_target_s": L.TOP_TARGET_S, "startup_buffer_s": 2.0,
            "session_segments_K": 50, "chunk0_rung": chunk0_rung, "playback_starts_after_segments": 1}


def parse_chunk0(var: dict[str, Any]) -> int:
    """Chunk-0 rung of a frozen variant: key "chunk0" = "rung0" (default) | "rung2" | "rung<N>" | int N, 0 <= N < 8."""
    c = var.get("chunk0", "rung0")
    if isinstance(c, bool):
        raise RuntimeError(f"chunk0={c!r} is not a rung")
    if isinstance(c, str) and c.startswith("rung") and c[4:].isdigit():
        c = int(c[4:])
    if not isinstance(c, int) or not 0 <= c < L.N_RUNGS:
        raise RuntimeError(f"chunk0={var.get('chunk0')!r}: expected 'rung0'..'rung{L.N_RUNGS - 1}' or an integer rung (planner variants are not supported)")
    return c


def needs_r6(var: dict[str, Any]) -> bool:
    return any(var.get(k) is not None for k in R6_KEYS)


def freeze(variant_path: str | Path, name: str) -> Path:
    v = load_variant(variant_path)
    var = v.get("variant") or {}
    r6 = needs_r6(var)
    files = CODE_FILES + (CODE_FILES_R6 if r6 else [])
    cfg: dict[str, Any] = {
        "name": name, "what": "shared frozen config of the R14 ML candidate (sim14 and the browser decider build from it)",
        "variant_id": v["id"], "variant_sha256": variant_sha(v), "variant_source_sha256": v.get("sha256"),
        "media": _media_block(parse_chunk0(var)),
        "models_sha256": {m: sha((L.BASE / m).read_bytes()) for m in model_paths(v["specs"])},
        "code_sha256": {f"{r}:{f}": sha((_root(r) / f).read_bytes()) for r, f in files},
        "abr_v2_src_tree_sha256": src_tree_sha256(),
    }
    if r6:
        import r6common as R6
        cfg["build_path"] = "r6"
        cfg["stall_p0_mu"] = R6.PRICE      # value -= mu * max(0, p_stall - p0) per rung (r6common R1); NOT the spec's stall_price (0 in q4)
    cfg["sha256"] = config_sha(cfg)
    out = HERE / "frozen" / f"{name}.json"
    out.write_text(json.dumps(cfg, indent=1, sort_keys=True) + "\n")
    return out


def check_environment(cfg: dict[str, Any], spec: dict[str, Any]) -> None:
    """Refuse on any difference between this process's media/ladder/code/models and the frozen config."""
    if cfg["media"] != _media_block(cfg["media"].get("chunk0_rung", 0)):
        raise RuntimeError("media/ladder constants differ from the frozen config")
    lad = L.install(startup_buffer_s=cfg["media"]["startup_buffer_s"])
    from abr.config import Config
    got = Config().ladder
    if (tuple(got.bitrates_kbps), got.segment_duration_s, got.buffer_cap_s, got.startup_buffer_s) != (
            tuple(L.BITRATES_KBPS), L.SEG_S, L.BUFFER_TARGET_S, cfg["media"]["startup_buffer_s"]) or got.real_sizes != lad.real_sizes:
        raise RuntimeError("Config().ladder is not the frozen R14 ladder")
    path = cfg.get("build_path", "r4")
    if path not in ("r4", "r6"):
        raise RuntimeError(f"unknown build_path {path!r}")
    if path == "r6":
        for r, f in CODE_FILES_R6:
            if f"{r}:{f}" not in cfg["code_sha256"]:
                raise RuntimeError(f"frozen config does not pin {r}:{f}")
    for key, want in cfg["code_sha256"].items():
        r, f = key.split(":", 1)
        if sha((_root(r) / f).read_bytes()) != want:
            raise RuntimeError(f"code file {key} differs from the frozen config")
    if src_tree_sha256() != cfg["abr_v2_src_tree_sha256"]:
        raise RuntimeError("abr_v2/src differs from the frozen config")
    for m in model_paths({"s": spec}):
        if m not in cfg["models_sha256"] or sha((L.BASE / m).read_bytes()) != cfg["models_sha256"][m]:
            raise RuntimeError(f"model file {m} is not the frozen one")


class Candidate:
    """The built ML arm: ``policy`` (abr Policy), ``fetch_rule`` (its abandonment rule or None), decide/reset."""

    def __init__(self, policy: Any, spec: dict[str, Any], variant: dict[str, Any], cfg: dict[str, Any], key: str | None) -> None:
        self.policy, self.spec, self.variant_entry, self.frozen, self.key = policy, spec, variant, cfg, key
        self.n_rungs = L.N_RUNGS
        self._first = parse_chunk0(variant.get("variant") or {})
        if self._first != cfg["media"].get("chunk0_rung", 0):
            raise RuntimeError("variant chunk0 differs from the frozen config's media.chunk0_rung")

    def first_rung(self) -> int:
        """Rung of the FIRST segment (k=0, before any download), from the frozen variant key "chunk0" ("rung0" default | "rung2" | int).
        A constant: it consults no policy state."""
        return self._first

    def decide_first(self) -> int:
        """For W1's browser decider: call ONCE at k=0 (after reset(), before any download is observed) instead of decide(); returns
        first_rung(). Segments k >= 1 use decide(state) (+ stepwise_abandon for k >= 1 downloads as before; the k=0 download has no
        rung change to make by the policy either way, the simulator also applies the abandonment rule to it as to any download)."""
        return self._first

    @property
    def fetch_rule(self) -> Any:
        return getattr(self.policy, "fetch_rule", None)

    def reset(self) -> None:
        self.policy.reset()

    def decide(self, state: Any) -> int:
        """Rung for the next segment, clamped as the simulator does (sim: max(0, min(n_rungs-1, rung)))."""
        return max(0, min(self.n_rungs - 1, int(self.policy.decide(state))))


def stepwise_abandon(cand: "Candidate") -> Any:
    """The stepwise abandonment rule exactly as the browser decider builds it (realplayer13/control.py make_abandon, R11 branch):
    ``abandon11.Learned11(cand.policy, StallNet(<abandon_net>), abandon_threshold * thr_scale, margin, fill, guard, min_k,
    steady_min_k, persist)`` from the candidate's spec (``abandon`` = [rule, [thr_scale, margin, fill, guard, min_k, smk, persist]]).
    Protocol: start(rung, sizes, seg_s, buffer_s, playing); check(k, got_kbit, rtt_s) at k = 1, 2, ... Returns None if the spec has no
    abandonment (player rule A1). Bound to ``cand.policy``: the rule reads the policy's session context, so the same policy must
    receive the decide() calls."""
    spec = cand.spec
    if "abandon" not in spec:
        return None
    rule, args = spec["abandon"]
    if rule != "learned11" or "refetch_frac" in spec:
        raise NotImplementedError(f"stepwise_abandon covers the plain learned11 rule, not {rule!r}/refetch")
    from abr.eval.abandon11 import Learned11
    from abr.policy.stallnet import StallNet
    ts, margin, fill, guard, min_k, smk, persist = args
    return Learned11(cand.policy, StallNet(str(L.BASE / spec["abandon_net"])), float(spec["abandon_threshold"]) * ts,
                     margin, fill, guard, min_k, smk, int(persist))


def build(spec: str | int | dict[str, Any], frozen_variant_json: str | Path | dict[str, Any],
          frozen_config: str | Path | None = None) -> Candidate:
    cfg = load_frozen(frozen_config)
    v = load_variant(frozen_variant_json)
    if variant_sha(v) != cfg["variant_sha256"]:
        raise RuntimeError(f"variant JSON sha256 {variant_sha(v)} != frozen config's {cfg['variant_sha256']}")
    key = None
    if isinstance(spec, (str, int)):
        key = spec if isinstance(spec, str) else f"ml_s{spec}"
        spec = v["specs"][key]
    else:
        for k, s in v["specs"].items():
            if canon(s) == canon(spec):
                key = k
        if key is None:
            raise RuntimeError("spec is not one of the frozen variant's specs")
    check_environment(cfg, spec)
    import r4common as R4
    var0 = v.get("variant") or {}
    first = parse_chunk0(var0)
    var = {k: x for k, x in var0.items() if k not in NON_POLICY_KEYS}      # the policy builder never sees chunk0
    if first != cfg["media"].get("chunk0_rung", 0):
        raise RuntimeError(f"variant chunk0 rung {first} != frozen config's {cfg['media'].get('chunk0_rung', 0)}")
    path = cfg.get("build_path", "r4")
    if needs_r6(var) and path != "r6":
        raise RuntimeError("variant needs stall_p0/conf_g: the frozen config must pin build_path r6 (round5/r5common, round6/r6common)")
    if path == "r6" and var:
        import r6common as R6
        if cfg.get("stall_p0_mu") != R6.PRICE:
            raise RuntimeError(f"r6common.PRICE {R6.PRICE} != frozen stall_p0_mu {cfg.get('stall_p0_mu')}")
        pol = R6.build_ml(spec, var)
    else:
        pol = R4.C.build_ml(spec) if not var else R4.build_ml(spec, var)
    return Candidate(pol, spec, v, cfg, key)


# ---- State <-> JSON (the browser decider's wire form; also used by the parity test) ----------------------------------
def state_to_json(s: Any) -> str:
    import numpy as np
    d = {k: getattr(s, k) for k in s.__dataclass_fields__}
    if d["features"] is not None:
        d["features"] = {"dtype": str(d["features"].dtype), "shape": list(d["features"].shape), "data": np.asarray(d["features"]).ravel().tolist()}
    return json.dumps(d)


def state_from_json(txt: str) -> Any:
    import numpy as np

    from abr.policy.base import State
    d = json.loads(txt)
    f = d["features"]
    if f is not None:
        d["features"] = np.asarray(f["data"], dtype=f["dtype"]).reshape(f["shape"])
    for k in ("throughput_history_kbps", "size_history_kbit", "download_history_s"):
        d[k] = tuple(d[k])
    d["sizes_ahead_kbit"] = tuple(tuple(r) for r in d["sizes_ahead_kbit"])
    return State(**d)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["freeze", "check"])
    ap.add_argument("variant")
    ap.add_argument("name", nargs="?", default="r14_shared_n2")
    a = ap.parse_args()
    if a.cmd == "freeze":
        print(freeze(a.variant, a.name))
    else:
        c = build("ml_s0", a.variant)
        print("ok", c.key, c.frozen["sha256"])
