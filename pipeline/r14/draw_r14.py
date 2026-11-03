#!/usr/bin/env python3
"""Draw R14's sealed weeks from the never-read Puffer months (PIPELINE_R14.md stage 2), like draw_r13.py.

    python draw_r14.py --list-excluded    # print every burned / read / reserved month with its sources; no network
    python draw_r14.py --self-test        # the draw rule on synthetic month lists (no repository data, no network)
    python draw_r14.py                    # THE draw: once, after PREREG_R14.md, the gate and the lock are committed

The draw reads file METADATA only (an HTTP HEAD per day file, ``draw9.complete``: are video_sent / video_acked
non-empty for days 1-7?), never data. It refuses to run while SEED below is a TODO, if its output exists ("the weeks
are drawn once"), or with fewer complete never-read months than weeks.

Excluded months (the burned / sealed list, rebuilt from the repository each run, never typed in):
  1. READ sets of every pipeline/draw*.py (draw9, draw_rp9, draw_rp10, draw_s11, draw_r13): months read by a study or
     reserved by it (TRAIN, dev, devcheck, confirm/test splits of PREREG2..PREREG9, RP1, RP2, S11's burn ...);
  2. the weeks drawn by each draw*.json (confirm9/test9, rp9, rp10, s11, confirm13/test13/rp13, ...);
  3. the ``week`` of every look in TEST_LOOKS.jsonl (logged looks, whether or not a result exists);
  4. LEDGER.jsonl: ``abandoned`` events (the S11 week "counts as read (burned)") and any sentence of a ledger event
     that says "burned" (R11-start: RP9's week and confirm9/test9 become development data).
Each month keeps the list of sources that excluded it; a month is never drawn if it has at least one. A week that is
being played (RP13: 2023-12) is excluded by (2) and (3) until it is analysed, and afterwards as read.

The draw itself is draw_r13's rule: shuffle the never-read months with random.Random(SEED), take the first
``len(WEEKS)`` months in that order whose days 1-7 all have non-empty files; the week is days 1-7 of the month.
"""
from __future__ import annotations

import contextlib
import hashlib
import importlib
import io
import json
import random
import re
import sys
import tempfile
from collections.abc import Callable, Iterable
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True


def _repo() -> Path:
    import os
    env = os.environ.get("FCABR_REPO")
    if env:
        return Path(env).resolve()
    for p in HERE.parents:
        if (p / "pipeline" / "draw_r13.py").is_file():
            return p
    raise SystemExit("cannot find the repository root: set FCABR_REPO")


REPO = _repo()
PIPE = REPO / "pipeline"

# ------------------------------------------------------------------------------------------ R14 parameters
SEED: int | None = None                  # TODO(coordinator): fix a seed in this file and commit it BEFORE the draw
WEEKS = ("confirm14", "test14", "rp14")   # simulator confirm (1500 windows), simulator test (3000), browser week (6000)
YEARS = (2022, 2023, 2024)               # the months Puffer's release offers, as draw_r13
OUT = PIPE / "p14" / "draw_r14.json"
MONTH = re.compile(r"\b(20\d\d-(?:0[1-9]|1[0-2]))(?!\d)")


def universe(years: Iterable[int] = YEARS) -> list[str]:
    return [f"{y}-{m:02d}" for y in years for m in range(1, 13)]


# ------------------------------------------------------------------------------------- the burned / sealed list
def _add(out: dict[str, list[str]], month: str, why: str) -> None:
    if why not in out.setdefault(month, []):
        out[month].append(why)


def burned_sentences(text: str) -> list[str]:
    """Sentences of a ledger text that declare months burned / read (not the sentences that list never-read months)."""
    parts = re.split(r"(?<=[A-Za-z0-9\)])\.\s+(?=[A-Z])", text)
    return [p for p in parts if re.search(r"burn|counts as read", p, re.I)]


def collect_excluded(pipe: Path = PIPE) -> dict[str, list[str]]:
    """{month: [sources]} for every month that some study read, reserved, burned or abandoned."""
    out: dict[str, list[str]] = {}
    added = str(pipe) not in sys.path
    if added:
        sys.path.insert(0, str(pipe))
    try:
        for f in sorted(pipe.glob("draw*.py")):
            if f.name == Path(__file__).name:
                continue
            mod = importlib.import_module(f.stem)
            if getattr(mod, "__file__", None) and Path(mod.__file__).resolve().parent != pipe.resolve():
                raise SystemExit(f"{f.stem} imported from {mod.__file__}, not from {pipe}: refusing")
            for m in sorted(getattr(mod, "READ", ())):
                _add(out, m, f"{f.name} READ")
    finally:
        if added:
            sys.path.remove(str(pipe))
    for f in sorted(pipe.glob("*/draw*.json")):
        if f.resolve() == OUT.resolve():
            continue
        for k, v in json.loads(f.read_text()).items():
            if isinstance(v, str) and re.fullmatch(r"20\d\d-\d\d-01", v):
                _add(out, v[:7], f"{f.relative_to(pipe).as_posix()} {k}")
    looks = pipe / "TEST_LOOKS.jsonl"
    if looks.exists():
        for i, line in enumerate(looks.read_text().splitlines(), 1):
            if line.strip():
                e = json.loads(line)
                if isinstance(e.get("week"), str) and MONTH.match(e["week"]):
                    _add(out, e["week"][:7], f"TEST_LOOKS.jsonl:{i} {e.get('prereg')} {e.get('event')} {e.get('kind')}")
    ledger = pipe / "LEDGER.jsonl"
    if ledger.exists():
        for i, line in enumerate(ledger.read_text().splitlines(), 1):
            if not line.strip():
                continue
            e = json.loads(line)
            if e.get("event") == "abandoned":
                for m in MONTH.findall(str(e.get("note", ""))):
                    _add(out, m, f"LEDGER.jsonl:{i} abandoned {e.get('prereg')}")
            for k in ("what", "note", "decision", "verdict"):
                for s in burned_sentences(str(e.get(k, ""))):
                    for m in MONTH.findall(s):
                        _add(out, m, f"LEDGER.jsonl:{i} {e.get('iteration') or e.get('event')} ({k}: burned)")
    return {m: out[m] for m in sorted(out)}


# ------------------------------------------------------------------------------------------------ the draw
def draw(seed: int, never_read: list[str], weeks: tuple[str, ...], complete: Callable[[str], bool]) -> dict[str, object]:
    """draw_r13's rule: shuffle with Random(seed); the first len(weeks) months in order with complete files."""
    order = list(never_read)
    random.Random(seed).shuffle(order)
    chosen: list[str] = []
    skipped: list[str] = []
    for m in order:
        if complete(m):
            chosen.append(m)
        else:
            skipped.append(m)
        if len(chosen) == len(weeks):
            break
    else:
        raise SystemExit(f"fewer than {len(weeks)} complete never-read months ({len(chosen)} found)")
    return {"seed": seed, "never_read": list(never_read), "order": order, "skipped_incomplete": skipped,
            **{w: f"{m}-01" for w, m in zip(weeks, chosen)}}


def print_excluded(ex: dict[str, list[str]], uni: list[str]) -> None:
    print(f"excluded months (burned / read / reserved): {len(ex)}")
    for m, why in ex.items():
        print(f"  {m}   {'; '.join(why)}")
    out_of_range = [m for m in ex if m not in uni]
    never = [m for m in uni if m not in ex]
    print(f"universe {uni[0]}..{uni[-1]}: {len(uni)} months; excluded inside it: {len(uni) - len(never)}; "
          f"never read: {len(never)}")
    print("  never read: " + " ".join(never))
    if out_of_range:
        print("  excluded months outside the universe: " + " ".join(out_of_range))
    print(f"  sha256 of the excluded list: {hashlib.sha256(json.dumps(sorted(ex)).encode()).hexdigest()[:16]}")


def real_draw() -> None:
    if SEED is None:
        raise SystemExit("SEED is a TODO in draw_r14.py: fix and commit a seed before the draw")
    if OUT.exists():
        raise SystemExit(f"{OUT.name} exists: the weeks are drawn once")
    import draw9                                           # metadata only: draw9.complete does HTTP HEAD per day file
    ex = collect_excluded()
    uni = universe()
    never = [m for m in uni if m not in ex]
    print_excluded(ex, uni)
    assert not set(never) & set(ex)
    out = draw(SEED, never, WEEKS, draw9.complete)
    out["excluded"] = ex
    out["excluded_sha256"] = hashlib.sha256(json.dumps(sorted(ex)).encode()).hexdigest()
    out["metadata_only"] = True
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in (*WEEKS, "skipped_incomplete")}))


# --------------------------------------------------------------------------------------------------- self-test
def self_test() -> None:
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            n = _self_test()
    except AssertionError:
        sys.stdout.write(buf.getvalue())
        raise
    print(f"draw_r14 self-test: {n} checks passed")
    print("draw_r14 self-test OK")


def _self_test() -> int:
    checks = 0
    # 1. the burned-sentence reader takes the sentences that declare a burn and not the ones that list never-read months
    txt = ("RP9's week (Puffer 2024-07-01..07) is development data (burned), like confirm9/test9 (2023-05, 2024-06) "
           "after PREREG9. Never-read months left: 2022-05, 2022-08. The 2024-08 week counts as read (burned).")
    got = {m for s in burned_sentences(txt) for m in MONTH.findall(s)}
    assert got == {"2024-07", "2023-05", "2024-06", "2024-08"}, got
    checks += 1
    # 2. the collector on a synthetic pipeline directory (draw modules, draw json, looks, ledger)
    with tempfile.TemporaryDirectory(prefix="draw_r14_selftest_") as td:
        pipe = Path(td).resolve() / "pipeline"
        (pipe / "px_runs").mkdir(parents=True)
        (pipe / "draw_st_a.py").write_text('READ = {"2022-01", "2022-02"}\n')
        (pipe / "draw_st_b.py").write_text('import draw_st_a\nREAD = draw_st_a.READ | {"2022-03"}\n')
        (pipe / "px_runs" / "draw_st.json").write_text(json.dumps({"seed": 1, "never_read": ["2022-09"], "rpx": "2022-04-01"}))
        (pipe / "TEST_LOOKS.jsonl").write_text(
            json.dumps({"prereg": "P", "event": "logged", "kind": "k", "week": "2022-05-01"}) + "\n"
            + json.dumps({"prereg": "P", "event": "result", "kind": "k"}) + "\n")
        (pipe / "LEDGER.jsonl").write_text(
            json.dumps({"event": "abandoned", "prereg": "S", "note": "stopped. The 2022-06 week counts as read (burned)."}) + "\n"
            + json.dumps({"event": "iteration", "iteration": "X", "what": "week (2022-07-01..07) is burned. Left: 2022-10.",
                          "result": "never-read: 2022-11, 2022-12"}) + "\n")
        ex = collect_excluded(pipe)
        assert set(ex) == {"2022-01", "2022-02", "2022-03", "2022-04", "2022-05", "2022-06", "2022-07"}, sorted(ex)
        assert "2022-09" not in ex and "2022-10" not in ex and "2022-11" not in ex
        assert ex["2022-04"] == ["px_runs/draw_st.json rpx"] and any("abandoned" in w for w in ex["2022-06"])
        checks += 1
    # 3. the draw: only never-read months, reproducible, equals the manual shuffle, skips incomplete months
    uni = universe()
    burned = {f"{y}-{m:02d}" for y in (2022, 2023) for m in range(1, 13)} | {"2024-01", "2024-04", "2024-07", "2024-08"}
    never = [m for m in uni if m not in burned]
    assert len(never) == 36 - 24 - 4 and not set(never) & burned
    d1 = draw(777, never, WEEKS, lambda m: True)
    d2 = draw(777, never, WEEKS, lambda m: True)
    assert d1 == d2
    manual = list(never)
    random.Random(777).shuffle(manual)
    assert [d1[w][:7] for w in WEEKS] == manual[:3] and d1["order"] == manual and d1["skipped_incomplete"] == []
    assert all(d1[w][:7] not in burned and d1[w].endswith("-01") for w in WEEKS)
    checks += 3
    bad = {manual[0], manual[2]}
    d3 = draw(777, never, WEEKS, lambda m: m not in bad)
    assert [d3[w][:7] for w in WEEKS] == [manual[1], manual[3], manual[4]] and d3["skipped_incomplete"] == [manual[0], manual[2]]
    checks += 1
    assert draw(778, never, WEEKS, lambda m: True)["order"] != d1["order"]            # the seed matters
    checks += 1
    # 4. across 200 seeds a burned month is never drawn, and too few complete months stops the draw
    for sd in range(200):
        out = draw(sd, never, WEEKS, lambda m: sum(map(ord, m)) % 4 != 0)
        assert not {out[w][:7] for w in WEEKS} & burned
    checks += 1
    try:
        draw(1, never, WEEKS, lambda m: m == never[0])
        raise AssertionError("fewer than three complete months must stop the draw")
    except SystemExit as e:
        assert "fewer than 3" in str(e)
    checks += 1
    # 5. the real draw refuses without a seed (the module constant is a TODO until the coordinator fixes it)
    if SEED is None:
        try:
            real_draw()
            raise AssertionError("real_draw must refuse while SEED is None")
        except SystemExit as e:
            assert "SEED is a TODO" in str(e)
        checks += 1
    return checks


def main(argv: list[str]) -> None:
    if argv == ["--self-test"]:
        self_test()
    elif argv == ["--list-excluded"]:
        print_excluded(collect_excluded(), universe())
    elif not argv:
        real_draw()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
