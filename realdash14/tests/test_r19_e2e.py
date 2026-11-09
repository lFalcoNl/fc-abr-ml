"""R19 kit, synthetic end-to-end (no real data, no browser, single process): ~40 windows x 6 arms (ml = R19n, ml_r15, Thr, BOLA, RMPC, Fugu) written in the exact formats r19_report.py reads
(per-slice jsonl rows with env + row_sha256, concatenated-gzip window logs with the ML candidate meta) behind a fake git source; the real analysis14 / FG.gate runs with a small B."""
import gzip, hashlib, json, sys
from pathlib import Path
import numpy as np
import pytest
try:
    import torch  # noqa: F401
except ImportError:                                         # analysis / gate never run torch; a bare environment may lack it
    from unittest import mock
    for _m in ("torch", "torch.nn", "torch.nn.functional", "torch.optim", "torch.utils", "torch.utils.data"):
        sys.modules[_m] = mock.MagicMock()
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "pipeline" / "r14"), str(ROOT / "pipeline" / "r14" / "fcabr"), str(ROOT / "pipeline" / "r14" / "w4")]
import r19_identity as ID  # noqa: E402
import r19_report as R  # noqa: E402
import fcabr.analysis as FA  # noqa: E402
from fcabr.pipeline import gate as FG  # noqa: E402

AN = FA.scorer(); NW, NS = 40, 4
ENV = {"chrome_version": "Chrome 141", "chrome_sha256": "c" * 64, "torch_version": "2.x", "torch_git": None, "torch_build_sha": "abc"}
SHIPPED = ID.TABLE                                                     # pipeline/r19/IDENTITY_R19.json: ml = R19n only
TABLE1 = ID.load()
SECOND = list(AN.SECONDARY) + list(AN.YIN_SENSITIVITY)


def table_file(tmp):
    p = tmp / "ident.json"; p.write_text(SHIPPED.read_text()); return p


def score(rng, slot, rec_eff, i):
    ml = slot.startswith("ml"); strong = slot == "ml"; eff = 1.0 if strong else (0.5 if ml else 0.0)
    reb = max(0.0, 0.03 - 0.03 * eff + rec_eff * 0.002 + rng.normal(0, 0.001))
    sc = {"primary": {"yin_qoe_bitrate": 1000 + 600 * eff + rec_eff * 50 + rng.normal(0, 20), "rebuffer_ratio": reb, "vmaf_mean": 80 + 10 * eff + rec_eff + rng.normal(0, 0.5)}, "first_rung": 2}
    for k in SECOND: sc[k] = float(rng.gamma(2.0, 0.5) + rec_eff * 0.01)
    sc.update(sc["primary"]); return sc


class FakeSrc:
    def __init__(self, files): self.files = files
    def fetch(self, b): return "tip-" + b if any(k[0] == f"origin/{b}" for k in self.files) else None
    def show(self, ref, rel): return self.files.get((ref, rel))


def build(tmp, ident=None, nw=NW, ns=NS, mutate=None, seed=5):
    """-> (FakeSrc, score_fn, draw_dir, identity_file). mutate(i, slot, entry) -> entry or None (drop the session entirely); entry = {"error"..} | {"tree"..}"""
    ident = ident or TABLE1; rng = np.random.default_rng(seed); arms = ID.arms(ident); rec_eff = {r: rng.normal() for r in range(nw)}
    files, fake = {}, {}
    for k in range(ns):
        rows, lg = [], b""
        for i in range(k, nw, ns):
            win = {"i": i, "logs": {}}; row = {"i": i, "name": f"rec{i // 2}#{i % 2}", "lane": 0, "order": arms, "arms": {}}
            for s in arms:
                cfg = ident[s] if s in ident else None
                ent = {"error": None} if False else {}
                if mutate: ent = mutate(i, s) or {}
                if ent.get("drop"): continue
                if "error" in ent: row["arms"][s] = {"arm": s, "error": ent["error"], "attempts": ent.get("attempts", 1)}; continue
                sc = score(rng, s, rec_eff[i // 2], i); sc["first_rung"] = ent.get("first_rung", 2); fake[(i, s)] = sc
                cand = {"config": (ent.get("config") or cfg["config"]), "tree_sha256": ent.get("tree") or cfg["tree_sha256"], "frozen_verified": ent.get("verified", True)} if cfg else {}
                row["arms"][s] = {"arm": s, "first_rung": ent.get("first_rung", 2)}
                win["logs"][s] = {"events": [{"type": "segment_loaded", "index": 0, "rung": 2}], "extra": {"meta": {"candidate": cand}, "requests": [1]}, "fake": [i, s]}
            rec = json.dumps({"i": i, "logs": win["logs"]}); lg += gzip.compress((rec + "\n").encode())
            row["env"] = ENV if not (mutate and mutate(i, "__env__") and mutate(i, "__env__").get("env")) else {**ENV, "chrome_sha256": "d" * 64}
            row["row_sha256"] = hashlib.sha256(rec.encode()).hexdigest(); rows.append(row)
        ref = f"origin/claude/r19-{k}"; rel = f"realdash14/runs/r19/r19_{k}.jsonl"
        files[(ref, rel)] = ("\n".join(json.dumps(r) for r in rows) + "\n").encode(); files[(ref, rel + ".logs.jsonl.gz")] = lg
    d = tmp / "draw"; d.mkdir(exist_ok=True)
    NPZ = "ab" * 32; (d / "draw19_windows.sha256").write_text(f"{NPZ}  draw19_windows.npz\n")
    (d / "draw19.json").write_text(json.dumps({"source": "synthetic", "n": nw, "npz_sha256": NPZ, "windows": [{"i": i, "stratum": "slow" if i % 2 == 0 else "normal", "month": f"2022-0{1 + i % 4}", "name": f"rec{i // 2}#{i % 2}"} for i in range(nw)]}))
    (d / "DRAW19.json").write_text(json.dumps({"months": {"2022-01": {"eligible_slow_all": 300, "eligible_normal_all": 700}, "2022-02x": {"eligible_slow_all": 9999, "eligible_normal_all": 1}}}))
    return FakeSrc(files), (lambda win, slot: json.loads(json.dumps(fake[tuple(win["logs"][slot]["fake"])]))), d


def run_report(tmp, ident=None, idfile=None, **kw):
    src, sf, d = build(tmp, ident, **kw); out = tmp / "rep"; idfile = idfile or table_file(tmp)
    prov = R.main(["--out", str(out), "--n", str(NS), "--expect", str(kw.get("nw", NW)), "--draw-dir", str(d), "--identity", str(idfile)], src=src, score_fn=sf)
    return out, prov, idfile


@pytest.fixture(scope="module")
def clean(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("clean"); out, prov, idf = run_report(tmp); return out, prov, idf, tmp


def test_identity_table_shipped_and_validated(tmp_path):
    t = ID.load(); assert list(t) == ["ml"] and t["ml"]["config"] == "r19n" and t["ml"]["tree_sha256"].startswith("4c6f982e") and t["ml"]["frozen_verified"] is True
    assert ID.arms(t) == ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"] and ID.ml_configs_env(t) == "{}"
    raw = json.loads(SHIPPED.read_text())
    for name, mut in (("r15slot", lambda d: d["slots"].update(ml_r15={"config": ID.R15_CONFIG, "tree_sha256": ID.R15_TREE, "frozen_verified": True})),
                      ("ml_is_r15", lambda d: d["slots"].update(ml={"config": ID.R15_CONFIG, "tree_sha256": ID.R15_TREE, "frozen_verified": True})),
                      ("not_verified", lambda d: d["slots"]["ml"].update(frozen_verified=False)), ("bad_hash", lambda d: d["slots"]["ml"].update(tree_sha256="xyz"))):
        d = json.loads(json.dumps(raw)); mut(d); p = tmp_path / f"{name}.json"; p.write_text(json.dumps(d))
        with pytest.raises(SystemExit): ID.load(p)


def test_identity_matches_the_frozen_package_byte_for_byte():
    pk = json.loads((ROOT / "pipeline/r19/freeze/r19n/IDENTITY_r19n.json").read_text())["slots"]["ml"]; assert json.loads(SHIPPED.read_text())["slots"]["ml"] == pk
    assert ID.check_frozen(ID.load()) == []                                           # R15 base verifies, named.tree_sha256('r19n') == table


def test_clean_report_interface_for_the_verdict(clean):
    out, prov, idf, _ = clean
    assert prov["verdict_input"] == "OK" and prov["n_expected_sessions"] == NW * 5 and prov["arms"] == ID.arms(TABLE1) and prov["natural_slow_share"] == pytest.approx(0.3)
    assert prov["identity_table_sha256"] == ID.table_sha(idf) and set(prov["draw_files_sha256"]) == {"draw19.json", "DRAW19.json", "draw19_windows.sha256", "draw19_windows.npz"}
    for k in ("report_commit", "input_hashes", "tips", "row_sha256", "env_values", "per_arm", "causes", "classes", "ml_first_rung", "replay_sessions", "dup_policy"): assert k in prov, k
    w = json.loads((out / "windows.json").read_text()); assert len(w) == NW and set(w[0]) >= {"i", "name", "recording", "slice", "source", "stratum", "month", "arms"} and w[5]["source"] == "claude/r19-1"
    assert all(set(x["arms"]) == set(ID.arms(TABLE1)) and all(a["status"] == "ok" for a in x["arms"].values()) for x in w)
    sc = [json.loads(l) for l in gzip.open(out / "scores.jsonl.gz", "rt")]; assert len(sc) == NW and set(sc[0]["arms"]) == set(ID.arms(TABLE1)) and (out / "replay_sessions.json").read_text() == "{}"


def test_refuses_missing_session(tmp_path):
    out, prov, idf = run_report(tmp_path, mutate=lambda i, s: {"drop": True} if (i, s) == (7, "fugu") else None)
    assert prov["verdict_input"] == "REFUSED" and prov["replay_sessions"] == {"7": ["fugu"]} and prov["per_arm"]["fugu"]["MISSING"] == 1


def test_refuses_identity_mismatch_and_voids_slice(tmp_path):
    out, prov, _ = run_report(tmp_path, mutate=lambda i, s: {"tree": "0" * 64} if (i, s) == (6, "ml") else None)
    assert prov["verdict_input"] == "REFUSED" and any("identity" in r for r in prov["refusal_reasons"]) and prov["void_branches"] == ["claude/r19-2"]
    assert prov["per_arm"]["ml"]["IDENTITY_FAIL"] == 1 and sorted(map(int, prov["replay_sessions"])) == list(range(2, NW, NS))          # the whole slice 2 is to be re-played


def test_ml_decider_refusal_is_identity_fail_not_arm(tmp_path):
    out, prov, _ = run_report(tmp_path, mutate=lambda i, s: {"error": "fcabr tree differs from the frozen manifest of X", "attempts": 1} if (i, s) == (5, "ml") else None)
    assert prov["verdict_input"] == "REFUSED" and "claude/r19-1" in prov["void_branches"] and prov["per_arm"]["ml"].get("ARM", 0) == 0


def test_refuses_unclassified_and_unverified_ml(tmp_path):
    out, prov, _ = run_report(tmp_path, mutate=lambda i, s: {"error": "something odd", "attempts": 1} if (i, s) == (3, "robustmpc") else None)
    assert prov["verdict_input"] == "REFUSED" and prov["unclassified"] == [[3, "robustmpc"]]
    out, prov, _ = run_report(tmp_path / "v" if (tmp_path / "v").mkdir() is None else tmp_path, mutate=lambda i, s: {"verified": False} if (i, s) == (4, "ml") else None)
    assert prov["verdict_input"] == "REFUSED" and prov["per_arm"]["ml"]["IDENTITY_FAIL"] == 1


def test_refuses_env_not_single_valued_and_first_rung(tmp_path):
    out, prov, _ = run_report(tmp_path, mutate=lambda i, s: {"env": 1} if (i, s) == (1, "__env__") else None)
    assert "Chrome/torch identity not a single value" in prov["refusal_reasons"]
    (tmp_path / "f").mkdir(); out, prov, _ = run_report(tmp_path / "f", mutate=lambda i, s: {"first_rung": 0} if s == "ml" and i % 10 == 0 else None)
    assert any("first-rung" in r for r in prov["refusal_reasons"])                 # 4 of 40 windows = 10% > 2%


def test_failure_classes_and_accounting(tmp_path):
    def mut(i, s):
        if (i, s) == (2, "ml"): return {"error": "player error: x", "attempts": 1}                       # ARM
        if (i, s) == (3, "dashjs_bola"): return {"error": "produced no result", "attempts": 3}             # persists after 3 -> still ARM unless the log proves zero requests?  (no log: error only)
        if (i, s) == (4, "fugu"): return {"error": "late start", "attempts": 3}                            # HARNESS_PERSIST
        if (i, s) == (5, "robustmpc"): return {"error": "did not start", "attempts": 2}                    # HARNESS < 3: re-play pending
        return None
    out, prov, _ = run_report(tmp_path, mutate=mut); w = {x["i"]: x for x in json.loads((out / "windows.json").read_text())}
    assert w[2]["arms"]["ml"]["status"] == "ARM" and w[3]["arms"]["dashjs_bola"]["status"] == "ARM" and w[4]["arms"]["fugu"]["status"] == "HARNESS_PERSIST" and w[5]["arms"]["robustmpc"]["status"] == "HARNESS"
    assert prov["replay_sessions"] == {"5": ["robustmpc"]} and prov["verdict_input"] == "REFUSED" and prov["causes"]["fugu"] == {"HARNESS_PERSIST:late start": 1}


def test_no_hardcoded_identities_and_shell_syntax():
    import subprocess
    for f in ("pipeline/realdash14/r19_run.sh", "realdash14/r19_report.py"):
        t = (ROOT / f).read_text(); assert "srch_abm" not in t and "b92fedba" not in t and "4c6f982e" not in t, f
    for f in ("r19_run.sh", "materialize_r19.sh"): assert subprocess.run(["sh", "-n", str(ROOT / "pipeline/realdash14" / f)]).returncode == 0
    t = (ROOT / "pipeline/realdash14/r19_run.sh").read_text()
    for needle in ("--check-frozen", "r19_identity.py --arms", "RD14_ML_CONFIGS", "draw19_windows.sha256", "--order-hash-prefix 19:", "--order-seed 19", "claude/$BR-$K", "R19_REPLAY_LIST", "RD14_BLIND=1", "--play-s $PLAYS"): assert needle in t, needle
    assert "N=${2:?slices}" in t and "--slice $K/$N" in t                                    # the slice count is a parameter


def test_harness_is_byte_identical_to_r18():
    import subprocess
    r = subprocess.run([sys.executable, "-I", str(ROOT / "realdash14/r19_harness_check.py")], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0 and "HARNESS IDENTICAL" in r.stdout, r.stdout + r.stderr


def test_order_seed_and_prefix_reproduce_the_run_script():
    import play14                                                                              # the same permutation play14 draws for --order-hash-prefix 19: --id-offset 0
    o = play14.hash_order(ID.arms(TABLE1), 123, "19:")
    assert sorted(o) == sorted(ID.arms(TABLE1)) and o == play14.hash_order(ID.arms(TABLE1), 123, "19:") and o != play14.hash_order(ID.arms(TABLE1), 123, "18:")


def test_r19R_branch_rows_are_read_as_r19_K_of_that_slice_only(tmp_path):
    """DECISIONS 2026-11-09 14:30: claude/r19R-K carries r19_K.jsonl (+logs); another slice's file on that branch is ignored; the verified-pair rule still applies."""
    src, sf, d = build(tmp_path); files = {}
    for (ref, rel), v in src.files.items(): files[(ref.replace("claude/r19-", "claude/r19R-"), rel)] = v
    for k in range(NS):                                   # decoy: a foreign slice's file on every r19R branch (must not be read) and no r19R_K file
        other = (k + 1) % NS; files[(f"origin/claude/r19R-{k}", f"realdash14/runs/r19/r19_{other}.jsonl")] = b"not json\n"
    rsrc = FakeSrc(files); out = tmp_path / "rep"
    prov = R.main(["--out", str(out), "--n", str(NS), "--expect", str(NW), "--draw-dir", str(d), "--identity", str(table_file(tmp_path))], src=rsrc, score_fn=sf)
    assert prov["verdict_input"] == "OK" and prov["row_sha256"]["unmatched_logs_ignored"] == 0 and (out / "replay_sessions.json").read_text() == "{}"
    files2 = {kk: (v[:-20] if kk[1].endswith(".logs.jsonl.gz") and kk[0].endswith("-0") else v) for kk, v in files.items()}   # torn log of slice 0: unverified pair -> MISSING, not used
    out2 = tmp_path / "rep2"; prov2 = R.main(["--out", str(out2), "--n", str(NS), "--expect", str(NW), "--draw-dir", str(d), "--identity", str(table_file(tmp_path))], src=FakeSrc(files2), score_fn=sf)
    assert prov2["verdict_input"] == "REFUSED"
