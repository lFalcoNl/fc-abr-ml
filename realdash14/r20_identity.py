#!/usr/bin/env python3
"""R20 smoke/pilot arm identity table (pipeline/r20/IDENTITY_R20P.json): slots exactly {ml, r20b}. ml must be R19n (config r19n, tree 4c6f982e);
r20b is the R20b overlay. Each slot's frozen BASE must verify (fcabr.frozen.verify) and named.tree_sha256(config) must equal the table.
    python3 -I realdash14/r20_identity.py --arms | --primary-config | --ml-configs | --check-frozen | --show"""
import argparse, hashlib, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
TABLE = ROOT / "pipeline" / "r20" / "IDENTITY_R20P.json"
R19N = ("r19n", "4c6f982ecdcc8a99330939899b80acb277128995a89a6f8f9666ae1e4b026a93")
SLOTS = ("ml", "r20b")


def load(path=None):
    slots = json.loads(Path(path or TABLE).read_text())["slots"]
    if set(slots) != set(SLOTS):
        raise SystemExit(f"IDENTITY_R20P: slots must be exactly {SLOTS}, got {sorted(slots)}")
    if (slots["ml"]["config"], slots["ml"]["tree_sha256"]) != R19N:
        raise SystemExit("IDENTITY_R20P: slot ml must be R19n (config r19n, tree 4c6f982e...)")
    return slots


def check_frozen(ident):
    sys.path.insert(0, str(ROOT / "pipeline" / "r14" / "fcabr"))
    from fcabr.frozen import verify
    from fcabr.variants import named
    bad = []
    for s in SLOTS:
        n = ident[s]["config"]; r = named.resolve(n); base = n if r is None else r[0].load_variant(r[1]).base
        v = verify(base); h = named.tree_sha256(n)
        if v: bad.append(f"{s}: frozen base {base[:40]} does not verify {v[:3]}")
        if h != ident[s]["tree_sha256"]: bad.append(f"{s}: tree_sha256 {h[:12]} != table {ident[s]['tree_sha256'][:12]}")
    return bad


def main():
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True)
    for f in ("arms", "ml-configs", "primary-config", "check-frozen", "show"): g.add_argument("--" + f, action="store_true")
    a = ap.parse_args(); ident = load()
    if a.arms: print(",".join(SLOTS))
    elif a.primary_config: print(ident["ml"]["config"])
    elif a.ml_configs: print(json.dumps({"r20b": ident["r20b"]["config"]}, sort_keys=True))
    elif a.show: print(json.dumps({"table_sha256": hashlib.sha256(TABLE.read_bytes()).hexdigest(), "slots": ident}, indent=1))
    else:
        bad = check_frozen(ident)
        if bad: print("FROZEN/TREE MISMATCH", *bad, sep="\n  "); sys.exit(1)
        print("FROZEN OK", {s: ident[s]["tree_sha256"][:12] for s in SLOTS}, "table", hashlib.sha256(TABLE.read_bytes()).hexdigest()[:12])


if __name__ == "__main__":
    main()
