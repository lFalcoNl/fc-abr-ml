"""R20 Pensieve SIMULATOR arm adapter for pipeline/r14/w3/r20/conf_r20.py (the hook's contract: ROW_KEY, tree_sha256(), shard_cmd(...)).
The arm itself is the coordinator's pipeline/r14/pensieve20 (merged from claude/r20-pensieve 41da7bcd): run_pensieve.py adds the arm "pensieve" to
sim14 / screen.COMPARATORS in its own process and runs cand15/run_screen2.py exactly as the other comparator jobs (sim15, profile none_j0), with the
retrained actor pensieve_r19_actor.npz (sha256 checked by pensieve20 against pensieve_r19_meta.json). Rows: <out>/pensieve.s<K>of<N>.jsonl, and the descriptive simulator-only sensitivity arm pensieve_norepl (run-1 weights, PENSIEVE_ARM=pensieve_norepl)
in <out>/pensieve_norepl.s<K>of<N>.jsonl (same shard command, after the main arm)."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
P20 = ROOT / "pipeline" / "r14" / "pensieve20"
ROW_KEY = "pensieve"
EXTRA_KEYS = ("pensieve_norepl",)        # descriptive sensitivity arm, simulator only (run-1 weights; coordinator 2026-11-13)
FILES = ("pensieve20.py", "pensieve_torch.py", "run_pensieve.py", "comparators_pensieve.json", "pensieve_r19_actor.npz", "pensieve_r19_meta.json",
         "comparators_pensieve_norepl.json", "pensieve_r19_norepl_actor.npz", "pensieve_r19_norepl_meta.json")


def tree_sha256() -> str:
    """sha256 over (name, sha256) of the arm's files, sorted by name."""
    h = hashlib.sha256()
    for f in sorted(FILES):
        h.update(f"{f}\0{hashlib.sha256((P20 / f).read_bytes()).hexdigest()}\n".encode())
    return h.hexdigest()


def shard_cmd(w3, list_name, k, n, out_dir):
    """Shell words run after `cd <W3>` (conf_r20 joins them with spaces inside bash -c): the comparator job of cand15 with the pensieve runner."""
    w3 = Path(w3)
    m = w3 / "progF" / "lc" / "models" / "r150"
    common = ["--shard", f"{k}/{n}", "--list", f"lists/{list_name}.json", "--out", Path(out_dir).name, "--plan-k", "76", "--fc-dir", str(m),
              "--rq-map", str(m / "rq_map.json")]
    return (["cd", str(w3 / "cand15"), "&&", sys.executable, "-I", str(P20 / "run_pensieve.py"), "--variants", str(P20 / "comparators_pensieve.json"), *common,
             "&&", "PENSIEVE_ARM=pensieve_norepl", sys.executable, "-I", str(P20 / "run_pensieve.py"), "--variants",
             str(P20 / "comparators_pensieve_norepl.json"), *common])
