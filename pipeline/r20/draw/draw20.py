"""R20 confirmation draw (pipeline/r20/R20_PREREG.md section 2). A parameterised port of pipeline/r14/w3/r19/draw19.py: the R19 helpers are IMPORTED
from the sha-pinned draw19.py (stream / is_slow / pins / listing helpers unchanged), only the pool, the sizes, the seed and the guards are R20's.

Committed BEFORE any draw. It REFUSES unless all of these hold (checked in this order, before anything is written):
  - `--go` is given;
  - pipeline/r20/REGISTERED exists (written by the coordinator only, after the prereg is committed, tagged and pushed) and names the registered
    prereg commit (`prereg_commit <40 hex>`; optional `tag <name>` must resolve to the same commit); that commit exists, is an ancestor of HEAD, contains
    pipeline/r20/R20_PREREG.md, and THIS file, DRAW20_PARAMS.json, FREEZE_MANIFEST.json, EXCLUDED_MONTHS_R20.json, LISTING20.json and R20_PREREG.md
    are byte-identical to their versions in that commit (REGISTERED_FILES);
  - the kit freeze manifest matches (pipeline/r20/make_freeze_manifest.py --check: sha256 of every kit file);
  - draw20.json does not exist yet (single draw);
  - a pinned LISTING20.json exists and still equals the live bucket listing (metadata only).

Pool (POOL20): the 21 months of the 2025-2026 pool of R19 (draw19.POOL: 2025-01 .. 2026-10 without 2025-12)
  minus the R19 draw months (DRAW19.json draw_months; asserted equal to the months of draw19.json windows), minus every R19 substitute month
  (DRAW19.json substitutions[].by), minus pipeline/r14/w3/r19/EXCLUDED_MONTHS.json (2025-08, the R19 dry-run month), minus
  pipeline/r20/draw/EXCLUDED_MONTHS_R20.json (months the coordinator rules used before the freeze; empty by default).
  DRAW19.json, draw19.json, EXCLUDED_MONTHS.json, draw18.json, draw19.py and draw14.py are sha256-pinned (PINS20).  The pool is NOT printed by
  any mode except --go (the draw itself) and --check-listing (month names are listing metadata; no order is computed there).
Procedure (seed and sizes from DRAW20_PARAMS.json: seed 20, 8 draw months + 0 reserves, simulator 4,000 slow + 4,000 normal, browser 3,500 slow +
3,250 normal, KEEP_M 60,000 (prereg V4)):
 1. order = random.Random(SEED).sample(sorted(POOL20), N_MONTHS + N_RESERVE); first N_MONTHS = draw months, last N_RESERVE = reserves.  Written to
    DRAW20.json BEFORE any download.  Reserve rule, restart rule and single-draw rule exactly as R19 (draw19.py docstring steps 1 and 7).
 2. Every draw month: first week (days 01..07), puffer6 hash order, first KEEP_M kept, classified on the fly by draw14.is_slow (the R19 strata).
 3. Eligible = recording not in the R18 draw (draw18.json) and not in the R19 draw (draw19.json).  Month-disjointness carries the rest.
 4. Per month (idx = position among the draw months): the first quota(sim_slow) eligible slow and the first quota(sim_normal) eligible normal windows
    in hash order, quota(n) = n // N_MONTHS + (1 for the first n % N_MONTHS months); the balanced part is cross-checked against draw14.enrich_select.
    Shortfall: pass 1 (more slow windows of the kept prefixes, seeded month order), pass 2 (days 08..end, sets r20_YYYY-MMx).
 5. Simulator tier: sim_slow + sim_normal windows.  Browser tier (prereg V3 section 2): per month, the first quota(browser_slow) slow and the first
    quota(browser_normal) normal selected windows in (extension flag, hash position) order; if a month cannot supply its browser quota, the rest
    comes from the next unflagged windows of that stratum in (month position, extension, hash) order (logged).  Analysis order: sort by (month
    position, extension flag, hash position), then random.Random("<SEED>:enrich").shuffle; list id i = position; seed = i % 5.
    natural_slow_share = slow share of the first natural_share_prefix (20,000) kept windows of each first week (as R19).
 6. Outputs (pipeline/r20/draw/): DRAW20.json (record), draw20.json {source, n, n_browser, npz_sha256, windows}, draw20_windows.npz
    (set, pos, names, cap, rtt; all N_SIM windows), draw20_windows.sha256, draw20.json.sha256.  draw20.json is written last (its existence = done).
Modes:
  python3 -I pipeline/r20/draw/draw20.py --check            pins, pool size, exclusion size (no months printed, no order, no download)
  python3 -I pipeline/r20/draw/draw20.py --check-listing    bucket LISTINGS of the pool months only (never an object's content): writes / compares LISTING20.json
  python3 -I pipeline/r20/draw/draw20.py --feasibility      from LISTING20.json (file sizes) and the R19 per-month counts only (no trace content, no order):
                                                            can the pool supply the quotas within KEEP_M?  writes FEASIBILITY20.json
  python3 -I pipeline/r20/draw/draw20.py --go               the single draw (refuses unless every guard above passes)"""
import datetime as dt
import hashlib
import importlib.util
import json
import random
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE
PARAMS = HERE / "DRAW20_PARAMS.json"
REGISTERED = ROOT / "pipeline" / "r20" / "REGISTERED"
PREREG_REL = "pipeline/r20/R20_PREREG.md"
SELF_REL = "pipeline/r20/draw/draw20.py"
PARAMS_REL = "pipeline/r20/draw/DRAW20_PARAMS.json"
REGISTERED_FILES = (SELF_REL, PARAMS_REL, "pipeline/r20/FREEZE_MANIFEST.json", "pipeline/r20/draw/EXCLUDED_MONTHS_R20.json",
                    "pipeline/r20/draw/LISTING20.json", PREREG_REL)        # byte-identical to the registered (freeze) commit
DRAW19_REC = ROOT / "pipeline/r19/draw/DRAW19.json"
DRAW19_LIST = ROOT / "pipeline/r19/draw/draw19.json"
EXCL19 = ROOT / "pipeline/r14/w3/r19/EXCLUDED_MONTHS.json"
EXCL20 = HERE / "EXCLUDED_MONTHS_R20.json"
LISTING = HERE / "LISTING20.json"
PINS20 = {
    "pipeline/r14/w3/r19/draw19.py": "430f1c1c4d5a300bb5a9be5646176ab1f85136ada4804beadd2df69780e61ae1",
    "pipeline/r19/draw/DRAW19.json": "02b2ed3ebfe8f3f8a8c83a418f8bfe728af6c8ba344352aa60ed1f077114e237",
    "pipeline/r19/draw/draw19.json": "cd9a1ff22d9e8751647e704cfe90842cd44d8ef6e47485038c9d08dd783a768e",
    "pipeline/r14/w3/r19/EXCLUDED_MONTHS.json": "55253233729005283ddbd876d57d3f9ecc3a67d85d1d6541cc4a780061fd07a5",
    "pipeline/r14/w3/r18/draw/draw18.json": "3539befe64f5bbe5236bc8738f7c2f2b35d31ddcc9b5563bc40cec5b43a8ac7d",
    "pipeline/r14/w4/draw14.py": "426a8a1df21c260634e7dec31c64d3c3ece4a075e62a5c86083e3c50ae490fd2",
}
NAME_RE = re.compile(r"puffer/[A-Za-z0-9+/=]+(?:#[0-9.]+)?")
rec_of = lambda n: str(n).split("#")[0]  # noqa: E731


def pins20() -> dict:
    got = {}
    for rel, want in PINS20.items():
        f = ROOT / rel
        if not f.is_file():
            raise SystemExit(f"draw20: pinned file {rel} is absent from the kit tree")
        got[rel] = hashlib.sha256(f.read_bytes()).hexdigest()
        if got[rel] != want:
            raise SystemExit(f"draw20: {rel} sha256 {got[rel]} != pinned {want}")
    return got


def load_d19():
    """The R19 draw module (sha-pinned file of the kit tree); its own PINS are checked by its helpers at every use."""
    pins20()
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("draw19_for_r20", ROOT / "pipeline/r14/w3/r19/draw19.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


D19 = load_d19()


def params(path: Path | None = None) -> dict:
    p = json.loads(Path(path or PARAMS).read_text())
    for k in ("seed", "n_months", "sim_slow", "sim_normal", "browser_slow", "browser_normal", "keep_per_month", "natural_share_prefix"):
        if not (isinstance(p.get(k), int) and p[k] > 0):
            raise SystemExit(f"DRAW20_PARAMS: {k} must be a positive integer")
    if not (isinstance(p.get("n_reserve"), int) and p["n_reserve"] >= 0):
        raise SystemExit("DRAW20_PARAMS: n_reserve must be an integer >= 0")
    if not (p["browser_slow"] <= p["sim_slow"] and p["browser_normal"] <= p["sim_normal"]):
        raise SystemExit("DRAW20_PARAMS: the browser tier must be a subset of the simulator tier")
    return p


def quota(n: int, n_months: int, idx: int) -> int:
    """Equal quota per month: n // n_months, plus 1 for the first n % n_months months in draw order (idx = 0-based position among the draw months)."""
    return n // n_months + (1 if idx < n % n_months else 0)


def used_months_r19() -> tuple[set, dict]:
    """Months read by R19 (draw months, substitutes, dry-run months) from the pinned files; asserts the draw19.json windows lie in the draw months."""
    pins20()
    rec = json.loads(DRAW19_REC.read_text())
    draw = set(rec["draw_months"])
    subs = {s["by"] for s in rec.get("substitutions", [])}
    wins = {w["month"] for w in json.loads(DRAW19_LIST.read_text())["windows"]}
    if wins != draw:
        raise SystemExit("draw20: draw19.json window months differ from DRAW19.json draw_months")
    ex19 = set(json.loads(EXCL19.read_text())["months"])
    if not EXCL20.is_file():                                                     # mandatory (review D4): an absent file must not silently widen the pool
        raise SystemExit(f"draw20: {EXCL20.name} is absent (it lists the months ruled used before the freeze)")
    ex20 = set(json.loads(EXCL20.read_text())["months"])
    return draw | subs | ex19 | ex20, {"r19_draw": len(draw), "r19_substitutes": len(subs), "r19_dry_run": len(ex19), "r20_ruled_used": len(ex20)}


def pool20() -> list[str]:
    used, _ = used_months_r19()
    pool = sorted(set(D19.POOL) - used)
    if not pool or min(pool) <= "2024-12" or set(pool) & set(D19.USED_MONTHS) or set(pool) & used:
        raise SystemExit("draw20: pool20: a month is not after the 2022-2024 universe, or is a used month")
    return pool


def month_order(p: dict) -> list[str]:
    pool = pool20()
    need = p["n_months"] + p["n_reserve"]
    if len(pool) != need:                                                       # prereg V4 section 2: the pool is exactly n_months + n_reserve (8 + 0) months
        raise SystemExit(f"draw20: pool has {len(pool)} months, exactly {need} required (n_months + n_reserve); fix EXCLUDED_MONTHS_R20.json or the params before registration")
    return random.Random(p["seed"]).sample(pool, need)


def exclude_recordings() -> tuple[set[str], dict]:
    """Recordings of the R18 draw and of the R19 draw (both sha-pinned)."""
    pins20()
    r18 = {rec_of(n) for n in NAME_RE.findall((ROOT / "pipeline/r14/w3/r18/draw/draw18.json").read_text())}
    r19 = {rec_of(w["name"]) for w in json.loads(DRAW19_LIST.read_text())["windows"]}
    return r18 | r19, {"r18:draw18.json": len(r18), "r19:draw19.json": len(r19)}


# ------------------------------------------------------------------------------------------------ guards
def git(*a: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True)


def registered_guard(path: Path | None = None) -> dict:
    """pipeline/r20/REGISTERED: `prereg_commit <sha>` (+ optional `tag <name>`). Refuses unless the commit exists, is an ancestor of HEAD, holds the
    prereg, and draw20.py + DRAW20_PARAMS.json equal their registered versions byte for byte."""
    path = Path(path or REGISTERED)
    if not path.is_file():
        raise SystemExit("draw20: refuses: pipeline/r20/REGISTERED is absent (written only by the coordinator after the prereg is committed and tagged)")
    kv = {}
    for line in path.read_text().splitlines():
        parts = line.split()
        if len(parts) >= 2:
            kv[parts[0]] = parts[1]
        elif len(parts) == 1 and re.fullmatch(r"[0-9a-f]{40}", parts[0]):
            kv.setdefault("prereg_commit", parts[0])
    sha = kv.get("prereg_commit", "")
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise SystemExit("draw20: refuses: REGISTERED has no full 40-hex prereg_commit")
    if git("cat-file", "-e", f"{sha}^{{commit}}").returncode:
        raise SystemExit(f"draw20: refuses: registered commit {sha[:12]} is not in this clone (git fetch the prereg tag)")
    if git("merge-base", "--is-ancestor", sha, "HEAD").returncode:
        raise SystemExit(f"draw20: refuses: registered commit {sha[:12]} is not an ancestor of HEAD")
    if "tag" in kv:
        t = git("rev-parse", f"{kv['tag']}^{{commit}}").stdout.decode().strip()
        if t != sha:
            raise SystemExit(f"draw20: refuses: tag {kv['tag']} -> {t[:12]} != registered commit {sha[:12]}")
    if git("cat-file", "-e", f"{sha}:{PREREG_REL}").returncode:
        raise SystemExit(f"draw20: refuses: {PREREG_REL} is absent from the registered commit")
    for rel in REGISTERED_FILES:                                                # review D3: every file that fixes the pool, the order, the sizes or the kit
        old = git("show", f"{sha}:{rel}")
        if old.returncode or old.stdout != (ROOT / rel).read_bytes():
            raise SystemExit(f"draw20: refuses: {rel} differs from its version in the registered commit {sha[:12]}")
    prereg = git("show", f"{sha}:{PREREG_REL}").stdout
    return {"prereg_commit": sha, "tag": kv.get("tag"), "prereg_sha256": hashlib.sha256(prereg).hexdigest(),
            "registered_file_sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def freeze_guard() -> str:
    p = subprocess.run([sys.executable, "-I", str(ROOT / "pipeline/r20/make_freeze_manifest.py"), "--check"], cwd=ROOT, capture_output=True, text=True)
    if p.returncode or "MATCH" not in p.stdout:
        raise SystemExit(f"draw20: refuses: freeze manifest check failed: {(p.stdout + p.stderr)[-400:]}")
    return p.stdout.strip().splitlines()[-1]


# ------------------------------------------------------------------------------------------------ listing (metadata only)
def build_listing(list_month=None) -> dict:
    list_month = list_month or D19.fetch_month_listing
    objs = {}
    pool = pool20()
    for month in pool:
        objs.update(D19.month_objects(month, list_month(month)))
    return {"bucket": "puffer-data-release", "pool": pool, "min_bytes": D19.MIN_BYTES, "n_objects": len(objs), "objects": objs}


def check_listing(list_month=None, path: Path | None = None) -> str:
    path = Path(path or LISTING)
    fresh = D19.listing_bytes(build_listing(list_month))
    if not path.exists():
        path.write_bytes(fresh)
        print(f"[draw20] LISTING20.json written: sha256 {hashlib.sha256(fresh).hexdigest()}  n_objects {json.loads(fresh)['n_objects']}", flush=True)
        return "WRITTEN"
    if path.read_bytes() != fresh:
        pin, live = json.loads(path.read_text())["objects"], json.loads(fresh)["objects"]
        diff = sorted(k for k in set(pin) | set(live) if pin.get(k) != live.get(k))
        raise SystemExit(f"draw20 listing: live listing differs from the pinned {path.name} in {len(diff)} objects, e.g. {diff[:3]}")
    print(f"[draw20] listing MATCHES the pinned {path.name}: sha256 {hashlib.sha256(fresh).hexdigest()}", flush=True)
    return "MATCH"


def feasibility(p: dict) -> dict:
    """Before the freeze (prereg V3 section 2): from FILE LISTINGS only. Calibration on the R19 draw months (already read): windows per MB of first-week
    video_sent (DRAW19 windows_seen / LISTING19 sizes) and the slow share of the kept windows (kept_slow / kept). Applied to each pool month's
    first-week video_sent MB (LISTING20): estimated windows in the first week, and slow windows within KEEP_M at the lowest and at the median R19
    share, against the per-month slow quota. No object content is read and no month order is computed."""
    rec19 = json.loads(DRAW19_REC.read_text())
    lst19 = json.loads((ROOT / "pipeline/r14/w3/r19/LISTING19.json").read_text())["objects"]
    lst20 = json.loads(LISTING.read_text())
    if lst20["pool"] != pool20():
        raise SystemExit("draw20: LISTING20.json pool differs from the current pool (rerun --check-listing after the pool changed)")

    def week_mb(objs, month):
        return sum(o["size"] for n, o in objs.items() if n.startswith(month + "-") and "/video_sent_" in n and int(n[8:10]) <= 7) / 1e6

    cal = []
    for m in rec19["draw_months"]:
        v = rec19["months"][m]
        cal.append({"windows_per_mb": v["windows_seen"] / week_mb(lst19, m), "kept_slow_share": v["kept_slow"] / v["kept"],
                    "slow_share_all": v["eligible_slow_all"] / v["windows_seen"]})
    wpm = min(c["windows_per_mb"] for c in cal)
    sh = sorted(c["kept_slow_share"] for c in cal)
    lo, med = sh[0], sh[len(sh) // 2]
    qs = max(quota(p["sim_slow"], p["n_months"], k) for k in range(p["n_months"]))
    qn = max(quota(p["sim_normal"], p["n_months"], k) for k in range(p["n_months"]))
    months = {}
    for m in lst20["pool"]:
        w = week_mb(lst20["objects"], m) * wpm
        kept = min(p["keep_per_month"], w)
        months[m] = {"first_week_video_sent_mb": round(week_mb(lst20["objects"], m), 1), "est_windows_first_week": int(w), "est_kept": int(kept),
                     "est_slow_in_kept_low": int(kept * lo), "est_slow_in_kept_median": int(kept * med), "est_normal_in_kept_low": int(kept * (1 - sh[-1])),
                     "slow_quota": qs, "normal_quota": qn, "ok_low": kept * lo >= qs and kept * (1 - sh[-1]) >= qn}
    n_ok = sum(v["ok_low"] for v in months.values())
    return {"basis": "file listings (LISTING20.json sizes) + R19 per-month counts (DRAW19.json, LISTING19.json); no object content read, no month order computed",
            "calibration": {"windows_per_mb_min": round(wpm, 1), "kept_slow_share_min": round(lo, 4), "kept_slow_share_median": round(med, 4),
                            "kept_slow_share_max": round(sh[-1], 4), "r19_months": len(cal)},
            "params": {k: p[k] for k in ("n_months", "n_reserve", "sim_slow", "sim_normal", "browser_slow", "browser_normal", "keep_per_month")},
            "pool_months": len(months), "months_ok_at_lowest_share": n_ok, "months": months,
            "verdict": ("FEASIBLE: every pool month is expected to supply its slow and normal quota within KEEP_M at the lowest R19 slow share"
                        if n_ok == len(months) else
                        f"AT RISK: {len(months) - n_ok} pool month(s) may fall short at the lowest R19 share; the registered shortfall passes "
                        "(more slow windows of the other months' kept prefixes, then days 08..end) apply")}


# ------------------------------------------------------------------------------------------------ the draw
def main(list_month=None, guards=True):
    p = params()
    if "--feasibility" in sys.argv:
        f = feasibility(p)
        (HERE / "FEASIBILITY20.json").write_text(json.dumps(f, indent=1, sort_keys=True) + "\n")
        print(json.dumps({k: f[k] for k in ("calibration", "pool_months", "months_ok_at_lowest_share", "verdict")}))
        return
    if "--check-listing" in sys.argv:
        check_listing(list_month)
        return
    if "--check" in sys.argv:
        ex, src = exclude_recordings()
        _, used_src = used_months_r19()
        print(json.dumps({"pool_months_n": len(pool20()), "used_sources": used_src, "excluded_recordings_n": len(ex), "sources": src,
                          "params": p, "pins20": pins20(), "pins19": D19.pins_check()}))
        return
    if "--go" not in sys.argv:
        raise SystemExit("draw20: refuses (needs --go, pipeline/r20/REGISTERED, a matching freeze manifest and a pinned LISTING20.json)")
    reg = registered_guard() if guards else {"prereg_commit": "TEST"}
    frz = freeze_guard() if guards else "TEST"
    if (OUT / "draw20.json").exists():
        raise SystemExit("draw20: draw20.json exists: single draw only")
    if not LISTING.is_file():
        raise SystemExit("draw20: refuses: no pinned LISTING20.json (run --check-listing at the freeze)")
    pins20()
    D19.pins_check()
    check_listing(list_month)
    SEED, N_MONTHS, N_RES = p["seed"], p["n_months"], p["n_reserve"]
    N_SIM = p["sim_slow"] + p["sim_normal"]
    D19.KEEP_M = p["keep_per_month"]                                             # stream() reads the module global at call time
    tag = f"r{SEED}_"
    order = month_order(p)
    rec_path = OUT / "DRAW20.json"
    if rec_path.exists():                                                        # restart of a draw that died before draw20.json
        old = json.loads(rec_path.read_text())
        if not (old["seed"] == SEED and old["order"] == order):
            raise SystemExit("draw20: restart: DRAW20.json month order != the seeded order")
        rec = {k: old[k] for k in ("seed", "order", "utc_order_written")}       # review D5: sizes always from the current (registered) params
        rec.update(per_month={"slow": [quota(p["sim_slow"], N_MONTHS, k) for k in range(N_MONTHS)],
                              "normal": [quota(p["sim_normal"], N_MONTHS, k) for k in range(N_MONTHS)]},
                   n_sim=N_SIM, keep_per_month=p["keep_per_month"], params=p,
                   params_history=old.get("params_history", []) + [{"params": old.get("params"), "until": dt.datetime.now(dt.timezone.utc).isoformat()}],
                   months={}, shortfall=[], substitutions=[], restarts=old.get("restarts", []) + [dt.datetime.now(dt.timezone.utc).isoformat()])
        print(f"[draw20] RESTART {len(rec['restarts'])}: DRAW20.json reused, month order identical", flush=True)
    else:
        rec = {"seed": SEED, "order": order, "per_month": {"slow": [quota(p["sim_slow"], N_MONTHS, k) for k in range(N_MONTHS)],
                                                           "normal": [quota(p["sim_normal"], N_MONTHS, k) for k in range(N_MONTHS)]}, "n_sim": N_SIM, "keep_per_month": p["keep_per_month"], "params": p,
               "utc_order_written": dt.datetime.now(dt.timezone.utc).isoformat(), "months": {}, "shortfall": [], "substitutions": []}
    rec["registered"], rec["freeze_check"] = reg, frz
    rec["listing_sha256"] = hashlib.sha256(LISTING.read_bytes()).hexdigest()
    rec["pool_months_n"] = len(pool20())
    rec_path.write_text(json.dumps(rec, indent=1) + "\n")                        # the order exists before any download
    is_slow, d14 = D19.is_slow_fn()
    D14 = sys.modules["draw14_r19"]
    rec["draw14_sha256"] = d14
    excl, src = exclude_recordings()
    rec["pins20"] = pins20()
    rec["excluded_recordings_n"], rec["exclusion_sources"] = len(excl), src
    weeks, sel = {}, []
    draw_months, reserves = list(order[:N_MONTHS]), list(order[N_MONTHS:])

    def eligible(month, ext):
        items, (total, es, en, ks) = D19.stream(D19.days_of(month, ext), is_slow, excl)
        el = [(pos, nm, cap, rtt, is_slow(cap)) for pos, (nm, cap, rtt) in enumerate(items) if rec_of(nm) not in excl]
        pre = items[: p["natural_share_prefix"]]
        return el, {"windows_seen": total, "eligible_slow_all": es, "eligible_normal_all": en, "kept": len(items), "kept_slow": ks,
                    "natural_prefix": len(pre), "natural_prefix_slow": int(sum(bool(is_slow(c)) for _, c, _ in pre))}

    def take(month, ext, el, k_slow, k_norm, skip_slow=0):
        slow = [w for w in el if w[4]][skip_slow:skip_slow + k_slow]
        norm = [w for w in el if not w[4]][:k_norm]
        s = tag + month + ("x" if ext else "")
        return [{"set": s, "pos": q, "name": nm, "stratum": "slow" if f else "normal", "month": month, "_cap": c, "_rtt": r}
                for q, nm, c, r, f in slow + norm]

    short, idx = 0, 0
    while idx < len(draw_months):
        month = draw_months[idx]
        try:
            el, info = eligible(month, 0)
        except D19.NoChunks as e:
            if not reserves:
                rec_path.write_text(json.dumps(rec, indent=1) + "\n")
                raise SystemExit(f"draw20: {month}: {e}; no reserve month left (DRAW20.json remains; no draw20.json)")
            rep = reserves.pop(0)
            rec["substitutions"].append({"substituted": month, "by": rep, "reason": str(e)})
            print(f"[draw20] SUBSTITUTION {month} -> {rep}: {e}", flush=True)
            draw_months[idx] = rep
            rec_path.write_text(json.dumps(rec, indent=1) + "\n")
            continue
        weeks[month] = el
        ns = sum(w[4] for w in el)
        qs, qn = quota(p["sim_slow"], N_MONTHS, idx), quota(p["sim_normal"], N_MONTHS, idx)
        if sum(not w[4] for w in el) < qn:
            rec_path.write_text(json.dumps(rec, indent=1) + "\n")
            raise SystemExit(f"draw20: {month}: fewer than {qn} normal windows in the kept prefix (DRAW20.json remains; no draw20.json)")
        if ns >= qs:
            got = take(month, 0, el, qs, qn)
            m = min(qs, qn)                                                      # cross-check of the balanced part with the registered draw14.enrich_select
            es = D14.enrich_select([w[4] for w in el], 2 * m, SEED)
            if not (es["status"] == "ok" and not es["fallback"]):
                raise SystemExit(f"draw20: {month}: draw14.enrich_select status {es['status']} fallback {es['fallback']}")
            mine = sorted([w["pos"] for w in got if w["stratum"] == "slow"][:m] + [w["pos"] for w in got if w["stratum"] == "normal"][:m])
            if sorted(el[x["hash_pos"]][0] for x in es["windows"]) != mine:
                raise SystemExit(f"draw20: {month}: selection differs from draw14.enrich_select")
        else:
            got = take(month, 0, el, ns, qn)
            short += qs - ns
            rec["shortfall"].append({"month": month, "slow_available_first_week": info["eligible_slow_all"], "missing": qs - ns})
        sel += got
        rec["months"][month] = dict(info, slow=sum(w["stratum"] == "slow" for w in got), normal=sum(w["stratum"] == "normal" for w in got))
        rec_path.write_text(json.dumps(rec, indent=1) + "\n")
        idx += 1
    rec["draw_months"] = list(draw_months)
    for ext in (0, 1):
        for month in draw_months:
            if short <= 0:
                break
            if ext == 0:
                extra = take(month, 0, weeks[month], short, 0, skip_slow=rec["months"][month]["slow"])
            else:
                try:
                    el, info = eligible(month, 1)
                except D19.NoChunks as e:                                       # review D7: an unreadable extension ends the draw, logged
                    rec["shortfall"].append({"from": month, "extension": True, "error": str(e)})
                    rec_path.write_text(json.dumps(rec, indent=1) + "\n")
                    raise SystemExit(f"draw20: {month} days 08..end: {e} (DRAW20.json remains; no draw20.json)")
                extra = take(month, 1, el, short, 0)
                rec["months"][month + "x"] = info
            sel += extra
            short -= len(extra)
            if extra:
                rec["shortfall"].append({"from": month, "extension": bool(ext), "slow_taken": len(extra)})
                rec_path.write_text(json.dumps(rec, indent=1) + "\n")            # every shortfall step is logged as it happens
    if short > 0:
        rec_path.write_text(json.dumps(rec, indent=1) + "\n")
        raise SystemExit(f"draw20: {short} slow windows missing after the full shortfall rule (DRAW20.json remains; no draw20.json)")
    sel.sort(key=lambda w: (draw_months.index(w["month"]), w["set"].endswith("x"), w["pos"]))
    cap_b = {"slow": p["browser_slow"], "normal": p["browser_normal"]}
    for w in sel:                                                                # browser tier: per month, the first windows of each stratum in hash order
        w["browser"] = False                                                     # (first week before extension), equal quota per month (quota())
    for k, month in enumerate(draw_months):
        for st in ("slow", "normal"):
            for w in [w for w in sel if w["month"] == month and w["stratum"] == st][:quota(cap_b[st], N_MONTHS, k)]:
                w["browser"] = True
    for st in ("slow", "normal"):                                                # a month short of its browser quota: the rest from the other months,
        miss = cap_b[st] - sum(w["browser"] for w in sel if w["stratum"] == st)  # next windows in the same (month, extension, hash) order
        for w in [w for w in sel if w["stratum"] == st and not w["browser"]][:max(0, miss)]:
            w["browser"] = True
        if miss > 0:
            rec["shortfall"].append({"browser_stratum": st, "filled_from_other_months": miss})
    random.Random(f"{SEED}:enrich").shuffle(sel)
    nb = {"slow": 0, "normal": 0}
    for i, w in enumerate(sel):
        w["i"], w["seed"] = i, i % 5
        nb[w["stratum"]] += w["browser"]
    n_s = sum(w["stratum"] == "slow" for w in sel)
    if not (len(sel) == N_SIM and n_s == p["sim_slow"]):
        raise SystemExit(f"draw20: final size {len(sel)} / slow {n_s} != {N_SIM} / {p['sim_slow']}")
    if nb != cap_b:
        raise SystemExit(f"draw20: browser tier {nb} != {cap_b}")
    if len({(w["set"], w["pos"]) for w in sel}) != len(sel):
        raise SystemExit("draw20: a window is selected twice")
    if {rec_of(w["name"]) for w in sel} & excl:
        raise SystemExit("draw20: disjointness check failed (a recording of the R18 or R19 draw is selected)")
    kept_n = sum(rec["months"][m]["natural_prefix"] for m in draw_months)
    kept_s = sum(rec["months"][m]["natural_prefix_slow"] for m in draw_months)
    rec["natural_slow_share"] = kept_s / kept_n
    rec["natural_slow_share_counts"] = {"slow": kept_s, "classified": kept_n, "scope": f"first {p['natural_share_prefix']} kept windows (hash order) of each first week of the draw months"}
    rec["disjointness"] = {"draw_vs_excluded_recordings": 0, "recordings_in_draw": len({rec_of(w["name"]) for w in sel}),
                           "recordings_in_browser_tier": len({rec_of(w["name"]) for w in sel if w["browser"]})}
    np.savez(OUT / "draw20_windows.npz", set=np.array([w["set"] for w in sel]), pos=np.array([w["pos"] for w in sel]),
             names=np.array([w["name"] for w in sel]), cap=np.array([w["_cap"] for w in sel], dtype=np.float64),
             rtt=np.array([w["_rtt"] for w in sel], dtype=np.float64))
    sha = hashlib.sha256((OUT / "draw20_windows.npz").read_bytes()).hexdigest()
    meta = [{k: w[k] for k in ("i", "set", "pos", "name", "stratum", "seed", "month", "browser")} for w in sel]
    rec["draw20"] = {"n": len(sel), "slow": n_s, "n_browser": sum(nb.values()), "browser": nb, "npz_sha256": sha}
    (OUT / "draw20_windows.sha256").write_text(f"{sha}  draw20_windows.npz\n")
    rec_path.write_text(json.dumps(rec, indent=1) + "\n")
    body = (json.dumps({"source": f"R20 draw (draw20.py, seed {SEED})", "n": len(sel), "n_browser": sum(nb.values()), "npz_sha256": sha,
                        "windows": meta}, indent=0) + "\n").encode()
    (OUT / "draw20.json.sha256").write_text(f"{hashlib.sha256(body).hexdigest()}  draw20.json\n")
    (OUT / "draw20.json").write_bytes(body)                                      # last: its existence = done
    print(json.dumps({"draw20_json_sha256": hashlib.sha256(body).hexdigest(), "npz_sha256": sha, "n": len(sel), "browser": nb}), flush=True)


if __name__ == "__main__":
    main()
