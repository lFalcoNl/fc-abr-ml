"""PIPELINE_SPEED A2 (coordinator 20:10Z, main 55cd1f06): puffer6.load with each split's arrays read ONCE per process (puffer6.load decompresses the whole npz for
every window).  Identical Trace objects (checked: p6cache_check in the LEDGER entry); installed at import, before any ProcessPoolExecutor fork, so bank workers inherit it.
Used by lc_shard.py and lc_train.py (forecast8._bank_part / capacity6 training call puffer6.load inside the same process)."""
import numpy as np


def install():
    """R15-0: the extended train6 file (train6 + train15x, 135000 windows) is large; puffer6.load re-reads cap/rtt from the npz for EVERY window.
    Same function with the split's arrays read once per process (identical Trace objects); forked bank workers inherit it."""
    import puffer6
    if getattr(puffer6.load, "_cached", False):
        return
    f0, memo = puffer6.load, {}

    def load(split, positions=None):
        if split not in puffer6.OPEN and not puffer6.SEALED_OK:
            return f0(split, positions)
        from abr.data.traces import Trace, TraceSample
        if split not in memo:
            z = np.load(puffer6.CACHE / f"windows6_{split}.npz")
            memo[split] = (z["names"], z["cap"], z["rtt"])
        nm, cap, rtt = memo[split]
        idx = list(positions) if positions is not None else range(len(nm))
        return [Trace(name=str(nm[i]), seed=0, samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0,
                                                                          packet_loss=0.0, cross_traffic=0.0) for b, r in zip(cap[i], rtt[i]))) for i in idx]
    load._cached = True
    puffer6.load = load



install()
