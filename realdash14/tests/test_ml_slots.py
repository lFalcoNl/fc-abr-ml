"""R17 per-slot ML configs: ml_<label>_s<k> resolves RD14_ML_CONFIGS[label]; ml_s<k> keeps RD14_FCABR_CONFIG; unknown labels fail; arm names; identity hash per slot (synthetic, no browser)."""
import json, os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "realdash14"), str(ROOT / "realplayer13"), str(ROOT / "abr_v2" / "src"), str(ROOT / "pipeline"), str(ROOT / "pipeline" / "r14")]
os.environ["RD14_ML"] = "fcabr"
BASE = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
os.environ["RD14_FCABR_CONFIG"] = BASE
os.environ["RD14_ML_CONFIGS"] = json.dumps({"c1a": BASE + "_bm0.3", "c2a": BASE + "_bro0.0188"})
import decider14 as D  # noqa: E402
import play14  # noqa: E402


def test_policy_names_and_configs():
    assert D.fcabr_config_for("ml_s3") == (BASE, 3)
    assert D.fcabr_config_for("ml_c1a_s4") == (BASE + "_bm0.3", 4)
    assert D.ML_POLICY.match("ml_f1_s0") and not D.ML_POLICY.match("mlx_s0") and not D.ML_POLICY.match("fugu")


def test_unknown_label_is_an_error():
    import pytest
    with pytest.raises(RuntimeError): D.fcabr_config_for("ml_zzz_s0")


def test_sessions_carry_their_own_identity():
    sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "fcabr"))
    from fcabr.variants import named
    for pol, cfg in (("ml_s0", BASE), ("ml_c1a_s1", BASE + "_bm0.3"), ("ml_c2a_s2", BASE + "_bro0.0188")):
        ds = D.make_session(pol, "sid")
        assert ds.meta["config"] == cfg and ds.meta["tree_sha256"] == named.tree_sha256(cfg) and ds.meta["frozen_verified"] is True


def test_arm_names():
    assert play14.arm_name("ml", 7) == "svc:ml_s2" and play14.arm_name("ml_c1a", 7) == "svc:ml_c1a_s2" and play14.arm_name("dashjs_throughput", 1) == "dashjs_throughput"
