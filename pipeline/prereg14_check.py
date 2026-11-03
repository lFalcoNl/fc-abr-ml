#!/usr/bin/env python3
"""Check PREREG_R14.md before the freeze (PIPELINE_R14.md checklist item 15a): no open `[[Dn ...]]` decision marker,
decisions D1-D12 all present in the register, and the constants in section 8 equal the constants in the code.

    python3 pipeline/prereg14_check.py pipeline/PREREG_R14.md [--gate gate_r14.py] [--claim claim14.py] [--freeze]
                                       [--play realplayer14/play.py] [--harness realplayer14/harness.py] [--ff from_findings14.py]
    python3 pipeline/prereg14_check.py --self-test

Exit 0 only when nothing is open and every constant agrees. ``--freeze`` also requires ``DRAFT = False`` in the gate.
Reads text only (the code is parsed with ``ast``, never imported or run); touches no sealed data.
"""
from __future__ import annotations

import ast
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARK = re.compile(r"\[\[D\d+")
# T3: constants of the claim that PREREG section 8 must state (DRAFT values in claim14.py): the pool, the P.1203 switch
# ('none' = secondary; 'sup'; 'ni:<margin>'), the failed-window and lost-machine limits, the stall NI margins.
NI_STALL_KEYS = ("rebuffer_s", "rebuffer_ratio", "stall_count", "longest_stall_s", "stalled")
# T3 (owner 20:10Z): the primary family (superiority, Holm), the per-seed rule of the simulator looks and the secondary list.
CLAIM_KEYS = ("pool", "primary_p1203", "primary_metrics", "multiplicity", "per_seed_rule", "secondary_tests", "max_excluded",
              "min_analysed", *(f"ni_stall_{m}" for m in NI_STALL_KEYS))
# Phase B review M5: constants that decide the analysed sample or the play, now compared with the code too: the segment
# deadlines (gate), the lanes (gate LANES), RETRIES (play.py), BACKOFF_S and MACHINE_CLASSES (from_findings14.py),
# SESSION_TIMEOUT_S and QUIET_S (harness.py), the non-inferiority margins of startup / bitrate / SSIM and the NI overrides (claim14.py).
OPS_KEYS = ("segment_deadline_h", "lanes", "retries", "backoff_s", "machine_classes", "session_timeout_s", "quiet_s",
            "ni_startup_s", "ni_bitrate_mbps", "ni_ssim_db", "ni_overrides")
CONST_KEYS = ("machines", "push_every", "order_seed", "lanes", "rp_windows", "confirm_windows", "test_windows",
              "bootstrap_seed_decide", "bootstrap_seed_report", "alpha", "candidate",
              *CLAIM_KEYS, *(k for k in OPS_KEYS if k != "lanes"))


def module_consts(path: Path) -> dict[str, object]:
    """Top-level NAME = <literal or arithmetic on earlier names> and tuple targets, evaluated without running the module."""
    env: dict[str, object] = {}
    if not path.is_file():
        return env
    for node in ast.parse(path.read_text()).body:
        if isinstance(node, ast.AnnAssign) and node.value is not None and isinstance(node.target, ast.Name):
            node = ast.Assign(targets=[node.target], value=node.value)            # NAME: type = literal
        if isinstance(node, ast.Assign):
            try:
                val = eval(compile(ast.Expression(node.value), str(path), "eval"),  # noqa: S307
                           {"__builtins__": {"frozenset": frozenset}}, dict(env))
            except Exception:                                   # noqa: BLE001 - non-constant right-hand side
                continue
            for tgt in node.targets:
                if isinstance(tgt, ast.Name):
                    env[tgt.id] = val
                elif isinstance(tgt, ast.Tuple) and isinstance(val, tuple) and len(tgt.elts) == len(val):
                    for t, v in zip(tgt.elts, val, strict=True):
                        if isinstance(t, ast.Name):
                            env[t.id] = v
    return env


def prereg_block(text: str) -> dict[str, str]:
    m = re.search(r"PREREG_CONSTANTS\n(.*?)```", text, re.S)
    out: dict[str, str] = {}
    if m:
        for line in m.group(1).splitlines():
            if "=" in line:
                k, v = line.split("=", 1)
                out[k.strip()] = v.strip()
    return out


def _p1203_text(v: object) -> str:
    return "none" if v is None else (f"ni:{v[1]:g}" if isinstance(v, tuple) else str(v))


def claim_problems(block: dict[str, str], c: dict[str, object]) -> list[str]:
    """PREREG section 8's claim constants against claim14.py (T3): the text must match the code, key by key."""
    want: dict[str, str] = {"pool": ",".join(c.get("COMPARATORS") or ()),                  # type: ignore[arg-type]
                            "primary_p1203": _p1203_text(c.get("PRIMARY_P1203", "?")),
                            "primary_metrics": ",".join(c.get("PRIMARY_METRICS") or ("?",)),              # type: ignore[arg-type]
                            "multiplicity": str(c.get("MULTIPLICITY")), "per_seed_rule": str(c.get("PER_SEED_RULE")),
                            "secondary_tests": ",".join(c.get("SECONDARY_TESTS") or ("?",)),              # type: ignore[arg-type]
                            "max_excluded": str(c.get("MAX_EXCLUDED")), "min_analysed": str(c.get("MIN_ANALYSED"))}
    ni = c.get("NI_STALL") or {}
    for m in NI_STALL_KEYS:
        want[f"ni_stall_{m}"] = f"{ni.get(m):g}" if isinstance(ni, dict) and m in ni else "?"      # type: ignore[union-attr]
    out = []
    for k in CLAIM_KEYS:
        if k not in block or MARK.search(block[k]):
            continue                                              # reported elsewhere (missing / open)
        got = block[k].replace(" ", "")
        if k.startswith("ni_stall_"):
            try:
                got = f"{float(got):g}"
            except ValueError:
                pass
        if got != want[k]:
            out.append(f"constant {k}: PREREG says {block[k]!r}, code says {want[k]!r}")
    return out


def _nums(v: object) -> str:
    """'a,b' for a tuple of numbers ('18,30', '0.1,0.25'), whatever int/float spelling the code uses."""
    return ",".join(f"{float(x):g}" for x in v) if isinstance(v, (tuple, list)) else "?"


def ops_problems(block: dict[str, str], g: dict[str, object], c: dict[str, object], f: dict[str, object],
                 pl: dict[str, object], h: dict[str, object]) -> list[str]:
    """PREREG section 8's operational constants against the code (M5): text on the left, the code's value on the right."""
    ni = c.get("NI") or {}
    ov = c.get("NI_OVERRIDES")
    classes = f.get("MACHINE_CLASSES")
    want: dict[str, str] = {
        "segment_deadline_h": _nums(g.get("SEGMENT_DEADLINE_H")),
        "lanes": str(g.get("LANES")),
        "retries": str(pl.get("RETRIES")),
        "backoff_s": _nums(f.get("BACKOFF_S")),
        "machine_classes": ",".join(sorted(classes)) if isinstance(classes, (set, frozenset)) else "?",
        "session_timeout_s": f"{float(h['SESSION_TIMEOUT_S']):g}" if isinstance(h.get("SESSION_TIMEOUT_S"), (int, float)) else "?",
        "quiet_s": f"{float(h['QUIET_S']):g}" if isinstance(h.get("QUIET_S"), (int, float)) else "?",
        "ni_overrides": "none" if ov == {} else "?",
    }
    for m in ("startup_s", "bitrate_mbps", "ssim_db"):
        want[f"ni_{m}"] = _nums(ni.get(m)) if isinstance(ni, dict) else "?"          # type: ignore[union-attr]
    out = []
    for k in OPS_KEYS:
        if k not in block or MARK.search(block[k]):
            continue
        got = block[k].replace(" ", "")
        if k in ("segment_deadline_h", "backoff_s") or k.startswith("ni_") and k != "ni_overrides":
            try:
                got = ",".join(f"{float(x):g}" for x in got.split(","))
            except ValueError:
                pass
        elif k in ("session_timeout_s", "quiet_s"):
            try:
                got = f"{float(got):g}"
            except ValueError:
                pass
        elif k == "machine_classes":
            got = ",".join(sorted(got.split(",")))
        if got != want[k]:
            out.append(f"constant {k}: PREREG says {block[k]!r}, code says {want[k]!r}")
    return out


def check(prereg: Path, gate: Path, claim: Path, freeze: bool = False, play: Path | None = None,
          harness: Path | None = None, ffile: Path | None = None) -> list[str]:
    text = prereg.read_text()
    problems: list[str] = []
    for n, line in enumerate(text.splitlines(), 1):
        if MARK.search(line):
            problems.append(f"{prereg.name}:{n}: open decision {MARK.search(line).group(0)}]]")        # type: ignore[union-attr]
    for d in range(1, 13):
        if not re.search(rf"^\| D{d} \|", text, re.M):
            problems.append(f"decision D{d} is missing from the register table")
    block = prereg_block(text)
    for k in CONST_KEYS:
        if k not in block:
            problems.append(f"section 8 has no constant {k!r}")
    g, c = module_consts(gate), module_consts(claim)
    want = {"machines": g.get("MACHINES"), "push_every": g.get("PUSH_EVERY"), "order_seed": g.get("ORDER_SEED"),
            "rp_windows": g.get("RP_WINDOWS"), "confirm_windows": (g.get("SIM_WEEKS") or {}).get("confirm14"),   # type: ignore[union-attr]
            "test_windows": (g.get("SIM_WEEKS") or {}).get("test14"),                                           # type: ignore[union-attr]
            "bootstrap_seed_decide": c.get("SEED_DECIDE"), "bootstrap_seed_report": c.get("SEED_REPORT"),
            "alpha": c.get("ALPHA"), "candidate": g.get("CAND_NAME")}
    for k, code_val in want.items():
        if k not in block or MARK.search(block[k]):
            continue                                              # already reported as open / missing
        try:
            reg = float(block[k]) if k == "alpha" else (block[k] if k == "candidate" else int(block[k]))
        except ValueError:
            problems.append(f"constant {k} = {block[k]!r} is not a plain value")
            continue
        if reg != code_val:
            problems.append(f"constant {k}: PREREG says {reg!r}, code says {code_val!r}")
    problems += claim_problems(block, c)
    root = HERE.parent
    play = play or root / "realplayer14" / "play.py"
    harness = harness or root / "realplayer14" / "harness.py"
    ffile = ffile or HERE / "from_findings14.py"
    problems += ops_problems(block, g, c, module_consts(ffile), module_consts(play), module_consts(harness))
    if freeze and g.get("DRAFT") is not False:
        problems.append(f"{gate.name}: DRAFT is {g.get('DRAFT')!r}; the freeze commit sets it False")
    return problems


def self_test() -> int:
    fails = 0

    def ok(name: str, cond: bool) -> None:
        nonlocal fails
        fails += not cond
        print(("ok   " if cond else "FAIL ") + name)
    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        gate = d / "gate.py"
        claim = d / "claim.py"
        gate.write_text("DRAFT = True\nMACHINES = 12\nPUSH_EVERY = 50 * MACHINES\nORDER_SEED = 14052\nRP_WINDOWS = 6000\n"
                        "SIM_WEEKS = {'confirm14': 1500, 'test14': 3000}\nCAND_NAME = 'r11c'\nSEGMENT_DEADLINE_H = (18, 30)\nLANES = 8\n")
        playf, harnf, fff = d / "play.py", d / "harness.py", d / "ff.py"
        playf.write_text("RETRIES = 3\n")
        harnf.write_text("SESSION_TIMEOUT_S = 1200.0\nQUIET_S = 180.0\n")
        fff.write_text("BACKOFF_S = (10.0, 30.0, 60.0)\nMACHINE_CLASSES = frozenset({'quiet_hang', 'conn_refused', 'decider_dead'})\n")
        claim.write_text("ALPHA = 0.05\nSEED_DECIDE, SEED_REPORT = 14050, 14051\nR = ('a', 'b')\nX = ('c',)\nCOMPARATORS = R + X\n"
                         "PRIMARY_P1203 = None\nPRIMARY_METRICS = ('qoe_lin', 'rebuffer_s')\nMULTIPLICITY = 'holm'\nPER_SEED_RULE = 'direction'\n"
                         "SECONDARY_TESTS = ('rebuffer_ratio', 'startup_s')\nMAX_EXCLUDED: int | None = 30\nMIN_ANALYSED = 4800\n"
                         "NI_STALL = {'rebuffer_s': 0.02, 'rebuffer_ratio': 0.0001, 'stall_count': 0.01, 'longest_stall_s': 0.02, 'stalled': 0.005}\n"
                         "NI = {'startup_s': (0.10, 0.25), 'bitrate_mbps': (0.02, 0.0), 'ssim_db': (0.0, 0.2)}\nNI_OVERRIDES: dict = {}\n")
        rows = "".join(f"| D{i} | x |\n" for i in range(1, 13))
        good = ("%s\n```\nPREREG_CONSTANTS\nmachines = 12\npush_every = 600\norder_seed = 14052\nlanes = 8\nrp_windows = 6000\n"
                "confirm_windows = 1500\ntest_windows = 3000\nbootstrap_seed_decide = 14050\nbootstrap_seed_report = 14051\n"
                "alpha = 0.05\ncandidate = r11c\npool = a,b,c\nprimary_p1203 = none\nprimary_metrics = qoe_lin,rebuffer_s\nmultiplicity = holm\n"
                "per_seed_rule = direction\nsecondary_tests = rebuffer_ratio,startup_s\nmax_excluded = 30\nmin_analysed = 4800\n"
                "ni_stall_rebuffer_s = 0.02\nni_stall_rebuffer_ratio = 0.0001\nni_stall_stall_count = 0.01\n"
                "ni_stall_longest_stall_s = 0.02\nni_stall_stalled = 0.005\n"
                "segment_deadline_h = 18,30\nretries = 3\nbackoff_s = 10,30,60\n"
                "machine_classes = conn_refused,decider_dead,quiet_hang\nsession_timeout_s = 1200\nquiet_s = 180\n"
                "ni_startup_s = 0.10,0.25\nni_bitrate_mbps = 0.02,0\nni_ssim_db = 0,0.2\nni_overrides = none\n```\n" % rows)
        p = d / "p.md"
        p.write_text(good)
        def chk(**kw: object) -> list[str]:
            return check(p, gate, claim, play=playf, harness=harnf, ffile=fff, **kw)       # type: ignore[arg-type]
        ok("a complete, consistent register passes", chk() == [])
        ok("--freeze refuses DRAFT = True", any("DRAFT" in x for x in chk(freeze=True)))
        p.write_text(good.replace("machines = 12", "machines = [[D10]]"))
        ok("an open [[D10]] marker is reported", any("open decision [[D10]]" in x for x in chk()))
        p.write_text(good.replace("machines = 12", "machines = 10"))
        ok("a constant that differs from the gate is reported", any("machines: PREREG says 10, code says 12" in x for x in chk()))
        p.write_text(good.replace("| D7 | x |\n", ""))
        ok("a missing decision D7 is reported", any("D7 is missing" in x for x in chk()))
        p.write_text(good.replace("alpha = 0.05\n", ""))
        ok("a missing constant is reported", any("no constant 'alpha'" in x for x in chk()))
        p.write_text(good.replace("push_every = 600", "push_every = 500"))
        ok("PUSH_EVERY 500 vs the code's 50 x MACHINES = 600 is reported", any("push_every" in x for x in chk()))
        for k, old, new in (("primary_metrics", "primary_metrics = qoe_lin,rebuffer_s", "primary_metrics = qoe_lin"),
                            ("multiplicity", "multiplicity = holm", "multiplicity = bonferroni"),
                            ("per_seed_rule", "per_seed_rule = direction", "per_seed_rule = holm"),
                            ("secondary_tests", "secondary_tests = rebuffer_ratio,startup_s", "secondary_tests = startup_s")):
            p.write_text(good.replace(old, new))
            ok(f"T3: a changed {k} is reported", any(f"constant {k}:" in x for x in chk()))
        p.write_text(good.replace("max_excluded = 30", "max_excluded = 60"))
        ok("a MAX_EXCLUDED that differs from the code is reported", any("max_excluded: PREREG says '60', code says '30'" in x for x in chk()))
        p.write_text(good.replace("primary_p1203 = none", "primary_p1203 = sup"))
        ok("a P.1203 switch that differs from the code is reported", any("primary_p1203" in x for x in chk()))
        p.write_text(good.replace("ni_stall_stalled = 0.005", "ni_stall_stalled = 0.01"))
        ok("a changed NI stall margin is reported", any("ni_stall_stalled" in x for x in chk()))
        p.write_text(good.replace("pool = a,b,c", "pool = a,b"))
        ok("a pool that differs from the code is reported", any("pool: PREREG" in x for x in chk()))
        p.write_text(good.replace("max_excluded = 30\n", ""))
        ok("a missing claim constant is reported", any("no constant 'max_excluded'" in x for x in chk()))
        ok("module_consts evaluates arithmetic and tuple targets", module_consts(gate)["PUSH_EVERY"] == 600 and module_consts(claim)["SEED_REPORT"] == 14051)
        for k, old, new in (("segment_deadline_h", "segment_deadline_h = 18,30", "segment_deadline_h = 6,30"),
                            ("retries", "retries = 3", "retries = 1"), ("backoff_s", "backoff_s = 10,30,60", "backoff_s = 1,1,1"),
                            ("machine_classes", "conn_refused,decider_dead,quiet_hang", "conn_refused,decider_dead,quiet_hang,timeout"),
                            ("session_timeout_s", "session_timeout_s = 1200", "session_timeout_s = 2400"),
                            ("quiet_s", "quiet_s = 180", "quiet_s = 60"), ("ni_startup_s", "ni_startup_s = 0.10,0.25", "ni_startup_s = 0.20,0.25"),
                            ("ni_bitrate_mbps", "ni_bitrate_mbps = 0.02,0", "ni_bitrate_mbps = 0.05,0"),
                            ("ni_ssim_db", "ni_ssim_db = 0,0.2", "ni_ssim_db = 0,0.5"), ("ni_overrides", "ni_overrides = none", "ni_overrides = x")):
            p.write_text(good.replace(old, new))
            ok(f"M5: a changed {k} is reported", any(f"constant {k}:" in x for x in chk()))
        p.write_text(good.replace("retries = 3\n", ""))
        ok("M5: a missing retries constant is reported", any("no constant 'retries'" in x for x in chk()))
        gate.write_text(gate.read_text().replace("(18, 30)", "(6, 30)"))
        p.write_text(good)
        ok("M5: a SEGMENT_DEADLINE_H changed in the gate (PREREG still 18,30) is reported", any("segment_deadline_h" in x for x in chk()))
        gate.write_text(gate.read_text().replace("LANES = 8", "LANES = 4").replace("(6, 30)", "(18, 30)"))
        ok("M5: lanes (compared with the gate's LANES) is reported when it differs", any("constant lanes:" in x for x in chk()))

    real = HERE / "PREREG_R14.md"
    if real.is_file() and (HERE / "gate_r14.py").is_file():
        probs = check(real, HERE / "gate_r14.py", HERE / "claim14.py")
        decisions = {re.search(r"\[\[D\d+", x).group(0) for x in probs if "open decision" in x}      # type: ignore[union-attr]
        ok("the real skeleton has no problem except open decisions and not-yet-written claim constants (T3 keys)",
           all("open decision" in x or any(f"no constant {k!r}" in x for k in CLAIM_KEYS) for x in probs))
        print(f"info {sum('no constant' in x for x in probs)} claim constants are not yet in PREREG section 8")
        print(f"info the skeleton still has {sum('open decision' in x for x in probs)} open-marker lines "
              f"covering {sorted(decisions, key=lambda s: int(s[3:]))}")
    print("prereg14_check self-test OK" if not fails else f"prereg14_check self-test FAILED: {fails}")
    return 1 if fails else 0


def main() -> int:
    a = sys.argv[1:]
    if "--self-test" in a:
        return self_test()
    if not a:
        print(__doc__)
        return 2
    gate = Path(a[a.index("--gate") + 1]) if "--gate" in a else HERE / "gate_r14.py"
    claim = Path(a[a.index("--claim") + 1]) if "--claim" in a else HERE / "claim14.py"
    opt = {k: Path(a[a.index(f"--{k}") + 1]) if f"--{k}" in a else None for k in ("play", "harness", "ff")}
    problems = check(Path(a[0]), gate, claim, "--freeze" in a, opt["play"], opt["harness"], opt["ff"])
    print("\n".join(problems) if problems else "PREREG_R14 check OK: nothing open, constants agree")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
