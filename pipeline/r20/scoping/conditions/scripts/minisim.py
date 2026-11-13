"""Mini trace simulator for ladder experiments: the fcabr controller (R19n or its base) on fcabr's own dash.js player model
(fcabr.player_model.PlayerModel) driven by the TRUE capacity trace of an R19 window. NOT sim15: no TCP slow start / first-download model,
no dash.js rule ports. Comparator 'thr' is a PROXY of dash.js ThroughputRule (mean of the last 4 goodputs x 0.9, highest rung whose mean
bitrate fits; fastSwitch on), not the port used in R19.
  python3 -I minisim.py LADDER_DIR IDS_FILE OUT_JSONL [--arms r19n,thr] [--seed 2] [--cfg-patch JSON]
The media tables are injected without editing fcabr: fcabr.controller.load_media / SwitchTable are replaced in this process only.
--cfg-patch: JSON of {"objective": {...}, "planner": {...}, "player": {...}} fields replaced in the controller config (ladder-aware variants)."""
import sys, json, argparse, hashlib
sys.dont_write_bytecode = True
from dataclasses import replace
from pathlib import Path
import numpy as np
FC = "/home/user/desc_work/cand/pipeline/r14/fcabr"
sys.path.insert(0, FC)
import torch; torch.set_num_threads(1)
import fcabr.controller as C
import fcabr.media as M
from fcabr.abandon import Fetch
from fcabr.planner import SwitchTable
from fcabr.player_model import PlayerModel, ModelState, NO_LOCK
from fcabr.state import Download, Observation
from fcabr.ttp import CapacityPath, deliver
from fcabr.batch_search import BatchSearch

ap = argparse.ArgumentParser(); ap.add_argument("ladder"); ap.add_argument("ids"); ap.add_argument("out")
ap.add_argument("--arms", default="r19n,thr"); ap.add_argument("--seed", type=int, default=2); ap.add_argument("--cfg-patch", default="")
ap.add_argument("--npz", default="/home/user/desc_work/kit/pipeline/r19/draw/draw19_windows.npz")
a = ap.parse_args()
LD = Path(a.ladder)
raw = (LD / "media.json").read_bytes(); d = json.loads(raw); n = len(d["ladder_kbps"])
media = M.Media(float(d["segment_s"]), tuple(tuple(int(b) * 8 / 1000.0 for b in d["sizes_bytes"][str(r)]) for r in range(n)),
                tuple(tuple(float(x) for x in d["per_segment"][str(r)]) for r in range(n)), hashlib.sha256(raw).hexdigest())
C.load_media = lambda *x, **k: media
C.SwitchTable = lambda path: SwitchTable(LD / "ssim_table.json")
from fcabr.variants.named import build_named
NOM = [float(x) for x in d["ladder_kbps"]]; MEANBR = [sum(r) / (len(r) * media.segment_s) for r in media.sizes_kbit]
z = np.load(a.npz, allow_pickle=True)
ids = [int(x) for x in Path(a.ids).read_text().replace(",", " ").split()]
K = 76

LAST = [0.0, 1.0]
def never(path, t0, rung, sizes, rtt_s, seg_s, buf, playing):
    end, _, capped = deliver(path, t0, sizes[rung], rtt_s)
    LAST[:] = [sizes[rung], max(1e-3, end - t0)]
    return Fetch(rung, end - t0, end - t0, False, 0.0, capped)

def patch(ctl):
    if not a.cfg_patch: return
    p = json.loads(a.cfg_patch); cfg = ctl.cfg
    for sec, kv in p.items():
        cfg = replace(cfg, **{sec: replace(getattr(cfg, sec), **kv)})
    ctl.cfg = cfg
    ctl.objective = C.build_objective(cfg.objective)
    ctl.batch = BatchSearch(ctl.media, cfg.player, cfg.planner, cfg.objective, ctl.switch_table)

ctl = None
def session(i, arm):
    global ctl
    cap = [max(1.0, float(x)) for x in z["cap"][i]]; rtt = float(np.median(z["rtt"][i]))
    path = CapacityPath(tuple(cap), rtt)
    if arm != "thr":
        if ctl is None:
            ctl = build_named(a.seed, arm); patch(ctl)
        ctl.reset(); pcfg = ctl.cfg.player; first = ctl.first_rung()
    else:
        pcfg = base_player; first = base_player.first_rung
    pm = PlayerModel(path, media, pcfg, never)
    s = ModelState(0.0, 0.0, False, first, -1, 0, NO_LOCK, 0.0, tuple([-1] * K), tuple([-1] * K))
    stall = startup = total = redo = 0.0; gps = []; rung = first; fs = True; stalls = 0
    for k in range(K):
        s, st = pm.advance(s, rung, fs)
        stall += st.stall_s; startup += st.startup_s; total += st.total_kbit; redo += st.redo_kbit; stalls += st.stall_s > 1e-6
        size, dl = LAST  # the new segment's own request (size, request -> end of delivery), as the controller observes it
        gp = size / dl
        gps.append(gp)
        if k + 1 >= K: break
        if arm == "thr":
            est = 0.9 * float(np.mean(gps[-4:])); rung = max([r for r in range(n) if MEANBR[r] <= est] or [0]); fs = True
        else:
            rung = ctl.decide(Observation(k + 1, s.buf, s.playing, s.last, Download(size, dl, rtt, gp))); fs = ctl.last_fast_switch
    fin = list(s.final); q = [NOM[r] for r in fin]
    sw = sum(abs(b - a_) for a_, b in zip(q, q[1:]))
    yin = (sum(q) - sw - 3000.0 * stall - 3000.0 * startup) / K
    vm = [media.vmaf[r][j % media.n_encoded] for j, r in enumerate(fin)]
    return {"i": i, "arm": arm, "yin_qoe": yin, "mean_nominal_kbps": float(np.mean(q)), "vmaf_mean": float(np.mean(vm)), "stall_s": stall, "stalls": int(stalls),
            "startup_s": startup, "switches": int(sum(x != y for x, y in zip(fin, fin[1:]))), "top_share": float(np.mean([r == n - 1 for r in fin])),
            "ge6000_share": float(np.mean([NOM[r] >= 6000 for r in fin])), "total_mbit": total / 1000, "redo_mbit": redo / 1000,
            "t_top_seg": next((j for j, r in enumerate(fin) if r == n - 1), None), "final": fin, "median_cap_kbps": float(np.median(cap[:160]))}

from fcabr.config import load_config, CONFIGS
base_player = load_config(CONFIGS / "srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch.json").player
with open(a.out, "w") as fh:
    for arm in a.arms.split(","):
        ctl = None
        for i in ids:
            fh.write(json.dumps(session(i, arm)) + "\n"); fh.flush()
