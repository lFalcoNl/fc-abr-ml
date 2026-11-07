#!/usr/bin/env python3
"""R18 arm identity table (pipeline/r18/IDENTITY_R18.json): the ONLY place the ML identities live. r18_run.sh, r18_report.py and r18_verdict.py read it; nothing is hard-coded elsewhere.
Slots: `ml` (R18c, required) and `ml_r15` (frozen R15, optional: present iff R18c != R15). Each slot = {config, tree_sha256, frozen_verified: true}.
    python realdash14/r18_identity.py --arms | --ml-configs | --primary-config | --check-frozen | --show     (shell interface of r18_run.sh)"""
import argparse, hashlib, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
TABLE = ROOT / "pipeline" / "r18" / "IDENTITY_R18.json"
R15_CONFIG = "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch"
R15_TREE = "b92fedbae67c7104e1af5d9d061db5de11461ef9659fff5360b2a16de9b2adb1"
COMPARATORS = ["dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]
SLOTS = ("ml", "ml_r15")


def load(path=None):
    """-> {slot: {"config", "tree_sha256", "frozen_verified"}} (validated). Refuses on unknown slots, a missing `ml`, malformed hashes, frozen_verified != true, ml_r15 != the frozen R15, or ml_r15 present while ml IS R15."""
    p = Path(path) if path else TABLE
    try: slots = json.loads(p.read_text())["slots"]
    except (OSError, ValueError, KeyError) as e: raise SystemExit(f"IDENTITY table {p} unreadable: {e}")
    if "ml" not in slots or set(slots) - set(SLOTS): raise SystemExit(f"IDENTITY table: slots must be `ml` (+ optional `ml_r15`), got {sorted(slots)}")
    out = {}
    for s, e in slots.items():
        if not (isinstance(e.get("config"), str) and e["config"] and re.fullmatch(r"[0-9a-f]{64}", str(e.get("tree_sha256", ""))) and e.get("frozen_verified") is True):
            raise SystemExit(f"IDENTITY table: slot {s} needs config, a 64-hex tree_sha256 and frozen_verified=true")
        out[s] = {"config": e["config"], "tree_sha256": e["tree_sha256"], "frozen_verified": True}
    if "ml_r15" in out and (out["ml_r15"]["config"], out["ml_r15"]["tree_sha256"]) != (R15_CONFIG, R15_TREE): raise SystemExit("IDENTITY table: slot ml_r15 must be the frozen R15 (config + tree b92fedba...)")
    if "ml_r15" in out and (out["ml"]["config"], out["ml"]["tree_sha256"]) == (R15_CONFIG, R15_TREE): raise SystemExit("IDENTITY table: R18c == R15, so slot ml_r15 must be removed (5 arms)")
    return out


def table_sha(path=None): return hashlib.sha256(Path(path or TABLE).read_bytes()).hexdigest()
def ml_slots(ident): return [s for s in SLOTS if s in ident]
def arms(ident): return ml_slots(ident) + COMPARATORS
def expected_tuple(ident, slot): return (ident[slot]["config"], ident[slot]["tree_sha256"], True)
def ml_configs_env(ident): return json.dumps({s[3:]: ident[s]["config"] for s in ml_slots(ident) if s != "ml"}, sort_keys=True)     # label = slot minus "ml_" (RD14_ML_CONFIGS)


def check_frozen(ident):
    """Frozen base of every configured ML slot verifies (fcabr.frozen.verify) and named.tree_sha256 equals the table. -> list of problems (empty = OK)."""
    sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "fcabr"))
    from fcabr.frozen import verify
    from fcabr.variants import named
    bad = []
    for s in ml_slots(ident):
        n = ident[s]["config"]; r = named.resolve(n); base = n if r is None else r[0].load_variant(r[1]).base
        v = verify(base); h = named.tree_sha256(n)
        if v: bad.append(f"{s}: frozen base {base[:40]} does not verify {v[:3]}")
        if h != ident[s]["tree_sha256"]: bad.append(f"{s}: tree_sha256 {h[:12]} != table {ident[s]['tree_sha256'][:12]}")
    return bad


def main():
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True)
    for f in ("arms", "ml-configs", "primary-config", "check-frozen", "show"): g.add_argument("--" + f, action="store_true")
    ap.add_argument("--file", default=None); a = ap.parse_args(); ident = load(a.file)
    if a.arms: print(",".join(arms(ident)))
    elif a.ml_configs: print(ml_configs_env(ident))
    elif a.primary_config: print(ident["ml"]["config"])
    elif a.show: print(json.dumps({"table_sha256": table_sha(a.file), "slots": ident, "arms": arms(ident)}, indent=1))
    else:
        bad = check_frozen(ident)
        if bad: print("FROZEN/TREE MISMATCH", *bad, sep="\n  "); sys.exit(1)
        print("FROZEN OK", {s: ident[s]["tree_sha256"][:12] for s in ml_slots(ident)}, "table", table_sha(a.file)[:12])


if __name__ == "__main__":
    main()
