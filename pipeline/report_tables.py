#!/usr/bin/env python3
"""The registered-tests tables of the FC-ABR paper, from the committed records only.

Reads (never a row of sealed data): ``TEST_LOOKS.jsonl`` (every registered look), ``LEDGER.jsonl`` (every event),
the committed look files of each registration (``look*.json``, ``*_result.json``, ``result.json``: they hold the
statistics), the draw files (``draw*.json``) and the seed, look-size and alpha constants of the gate and claim scripts.

Writes ``REGISTERED_TESTS.md`` with
  (a) one table of every registered look in chronological order (protocol, kind, week, windows, seeds, decision,
      tests passed of, the weakest test with its difference, CI and p, commit, status);
  (b) the full per-test tables of RP10 (both looks), confirm13 and test13, read from their look files, and RP9's final
      look (the registered FAIL);
  (c) a window-flow summary per registration (drawn -> logged -> played -> analysed, with the exclusion fields the
      look files record);
  (d) the deviations and amendments recorded in ``LEDGER.jsonl`` (events ``amendment``, ``lock`` with their reasons,
      ``abandoned``, and the recorded overrides and stops);
  and, last, the generation log: everything the script read and everything it could not find.

A field that the records do not hold is reported as missing and never guessed. A missing *required* field (the
fields a row cannot be stated without) is printed as ``ERROR`` and the script exits with status 1 after writing the
document. RP13 (the browser test of PREREG_R13) has no result in the records while it runs: its row is ``pending``.

Usage::

    python3 report_tables.py [--root PIPELINE_DIR] [--out REGISTERED_TESTS.md] [--figs FIGS_DIR]

``--root`` is the pipeline directory that holds TEST_LOOKS.jsonl (default: this file's directory); ``--out`` defaults
to ``<root>/REGISTERED_TESTS.md``; ``--figs`` (default ``<root>/figs``) is only searched for the two hand-written
flow figures, whose numbers are checked against the tables.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

# --------------------------------------------------------------------------------------------------------------------
# What the records are, and where the statistics of each registered look were committed.
# These tables name files; every number in the document comes from the files themselves.
# --------------------------------------------------------------------------------------------------------------------

# The committed look file of each registered look: (prereg, kind, look) -> where its deciding analysis, its second
# bootstrap seed and (real-player looks) the simulator's unregistered score of the same windows sit in the file.
LOOK_FILES: dict[tuple[str, str | None, int | None], dict[str, Any]] = {
    # PREREG2 wrote its gate result into TEST_LOOKS itself; its primary endpoint is the pooled QoE test plus the
    # Amendment-1 tests (PREREG2.md section 3); the per-scenario tests are secondary.
    ("PREREG2", "run", None): {"inline": "gate", "inline_keys": ["pool", "amendment1"]},
    ("PREREG2", "confirm", None): {"inline": "gate", "inline_keys": ["pool", "amendment1"]},
    ("PREREG4", "dev-confirm", None): {"file": "p4_runs/dev-confirm_c2/result.json", "deciding": ["claim"]},
    ("PREREG4", "test", None): {"file": "p4_runs/test_c2/result.json", "deciding": ["claim"]},
    ("PREREG5", "dev-confirm5", None): {"file": "p4_runs/p5/dev-confirm5_c2r/result.json", "deciding": ["claim"]},
    ("PREREG5", "test5", None): {"file": "p4_runs/p5/test5_c2r/result.json", "deciding": ["claim"]},
    ("PREREG6", "confirm6", None): {"file": "p6_runs/confirm6_h1/result.json", "deciding": ["claim"]},
    ("PREREG6", "test6", None): {"file": "p6_runs/test6_h1/result.json", "deciding": ["claim"]},
    ("PREREG7", "test7", None): {"file": "p7_runs/test7_h1/result.json", "deciding": ["claim"],
                                 "exclude": ["secondary"], "secondary": ["claim", "secondary"]},
    ("RP1", "rp1", None): {},                                # no committed look file is known to this script
    ("PREREG8C", "confirm8", None): {"file": "p8_runs/sealed8/confirm8_result.json", "deciding": ["claim"]},
    ("PREREG8D", "test8", None): {"file": "p8_runs/sealed8/test8_result.json", "deciding": ["claim"]},
    ("PREREG9", "confirm9", None): {"file": "p9_runs/sealed9/confirm9_result.json", "deciding": ["target"]},
    ("PREREG9", "test9", None): {"file": "p9_runs/sealed9/test9_result.json", "deciding": ["target"]},
    ("RP9", "rp9", 1): {"file": "p9_runs/sealed_rp9/look1.json", "deciding": ["real"],
                        "second": ["real_second_seed"], "sim": ["sim_not_registered"]},
    ("RP9", "rp9", 2): {"file": "p9_runs/sealed_rp9/look2.json", "deciding": ["real"],
                        "second": ["real_second_seed"], "sim": ["sim_not_registered"],
                        "extras": ["p9_runs/sealed_rp9/look2_descriptive.json"]},
    ("RP9", "rp9", 3): {"file": "p9_runs/sealed_rp9/look3.json", "deciding": ["real"],
                        "second": ["real_second_seed"], "sim": ["sim_not_registered"],
                        "extras": ["p9_runs/sealed_rp9/look3_descriptive.json",
                                   "p9_runs/sealed_rp9/look3_without_moved.json"]},
    ("RP10", "rp10", 1): {"file": "p11_runs/sealed_rp10/look1.json", "deciding": ["real"],
                          "second": ["real_second_seed"], "sim": ["sim_not_registered"]},
    ("RP10", "rp10", 2): {"file": "p11_runs/sealed_rp10/look2.json", "deciding": ["real"],
                          "second": ["real_second_seed"], "sim": ["sim_not_registered"]},
    ("PREREG_S11", "s11", None): {},                         # abandoned before any result was computed
    ("PREREG_R13", "confirm13", None): {"file": "p13_runs/sealed_confirm13/look.json", "deciding": ["seed_13050"],
                                        "second": ["seed_13051"]},
    ("PREREG_R13", "test13", None): {"file": "p13_runs/sealed_test13/look.json", "deciding": ["seed_13050"],
                                     "second": ["seed_13051"]},
    ("PREREG_R13", "rp13", None): {},                        # running: nothing of sealed_rp13 is read
}

# The week draws (file metadata only, after each lock): prereg -> (draw file, {kind: key of the drawn week}).
DRAW_FILES: dict[str, tuple[str, dict[str, str]]] = {
    "PREREG9": ("p9_runs/draw9.json", {"confirm9": "confirm9", "test9": "test9"}),
    "RP9": ("p9_runs/draw_rp9.json", {"rp9": "rp9"}),
    "RP10": ("p11_runs/draw_rp10.json", {"rp10": "rp10"}),
    "PREREG_S11": ("p11_runs/draw_s11.json", {"s11": "s11"}),
    "PREREG_R13": ("p13_runs/draw_r13.json", {"confirm13": "confirm13", "test13": "test13", "rp13": "rp13"}),
}

# Where each protocol's bootstrap seeds (and, for the sequential and single-analysis designs, the look sizes, nominal
# levels and alpha) are fixed in code.
CODE_CONSTANTS: dict[str, list[str]] = {
    "PREREG4": ["gate4.py"], "PREREG5": ["gate5.py"], "PREREG6": ["gate6.py"], "PREREG7": ["gate7.py"],
    "RP1": ["gate_rp1.py"], "PREREG8C": ["gate8.py"], "PREREG8D": ["gate8d.py"], "PREREG9": ["gate9.py", "ml8.py"],
    "RP9": ["gate_rp9.py", "claim_rp9.py"], "RP10": ["gate_rp10.py", "claim_rp10.py", "claim_rp9.py"],
    "PREREG_S11": ["gate_s11.py"], "PREREG_R13": ["gate_r13.py", "claim13.py"],
}

# Looks played in the real browser (Chromium over mahimahi); every other look is the trace-driven simulator.
BROWSER_KINDS = {"rp1", "rp9", "rp10", "rp13"}
# The ML unit of a browser look, as the claim scripts define it (claim_rp9.py, claim13.py docstrings).
BROWSER_ML_UNIT = "ML slot: window i plays seed i mod 5"

# Research steps whose freeze event opens a registration's flow (LEDGER prereg of the step -> registration).
FREEZE_STEP: dict[str, str] = {"PREREG_R13": "R13"}

# LEDGER events listed under "deviations and amendments".
DEVIATION_EVENTS = ("amendment", "amendment1_adopted", "lock", "abandoned", "override", "stopped", "stop")

COMPARATOR_NAMES = {"ttp_mpc": "TTP-MPC", "ttp_mpc6": "TTP-MPC6", "mpc": "MPC", "robustmpc": "RobustMPC",
                    "bola": "BOLA", "pensieve_puffer": "Pensieve-Puffer", "fugu": "Fugu", "bba": "BBA"}

# Paths this script must never open (sealed rows, or the running test). Defensive: the registry above names none.
FORBIDDEN_PARTS = ("sealed_rp13",)
FORBIDDEN_NAMES = re.compile(r"(^rows.*\.jsonl$)|(\.logs\.jsonl\.gz$)|(^ml\.jsonl$)")

# --------------------------------------------------------------------------------------------------------------------
# Logging: everything read, everything not found.
# --------------------------------------------------------------------------------------------------------------------

LOG: list[str] = []
NOT_FOUND: list[str] = []
ERRORS: list[str] = []


class MissingField(Exception):
    """A field the records should hold is absent; the row is written with the gap named, never guessed."""


def log(msg: str) -> None:
    print(msg, flush=True)
    LOG.append(msg)


def not_found(msg: str) -> None:
    NOT_FOUND.append(msg)
    log(f"NOT FOUND: {msg}")


def error(msg: str) -> None:
    ERRORS.append(msg)
    log(f"ERROR: {msg}")


def need(d: dict[str, Any], key: str, where: str) -> Any:
    if key not in d:
        raise MissingField(f"{where}: required field '{key}' is missing")
    return d[key]


# --------------------------------------------------------------------------------------------------------------------
# Reading
# --------------------------------------------------------------------------------------------------------------------

def guard(path: Path) -> None:
    if any(part in FORBIDDEN_PARTS for part in path.parts) or FORBIDDEN_NAMES.search(path.name):
        raise SystemExit(f"refusing to open sealed data: {path}")


def read_json(path: Path) -> Any:
    guard(path)
    with path.open() as f:
        return json.load(f)


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    guard(path)
    rows = []
    with path.open() as f:
        for n, line in enumerate(f, 1):
            if line.strip():
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError as e:
                    raise SystemExit(f"{path}:{n}: not JSON ({e})")
    return rows


def utc(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def short_utc(s: str | None) -> str:
    return "n/a" if not s else utc(s).strftime("%Y-%m-%d %H:%M")


def blame_map(root: Path, rel: str) -> dict[int, str]:
    """TEST_LOOKS.jsonl line number (1-based) -> commit that added the line (git blame; append-only file)."""
    repo = root.parent
    if not (repo / ".git").exists():
        not_found(f"git repository above {root} (no .git): commits of the looks are not available")
        return {}
    try:
        out = subprocess.run(["git", "-C", str(repo), "blame", "--porcelain", "--", rel],
                             capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as e:
        not_found(f"git blame of {rel} failed ({e}); commits of the looks are not available")
        return {}
    if out.returncode != 0:
        not_found(f"git blame of {rel} failed: {out.stderr.strip()[:200]}")
        return {}
    m: dict[int, str] = {}
    for line in out.stdout.splitlines():
        parts = line.split()
        if len(parts) >= 3 and re.fullmatch(r"[0-9a-f]{40}", parts[0]) and parts[1].isdigit() and parts[2].isdigit():
            m[int(parts[2])] = parts[0]
    return m


def short_sha(sha: str | None) -> str:
    if not sha:
        return "n/a"
    return "uncommitted" if set(sha) == {"0"} else sha[:7]


def code_constants(root: Path, files: list[str]) -> dict[str, Any]:
    """SEEDS / SEED_DECIDE,SEED_REPORT / LOOKS / NOMINAL / ALPHA / RP_WINDOWS as the scripts write them (text only)."""
    found: dict[str, Any] = {}
    for name in files:
        p = root / name
        if not p.exists():
            not_found(f"{name} (constants of the protocol)")
            continue
        text = p.read_text()
        m = re.search(r"^SEEDS\s*=\s*\(([^)]*)\)", text, re.M)
        if m and "seeds" not in found:
            found["seeds"] = tuple(int(x) for x in re.findall(r"\d+", m.group(1)))
            found["seeds_source"] = name
        m = re.search(r"^SEEDS\s*=\s*\{([^}]*)\}", text, re.M)
        if m and "seeds_by_kind" not in found:
            found["seeds_by_kind"] = {k: (int(a), int(b)) for k, a, b in
                                      re.findall(r'"([^"]+)"\s*:\s*\(\s*(\d+)\s*,\s*(\d+)\s*\)', m.group(1))}
            found["seeds_source"] = name
        m = re.search(r"^SEED_DECIDE,\s*SEED_REPORT\s*=\s*(\d+),\s*(\d+)", text, re.M)
        if m and "seeds" not in found:
            found["seeds"] = (int(m.group(1)), int(m.group(2)))
            found["seeds_source"] = name
        for const in ("LOOKS", "NOMINAL"):
            m = re.search(rf"^{const}\s*=\s*\(([^)]*)\)", text, re.M)
            if m and const.lower() not in found:
                found[const.lower()] = tuple(float(x) if "." in x else int(x) for x in re.findall(r"[\d.]+", m.group(1)))
                found[const.lower() + "_source"] = name
        for const in ("ALPHA", "RP_WINDOWS", "FUTILITY_P"):
            m = re.search(rf"^{const}\s*=\s*([\d.]+)", text, re.M)
            if m and const.lower() not in found:
                found[const.lower()] = float(m.group(1)) if "." in m.group(1) else int(m.group(1))
                found[const.lower() + "_source"] = name
    return found


# --------------------------------------------------------------------------------------------------------------------
# Tests inside a look file
# --------------------------------------------------------------------------------------------------------------------

DIFF_KEYS = ("diff", "mean_diff", "mean_diff_good", "good_direction_diff")
CI_KEYS = ("ci", "ci95")
MARGIN_KEYS = ("margin", "boundary")
P_KEYS = ("p", "p_sup", "p_ni", "p_bh", "p_sup_bh", "p_ni_bh")
STRUCTURE = {"comparators", "tests", "units", "against", "scenarios"}


def is_test(o: Any) -> bool:
    return isinstance(o, dict) and "pass" in o and any(k in o for k in P_KEYS) and any(k in o for k in DIFF_KEYS)


def leaf_tests(o: Any, path: tuple[str, ...] = ()) -> list[tuple[tuple[str, ...], dict[str, Any]]]:
    """Every test dict (has pass, a p-value and a difference) under ``o``, with its path."""
    if is_test(o):
        return [(path, o)]
    out: list[tuple[tuple[str, ...], dict[str, Any]]] = []
    if isinstance(o, dict):
        for k, v in o.items():
            out.extend(leaf_tests(v, path + (str(k),)))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            out.extend(leaf_tests(v, path + (str(i),)))
    return out


def first(o: dict[str, Any], keys: tuple[str, ...]) -> tuple[str | None, Any]:
    for k in keys:
        if k in o and o[k] is not None:
            return k, o[k]
    return None, None


def label(path: tuple[str, ...]) -> str:
    parts = [COMPARATOR_NAMES.get(p, p) for p in path if p not in STRUCTURE]
    return " / ".join(parts)


def fnum(x: Any, signed: bool = True) -> str:
    if x is None:
        return "n/a"
    if isinstance(x, bool):
        return str(x)
    if not isinstance(x, (int, float)):
        return str(x)
    if x == 0:
        return "0"
    if abs(x) >= 0.001:
        return f"{x:+.4f}" if signed else f"{x:.4f}"
    return f"{x:+.3g}" if signed else f"{x:.3g}"


def fp(p: Any) -> str:
    if p is None:
        return "n/a"
    return f"{p:.4f}" if isinstance(p, (int, float)) else str(p)


def fci(ci: Any) -> str:
    if not isinstance(ci, (list, tuple)) or len(ci) != 2:
        return "n/a"
    return f"[{fnum(ci[0])}, {fnum(ci[1])}]"


def describe_test(path: tuple[str, ...], t: dict[str, Any]) -> str:
    pk, p = first(t, P_KEYS)
    dk, d = first(t, DIFF_KEYS)
    ck, ci = first(t, CI_KEYS)
    mk, m = first(t, MARGIN_KEYS)
    kind = t.get("test") or ("NI" if path and path[-1].endswith("_NI") else ("sup" if path and path[-1].endswith("_sup") else ""))
    s = f"{label(path)}" + (f" ({kind})" if kind else "") + f": diff {fnum(d)}"
    s += f", 95% CI {fci(ci)}" if ck else ", CI not recorded"
    s += f", {pk} {fp(p)}"
    if mk is not None:
        s += f", {mk} {fnum(m, signed=False)}"
    s += f", pass {t['pass']}"
    return s


def weakest(tests: list[tuple[tuple[str, ...], dict[str, Any]]]) -> tuple[tuple[str, ...], dict[str, Any]] | None:
    """The test with the largest p-value (ties: the smallest difference)."""
    if not tests:
        return None

    def key(item: tuple[tuple[str, ...], dict[str, Any]]) -> tuple[float, float]:
        _, t = item
        _, p = first(t, P_KEYS)
        _, d = first(t, DIFF_KEYS)
        return (float(p) if isinstance(p, (int, float)) else -1.0, -(float(d) if isinstance(d, (int, float)) else 0.0))

    return max(tests, key=key)


def dig(o: Any, path: list[str] | None) -> Any:
    if path is None:
        return None
    for k in path:
        if not isinstance(o, dict) or k not in o:
            return None
        o = o[k]
    return o


def count_pass(tests: list[tuple[tuple[str, ...], dict[str, Any]]]) -> tuple[int, int]:
    return sum(1 for _, t in tests if t.get("pass") is True), len(tests)


# --------------------------------------------------------------------------------------------------------------------
# Rows of table (a)
# --------------------------------------------------------------------------------------------------------------------

class Look:
    """One registered look: its logged event, its result event (if any) and its committed look file (if any)."""

    def __init__(self, prereg: str, kind: str | None, look: int | None) -> None:
        self.prereg, self.kind, self.look = prereg, kind, look
        self.logged: dict[str, Any] | None = None
        self.logged_line: int | None = None
        self.result: dict[str, Any] | None = None
        self.result_line: int | None = None
        self.file: Path | None = None
        self.data: Any = None
        self.deciding: Any = None
        self.second: Any = None
        self.sim: Any = None
        self.extras: dict[str, Any] = {}
        self.consts: dict[str, Any] = {}
        self.notes: list[str] = []
        self.cells: dict[str, str] = {}

    @property
    def key(self) -> tuple[str, str | None, int | None]:
        return (self.prereg, self.kind, self.look)

    @property
    def name(self) -> str:
        s = f"{self.prereg} {self.kind or '(kind not recorded)'}"
        return s + (f" look {self.look}" if self.look is not None else "")

    @property
    def when(self) -> dt.datetime:
        src = self.result or self.logged or {}
        return utc(src["utc"]) if "utc" in src else dt.datetime.max.replace(tzinfo=dt.timezone.utc)

    @property
    def environment(self) -> str:
        return "real browser" if (self.kind or "") in BROWSER_KINDS else "simulator"


def load_looks(test_looks: list[dict[str, Any]]) -> list[Look]:
    """Pair every 'result' row of TEST_LOOKS with its 'logged' row; keep logged rows without a result (pending)."""
    looks: dict[tuple[str, str | None, int | None], Look] = {}
    logged_rows: list[tuple[int, dict[str, Any]]] = []
    for n, r in enumerate(test_looks, 1):
        ev = r.get("event")
        prereg = r.get("prereg")
        if prereg is None:
            error(f"TEST_LOOKS.jsonl line {n}: no 'prereg' field; row skipped")
            continue
        if ev == "logged":
            logged_rows.append((n, r))
        elif ev == "result":
            kind = r.get("kind")
            look = r.get("look")
            lk = Look(prereg, kind, look)
            lk.result, lk.result_line = r, n
            if kind is None:
                lk.notes.append("result row has no 'kind' field")
            looks[lk.key] = lk
        else:
            error(f"TEST_LOOKS.jsonl line {n}: unknown event '{ev}'")
    for n, r in logged_rows:
        kind = r.get("kind")
        matched = [lk for lk in looks.values() if lk.prereg == r["prereg"] and (lk.kind == kind or kind is None)]
        if not matched:
            lk = Look(r["prereg"], kind, None)
            looks[lk.key] = lk
            matched = [lk]
        for lk in matched:
            lk.logged, lk.logged_line = r, n
            if kind is None:
                lk.notes.append("logged row has no 'kind' field (matched by protocol only)")
    for lk in looks.values():
        if lk.logged is None:
            not_found(f"{lk.name}: no 'logged' row in TEST_LOOKS.jsonl for this result")
    return sorted(looks.values(), key=lambda lk: lk.when)


def attach_files(lk: Look, root: Path) -> None:
    spec = LOOK_FILES.get(lk.key)
    if spec is None:
        not_found(f"{lk.name}: no committed look file is registered in this script for this look")
        return
    if "inline" in spec:
        if lk.result and spec["inline"] in lk.result:
            g = lk.result[spec["inline"]]
            keys = spec.get("inline_keys")
            if keys:
                lk.deciding = {k: g[k] for k in keys if k in g}
                for k in keys:
                    if k not in g:
                        not_found(f"{lk.name}: '{spec['inline']}.{k}' absent from its TEST_LOOKS result row")
                lk.notes.append(f"statistics inline in TEST_LOOKS ('{spec['inline']}': primary parts {', '.join(keys)})")
            else:
                lk.deciding = g
                lk.notes.append(f"statistics inline in TEST_LOOKS ('{spec['inline']}')")
        else:
            not_found(f"{lk.name}: inline field '{spec['inline']}' absent from its TEST_LOOKS result row")
        return
    if "file" not in spec:
        if lk.result is not None:
            not_found(f"{lk.name}: no committed look file is known for this look; TEST_LOOKS/LEDGER fields only")
        return
    p = root / spec["file"]
    if not p.exists():
        not_found(f"{lk.name}: look file {spec['file']} (absent under {root})")
        return
    lk.file = p
    lk.data = read_json(p)
    lk.deciding = dig(lk.data, spec["deciding"])
    if lk.deciding is None:
        not_found(f"{lk.name}: subtree {'/'.join(spec['deciding'])} absent from {spec['file']}")
    elif spec.get("exclude") and isinstance(lk.deciding, dict):
        lk.deciding = {k: v for k, v in lk.deciding.items() if k not in spec["exclude"]}
    if "secondary" in spec:
        sec = dig(lk.data, spec["secondary"])
        if sec is None:
            not_found(f"{lk.name}: secondary subtree {'/'.join(spec['secondary'])} absent from {spec['file']}")
        else:
            sp, sn = count_pass(leaf_tests(sec))
            lk.notes.append(f"secondary claim ({'/'.join(spec['secondary'])}, not decisive): PASS={sec.get('PASS')}, "
                            f"{sp} of {sn} tests counted")
    if "second" in spec:
        lk.second = dig(lk.data, spec["second"])
        if lk.second is None:
            not_found(f"{lk.name}: subtree {'/'.join(spec['second'])} (second bootstrap seed) absent from {spec['file']}")
    if "sim" in spec:
        lk.sim = dig(lk.data, spec["sim"])
        if lk.sim is None:
            not_found(f"{lk.name}: subtree {'/'.join(spec['sim'])} absent from {spec['file']}")
    for extra in spec.get("extras", []):
        q = root / extra
        if q.exists():
            lk.extras[extra] = read_json(q)
        else:
            not_found(f"{lk.name}: descriptive file {extra}")
    log(f"read {spec['file']}" + (f" + {len(lk.extras)} descriptive file(s)" if lk.extras else ""))


def draw_week(lk: Look, root: Path) -> tuple[str | None, dict[str, Any] | None]:
    """The week drawn for this look, from its protocol's draw file (returns (week, draw record))."""
    if lk.prereg not in DRAW_FILES:
        return None, None
    rel, keys = DRAW_FILES[lk.prereg]
    p = root / rel
    if not p.exists():
        not_found(f"{lk.name}: draw file {rel}")
        return None, None
    d = read_json(p)
    k = keys.get(lk.kind or "")
    if k is None or k not in d:
        not_found(f"{lk.name}: week key '{k}' in {rel}")
        return None, d
    return d[k], d


def seeds_text(lk: Look) -> str:
    c = lk.consts
    parts = []
    if "seeds_by_kind" in c:
        s = c["seeds_by_kind"].get(lk.kind or "")
        if s:
            parts.append(f"bootstrap {s[0]} decides, {s[1]} second ({c['seeds_source']})")
        else:
            not_found(f"{lk.name}: bootstrap seeds for kind '{lk.kind}' in {c['seeds_source']}")
    elif "seeds" in c:
        parts.append(f"bootstrap {c['seeds'][0]} decides, {c['seeds'][1]} second ({c['seeds_source']})")
    elif lk.result and "bootstrap_seed" in lk.result:
        parts.append(f"bootstrap {lk.result['bootstrap_seed']} (TEST_LOOKS)")
    else:
        not_found(f"{lk.name}: bootstrap seeds (no SEEDS constant found in {CODE_CONSTANTS.get(lk.prereg)})")
        parts.append("bootstrap seeds not found")
    if (lk.kind or "") in BROWSER_KINDS:
        parts.insert(0, BROWSER_ML_UNIT if lk.kind != "rp1" else "ML h1 (see PREREG_RP1.md)")
    elif isinstance(lk.deciding, dict) and isinstance(lk.deciding.get("units"), dict):
        parts.insert(0, "ML units: " + ", ".join(lk.deciding["units"].keys()))
    elif lk.deciding is not None:
        parts.insert(0, "ML units: not recorded in the look file")
    return "; ".join(parts)


# The LEDGER result event of an early look names its week in free text; the look's kind as those texts spell it.
KIND_TOKENS: dict[str, list[str]] = {
    "dev-confirm5": ["dev-confirm-5", "dev-confirm5"], "test5": ["test-5", "test5"],
    "confirm6": ["dev-confirm-6", "confirm6"], "test6": ["test-6", "test6"], "test7": ["test7"], "rp1": ["RP1"],
    "confirm8": ["confirm8"], "test8": ["test8"],
}
DATE_RANGE = re.compile(r"(\d{4}-\d{2}-\d{2})(?:\.\.|\s*(?:to|-)\s*)(\d{2})\b")


def week_from_ledger_text(lk: Look, ledger: list[dict[str, Any]]) -> str | None:
    """The one date range named in the 'what' text of this look's LEDGER result event, or None (ambiguity is
    reported, never resolved by choice)."""
    tokens = KIND_TOKENS.get(lk.kind or "")
    if not tokens:
        return None
    found: set[str] = set()
    for e in ledger:
        if e.get("prereg") != lk.prereg or e.get("event") != "result":
            continue
        text = " ".join(str(e.get(k, "")) for k in ("iteration", "what"))
        if not any(t in text for t in tokens):
            continue
        for m in DATE_RANGE.finditer(str(e.get("what", ""))):
            found.add(f"{m.group(1)}..{m.group(2)}")
    if len(found) == 1:
        return found.pop()
    if len(found) > 1:
        not_found(f"{lk.name}: week is ambiguous in the LEDGER result text ({sorted(found)}); left blank")
    return None


def decision_of(lk: Look) -> tuple[str, str]:
    """(decision, status) from the result row; pending/abandoned rows are decided by the caller."""
    r = lk.result
    assert r is not None
    where = f"TEST_LOOKS line {lk.result_line}"
    if "decision" in r:
        d = str(r["decision"])
        final = r.get("final")
        if d == "PASS":
            return d, "PASS" + (" (final look)" if final else "")
        if d == "FAIL":
            return d, "FAIL" + (" (final look)" if final else "")
        if d == "CONTINUE":
            return d, "interim look: CONTINUE (not a result)"
        return d, d
    if "gate" in r:
        g = r["gate"]
        p = need(g, "PASS", where + " gate")
        return ("PASS" if p else "FAIL"), ("PASS" if p else "FAIL")
    if "PASS" in r:
        p = r["PASS"]
        return ("PASS" if p else "FAIL"), ("PASS" if p else "FAIL")
    raise MissingField(f"{where}: none of 'decision', 'PASS', 'gate' present")


def passed_of(lk: Look) -> str:
    r = lk.result
    assert r is not None
    if "passed" in r and "of" in r:
        s = f"{r['passed']} of {r['of']}"
        if "second_seed_passed" in r:
            s += f" (2nd seed {r['second_seed_passed']})"
        elif "second_seed_decision" in r and isinstance(lk.second, dict) and "passed" in lk.second:
            s += f" (2nd seed {lk.second['passed']} of {lk.second.get('of', '?')})"
        return s
    if "gate" in r:
        g = r["gate"]
        bits = []
        if isinstance(g.get("pool"), dict) and "pass" in g["pool"]:
            bits.append(f"pooled QoE {'pass' if g['pool']['pass'] else 'fail'}")
        if isinstance(g.get("amendment1"), dict) and isinstance(g["amendment1"].get("tests"), dict):
            t = g["amendment1"]["tests"]
            bits.append(f"Amendment-1 tests {sum(1 for v in t.values() if v.get('pass'))} of {len(t)}")
        if "scenarios_passed" in g and isinstance(g.get("scenarios"), dict):
            bits.append(f"scenarios {g['scenarios_passed']} of {len(g['scenarios'])} (secondary)")
        return "; ".join(bits) if bits else "gate fields not recognised"
    if lk.deciding is not None:
        tests = leaf_tests(lk.deciding)
        if tests:
            p, n = count_pass(tests)
            lk.notes.append("passed/of not in TEST_LOOKS; counted from the look file's tests")
            return f"{p} of {n} (counted from look file)"
    not_found(f"{lk.name}: 'passed'/'of' (not in TEST_LOOKS and no test list in a look file)")
    return "not recorded"


def flags_text(r: dict[str, Any]) -> str:
    keys = ("final", "PASS", "confirm_PASS", "PASS_mean_only", "secondary_PASS", "second_seed_PASS", "primary_pass",
            "second_seed_decision", "wrong_side")
    bits = []
    for k in keys:
        if k in r:
            v = r[k]
            bits.append(f"{k}={v if not isinstance(v, list) else (len(v) or 'none')}")
    return ", ".join(bits) if bits else "-"


def build_cells(lk: Look, root: Path, blame: dict[int, str], ledger: list[dict[str, Any]]) -> None:
    c = lk.cells
    r = lk.result
    lg = lk.logged or {}
    c["protocol"] = lk.prereg
    c["look"] = (lk.kind or "(kind not recorded)") + (f", look {lk.look}" if lk.look is not None else "")
    c["env"] = lk.environment
    cand = lg.get("candidate") or (r or {}).get("candidate")
    sha = lg.get("candidate_file_sha256") or (r or {}).get("candidate_file_sha256")
    if cand is None:
        not_found(f"{lk.name}: 'candidate' (logged row)")
    c["candidate"] = (str(cand) if cand else "not recorded") + (f" ({sha[:8]})" if sha else "")
    # week
    week = lg.get("week")
    if week is not None:
        c["week"] = str(week)
    else:
        week, _ = draw_week(lk, root)
        if week is not None:
            c["week"] = f"{week} (draw file)"
        else:
            week = week_from_ledger_text(lk, ledger)
            if week is not None:
                c["week"] = f"{week} (LEDGER result text)"
            else:
                if lk.prereg not in DRAW_FILES:
                    not_found(f"{lk.name}: 'week' (not in TEST_LOOKS, no draw file for {lk.prereg}, not in a LEDGER "
                              f"result text; the protocol's PREREG document names it)")
                c["week"] = "not in records"
    # windows
    if r is not None:
        if "n_windows" in r:
            n_win = r["n_windows"]
        elif isinstance(r.get("gate"), dict) and isinstance(r["gate"].get("pool"), dict) \
                and "n_windows" in r["gate"]["pool"]:
            n_win = r["gate"]["pool"]["n_windows"]
            lk.notes.append("n_windows read from gate.pool (no top-level field in the result row)")
        else:
            raise MissingField(f"TEST_LOOKS line {lk.result_line}: required field 'n_windows' is missing")
        c["windows"] = str(n_win)
        if "windows" in lg and lg["windows"] != n_win:
            c["windows"] += f" of {lg['windows']} logged"
    elif "windows" in lg:
        c["windows"] = f"{lg['windows']} logged"
    else:
        not_found(f"{lk.name}: 'windows' (logged row has no window count)")
        c["windows"] = "not recorded"
    if "machines" in lg:
        c["windows"] += f"; {lg['machines']} machines (logged)"
    c["seeds"] = seeds_text(lk)
    c["logged"] = f"{short_utc(lg.get('utc'))} {short_sha(blame.get(lk.logged_line or -1))}" if lg else "no logged row"
    if r is not None:
        c["scored"] = f"{short_utc(r.get('utc'))} {short_sha(blame.get(lk.result_line or -1))}"
        d, status = decision_of(lk)
        c["decision"] = d
        if "second_seed_decision" in r:
            c["decision"] += f" (2nd seed {r['second_seed_decision']})"
        elif "second_seed_PASS" in r:
            c["decision"] += f" (2nd seed {'PASS' if r['second_seed_PASS'] else 'FAIL'})"
        elif "confirm_PASS" in r:
            c["decision"] += f" (2nd seed {'PASS' if r['confirm_PASS'] else 'FAIL'})"
        c["passed"] = passed_of(lk)
        c["status"] = status
        c["flags"] = flags_text(r)
    else:
        c["scored"] = "-"
        c["decision"] = "-"
        c["passed"] = "-"
        c["flags"] = "-"
        c["status"] = "pending (no result recorded)"   # refined by the caller from the LEDGER
    # weakest test
    if lk.deciding is not None:
        tests = leaf_tests(lk.deciding)
        w = weakest(tests)
        if w is None:
            not_found(f"{lk.name}: no test with (pass, p, diff) in the deciding subtree")
            c["weakest"] = "no test list in look file"
        else:
            c["weakest"] = describe_test(*w)
            if isinstance(lk.deciding, dict) and "nominal_alpha" in lk.deciding:
                c["weakest"] += f"; nominal level {lk.deciding['nominal_alpha']}"
            elif "alpha" in lk.consts and lk.prereg == "PREREG_R13":
                c["weakest"] += f"; alpha {lk.consts['alpha']} ({lk.consts['alpha_source']})"
            elif isinstance(lk.deciding, dict) and "alpha" in lk.deciding:
                c["weakest"] += f"; alpha {lk.deciding['alpha']}"
    else:
        c["weakest"] = "no look file" if r is not None else "-"
    if lk.sim is not None and isinstance(lk.sim, dict):
        lk.notes.append(f"simulator on the same windows (not registered): {lk.sim.get('decision')} "
                        f"{lk.sim.get('passed')} of {lk.sim.get('of')}")
    c["notes"] = "; ".join(lk.notes) if lk.notes else "-"


# --------------------------------------------------------------------------------------------------------------------
# Markdown helpers
# --------------------------------------------------------------------------------------------------------------------

def esc(s: Any) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def table(headers: list[str], rows: list[list[Any]]) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    for row in rows:
        out.append("| " + " | ".join(esc(x) for x in row) + " |")
    return "\n".join(out) + "\n"


def quote(s: Any, limit: int = 900) -> str:
    s = str(s).replace("\n", " ")
    return s if len(s) <= limit else s[:limit] + " [...]"


# --------------------------------------------------------------------------------------------------------------------
# Section (b): per-test tables
# --------------------------------------------------------------------------------------------------------------------

def per_test_rows_sequential(deciding: dict[str, Any], second: dict[str, Any] | None) -> list[list[Any]]:
    rows = []
    for cname, cc in deciding["comparators"].items():
        for tname, t in cc["tests"].items():
            t2 = (second or {}).get("comparators", {}).get(cname, {}).get("tests", {}).get(tname, {})
            rows.append([COMPARATOR_NAMES.get(cname, cname), tname, t.get("test", ""), fnum(t.get("diff")),
                         fci(t.get("ci")), fp(t.get("p")), fnum(t.get("margin"), signed=False),
                         "yes" if t.get("pass") else "no", fp(t2.get("p")), fci(t2.get("ci")),
                         "yes" if t2.get("pass") else ("no" if t2 else "n/a"),
                         "yes" if t.get("wrong_side") else "no"])
    return rows


SEQ_HEADERS = ["comparator", "test", "kind", "diff (ML better > 0)", "95% CI", "p", "margin", "pass",
               "p (2nd seed)", "95% CI (2nd seed)", "pass (2nd seed)", "wrong side"]


def section_sequential(lk: Look) -> str:
    d, s = lk.deciding, lk.second
    if not isinstance(d, dict) or "comparators" not in d:
        return f"_{lk.name}: no per-test table (deciding subtree missing)._\n"
    head = (f"**{lk.name}** ({lk.environment}; {d.get('n_windows')} windows; nominal level {d.get('nominal_alpha')}; "
            f"decision {d.get('decision')}, {d.get('passed')} of {d.get('of')}; wrong-side tests: "
            f"{len(d.get('wrong_side', [])) if isinstance(d.get('wrong_side'), list) else 'n/a'}")
    if isinstance(s, dict):
        head += f"; second seed: {s.get('decision')}, {s.get('passed')} of {s.get('of')}"
    if isinstance(lk.sim, dict):
        head += (f"; simulator on the same windows, not registered: {lk.sim.get('decision')}, "
                 f"{lk.sim.get('passed')} of {lk.sim.get('of')}")
    head += f"; file `{lk.file.relative_to(lk.file.parents[2])}`)" if lk.file else ")"
    return head + "\n\n" + table(SEQ_HEADERS, per_test_rows_sequential(d, s if isinstance(s, dict) else None))


def section_units(lk: Look, alpha: Any) -> str:
    """confirm13 / test13: every unit (5-seed mean, s0..s4) against every comparator, every primary test; then the
    secondary metrics, reported in full."""
    d, s = lk.deciding, lk.second
    if not isinstance(d, dict) or "units" not in d:
        return f"_{lk.name}: no per-test table (deciding subtree missing)._\n"
    out = [f"**{lk.name}** (simulator; {d.get('n_windows')} windows; alpha {alpha}; PASS {d.get('PASS')}, "
           f"{d.get('passed')} of {d.get('of')}" +
           (f"; second seed PASS {s.get('PASS')}, {s.get('passed')} of {s.get('of')}" if isinstance(s, dict) else "") +
           (f"; file `{lk.file.relative_to(lk.file.parents[2])}`)" if lk.file else ")"), ""]
    headers = ["unit", "comparator", "test", "kind", "diff (ML better > 0)", "95% CI", "p", "margin", "pass",
               "p (2nd seed)", "pass (2nd seed)"]
    for uname, u in d["units"].items():
        rows = []
        for cname, cc in u["comparators"].items():
            for tname, t in cc["tests"].items():
                t2 = ((s or {}).get("units", {}).get(uname, {}).get("comparators", {}).get(cname, {})
                      .get("tests", {}).get(tname, {}))
                rows.append([uname, COMPARATOR_NAMES.get(cname, cname), tname, t.get("test", ""), fnum(t.get("diff")),
                             fci(t.get("ci")), fp(t.get("p")), fnum(t.get("margin"), signed=False),
                             "yes" if t.get("pass") else "no", fp(t2.get("p")),
                             "yes" if t2.get("pass") else ("no" if t2 else "n/a")])
        p, n = count_pass(leaf_tests(u))
        title = f"Unit `{uname}`" + (" (the 5-seed mean)" if uname == "mean" else "") + f": {p} of {n} tests pass"
        if uname == "mean":
            out += [f"{title}.", "", table(headers, rows)]
        else:
            out += ["<details>", f"<summary>{title} (click to expand)</summary>", "", table(headers, rows),
                    "</details>", ""]
    # secondary metrics
    sec_rows = []
    for uname, u in d["units"].items():
        for cname, cc in u["comparators"].items():
            for mname, m in (cc.get("secondary") or {}).items():
                sec_rows.append([uname, COMPARATOR_NAMES.get(cname, cname), mname, fnum(m.get("diff")),
                                 fci(m.get("ci")), fp(m.get("p"))])
    if sec_rows:
        out += ["Secondary metrics (reported in full, not decisive; positive = ML better): Puffer's SSIM-QoE "
                "(`ssim_qoe`) and SSIM variation (`ssim_var_db`).", "",
                table(["unit", "comparator", "metric", "diff (ML better > 0)", "95% CI", "one-sided p"], sec_rows)]
    else:
        not_found(f"{lk.name}: secondary metrics in the look file")
    return "\n".join(out)


# --------------------------------------------------------------------------------------------------------------------
# Section (c): window flow
# --------------------------------------------------------------------------------------------------------------------

EXCLUSION_KEY = re.compile(r"exclu|aside|moved|left_out|skipped|dropped|n_windows_used|replay|lost", re.I)


def exclusion_fields(o: Any, path: tuple[str, ...] = (), depth: int = 0) -> list[tuple[str, Any]]:
    """Scalar fields whose name speaks of an exclusion (moved, left out, set aside, skipped, dropped, lost)."""
    out: list[tuple[str, Any]] = []
    if depth > 4:
        return out
    if isinstance(o, dict):
        for k, v in o.items():
            if EXCLUSION_KEY.search(str(k)) and not isinstance(v, (dict, list)):
                out.append(("/".join(path + (str(k),)), v))
            elif isinstance(v, (dict, list)) and EXCLUSION_KEY.search(str(k)):
                out.append(("/".join(path + (str(k),)), f"{type(v).__name__} of {len(v)}"))
            else:
                out.extend(exclusion_fields(v, path + (str(k),), depth + 1))
    return out


def ledger_for(ledger: list[dict[str, Any]], prereg: str) -> list[dict[str, Any]]:
    out = [e for e in ledger if e.get("prereg") == prereg]
    step = FREEZE_STEP.get(prereg)
    if step:
        out += [e for e in ledger if e.get("prereg") == step and
                (e.get("event") == "freeze" or str(e.get("iteration", "")).endswith("-freeze"))]
    return sorted(out, key=lambda e: utc(e["utc"]) if "utc" in e else dt.datetime.max.replace(tzinfo=dt.timezone.utc))


def flow_section(prereg: str, looks: list[Look], ledger: list[dict[str, Any]], root: Path,
                 abandoned: dict[str, dict[str, Any]]) -> str:
    out = [f"### {prereg}", ""]
    ev = ledger_for(ledger, prereg)
    # candidate and freeze / lock
    cands = {lk.cells.get("candidate") for lk in looks}
    out.append(f"- **Candidate (logged):** {', '.join(sorted(c for c in cands if c))}.")
    for e in ev:
        if e.get("event") == "freeze" or str(e.get("iteration", "")).endswith("-freeze"):
            out.append(f"- **Candidate frozen** ({short_utc(e.get('utc'))} UTC, LEDGER `{e.get('iteration')}`): "
                       f"{quote(e.get('what') or e.get('result') or '', 400)}")
    locks = [e for e in ev if e.get("event") == "lock"]
    if locks:
        for e in locks:
            out.append(f"- **Lock** {short_utc(e['utc'])} UTC, sha256 `{str(e.get('lock_sha256', ''))[:12]}`, "
                       f"{len(e.get('changed', []))} file(s) hashed anew: {quote(e.get('reason', ''), 500)}")
    else:
        if prereg not in ("PREREG2", "PREREG4", "PREREG5", "PREREG6", "PREREG7", "RP1"):
            not_found(f"{prereg}: no 'lock' event in LEDGER.jsonl")
        lock_shas = {str((lk.logged or {}).get(k)) for lk in looks for k in ((lk.logged or {}).keys())
                     if k.endswith("sha256") and k not in ("candidate_file_sha256", "draw_sha256")}
        if lock_shas:
            out.append(f"- **Lock sha256 recorded in the logged row(s):** {', '.join(s[:12] for s in sorted(lock_shas))}"
                       " (no separate lock event in LEDGER.jsonl).")
    # draw
    if prereg in DRAW_FILES:
        rel, keys = DRAW_FILES[prereg]
        p = root / rel
        if p.exists():
            d = read_json(p)
            drawn = {k: d.get(v) for k, v in keys.items()}
            pos = {k: (d["order"].index(str(w)[:7]) + 1 if isinstance(d.get("order"), list) and str(w)[:7] in d["order"]
                       else "?") for k, w in drawn.items() if w}
            out.append(f"- **Draw** (`{rel}`, seed {d.get('seed')}): {len(d.get('never_read', []))} never-read months; "
                       f"shuffled order position of each drawn week: " +
                       ", ".join(f"{k} = {w} (position {pos[k]})" for k, w in drawn.items() if w) +
                       (f"; skipped as incomplete: {d['skipped_incomplete']}" if d.get("skipped_incomplete") else
                        "; no month skipped as incomplete."))
        else:
            not_found(f"{prereg}: draw file {rel}")
    else:
        out.append("- **Draw:** no draw file for this protocol in the records (the week is named in the protocol's "
                   "PREREG document and in the LEDGER result text quoted below).")
    # planned looks
    consts = looks[0].consts if looks else {}
    if "looks" in consts:
        out.append(f"- **Planned looks** (`{consts['looks_source']}`): {', '.join(str(x) for x in consts['looks'])} windows"
                   + (f"; nominal levels {', '.join(str(x) for x in consts['nominal'])}" if "nominal" in consts else "")
                   + (f"; futility p > {consts['futility_p']}" if "futility_p" in consts else "") + ".")
    if "rp_windows" in consts and any((lk.kind or "") in BROWSER_KINDS for lk in looks):
        out.append(f"- **Planned browser analysis** (`{consts['rp_windows_source']}`): one analysis of all "
                   f"{consts['rp_windows']} windows at alpha {consts.get('alpha', '?')}; no early stopping.")
    # per look flow
    for lk in looks:
        lg = lk.logged or {}
        bits = [f"logged {short_utc(lg.get('utc'))} UTC" + (f" ({lg['windows']} windows)" if "windows" in lg else
                " (window count not in the logged row)") if lg else "no logged row"]
        if lk.result is not None:
            n = lk.result.get("n_windows")
            shown = lk.cells.get("windows", str(n)).split(";")[0]
            bits.append(f"played and analysed {shown} windows ({lk.environment}), scored {short_utc(lk.result.get('utc'))} UTC")
            if lk.deciding is not None and isinstance(lk.deciding, dict) and lk.deciding.get("n_windows") not in (None, n):
                error(f"{lk.name}: n_windows differs between TEST_LOOKS ({n}) and the look file ({lk.deciding.get('n_windows')})")
            bits.append(f"decision {lk.cells.get('decision')}; {lk.cells.get('passed')}")
        elif prereg in abandoned:
            a = abandoned[prereg]
            bits.append(f"**abandoned unseen** {short_utc(a.get('utc'))} UTC by {a.get('by')}: {quote(a.get('note', ''), 600)}")
        else:
            bits.append("**pending**: no result in TEST_LOOKS.jsonl (the look has not been scored); nothing of its "
                        "sealed directory is read by this script")
        out.append(f"- **{lk.name}:** " + "; ".join(bits) + ".")
        # exclusion fields in the look file and its descriptive files
        fields: list[tuple[str, Any]] = []
        if lk.data is not None:
            fields += [(f"{lk.file.name}:{k}", v) for k, v in exclusion_fields(lk.data)]
        for name, d in lk.extras.items():
            fields += [(f"{Path(name).name}:{k}", v) for k, v in exclusion_fields(d)]
            if isinstance(d, dict) and "n_windows_used" in d:
                fields.append((f"{Path(name).name}:passed/of/decision",
                               f"{d.get('passed')} of {d.get('of')}, {d.get('decision')}"))
        if fields:
            out.append("  - exclusion-related fields recorded: " + "; ".join(f"`{k}` = {v}" for k, v in fields))
        elif lk.data is not None:
            out.append("  - no exclusion field in the look file (every analysed window is one of the first n in hash order).")
    # unplayed remainder of a sequential design
    results = [lk for lk in looks if lk.result is not None]
    if results and "looks" in consts:
        last = results[-1]
        planned = list(consts["looks"])
        done = [lk.result.get("n_windows") for lk in results]
        if last.result and last.result.get("final") and planned and done and done[-1] < planned[-1]:
            out.append(f"- **Not analysed:** windows {done[-1]}..{planned[-1] - 1} of the {planned[-1]} drawn "
                       f"(look {last.look} was final; look {len(planned)} not run).")
    # LEDGER quotes for the looks
    quotes = [e for e in ev if e.get("event") in ("result", "look")]
    for e in quotes:
        tag = e.get("iteration") or (f"look {e.get('look')}" if "look" in e else e.get("event"))
        txt = e.get("result") or e.get("what") or ""
        extra = f" (commit {e['commit']})" if e.get("commit") else ""
        out.append(f"- LEDGER `{tag}` {short_utc(e.get('utc'))} UTC{extra}: {quote(txt, 700)}")
    amend = [e for e in ev if e.get("event") in ("amendment", "amendment1_adopted")]
    if amend:
        out.append(f"- **Amendments recorded for this protocol:** {len(amend)} (section 4).")
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------------------------------------------------
# Section (d): deviations and amendments
# --------------------------------------------------------------------------------------------------------------------

def deviations(ledger: list[dict[str, Any]]) -> str:
    rows = []
    for e in ledger:
        if e.get("event") not in DEVIATION_EVENTS:
            continue
        ev = e["event"]
        text = e.get("reason") or e.get("what") or e.get("note") or e.get("change") or ""
        more = []
        for k in ("id", "iteration", "state", "change", "unchanged", "result", "verdict", "file", "by", "note", "reason"):
            if k in e and e[k] and e[k] != text:
                more.append(f"{k}: {e[k]}")
        files = e.get("changed")
        changed = ""
        if isinstance(files, list):
            changed = f"{len(files)} file(s)" + (": " + ", ".join(files) if len(files) <= 4 else
                                                 ": " + ", ".join(files[:3]) + ", ...")
        sha = e.get("lock_sha256") or e.get("new_lock_sha256") or ""
        rows.append([short_utc(e.get("utc")), e.get("prereg") or "-", ev, quote(text, 700),
                     quote(" ; ".join(more), 700) if more else "-", (str(sha)[:12] if sha else "-"), changed or "-"])
    log(f"deviations and amendments: {len(rows)} LEDGER events of types {', '.join(DEVIATION_EVENTS)}")
    return table(["UTC", "protocol", "event", "reason / what", "other recorded fields", "lock sha256", "files re-hashed"],
                 rows)


# --------------------------------------------------------------------------------------------------------------------
# Figures: the hand-written SVGs must carry the numbers of the table
# --------------------------------------------------------------------------------------------------------------------

def figure_check(figs: Path, looks: list[Look]) -> str:
    expected: dict[str, set[str]] = {"flow_programme.svg": set(), "flow_r13.svg": set()}
    for lk in looks:
        r = lk.result or {}
        lg = lk.logged or {}
        strs = set()
        if "passed" in r and "of" in r:
            strs.add(f"{r['passed']} of {r['of']}")
        if "n_windows" in r:
            strs.add(str(r["n_windows"]))
        elif "windows" in lg:
            strs.add(str(lg["windows"]))
        w = lg.get("week") or (lk.cells.get("week", "")[:7] if re.match(r"\d{4}-\d{2}", lk.cells.get("week", "")) else "")
        if w:
            strs.add(str(w)[:7])
        if lk.prereg in ("PREREG8C", "PREREG8D", "PREREG9", "RP9", "RP10", "PREREG_S11", "PREREG_R13"):
            expected["flow_programme.svg"] |= strs
        if lk.prereg == "PREREG_R13":
            expected["flow_r13.svg"] |= strs
    lines = []
    for name, strs in expected.items():
        p = figs / name
        if not p.exists():
            not_found(f"figure {p}")
            lines.append(f"- `{name}`: not found")
            continue
        text = p.read_text()
        missing = sorted(s for s in strs if s not in text)
        if "RP13" in text and re.search(r"RP13[^<]{0,80}\d+ of \d+", text):
            error(f"{name}: text near 'RP13' contains a 'N of M' count; RP13 has no result")
        msg = f"- `{name}`: {len(strs) - len(missing)} of {len(strs)} expected strings found" + \
              (f"; missing: {', '.join(missing)}" if missing else "")
        lines.append(msg)
        log(f"figure check {name}: {len(strs) - len(missing)}/{len(strs)} strings present" +
            (f"; missing {missing}" if missing else ""))
        if missing:
            not_found(f"{name}: expected strings {missing}")
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent,
                    help="pipeline directory with TEST_LOOKS.jsonl, LEDGER.jsonl and the p*_runs look files")
    ap.add_argument("--out", type=Path, default=None, help="REGISTERED_TESTS.md to write")
    ap.add_argument("--figs", type=Path, default=None, help="directory of the hand-written flow figures")
    a = ap.parse_args()
    root: Path = a.root.resolve()
    out: Path = (a.out or root / "REGISTERED_TESTS.md").resolve()
    figs: Path = (a.figs or root / "figs").resolve()
    started = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    log(f"report_tables.py started {started.isoformat()}; root {root}; out {out}")

    test_looks_path = root / "TEST_LOOKS.jsonl"
    ledger_path = root / "LEDGER.jsonl"
    for p in (test_looks_path, ledger_path):
        if not p.exists():
            raise SystemExit(f"required input missing: {p}")
    test_looks = read_jsonl(test_looks_path)
    ledger = read_jsonl(ledger_path)
    log(f"read TEST_LOOKS.jsonl: {len(test_looks)} rows; LEDGER.jsonl: {len(ledger)} rows")
    blame = blame_map(root, str(test_looks_path.relative_to(root.parent)) if (root.parent / ".git").exists() else "")
    if blame:
        log(f"git blame: commits for {len(blame)} TEST_LOOKS lines")

    abandoned = {e["prereg"]: e for e in ledger if e.get("event") == "abandoned" and "prereg" in e}
    looks = load_looks(test_looks)
    log(f"registered looks: {len(looks)} ({sum(1 for lk in looks if lk.result)} with a result, "
        f"{sum(1 for lk in looks if not lk.result)} without)")
    for lk in looks:
        attach_files(lk, root)
        lk.consts = code_constants(root, CODE_CONSTANTS.get(lk.prereg, []))
        if lk.prereg not in CODE_CONSTANTS:
            not_found(f"{lk.name}: no gate/claim script registered for its constants")
        try:
            build_cells(lk, root, blame, ledger)
        except MissingField as e:
            error(str(e))
            for k in ("protocol", "look", "env", "candidate", "week", "windows", "seeds", "logged", "scored", "decision",
                      "passed", "weakest", "status", "flags", "notes"):
                lk.cells.setdefault(k, f"MISSING: {e}")
        if lk.result is None:
            lk.cells["status"] = ("abandoned unseen" if lk.prereg in abandoned else
                                  "pending (running; no result recorded)")
            if lk.prereg in abandoned:
                lk.cells["decision"] = "abandoned before any result"
            else:
                lk.cells["decision"] = "none yet"

    # ---- (a) ----
    headers = ["#", "protocol", "kind / look", "environment", "candidate", "week (first day, as recorded)", "windows",
               "ML units; bootstrap seeds", "logged (UTC, commit)", "scored (UTC, commit)", "decision", "tests passed",
               "weakest test", "status"]
    rows_a, rows_n = [], []
    for i, lk in enumerate(looks, 1):
        c = lk.cells
        rows_a.append([i, c["protocol"], c["look"], c["env"], c["candidate"], c["week"], c["windows"], c["seeds"],
                       c["logged"], c["scored"], c["decision"], c["passed"], c["weakest"], c["status"]])
        rows_n.append([i, f"{c['protocol']} {c['look']}", c["flags"], c["notes"]])
    # compact summary per protocol
    by_proto: dict[str, list[Look]] = {}
    for lk in looks:
        by_proto.setdefault(lk.prereg, []).append(lk)
    rows_s = []
    for prereg, lks in by_proto.items():
        statuses = [lk.cells["status"] for lk in lks]
        verdict = statuses[-1]
        env = ", ".join(sorted({lk.environment for lk in lks}))
        weeks = ", ".join(dict.fromkeys(lk.cells["week"] for lk in lks))
        counts = "; ".join(f"{lk.cells['look']}: {lk.cells['passed']}" for lk in lks if lk.result)
        rows_s.append([prereg, env, weeks, counts or "-", verdict])
    # ---- document ----
    doc: list[str] = []
    doc.append("# Registered tests of the FC-ABR programme: every look, from the committed records\n")
    doc.append(f"Generated {started.strftime('%Y-%m-%d %H:%M')} UTC by `pipeline/report_tables.py` from "
               f"`TEST_LOOKS.jsonl` ({len(test_looks)} rows), `LEDGER.jsonl` ({len(ledger)} rows), the committed look "
               "files and draw files named in the generation log, and the seed and look constants of the gate and "
               "claim scripts. No row of sealed data was read. Fields the records do not hold are marked "
               "`not recorded` / `not in records`; nothing is inferred. **RP13 (PREREG_R13's browser test) is running "
               "and has no result: its row is `pending`, and no value is given for it anywhere in this document.**\n")
    doc.append("Columns: *windows* is `n_windows` of the scored look (the first n windows of the week in hash order); "
               "*tests passed* is `passed of of` as the gate logged it (the second bootstrap seed in brackets); "
               "*weakest test* is the test with the largest p-value in the deciding analysis of the look file "
               "(positive differences favour the ML; for a non-inferiority test the pass condition is diff > -margin "
               "with p below the level); *commit* is the commit that appended the line to `TEST_LOOKS.jsonl` "
               "(`git blame`).\n")
    doc.append("## 0. Summary by registration\n")
    doc.append(table(["protocol", "environment", "week(s)", "tests passed by look", "status of the last look"], rows_s))
    doc.append("## 1. Every registered look, in chronological order\n")
    doc.append(table(headers, rows_a))
    doc.append("### 1b. Flags and notes per look (as recorded)\n")
    doc.append(table(["#", "look", "flags in the result row", "notes"], rows_n))
    # ---- (b) ----
    doc.append("## 2. Per-test tables\n")
    doc.append("Read from the committed look files. *kind*: `sup` = one-sided superiority (margin 0), `NI` = "
               "non-inferiority (the ML may be worse by at most the margin). *p*: one-sided recording-clustered paired "
               "bootstrap, 10,000 resamples, deciding bootstrap seed; the second seed's p and CI are reported beside it. "
               "*wrong side*: the non-binding futility flag of the sequential designs (difference beyond the boundary "
               "and p above the futility level).\n")
    doc.append("### 2.1 RP10, real browser (r11c against six comparators; looks at 2000 and 4000 windows)\n")
    for lk in looks:
        if lk.prereg == "RP10" and lk.result is not None:
            doc.append(section_sequential(lk))
    doc.append("### 2.2 confirm13, simulator (r11c against R13's pool; 10 primary tests x 6 comparators x 6 units)\n")
    for lk in looks:
        if lk.prereg == "PREREG_R13" and lk.kind == "confirm13" and lk.result is not None:
            doc.append(section_units(lk, lk.consts.get("alpha", "not found in claim13.py")))
    doc.append("### 2.3 test13, simulator\n")
    for lk in looks:
        if lk.prereg == "PREREG_R13" and lk.kind == "test13" and lk.result is not None:
            doc.append(section_units(lk, lk.consts.get("alpha", "not found in claim13.py")))
    doc.append("### 2.4 RP9, real browser, final look (the registered FAIL, 47 of 48)\n")
    for lk in looks:
        if lk.prereg == "RP9" and lk.look == 3 and lk.result is not None:
            doc.append(section_sequential(lk))
            wm = lk.extras.get("p9_runs/sealed_rp9/look3_without_moved.json")
            if isinstance(wm, dict):
                tests = leaf_tests(wm.get("comparators"))
                w = weakest(tests)
                doc.append(f"Sensitivity analysis recorded beside look 3 (`look3_without_moved.json`): the "
                           f"{wm.get('moved_left_out')} windows moved between machines under Amendment 5 left out, "
                           f"{wm.get('n_windows_used')} windows used, same tests and level ({wm.get('nominal_alpha')}): "
                           f"{wm.get('passed')} of {wm.get('of')}, decision \"{wm.get('decision')}\"; weakest: "
                           f"{describe_test(*w) if w else 'n/a'}.\n")
    doc.append("### 2.5 RP13, real browser\n")
    doc.append("Pending. The single final analysis of all 6000 windows has not been run; no per-test value exists. "
               "The table will be read from `p13_runs/sealed_rp13/look.json` by this script once the gate commits it.\n")
    # ---- (c) ----
    doc.append("## 3. Window flow per registration (drawn -> logged -> played -> analysed)\n")
    doc.append("Every registered week was drawn from the never-read months after the protocol's lock, reading file "
               "metadata only; a look analyses the first n windows of the week in hash order. The fields below are "
               "those the records hold; where a look file records no exclusion field, none is reported.\n")
    for prereg, lks in by_proto.items():
        doc.append(flow_section(prereg, lks, ledger, root, abandoned))
    # ---- (d) ----
    doc.append("## 4. Deviations and amendments recorded in LEDGER.jsonl\n")
    doc.append("Every LEDGER event of type `amendment`, `amendment1_adopted`, `lock` (with its reason and the files it "
               "re-hashed), `abandoned`, `override`, `stopped` and `stop`, in order. The text is the record's own.\n")
    doc.append(deviations(ledger))
    # ---- figures ----
    doc.append("## 5. Flow figures\n")
    doc.append("`figs/flow_programme.svg` (the whole programme) and `figs/flow_r13.svg` (the R13 programme) are "
               "hand-written SVGs; this script checks that the counts, window numbers and weeks of the table appear "
               "in them:\n")
    doc.append(figure_check(figs, looks))
    # ---- log ----
    if ERRORS:
        log(f"{len(ERRORS)} ERROR(s): required fields missing or inconsistent")
    log(f"{len(NOT_FOUND)} item(s) not found (listed above as NOT FOUND)")
    finished = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    log(f"report_tables.py finished {finished.isoformat()}; wrote {out}")
    doc.append("## Generation log\n")
    doc.append("Console output of the run that wrote this file (everything read; everything not found).\n")
    doc.append("```text\n" + "\n".join(LOG) + "\n```\n")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(doc))
    return 1 if ERRORS else 0


if __name__ == "__main__":
    sys.exit(main())
