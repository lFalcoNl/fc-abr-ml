#!/usr/bin/env python3
"""R20 confirmatory arm identity table (pipeline/r20/IDENTITY_R20.json). Slots exactly ARMS7 (7 arms since pilot 3: R20b dropped, DECISIONS
2026-11-13) or, in the development pilots' tables, ARMS7 + the candidate slot r20. ml must be R19n (config r19n, tree 4c6f982e); r15 must be
frozen R15 (tree b92fedba); r20, when present, is the candidate overlay. Every ML slot's frozen BASE must verify (fcabr.frozen.verify) and
named.tree_sha256(config) must equal the table. A slot with "status": "pending" (pensieve until its branch is merged) makes --arms refuse unless
--allow-pending is given (local tests only); --check-frozen also checks a non-pending pensieve slot's adapter sha256.
    python3 -I realdash14/r20_kit_identity.py --arms [--allow-pending] | --primary-config | --ml-configs | --check-frozen | --pending | --show"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLE = ROOT / "pipeline" / "r20" / "IDENTITY_R20.json"
ARMS7 = ("ml", "r15", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu", "pensieve")
KINDS = {"ml": "ml", "r20": "ml", "r15": "ml", "dashjs_throughput": "native", "dashjs_bola": "native", "robustmpc": "released", "fugu": "released",
         "pensieve": "pensieve"}


def arms_of(slots) -> tuple:
    """The arm order of a table: ml, [r20 if the table has a candidate slot], r15, the comparators, pensieve."""
    return ("ml", "r20", *ARMS7[1:]) if "r20" in slots else ARMS7


def ml_of(slots) -> tuple:
    return ("ml", "r20", "r15") if "r20" in slots else ("ml", "r15")
R19N = ("r19n", "4c6f982ecdcc8a99330939899b80acb277128995a89a6f8f9666ae1e4b026a93")
R15 = ("srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch", "b92fedbae67c7104e1af5d9d061db5de11461ef9659fff5360b2a16de9b2adb1")


def load(path=None):
    slots = json.loads(Path(path or TABLE).read_text())["slots"]
    if tuple(sorted(slots)) != tuple(sorted(arms_of(slots))):
        raise SystemExit(f"IDENTITY_R20: slots must be exactly {ARMS7} (+ r20 in a pilot table), got {sorted(slots)}")
    if (slots["ml"]["config"], slots["ml"]["tree_sha256"]) != R19N:
        raise SystemExit("IDENTITY_R20: slot ml must be R19n (config r19n, tree 4c6f982e...)")
    if (slots["r15"]["config"], slots["r15"]["tree_sha256"]) != R15:
        raise SystemExit("IDENTITY_R20: slot r15 must be frozen R15 (tree b92fedba...)")
    if "r20" in slots and slots["r20"]["config"] in (R19N[0], R15[0]):
        raise SystemExit("IDENTITY_R20: slot r20 must be a new candidate, not R19n or R15")
    kinds = {s: slots[s]["kind"] for s in arms_of(slots)}
    assert kinds == {s: KINDS[s] for s in arms_of(slots)}, kinds
    return slots


def pending(ident):
    return [s for s in arms_of(ident) if ident[s].get("status") == "pending"]


def check_frozen(ident):
    sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "fcabr"))
    from fcabr.frozen import verify
    from fcabr.variants import named
    bad = []
    for s in ml_of(ident):
        n = ident[s]["config"]
        r = named.resolve(n)
        base = n if r is None else r[0].load_variant(r[1]).base
        v = verify(base)
        h = named.tree_sha256(n) if r is not None else __import__("fcabr.frozen", fromlist=["manifest"]).manifest(n)["tree_sha256"]
        if v:
            bad.append(f"{s}: frozen base {base[:40]} does not verify {v[:3]}")
        if h != ident[s]["tree_sha256"]:
            bad.append(f"{s}: tree_sha256 {h[:12]} != table {ident[s]['tree_sha256'][:12]}")
    p = ident["pensieve"]
    if p.get("status") != "pending":
        for k in ("adapter", "model", "meta"):
            if k not in p and k != "adapter":
                continue
            f = ROOT / p[k]
            if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest() != p.get(f"{k}_sha256"):
                bad.append(f"pensieve: {k} {p[k]} absent or sha256 != table")
        if "meta" in p and (ROOT / p["meta"]).is_file() and json.loads((ROOT / p["meta"]).read_text()).get("actor_npz_sha256") != p.get("model_sha256"):
            bad.append("pensieve: meta actor_npz_sha256 != table model_sha256")
    return bad


def candidate_overlay(ident):
    """Report provenance field `candidate_overlay` (prereg V3 1.1): slot, config, overlay file (repo path) and its sha256, family module sha256, tree hash."""
    sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "fcabr"))
    from fcabr.variants import named
    if "r20" not in ident:
        return None                                    # 7-arm kit: no candidate overlay (report provenance candidate_overlay = null)
    n = ident["r20"]["config"]
    r = named.resolve(n)
    if r is None:
        raise SystemExit(f"IDENTITY_R20: r20 config {n} is not an overlay variant")
    mod, path = r
    path = Path(path).resolve()
    return {"slot": "r20", "name": n, "label": ident["r20"]["name"], "config": n, "overlay_file": path.relative_to(ROOT).as_posix(),
            "overlay_sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "module_file": Path(mod.__file__).resolve().relative_to(ROOT).as_posix(),
            "module_sha256": hashlib.sha256(Path(mod.__file__).read_bytes()).hexdigest(), "tree_sha256": named.tree_sha256(n)}


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    for f in ("arms", "ml-configs", "primary-config", "check-frozen", "pending", "show", "candidate-overlay"):
        g.add_argument("--" + f, action="store_true")
    ap.add_argument("--allow-pending", action="store_true", help="local tests only: leave pending arms out of --arms instead of refusing")
    a = ap.parse_args()
    ident = load()
    if a.arms:
        pend = pending(ident)
        if pend and not a.allow_pending:
            print(f"IDENTITY_R20: arms pending {pend}: the kit is not final", file=sys.stderr)
            sys.exit(2)
        print(",".join(s for s in arms_of(ident) if s not in pend))
    elif a.primary_config:
        print(ident["ml"]["config"])
    elif a.ml_configs:
        print(json.dumps({s: ident[s]["config"] for s in ml_of(ident) if s != "ml"}, sort_keys=True))
    elif a.candidate_overlay:
        c = candidate_overlay(ident)
        if c is not None and c["tree_sha256"] != ident["r20"]["tree_sha256"]:
            raise SystemExit("IDENTITY_R20: r20 tree_sha256 differs from the table")
        print(json.dumps(c, sort_keys=True))
    elif a.pending:
        print(",".join(pending(ident)))
    elif a.show:
        print(json.dumps({"table_sha256": hashlib.sha256(TABLE.read_bytes()).hexdigest(), "slots": ident}, indent=1))
    else:
        bad = check_frozen(ident)
        if bad:
            print("FROZEN/TREE MISMATCH", *bad, sep="\n  ")
            sys.exit(1)
        print("FROZEN OK", {s: ident[s]["tree_sha256"][:12] for s in ml_of(ident)}, "pending", pending(ident), "table", hashlib.sha256(TABLE.read_bytes()).hexdigest()[:12])


if __name__ == "__main__":
    main()
