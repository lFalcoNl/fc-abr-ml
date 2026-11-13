"""R20 browser report builder (realdash14/r20_report.py), synthetic end-to-end: 7-arm rows and concatenated-gzip logs in the exact play20.py
formats (row_sha256, env, env_hardware, kit_sha, candidate_overlay, warmup_on; ML candidate meta; Pensieve weights_sha256) behind a fake git
source, a synthetic draw20.json / DRAW20.json; no real data, no browser. The report output is fed to r20_verdict.check_report and, at the
registered sizes, to `r20_verdict.py --mode verify --run browser`."""
import gzip
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14")]
import r20_report as R  # noqa: E402
import r20_verdict as V  # noqa: E402

IDENT = R.load_ident()
ARMS = R.arms(IDENT)
ENV = {"chrome_version": "Chrome 141", "chrome_sha256": "c" * 64, "torch_version": "2.x", "torch_git": None, "torch_build_sha": "abc"}
HW = {"cpu_model": "Synthetic CPU", "cores": 4, "ram_mb": 16000, "os": "Ubuntu", "kernel": "6", "python": "3.13", "image_digest": "x", "machine": "x86_64"}
KIT = "k" * 40
W = 4


def score(i, slot):
    b = (i * 7 + len(slot)) % 11
    sc = {"primary": {"yin_qoe_bitrate": 1000.0 + b, "rebuffer_ratio": 0.01 * (b % 3), "vmaf_mean": 80.0 + b / 10}, "first_rung": 2}
    for k in V.SCORE_KEYS:
        sc.setdefault(k, float(b % 5))
    sc.update(sc["primary"])
    return sc


def cand_of(slot, spec):
    if slot in ("ml", "r15"):
        return {"config": spec.get("config", IDENT[slot]["config"]), "tree_sha256": spec.get("tree", IDENT[slot]["tree_sha256"]), "frozen_verified": spec.get("verified", True)}
    if slot == "pensieve":
        return {"weights_sha256": spec.get("weights", IDENT["pensieve"]["model_sha256"])}
    return {}


def make_draw(tmp, n_slow, n_normal, n_extra=3):
    """browser windows: every other id (ids not contiguous) + n_extra simulator-only windows."""
    d = tmp / "draw"
    d.mkdir(exist_ok=True)
    ws, i = [], 0
    for st, n in (("slow", n_slow), ("normal", n_normal)):
        for j in range(n):
            ws.append({"i": i, "set": "x", "pos": i, "name": f"rec{i // 4}#{i % 4}", "stratum": st, "seed": i % 5, "month": f"2025-0{1 + j % 4}", "browser": True})
            i += 1
            if j < n_extra:
                ws.append({"i": i, "set": "x", "pos": i, "name": f"rec{i // 4}#{i % 4}", "stratum": st, "seed": i % 5, "month": "2025-01", "browser": False})
                i += 1
    npz = "ab" * 32
    (d / "draw20_windows.sha256").write_text(f"{npz}  draw20_windows.npz\n")
    body = (json.dumps({"source": "synthetic", "n": len(ws), "n_browser": n_slow + n_normal, "npz_sha256": npz, "windows": ws}, indent=0) + "\n").encode()
    (d / "draw20.json").write_bytes(body)
    (d / "draw20.json.sha256").write_text(f"{hashlib.sha256(body).hexdigest()}  draw20.json\n")
    (d / "DRAW20.json").write_text(json.dumps({"natural_slow_share": 0.04}))
    return d, {w["i"]: w for w in ws if w["browser"]}


class FakeSrc:
    def __init__(self, files):
        self.files = files

    def fetch(self, b):
        return "tip-" + b if any(k[0] == f"origin/{b}" for k in self.files) else None

    def show(self, ref, rel):
        return self.files.get((ref, rel))


def build(branches, draw, extra_row=None):
    """branches {(pf, k): [(i, {slot: spec})]}; spec: {} ok | {"error", "attempts"} | {"drop": 1} | {"tree"/"config"/"verified"/"weights"};
    extra_row(pf, k, i) -> dict merged into the row. -> (FakeSrc, score_fn)."""
    files, fake = {}, {}
    for (pf, k), rows_spec in branches.items():
        rows, lg = [], b""
        for i, specs in rows_spec:
            name = draw[i]["name"] if i in draw else f"out{i}#0"
            row = {"i": i, "rep": 1 if pf == "r20H" else 0, "name": name, "lane": 0, "order": ARMS, "arms": {}}
            logs = {}
            for s in ARMS:
                sp = specs.get(s, {})
                if sp.get("drop"):
                    continue
                if "error" in sp:
                    row["arms"][s] = {"arm": s, "error": sp["error"], "attempts": sp.get("attempts", 1), "harness_error": False}
                    continue
                tag = f"{pf}-{k}-{i}-{s}-{len(rows)}"
                fake[tag] = score(i, s)
                a = {"arm": s, "first_rung": 2, "attempts": 1}
                c = cand_of(s, sp)
                if s in ("ml", "r15"):
                    a.update(tree_sha256=c["tree_sha256"], config=c["config"])
                if s == "pensieve":
                    a.update(weights_sha256=c["weights_sha256"])
                row["arms"][s] = a
                logs[s] = {"events": [{"type": "segment_loaded", "index": 0, "rung": 2}], "extra": {"meta": {"candidate": c}, "requests": [1]}, "fake": tag}
            rec = json.dumps({"i": i, "rep": row["rep"], "logs": logs})
            lg += gzip.compress((rec + "\n").encode())
            row.update(env=ENV, row_sha256=hashlib.sha256(rec.encode()).hexdigest(), kit_sha=KIT, slice_kind=None, slice=k, candidate_overlay=None,
                       env_hardware=HW, warmup_on=True)
            if extra_row:
                row.update(extra_row(pf, k, i) or {})
            rows.append(row)
        ref, rel = f"origin/claude/{pf}-{k}", R.rows_rel(pf, k)
        files[(ref, rel)] = ("\n".join(json.dumps(r) for r in rows) + "\n").encode()
        files[(ref, rel + ".logs.jsonl.gz")] = lg
    return FakeSrc(files), (lambda win, slot: json.loads(json.dumps(fake[win["logs"][slot]["fake"]])))


def clean_branches(draw):
    br = {("r20", k): [] for k in range(W)}
    for n, i in enumerate(sorted(draw)):
        br[("r20", (n * 3) % W)].append((i, {}))                 # not strided by id: the R20 split is by expected duration
    return br


def run(tmp, branches, draw, d, extra_row=None, extra_args=()):
    src, sf = build(branches, draw, extra_row)
    out = tmp / "rep"
    prov = R.main(["--out", str(out), "--W", str(W), "--draw-dir", str(d), *extra_args], src=src, score_fn=sf)
    w = {x["i"]: x for x in json.loads((out / "windows.json").read_text())}
    return out, prov, w


def where(branches, i):
    return next(key for key, rows in branches.items() if any(r[0] == i for r in rows))


@pytest.fixture()
def small(tmp_path):
    d, draw = make_draw(tmp_path, 10, 8)
    return tmp_path, d, draw


def test_clean_report_interface_for_the_verdict(small):
    tmp, d, draw = small
    br = clean_branches(draw)
    out, prov, w = run(tmp, br, draw, d)
    assert prov["verdict_input"] == "OK", prov["refusal_reasons"]
    assert prov["arms"] == list(ID7) and prov["n_expected_windows"] == 18 and prov["n_expected_sessions"] == 18 * 7
    assert prov["identity_table"]["ml"]["tree_sha256"] == V.R19N_TREE and prov["natural_slow_share"] == pytest.approx(0.04)
    assert prov["env_hardware"] == [HW] and prov["kit_sha"] == KIT and prov["env_values"] == [json.dumps(ENV, sort_keys=True)]
    assert prov["candidate_overlay_values"] == [None] and prov["warmup_on_values"] == [True] and prov["dup_policy"] == "first"
    assert set(prov["draw_files_sha256"]) == {"draw20.json", "DRAW20.json", "draw20_windows.sha256", "draw20.json.sha256", "draw20_windows.npz"}
    assert set(w) == set(draw) and all(x["stratum"] == draw[i]["stratum"] and x["month"] == draw[i]["month"] and x["name"] == draw[i]["name"] for i, x in w.items())
    assert all(x["source"] == "claude/r20-%d" % where(br, i)[1] for i, x in w.items())
    assert (out / "replay_windows.json").read_text().strip() == "[]"
    p, wins, scores = V.load_report(out)
    assert V.check_report(p, wins, scores, "browser", {"slow": 10, "normal": 8}, *_launch_and_draw(p, d)) == []


ID7 = ("ml", "r15", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu", "pensieve")


def test_k1_arm_failure_on_r20_is_kept_over_a_later_clean_replay(small):
    tmp, d, draw = small
    br = clean_branches(draw)
    i0, i1, i2 = sorted(draw)[:3]
    k0 = where(br, i0)
    br[k0] = [(i, ({"ml": {"error": "player error: MEDIA_ERR", "attempts": 1}} if i == i0 else s)) for i, s in br[k0]]
    k1 = where(br, i1)
    br[k1] = [(i, ({"fugu": {"error": "did not start", "attempts": 1}} if i == i1 else s)) for i, s in br[k1]]      # HARNESS < 3: re-play
    k2 = where(br, i2)
    br[k2] = [(i, ({"robustmpc": {"drop": 1}} if i == i2 else s)) for i, s in br[k2]]                               # arm missing
    br[("r20H", 1)] = [(i0, {}), (i1, {})]
    br[("r20R", 3)] = [(i2, {})]
    out, prov, w = run(tmp, br, draw, d)
    assert w[i0]["source"] == f"claude/r20-{k0[1]}" and w[i0]["arms"]["ml"]["status"] == "ARM"           # never replaced by the clean r20H row
    assert w[i1]["source"] == "claude/r20H-1" and w[i1]["arms"]["fugu"]["status"] == "ok"
    assert w[i2]["source"] == "claude/r20R-3" and all(a["status"] == "ok" for a in w[i2]["arms"].values())
    assert prov["verdict_input"] == "OK" and prov["per_arm"]["ml"]["ARM"] == 1 and prov["windows_on_several_branches_of_one_prefix"] == 0
    sc = {json.loads(x)["i"]: json.loads(x) for x in gzip.open(out / "scores.jsonl.gz", "rt")}
    assert "ml" not in sc[i0]["arms"] and len(sc[i0]["arms"]) == 6


def test_unreplayed_harness_and_missing_are_listed_for_replay(small):
    tmp, d, draw = small
    br = clean_branches(draw)
    i0, i1 = sorted(draw)[:2]
    br[where(br, i0)] = [(i, ({"fugu": {"error": "late start", "attempts": 1}} if i == i0 else s)) for i, s in br[where(br, i0)]]
    br[where(br, i1)] = [r for r in br[where(br, i1)] if r[0] != i1]                                               # never played
    out, prov, w = run(tmp, br, draw, d)
    assert prov["verdict_input"] == "REFUSED" and prov["replay_windows"] == sorted([i0, i1]) and prov["replay_sessions"][str(i0)] == ["fugu"]
    assert w[i1]["source"] is None and all(a["status"] == "MISSING" for a in w[i1]["arms"].values())
    assert json.loads((out / "replay_windows.json").read_text()) == sorted([i0, i1])


def test_failure_classes(small):
    tmp, d, draw = small
    br = clean_branches(draw)
    ids = sorted(draw)
    errs = {ids[0]: ("ml", {"error": "player error: x", "attempts": 1}), ids[1]: ("dashjs_bola", {"error": "produced no result", "attempts": 3}),
            ids[2]: ("fugu", {"error": "session did not finish within 1100 s", "attempts": 1}), ids[3]: ("pensieve", {"error": "late start", "attempts": 3}),
            ids[4]: ("robustmpc", {"error": "something odd", "attempts": 1})}
    for i, (s, e) in errs.items():
        k = where(br, i)
        br[k] = [(j, ({s: e} if j == i else sp)) for j, sp in br[k]]
    out, prov, w = run(tmp, br, draw, d)
    got = {i: w[i]["arms"][s]["status"] for i, (s, _e) in errs.items()}
    assert got == {ids[0]: "ARM", ids[1]: "ARM", ids[2]: "ARM", ids[3]: "HARNESS_PERSIST", ids[4]: "UNCLASSIFIED"}
    assert prov["verdict_input"] == "REFUSED" and prov["unclassified"] == [[ids[4], "robustmpc"]] and prov["causes"]["pensieve"] == {"HARNESS_PERSIST:late start": 1}
    assert prov["replay_windows"] == []


def test_duplicates_first_policy(small):
    tmp, d, draw = small
    br = clean_branches(draw)
    i0 = sorted(draw)[0]
    k = where(br, i0)
    br[k] = br[k] + [(i0, {"ml": {"error": "player error: second copy", "attempts": 1}})]
    out, prov, w = run(tmp, br, draw, d)
    assert prov["duplicate_window_rows"] == 1 and w[i0]["arms"]["ml"]["status"] == "ok" and prov["verdict_input"] == "OK"


def test_identity_fail_voids_the_slice(small):
    tmp, d, draw = small
    for slot, spec in (("ml", {"tree": "0" * 64}), ("r15", {"verified": False}), ("pensieve", {"weights": "f" * 64}),
                       ("ml", {"error": "fcabr tree differs from the frozen manifest of X", "attempts": 1})):
        t = tmp / f"{slot}{len(spec)}{list(spec)[0]}"
        t.mkdir()
        br = clean_branches(draw)
        i0 = sorted(draw)[0]
        k = where(br, i0)
        br[k] = [(i, ({slot: spec} if i == i0 else s)) for i, s in br[k]]
        out, prov, w = run(t, br, draw, d)
        assert prov["verdict_input"] == "REFUSED" and prov["void_branches"] == [f"claude/r20-{k[1]}"], (slot, spec)
        assert prov["per_arm"][slot]["IDENTITY_FAIL"] == 1 and prov["per_arm"][slot].get("ARM", 0) == 0
        assert sorted(prov["replay_windows"]) == sorted(i for i, _ in br[k])                           # the whole slice is re-played elsewhere


def test_run_level_fields_refuse(small):
    tmp, d, draw = small
    i0 = sorted(draw)[0]
    for label, f, needle in (("hw", lambda pf, k, i: {"env_hardware": None} if i == i0 else None, "env_hardware"),
                             ("kit", lambda pf, k, i: {"kit_sha": "z" * 40} if i == i0 else None, "kit_sha"),
                             ("env", lambda pf, k, i: {"env": {**ENV, "chrome_sha256": "d" * 64}} if i == i0 else None, "Chrome/torch"),
                             ("overlay", lambda pf, k, i: {"candidate_overlay": {"slot": "r20"}} if i == i0 else None, "candidate_overlay"),
                             ("warmup", lambda pf, k, i: {"warmup_on": False} if i == i0 else None, "warmup_on")):
        t = tmp / label
        t.mkdir()
        out, prov, w = run(t, clean_branches(draw), draw, d, extra_row=f)
        assert prov["verdict_input"] == "REFUSED" and any(needle in r for r in prov["refusal_reasons"]), (label, prov["refusal_reasons"])
    t = tmp / "hwonly"
    t.mkdir()
    out, prov, w = run(t, clean_branches(draw), draw, d, extra_row=lambda pf, k, i: {"env_hardware": None})
    p, wins, scores = V.load_report(out)
    assert any("env_hardware" in r for r in V.check_report({**p, "verdict_input": "OK"}, wins, scores, "browser", {"slow": 10, "normal": 8}, *_launch_and_draw(p, d)))


def test_rows_outside_tier_unregistered_slot_launch_and_name(small):
    tmp, d, draw = small
    br = clean_branches(draw)
    outside = next(i for i in range(100) if i not in draw)
    br[("r20", 0)].append((outside, {}))
    out, prov, w = run(tmp / "", br, draw, d)
    assert prov["verdict_input"] == "REFUSED" and prov["rows_outside_browser_tier"] == 1
    t = tmp / "l"
    t.mkdir()
    out, prov, w = run(t, clean_branches(draw), draw, d, extra_args=("--launch-json-sha256", "0" * 64))
    assert any(r.startswith("launch_mismatch") for r in prov["refusal_reasons"])
    t = tmp / "l2"
    t.mkdir()
    js = hashlib.sha256((d / "draw20.json").read_bytes()).hexdigest()
    out, prov, w = run(t, clean_branches(draw), draw, d, extra_args=("--launch-json-sha256", js, "--launch-npz-sha256", "ab" * 32))
    assert prov["verdict_input"] == "OK"
    t = tmp / "n"
    t.mkdir()
    i0 = sorted(draw)[0]
    out, prov, w = run(t, clean_branches(draw), draw, d, extra_row=lambda pf, k, i: {"name": "other#9"} if i == i0 else None)
    assert prov["verdict_input"] == "REFUSED" and prov["row_name_differs_from_draw_count"] == 1
    t = tmp / "u"
    t.mkdir()
    br = clean_branches(draw)
    src, sf = build(br, draw)
    ref, rel = "origin/claude/r20-0", R.rows_rel("r20", 0)
    rows = [json.loads(x) for x in src.files[(ref, rel)].decode().splitlines()]
    rows[0]["arms"]["r20b"] = {"arm": "svc:ml_r20b_s0", "error": "player error", "attempts": 1}
    src.files[(ref, rel)] = ("\n".join(map(json.dumps, rows)) + "\n").encode()
    prov = R.main(["--out", str(t / "rep"), "--W", str(W), "--draw-dir", str(d)], src=src, score_fn=sf)
    assert prov["verdict_input"] == "REFUSED" and prov["unregistered_slots"] == ["r20b"]


def test_torn_log_is_not_used(small):
    tmp, d, draw = small
    br = clean_branches(draw)
    src, sf = build(br, draw)
    ref, rel = "origin/claude/r20-0", R.rows_rel("r20", 0) + ".logs.jsonl.gz"
    src.files[(ref, rel)] = src.files[(ref, rel)][:-20]
    prov = R.main(["--out", str(tmp / "rep"), "--W", str(W), "--draw-dir", str(d)], src=src, score_fn=sf)
    assert prov["verdict_input"] == "REFUSED" and prov["replay_windows"]


def test_registered_sizes_pass_the_verdict_verify(tmp_path):
    """At the registered browser sizes (DRAW20_PARAMS: 3,500 slow + 3,250 normal): check_report returns [] and the verdict CLI in verify mode passes."""
    ns, nn = V.N_STRATUM["browser"]["slow"], V.N_STRATUM["browser"]["normal"]
    d, draw = make_draw(tmp_path, ns, nn, n_extra=2)
    out, prov, w = run(tmp_path, clean_branches(draw), draw, d)
    assert prov["verdict_input"] == "OK", prov["refusal_reasons"]
    p, wins, scores = V.load_report(out)
    assert V.check_report(p, wins, scores, "browser", V.N_STRATUM["browser"], *_launch_and_draw(p, d)) == []
    r = subprocess.run([sys.executable, str(ROOT / "realdash14" / "r20_verdict.py"), "--report", str(out), "--run", "browser", "--mode", "verify",
                        "--out", str(tmp_path / "v"), *_verdict_cli_args(p, d, tmp_path)], capture_output=True, text=True, cwd=ROOT)
    print(r.stdout[-2000:], r.stderr[-2000:])
    if "REFUSED: sealed_guard.py" in r.stdout or "REFUSED: r20_sealed_check.py" in r.stdout:
        pytest.skip("verdict CLI guards refuse in this checkout; check_report passed above")
    assert r.returncode == 0 and "VERIFY PASS" in r.stdout


def test_no_hardcoded_identities():
    t = (ROOT / "realdash14" / "r20_report.py").read_text()
    assert "srch_abm" not in t and "b92fedba" not in t and "4c6f982e" not in t

def _launch_and_draw(prov, draw_dir):
    """The verdict's mandatory launch-line shas and draw20.json (freeze review 1, verdict defect 4)."""
    import json as _j
    sh = prov["draw_files_sha256"]
    return {"draw20.json": sh["draw20.json"], "draw20_windows.npz": sh["draw20_windows.npz"]}, _j.loads((Path(draw_dir) / "draw20.json").read_text())


def _verdict_cli_args(prov, draw_dir, tmp):
    import json as _j
    launch, _ = _launch_and_draw(prov, draw_dir)
    lf = Path(tmp) / "launch_shas.json"
    lf.write_text(_j.dumps(launch))
    return ["--launch-shas", str(lf), "--draw-json", str(Path(draw_dir) / "draw20.json")]
