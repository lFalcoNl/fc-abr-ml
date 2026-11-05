"""R14 X1 N4: R15-0's sharded forecaster recipe (W3 progF/lc/lc_shard.py, unchanged, imported) with the 8 N4 inputs (x1/n4feat.py) in every bank
rollout and forecaster call.  Positions = R15-0's r150 (lists/subsets_r15.json), outputs under x1/n4/{bank,models}/r150n4*.  Same rng, seeds,
shards, bank_max, epochs as R15-0: the only difference is the 36-input feature vector.
  python3 -I n4_shard.py bank r150n4 r1|r2 K N   |   python3 -I n4_shard.py train r150n4 SEED r1|final      (cwd: fable abr_v2, as lc_shard)"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LC = HERE.parents[1] / "w3" / "progF" / "lc"
sys.path[:0] = [str(LC), str(HERE.parent)]
import lc_shard as LS  # noqa: E402
import n4feat  # noqa: E402

n4feat.install_bank()                     # bank: fetch recorder + per-rollout reset + 36-input features6; train: harmless
_pos0 = LS.positions


def _positions(tag, rnd, conf):
    h, LS.HERE = LS.HERE, LC                                      # the position lists live in W3's lc/lists
    try:
        return _pos0("r150" if tag == "r150n4" else tag, rnd, conf)
    finally:
        LS.HERE = h


LS.positions = _positions
LS.HERE, LS.BANK = HERE, HERE / "bank"

if __name__ == "__main__":
    assert sys.argv[2] == "r150n4"
    if sys.argv[1] == "bank":
        LS.bank(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
    else:
        LS.train(sys.argv[2], sys.argv[3], sys.argv[4])
