"""R20 simulator report step (port of r19/score_r19_sim.py for the R20 verdict; R20_PREREG V4.1 sections 3, 11, 12).  Assembles the conf_r20.py rows
(cand15/runs/m/conf_r20_none_j0/<key>.s<K>of<N>.jsonl) into the verdict input of `realdash14/r20_verdict.py --run simulator`:
DIR/windows.json, DIR/scores.jsonl.gz, DIR/provenance.json (the format realdash14/r20_report.py writes for the browser run).  It computes no statistic.

SEALED as R19: refuses unless `--unblocked` is given AND origin/main DECISIONS.md has a header line "## ... R20 simulator verdict unblocked ..." (or
"## ... R20 verdict unblocked ...", both runs) written by the coordinator after the simulator run is complete.  No metric value is read before that.
It also refuses to overwrite an earlier output in --out.  The single look itself (once-only marker, push) belongs to the verdict's unseal step.
`--check` (blind, allowed before the unblock): distinct window counts per key against draw20.json; only the "i" and "key" fields of a row are read.

Arms (slot -> rows file key): ml -> IDENTITY_R20_SIM.json ml.config (r19n), r15 -> r15.config (frozen R15), dashjs_throughput, dashjs_bola,
robustmpc -> released_robustmpc, fugu -> released_fugu, pensieve -> pensieve.key.  The adapter's extra_keys (pensieve_norepl) are written to
DIR/descriptive/<key>.scores.jsonl.gz only: descriptive, never in scores.jsonl.gz, windows.json or the arm list.
Per row: the score dict is the row's "m" (as R19: score_gate14 / analysis14 read r["m"]; m_mode recorded); key, name and stratum must equal the key and
draw20.json; the same window in two shard files must carry identical m (as conf_r19.load).  Every draw20.json window (all, simulator tier) must hold
a scored row of every arm: the simulator has no failure classes (no harness), so a missing or unscored row refuses the verdict input (status
MISSING / UNSCORED), nothing is imputed.
    python3 -I pipeline/r14/w3/r20/score_r20_sim.py --check [--rows-dir DIR] [--draw-dir DIR]
    python3 -I pipeline/r14/w3/r20/score_r20_sim.py --unblocked --out DIR [--rows-dir DIR] [--draw-dir DIR]"""
import argparse
import glob
import gzip
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
ROOT = W3.parents[2]
sys.path[:0] = [str(HERE), str(ROOT / "realdash14")]
import conf_r20 as CF  # noqa: E402
from r20_report import load_draw20  # noqa: E402

ROWS_DIR = W3 / "cand15" / "runs" / "m" / CF.OUT
DRAW_DIR = ROOT / "pipeline" / "r20" / "draw"
SLOT_OF_COMP = {"dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "robustmpc", "released_fugu": "fugu"}
ARMS = ("ml", "r15", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu", "pensieve")
PRIMARY = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")
UNBLOCK = ("R20 simulator verdict unblocked", "R20 verdict unblocked")
INPUTS = ("pipeline/r14/w3/r20/score_r20_sim.py", "pipeline/r14/w3/r20/conf_r20.py", "realdash14/r20_report.py", "realdash14/r20_verdict.py",
          "pipeline/r20/IDENTITY_R20_SIM.json")


def row_keys(table=None):
    """-> ({slot: rows key} for the 7 verdict arms, {key: key} descriptive extra keys)."""
    t = CF.identity(table)
    assert set(CF.ml_slots(t)) == {"ml", "r15"}, f"the simulator verdict needs the 7-arm table (ml, r15, pensieve), got {sorted(t)}"
    p = t["pensieve"]
    assert p.get("status") == "frozen" and p.get("frozen_verified") is True, "pensieve slot not frozen"
    keys = {"ml": t["ml"]["config"], "r15": t["r15"]["config"], **{SLOT_OF_COMP[c]: k for c, k in CF.COMPS.items()}, "pensieve": p["key"]}
    assert tuple(keys) == ARMS or set(keys) == set(ARMS), keys
    extra = {k: k for k in p.get("extra_keys", [])}
    assert not set(extra) & set(keys.values()), extra
    return {s: keys[s] for s in ARMS}, extra


def shard_files(rows_dir, key):
    return sorted(glob.glob(str(Path(rows_dir) / f"{key}.s*of*.jsonl")))


def unblocked_line(root=ROOT):
    """The first DECISIONS header on origin/main naming the R20 simulator (or both-run) unblock, else None."""
    subprocess.run(["git", "-C", str(root), "fetch", "-q", "origin", "main"], capture_output=True)
    txt = subprocess.run(["git", "-C", str(root), "show", "origin/main:DECISIONS.md"], capture_output=True, text=True).stdout
    return next((ln for ln in txt.splitlines() if ln.startswith("## ") and any(u in ln for u in UNBLOCK)), None)


def guard(argv, out, line_fn=unblocked_line):
    if "--unblocked" not in argv:
        raise SystemExit("score_r20_sim: SEALED (prereg 11): needs --unblocked after the coordinator's 'R20 simulator verdict unblocked' DECISIONS line")
    line = line_fn()
    if line is None:
        raise SystemExit("score_r20_sim: SEALED: no DECISIONS header 'R20 simulator verdict unblocked' on origin/main")
    ex = [str(Path(out) / f) for f in ("scores.jsonl.gz", "windows.json", "provenance.json") if (Path(out) / f).exists()]
    if ex:
        raise SystemExit(f"score_r20_sim: REFUSED: an earlier output exists (no overwrite): {ex}")
    return line


def check(rows_dir, draw_dir):
    """Blind completeness: only 'i' and 'key' are read. -> (counts, ok)."""
    keys, extra = row_keys()
    meta, _, _ = load_draw20(draw_dir, browser_only=False)
    out, ok = {}, True
    for s, k in {**keys, **extra}.items():
        ids, badkey = set(), 0
        for f in shard_files(rows_dir, k):
            for ln in open(f):
                if ln.strip():
                    r = json.loads(ln)
                    ids.add(int(r["i"]))
                    badkey += r.get("key") != k
        out[s] = {"key": k, "windows": len(ids & set(meta)), "missing": len(set(meta) - ids), "outside_draw": len(ids - set(meta)), "wrong_key": badkey}
        ok &= s in extra or (out[s]["missing"] == 0 and out[s]["outside_draw"] == 0 and badkey == 0)
    return out, ok


def finite(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def load_key(rows_dir, key, meta, problems):
    """-> ({i: row}, {file: sha256}); problems gets (kind, i) entries."""
    rs, shas = {}, {}
    for f in shard_files(rows_dir, key):
        shas[Path(f).name] = hashlib.sha256(Path(f).read_bytes()).hexdigest()
        for ln in open(f):
            if not ln.strip():
                continue
            r = json.loads(ln)
            i = int(r["i"])
            if r.get("key") != key:
                problems.append(("wrong_key", i))
                continue
            if i in rs:
                if json.dumps(rs[i]["m"], sort_keys=True) != json.dumps(r["m"], sort_keys=True):
                    problems.append(("duplicate_differs", i))
                continue
            if i not in meta:
                problems.append(("outside_draw", i))
                continue
            if r.get("name") != meta[i]["name"] or r.get("stratum") != meta[i]["stratum"]:
                problems.append(("name_or_stratum_differs", i))
            rs[i] = r
    return rs, shas


def scored(r):
    m = r.get("m") or {}
    return not m.get("unscored") and all(finite((m.get("primary") or {}).get(x)) for x in PRIMARY)


def assemble(rows_dir, draw_dir, table=None):
    """-> (windows, score_lines, descriptive {key: lines}, prov_part, reasons)."""
    keys, extra = row_keys(table)
    meta, nat, shas = load_draw20(draw_dir, browser_only=False)
    rows, files, probs = {}, {}, {}
    for s, k in {**keys, **extra}.items():
        p = []
        rows[s], files[k] = load_key(rows_dir, k, meta, p)
        probs[s] = p
    windows, lines, per_arm, mmodes = [], [], {s: {} for s in ARMS}, {s: {} for s in ARMS}
    for i in sorted(meta):
        dd = meta[i]
        rec = {"i": i, "name": dd["name"], "recording": str(dd["name"]).split("#")[0], "stratum": dd["stratum"], "month": dd["month"], "arms": {}}
        sc = {}
        for s in ARMS:
            r = rows[s].get(i)
            st = "MISSING" if r is None else ("ok" if scored(r) else "UNSCORED")
            rec["arms"][s] = {"status": st, "key": keys[s]}
            per_arm[s][st] = per_arm[s].get(st, 0) + 1
            if st == "ok":
                sc[s] = r["m"]
                mm = str(r.get("m_mode"))
                mmodes[s][mm] = mmodes[s].get(mm, 0) + 1
        windows.append(rec)
        lines.append({"i": i, "name": dd["name"], "arms": sc})
    desc = {k: [{"i": i, "name": meta[i]["name"], "stratum": meta[i]["stratum"], "m": rows[k][i]["m"]} for i in sorted(rows[k]) if scored(rows[k][i])] for k in extra}
    bad = {s: {} for s in probs}
    for s, p in probs.items():
        for kind, _i in p:
            bad[s][kind] = bad[s].get(kind, 0) + 1
    reasons = []
    for s in ARMS:
        n_bad = sum(v for k_, v in per_arm[s].items() if k_ != "ok")
        if n_bad:
            reasons.append(f"{s}: {n_bad} windows without a scored row {dict((k_, v) for k_, v in per_arm[s].items() if k_ != 'ok')}")
        if bad[s]:
            reasons.append(f"{s}: row problems {bad[s]}")
    part = {"natural_slow_share": nat, "draw_files_sha256": shas, "row_keys": keys, "descriptive_keys": sorted(extra), "rows_files_sha256": files,
            "per_arm": per_arm, "row_problems": bad, "m_mode_values": mmodes,
            "descriptive_outputs": {k: f"descriptive/{k}.scores.jsonl.gz" for k in extra},
            "descriptive_scored_windows": {k: len(v) for k, v in desc.items()}}
    return windows, lines, desc, part, reasons


def main(argv=None, line_fn=unblocked_line):
    argv = sys.argv[1:] if argv is None else argv
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--rows-dir", default=str(ROWS_DIR))
    ap.add_argument("--draw-dir", default=str(DRAW_DIR))
    ap.add_argument("--identity", default=None)
    ap.add_argument("--unblocked", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    if a.check:
        counts, ok = check(a.rows_dir, a.draw_dir)
        print(json.dumps(counts, indent=1))
        print("R20_SIM_ROWS", "COMPLETE" if ok else "INCOMPLETE")
        return 0 if ok else 1
    if not a.out:
        ap.error("--out is required (or --check)")
    out = Path(a.out)
    line = guard(argv, out, line_fn)
    windows, lines, desc, part, reasons = assemble(a.rows_dir, a.draw_dir, a.identity)
    t = json.loads(Path(a.identity or CF.IDENTITY).read_text())["slots"]
    prov = {"run": "simulator", "report_commit": subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
            "command": " ".join(["score_r20_sim.py", *argv]), "unblocked_line": line, "n_expected_windows": len(windows), "arms": list(ARMS),
            "n_expected_sessions": len(windows) * len(ARMS), "profile": CF.PROF, "rows_dir": str(a.rows_dir),
            "identity_table": t, "identity_table_sha256": hashlib.sha256(Path(a.identity or CF.IDENTITY).read_bytes()).hexdigest(),
            "input_hashes": {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in INPUTS if (ROOT / p).exists()}, **part}
    prov["verdict_input"] = "REFUSED" if reasons else "OK"
    prov["refusal_reasons"] = reasons
    out.mkdir(parents=True, exist_ok=True)
    with gzip.open(out / "scores.jsonl.gz", "wt") as fh:
        for ln in lines:
            fh.write(json.dumps(ln) + "\n")
    (out / "descriptive").mkdir(exist_ok=True)
    for k, v in desc.items():
        with gzip.open(out / "descriptive" / f"{k}.scores.jsonl.gz", "wt") as fh:
            for ln in v:
                fh.write(json.dumps(ln) + "\n")
    (out / "windows.json").write_text(json.dumps(windows))
    (out / "provenance.json").write_text(json.dumps(prov, indent=1))
    print(json.dumps({k: prov[k] for k in ("report_commit", "verdict_input", "refusal_reasons", "per_arm")}, indent=1))
    return prov


if __name__ == "__main__":
    r = main()
    sys.exit(0 if isinstance(r, dict) and r["verdict_input"] == "OK" else (r if isinstance(r, int) else 1))
