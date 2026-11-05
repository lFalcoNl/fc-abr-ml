#!/usr/bin/env python3
"""R14: draw the test week and write the per-machine window lists (PREREG_R14_REALWORLD.md section 6).

    python pipeline/r14/w4/draw14.py excluded           # print the excluded months with reasons (no network)
    python pipeline/r14/w4/draw14.py draw               # called by freeze_draw14.sh only, after the seed commit

Reads file metadata only (HTTP HEAD of Puffer's public bucket, as draw9.complete), never data. The universe is every
month of 2022-2024 (the universe of every earlier draw here); EXCLUDED holds each month any study in this repo has
read, reserved, drawn or burned, with its source; the rest are the never-read months. They are shuffled with
random.Random(SEED), SEED read from the committed seed14.json; the week is days 1-7 of the first month in that order
whose days 1-7 all have non-empty video_sent and video_acked files.

Window lists: windows i = 0..N-1 of the enriched sample (DECISIONS 02:35Z: the harness classifies the week's windows in
hash order, PREREG4's trace rule via puffer6, with is_slow and takes enrich_select(..., N, SEED): 50 % slow / 50 %
normal, seeded analysis order, fallback and minimum count as in enrich_select). The layout matches W1's launch kit
(pipeline/realdash14/launch/gate14.py, claude/r14-w1 3c96cdf3):
  - list file freeze/list14.json = {"week", "N", "windows": [0..N-1] (window i at list position i), "replicate":
    {"windows": [N..N+499], ...}}; window ids N..N+499 are the REPLICATE block (DECISIONS 17:20Z item 3: 250 slow + 250
    normal, seeded, disjoint from the main sample; enrich_select(..., replicate_each=250) picks them);
  - list position i belongs to machine (i // 5) % 50; a machine's own positions (N / 50 of them), in list order, form
    ceil(N / 3000) segments of 60 (segment s = own positions [60 s, 60 s + 60); the last one shorter when N is not a
    multiple of 3000), so N must be a multiple of 500 (DECISIONS 2026-11-05 14:09Z; was 3000 = 50 machines x 60);
  - replicate position p (window N + p) belongs to machine (p // 5) % 50: 10 per machine, played as segment "r" with
    fastSwitchEnabled=false;
  - per machine freeze/windows/mKK.json = {"machine", "week", "N", "segments": [[{"i", "arm_order" (the 5 registered
    arms, arm_order(SEED, i)), "arm_order6" (with dashjs_dynamic, arm_order6(SEED, i))}]], "replicate": [{"p", "window",
    "arm_order6"}]}. dashjs_dynamic (DECISIONS 17:20Z item 9, descriptive) is the 6th arm on main and replicate windows.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import random
import subprocess
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
FREEZE = HERE / "freeze"
SEED_FILE = FREEZE / "seed14.json"
DRAW_FILE = FREEZE / "draw14.json"
WIN_DIR = FREEZE / "windows"
BUCKET = "https://storage.googleapis.com/puffer-data-release"
MACHINES = 50
BLOCK = 5
SEG_LEN = 60                 # windows per machine segment (W1 launch kit)
N_UNIT = 500                 # N must be a multiple of this (DECISIONS 2026-11-05 14:09Z; was MACHINES * SEG_LEN = 3000)
REPLICATE_EACH = 250         # DECISIONS 17:20Z item 3: 250 slow + 250 normal
LIST_FILE = FREEZE / "list14.json"

# month -> why it is out. Sources: pipeline/draw9.py READ (+ puffer.py, puffer5/6/8.py, gate7, gate_rp1/rp2),
# p9_runs/draw9.json, p9_runs/draw_rp9.json, p11_runs/draw_rp10.json, p11_runs/draw_s11.json, p13_runs/draw_r13.json,
# LEDGER.jsonl (R11-start: rp9 burned; S11 abandoned: 2024-08 burned; 2026-11-03T20:10Z: RP13's week burned).
EXCLUDED = {
    "2022-01": "TRAIN (puffer.SPLITS3 train, 14 days; train6)",
    "2022-02": "dev6 (puffer6, from 2022-02-15)",
    "2022-03": "PREREG3 dev (puffer.SPLITS3 dev)",
    "2022-04": "PREREG5 dev5 (puffer5)",
    "2022-06": "PREREG3/4 test (puffer.SPLITS3 test)",
    "2022-07": "devcheck (puffer8)",
    "2022-09": "test5 (puffer5)",
    "2022-11": "confirm6 (puffer6)",
    "2023-01": "test6 (puffer6)",
    "2023-02": "test13 (draw_r13.json; R13 simulator test look, read)",
    "2023-03": "test7 (gate7)",
    "2023-05": "confirm9 (draw9.json)",
    "2023-08": "RP1 (gate_rp1)",
    "2023-09": "RP2 (gate_rp2)",
    "2023-10": "confirm8 (puffer8)",
    "2023-11": "confirm13 (draw_r13.json; R13 simulator confirm look, read)",
    "2023-12": "rp13 (draw_r13.json; RP13 browser look; BURNED, R14 dev data)",
    "2024-01": "test8 (puffer8)",
    "2024-04": "rp10 (draw_rp10.json; RP10 browser look)",
    "2024-05": "devweek14 (draw_devweek14.json; R14 dev-holdout + confirm + stage B; BURNED for registered looks)",
    "2024-06": "test9 (draw9.json)",
    "2024-07": "rp9 (draw_rp9.json; BURNED at R11-start, R14 dev data)",
    "2024-08": "s11 (draw_s11.json; look stopped, counts as read: burned)",
}


def never_read() -> list[str]:
    return [f"{y}-{m:02d}" for y in (2022, 2023, 2024) for m in range(1, 13) if f"{y}-{m:02d}" not in EXCLUDED]


def _size(day: str, kind: str) -> int:
    req = urllib.request.Request(f"{BUCKET}/{day}/{kind}_{day}.csv", method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return int(r.headers.get("x-goog-stored-content-length") or r.headers.get("Content-Length") or 0)
    except Exception:                                      # a missing file counts as empty
        return 0


def complete(month: str) -> bool:
    """Days 1-7 all have non-empty video_sent and video_acked files (metadata only). Test hook: DRAW14_FAKE_COMPLETE
    = comma-separated months treated as the only complete ones (no network); used by the tests only."""
    fake = os.environ.get("DRAW14_FAKE_COMPLETE")
    if fake is not None:
        return month in fake.split(",")
    first = dt.date.fromisoformat(f"{month}-01")
    for d in range(7):
        a, b = first + dt.timedelta(days=d), first + dt.timedelta(days=d + 1)
        day = f"{a.isoformat()}T11_{b.isoformat()}T11"
        if not all(_size(day, k) > 0 for k in ("video_sent", "video_acked")):
            return False
    return True


def owner(i: int) -> int:
    return (i // BLOCK) % MACHINES


def segment(i: int, n: int) -> int:
    """Segment of list position i: its rank among its machine's own positions (list order) // SEG_LEN."""
    if n % N_UNIT:
        raise ValueError(f"N = {n} is not a multiple of {N_UNIT}")
    return (((i // BLOCK) // MACHINES) * BLOCK + i % BLOCK) // SEG_LEN


ARMS = ("ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")
EXTRA_ARMS = ("dashjs_dynamic",)   # descriptive, outside Holm (DECISIONS 17:20Z item 9)

# ---- enrichment (DECISIONS 2026-11-04 02:35Z; rule fixed on burned rp9 data, feasibility/slowrule.py)
SLOW_HORIZON_S = 100        # the K = 50 session horizon (100 s of media)
SLOW_M8_KBPS = 1500.0       # minimum 8-s moving mean of capacity
SLOW_MED_KBPS = 6000.0      # median capacity
SLOW_SHARE_TARGET = 0.5     # 50 % slow / 50 % normal
SLOW_MIN = 500              # fewer slow windows than this in the week's eligible windows: use the next month
SLOW_RULE = (f"slow iff, on the first {SLOW_HORIZON_S} s of the window's per-second capacity series (kb/s), the minimum "
             f"over t = 0..{SLOW_HORIZON_S - 8} of the mean of seconds t..t+7 is < {SLOW_M8_KBPS:g} kb/s, or the median "
             f"of the {SLOW_HORIZON_S} values is < {SLOW_MED_KBPS:g} kb/s; else normal")


def slow_features(cap_kbps) -> tuple[float, float]:
    """(min 8-s moving mean, median) of the first SLOW_HORIZON_S seconds of a per-second capacity series."""
    c = [float(x) for x in list(cap_kbps)[:SLOW_HORIZON_S]]
    if len(c) < SLOW_HORIZON_S:
        raise ValueError(f"capacity series shorter than {SLOW_HORIZON_S} s")
    run = sum(c[:8])
    m8 = run / 8
    for t in range(8, len(c)):
        run += c[t] - c[t - 8]
        m8 = min(m8, run / 8)
    srt = sorted(c)
    med = (srt[len(c) // 2 - 1] + srt[len(c) // 2]) / 2 if len(c) % 2 == 0 else srt[len(c) // 2]
    return m8, med


def is_slow(cap_kbps) -> bool:
    m8, med = slow_features(cap_kbps)
    return m8 < SLOW_M8_KBPS or med < SLOW_MED_KBPS


def enrich_select(slow_flags: list[bool], n: int, seed: int, replicate_each: int = 0) -> dict:
    """Enriched sample from the week's eligible windows in hash order (PREREG4 / puffer6 rule; slow_flags[p] = is_slow
    of the window at hash position p, the harness classifies the whole week or at least until both quotas are full).
    Take the first n/2 slow and the first n/2 normal positions in hash order. Fallback: fewer than n/2 slow in the
    whole week -> all S slow + the first S normal (n_eff = 2S); S < SLOW_MIN -> status "too_few_slow" (the harness
    moves to the next complete month of draw14.json "order"). The selected windows are put in analysis order by
    random.Random(f"{seed}:enrich").shuffle, window i = position in that order (so strata mix across machines).
    natural_slow_share = share of slow among the hash-order prefix scanned to fill both quotas (all windows on
    fallback)."""
    half = n // 2
    slow = [p for p, f in enumerate(slow_flags) if f]
    normal = [p for p, f in enumerate(slow_flags) if not f]
    fallback = len(slow) < half
    if fallback:
        if len(slow) < SLOW_MIN:
            return {"status": "too_few_slow", "n_slow": len(slow), "slow_min": SLOW_MIN}
        k = len(slow)
    else:
        k = half
    if len(normal) < k:
        return {"status": "too_few_normal", "n_normal": len(normal)}
    take_s, take_n = slow[:k], normal[:k]
    prefix = len(slow_flags) if fallback else max(take_s[-1], take_n[-1]) + 1
    nat = sum(1 for f in slow_flags[:prefix] if f) / prefix
    sel = [(q, "slow") for q in take_s] + [(q, "normal") for q in take_n]
    sel.sort()
    random.Random(f"{seed}:enrich").shuffle(sel)
    out = {"status": "ok", "fallback": fallback, "n": len(sel), "n_slow": k, "n_normal": k,
           "natural_slow_share": nat, "scanned_prefix": prefix, "rule": SLOW_RULE,
           "windows": [{"i": i, "hash_pos": q, "stratum": g} for i, (q, g) in enumerate(sel)]}
    if replicate_each:
        out["replicate"] = replicate_select(slow_flags, take_s, take_n, len(sel), seed, replicate_each)
    return out


def replicate_select(slow_flags: list[bool], take_s: list[int], take_n: list[int], n_main: int, seed: int,
                     each: int = REPLICATE_EACH) -> dict:
    """DECISIONS 17:20Z item 3: the fastSwitch-off replicate = the next `each` slow and the next `each` normal windows in
    hash order AFTER the main sample's (disjoint from it), put in order by random.Random(f"{seed}:replicate"); window
    ids n_main .. n_main + 2 each - 1. Fewer than `each` left in a stratum: all that are left, reported (descriptive
    block, a deviation, never a reason to change the main sample)."""
    used = set(take_s) | set(take_n)
    rs = [p for p, f in enumerate(slow_flags) if f and p not in used and p > (take_s[-1] if take_s else -1)][:each]
    rn = [p for p, f in enumerate(slow_flags) if not f and p not in used and p > (take_n[-1] if take_n else -1)][:each]
    sel = sorted([(q, "slow") for q in rs] + [(q, "normal") for q in rn])
    random.Random(f"{seed}:replicate").shuffle(sel)
    return {"n_slow": len(rs), "n_normal": len(rn), "short": len(rs) < each or len(rn) < each,
            "rule": f"next {each} slow + next {each} normal in hash order after the main sample; "
                    "random.Random(f'{seed}:replicate') order; fastSwitchEnabled=false; arms + dashjs_dynamic",
            "windows": [{"i": n_main + p, "p": p, "hash_pos": q, "stratum": g} for p, (q, g) in enumerate(sel)]}


def arm_order(seed: int, i: int) -> list[str]:
    """Play order of the 5 arms on window i: random.Random(f"{seed}:{i}") shuffle (str seeds are deterministic)."""
    a = list(ARMS)
    random.Random(f"{seed}:{i}").shuffle(a)
    return a


def arm_order6(seed: int, i: int) -> list[str]:
    """Play order of the 5 arms + dashjs_dynamic on window i: random.Random(f"{seed}:{i}:6") shuffle."""
    a = list(ARMS + EXTRA_ARMS)
    random.Random(f"{seed}:{i}:6").shuffle(a)
    return a


def window_lists(n: int, seed: int, replicate: int = 2 * REPLICATE_EACH) -> dict[int, dict]:
    """Per machine: ceil(N / 3000) segments of up to 60 own list positions (list order; N / 50 own positions) and its
    share of the replicate block."""
    if n % N_UNIT:
        raise ValueError(f"N = {n} is not a multiple of {N_UNIT}")
    nseg = -(-(n // MACHINES) // SEG_LEN)
    out: dict[int, dict] = {k: {"segments": [[] for _ in range(nseg)], "replicate": []} for k in range(MACHINES)}
    for i in range(n):
        out[owner(i)]["segments"][segment(i, n)].append({"i": i, "arm_order": arm_order(seed, i),
                                                         "arm_order6": arm_order6(seed, i)})
    for p in range(replicate):
        out[owner(p)]["replicate"].append({"p": p, "window": n + p, "arm_order6": arm_order6(seed, n + p)})
    return out


def list_record(n: int, week: str, replicate: int = 2 * REPLICATE_EACH) -> dict:
    """The kit's LIST file: window i at list position i; the replicate block's window ids follow the main sample."""
    return {"week": week, "N": n, "windows": list(range(n)),
            "replicate": {"windows": list(range(n, n + replicate)), "n_slow": replicate // 2,
                          "n_normal": replicate // 2, "fastSwitchEnabled": False, "extra_arms": list(EXTRA_ARMS),
                          "note": "descriptive, outside the Holm family (DECISIONS 17:20Z items 3, 9)"}}


def _git(*a: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *a], check=True, capture_output=True, text=True).stdout.strip()


def draw() -> dict:
    if DRAW_FILE.exists():
        raise SystemExit(f"{DRAW_FILE.name} exists: the week is drawn once")
    if _git("status", "--porcelain"):
        raise SystemExit("working tree dirty: refusing to draw")
    rel = str(SEED_FILE.relative_to(REPO))
    if not _git("log", "-1", "--format=%H", "--", rel):
        raise SystemExit("seed14.json is not committed: refusing to draw")
    seed_rec = json.loads(SEED_FILE.read_text())
    seed, n = int(seed_rec["seed"]), int(seed_rec["N"])
    if n % N_UNIT:
        raise SystemExit(f"N = {n} is not a multiple of {N_UNIT} (DECISIONS 2026-11-05 14:09Z)")
    assert not set(EXCLUDED) & set(never_read())
    order = never_read()
    random.Random(seed).shuffle(order)
    skipped = []
    for m in order:
        if complete(m):
            break
        skipped.append(m)
    else:
        raise SystemExit("no complete never-read month")
    rec = {"seed": seed, "seed_commit": _git("log", "-1", "--format=%H", "--", rel), "N": n,
           "excluded": EXCLUDED, "never_read": never_read(), "order": order, "skipped_incomplete": skipped,
           "week": f"{m}-01", "week_days": f"{m}-01..{m}-07", "machines": MACHINES,
           "owner_rule": "(i // 5) % 50", "segment_rule": "own positions in list order, 60 per segment (last one shorter), ceil(N/3000) segments",
           "arm_order_rule": "random.Random(f'{seed}:{i}').shuffle(ARMS)",
           "arm_order6_rule": "random.Random(f'{seed}:{i}:6').shuffle(ARMS + ('dashjs_dynamic',))",
           "replicate": {"windows": f"{n}..{n + 2 * REPLICATE_EACH - 1}", "each": REPLICATE_EACH,
                         "owner_rule": "(p // 5) % 50 of replicate position p = window - N", "segment": "r",
                         "select": "draw14.enrich_select(..., replicate_each=250)['replicate'] by the harness"},
           "enrichment": {"rule": SLOW_RULE, "share_slow": SLOW_SHARE_TARGET, "slow_min": SLOW_MIN,
                          "select": "draw14.enrich_select(slow flags in hash order, N, SEED) by the harness, "
                                    "after this draw; too_few_slow -> next month in 'order'"},
           "utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    WIN_DIR.mkdir(parents=True, exist_ok=True)
    for k, d in window_lists(n, seed).items():
        (WIN_DIR / f"m{k:02d}.json").write_text(json.dumps(
            {"machine": k, "week": rec["week"], "N": n, **d}) + "\n")
    LIST_FILE.write_text(json.dumps(list_record(n, rec["week"])) + "\n")
    DRAW_FILE.write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps({k: rec[k] for k in ("week", "seed", "N", "skipped_incomplete")}))
    return rec


def main() -> None:
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "excluded":
        print(json.dumps({"excluded": EXCLUDED, "never_read": never_read()}, indent=1))
    elif cmd == "draw":
        draw()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
