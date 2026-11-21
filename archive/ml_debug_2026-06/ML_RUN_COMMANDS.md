# ML Run Commands
Generated: 2026-06-07

## Quick validation (run yourself before long tests)

```bash
# 1. QoE formula sanity test (should print OK)
node scripts/validate_qoe_sanity.js

# 2. Frontend model contract check
node scripts/validate_frontend_model_contract.js

# 3. Python QoE syntax check
.venv-ml/bin/python3 -m py_compile ml/shared/qoe.py && echo SYNTAX OK

# 4. abrController syntax check
node --check frontend/public/js/player/abrController.js && echo SYNTAX OK
```

---

## STEPS 1+2 — Combined smoke test (≈12 min, run manually)

**Run history:**
- Run 1: FAILED — RTT threshold raise (260→320ms) caused 1 stall on home_evening. Reverted.
- Run 2: FAILED — train_tunnel 71s stall unchanged.
- 120-archive deep-dive: found the REAL root cause of all 22–71s stalls (23/40 Advanced
  runs). The buffer was being FLUSHED 8→0 in one tick by `hls.currentLevel`/`hls.nextLevel`
  during downgrades, then `stopLoad/startLoad` thrashing prevented recovery. Fixed by:
  (a) guarding currentLevel flush on `buffer < 3.0`, (b) guarding nextLevel flush the same
  way (use non-flushing nextLoadLevel otherwise), (c) a 3500ms abort-reload cooldown.
- Run 3: PENDING — should confirm home_evening 0 stalls AND that hard-trace stalls
  dropped from 40–71s to single digits (let buffer drain naturally + load floor behind it).

Tests all 3 algorithms on home_evening (regression check) AND train_tunnel (early-collapse check) in one shot.

```bash
DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=ewma_throughput,hybrid_buffer_throughput,advanced_full \
NETWORK_PROFILES=home_evening_mild_congestion,train_tunnel_fades \
TRACE_SEEDS=7 MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 \
./scripts/run_research_from_zero.sh 2>&1 | tee /tmp/smoke_combined.log
```

**What to send back:**
```bash
python3 -c "
import json, os
checks = [
    ('advanced_full',             'home_evening_mild_congestion', 7),
    ('hybrid_buffer_throughput',  'home_evening_mild_congestion', 7),
    ('ewma_throughput',           'home_evening_mild_congestion', 7),
    ('advanced_full',             'train_tunnel_fades',           7),
    ('hybrid_buffer_throughput',  'train_tunnel_fades',           7),
    ('ewma_throughput',           'train_tunnel_fades',           7),
]
for algo, trace, seed in checks:
    p = f'backend/final_results/R1_{algo}_{trace}_seed{seed}.json'
    if not os.path.exists(p):
        print(f'{algo} / {trace}: MISSING'); continue
    d = json.load(open(p)); s = d['summary']
    qoe   = s.get('qoe_0_100_v8_standard', s.get('mean_qoe', '?'))
    stall = s.get('total_stalls', '?')
    ss    = s.get('total_stall_duration_s', 0)
    br    = s.get('mean_delivered_bitrate', 0)
    p707  = s.get('percent_time_at_707', 0)
    print(f'{algo:<34} {trace:<34} qoe={qoe}, stalls={stall}, stall_s={ss:.1f}, br={br:.0f}, p707={p707:.0f}%')
"
```

**Success criteria:**
- home_evening / advanced: stalls=0 (was 1 after bad RTT fix; revert should restore 0)
- home_evening / advanced: qoe > 25
- train_tunnel  / advanced: stall_s < 30s (was 71s; early-collapse should cut it meaningfully)
- All rows: hls_fatal_errors=0, hls_abr_overrides=0

---

## STEP 3 — Dataset rebuild (≈10-30 min depending on machine)

Rebuilds the training dataset under the new v8.1 QoE formulas. Run AFTER both smoke tests pass.

```bash
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
GENERATE_TEACHERS=1 .venv-ml/bin/python3 ml/dataset_builder.py 2>&1 | tee /tmp/dataset_build.log
```

NOTE: `dataset_builder.py` and `train_models.py` now `os.chdir` to their own
directory, so they work whether invoked from project root (`ml/dataset_builder.py`)
or from inside `ml/`. Previously they only worked from inside `ml/`.

**What to send back:**
- Final lines of log (total samples, stall distribution, action balance)
- `ls -la ml/abr_dataset.npz` (file size should be > 50 MB)
- `cat ml/normalization.json | python3 -c "import json,sys; d=json.load(sys.stdin); print('qoe_version:', d['qoe_objective_version'])"`

**Success criteria:** `qoe_objective_version` = `qoe_0_100_v8_standard`
(the source schema was bumped from v7 → v8_standard; the rebuild propagates it).

---

## STEP 4 — Model retrain (≈20-60 min depending on machine)

Retrains the LSTM with the v8.1 QoE incentives.

```bash
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
.venv-ml/bin/python3 ml/train_models.py 2>&1 | tee /tmp/training.log
```

**What to send back:**
- Final 20 lines of training log (epoch, loss, validation QoE)
- `ls -la ml/advanced_lstm.onnx` (should be recent timestamp)
- `ls -la frontend/public/models/v1/advanced_lstm.onnx`

---

## STEP 5 — ONNX export and model deploy

If `train_models.py` does not auto-export, run:

```bash
.venv-ml/bin/python3 ml/export_onnx.py 2>&1 | tail -20
# Then copy to frontend:
cp ml/advanced_lstm.onnx frontend/public/models/v1/advanced_lstm.onnx
cp ml/normalization.json frontend/public/models/v1/normalization.json
```

**Verify contract:**
```bash
node scripts/validate_frontend_model_contract.js
```

IMPORTANT: This validator currently FAILS with
"Browser model QoE objective does not match source schema" because the source
schema is now v8_standard but the deployed model is still v7. That is the
intended stale-model signal. It will PASS again only after the rebuild +
retrain + deploy above re-tags the deployed artifacts to v8_standard.

---

## STEP 6 — Full benchmark (≈45-90 min)

Full 10-trace × 4-seed benchmark with all 3 algorithms.

```bash
DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
ALGORITHMS=ewma_throughput,hybrid_buffer_throughput,advanced_full \
NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
TRACE_SEEDS=7,42,123,999 MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 \
./scripts/run_research_from_zero.sh 2>&1 | tee /tmp/full_benchmark.log
```

---

## STEP 7 — Evaluate full benchmark results

After Step 6 completes, run the fair comparison analysis:

```bash
node -e "
const qoe = require('./backend/experiments/qoe');
const fs = require('fs');
const TRACES = {
    'stable_wifi_easy':'easy','office_wifi_easy':'easy',
    'home_evening_mild_congestion':'medium','fake_recovery_mobile':'medium','lte_5g_handover':'medium',
    'train_tunnel_fades':'hard','stadium_congestion_collapse':'hard',
    'docsis_bufferbloat_upload':'hard','competing_video_call':'hard','starlink_jitter_dropouts':'hard'
};
const SEEDS=[7,42,123,999];
const DIR='backend/final_results';
function getQ(path) {
    if(!fs.existsSync(path)) return null;
    const d=JSON.parse(fs.readFileSync(path,'utf8'));
    const records=d.results||[];
    if(!records.length) return null;
    const enhanced=records.map(r=>({...r,qoe:qoe.computeQoE(r)}));
    const s=d.summary||{};
    const totals={totalStalls:s.total_stalls||0,stallDuration:s.total_stall_duration_s||0,totalSwitches:s.total_switches||s.bitrate_switch_count||0,totalFatalErrors:s.hls_fatal_errors||0,durationSec:s.duration_sec||120};
    return qoe.computePublicationQoE(enhanced,totals).qoe_0_100_v8_standard;
}
const byD={easy:{a:[],c:[]},medium:{a:[],c:[]},hard:{a:[],c:[]}};
console.log('trace,diff,seed,adv,hyb,ewm,bestCls,win');
for(const[t,d] of Object.entries(TRACES)){for(const s of SEEDS){
    const av=getQ(\`\${DIR}/R1_advanced_full_\${t}_seed\${s}.json\`);
    const hv=getQ(\`\${DIR}/R1_hybrid_buffer_throughput_\${t}_seed\${s}.json\`);
    const ev=getQ(\`\${DIR}/R1_ewma_throughput_\${t}_seed\${s}.json\`);
    if(av===null) continue;
    const bc=Math.max(hv||0,ev||0);
    console.log(\`\${t},\${d},\${s},\${av?.toFixed(2)},\${hv?.toFixed(2)||'?'},\${ev?.toFixed(2)||'?'},\${bc.toFixed(2)},\${av>bc?'WIN':av===bc?'TIE':'LOSE'}\`);
    if(d in byD){byD[d].a.push(av);byD[d].c.push(bc);}
}}
console.log('\nDiff,AdvAvg,ClsAvg,Pct,Wins');
for(const d of['easy','medium','hard']){
    const {a,c}=byD[d];if(!a.length)continue;
    const aa=a.reduce((s,x)=>s+x,0)/a.length,cc=c.reduce((s,x)=>s+x,0)/c.length;
    const pct=cc>0?((aa-cc)/cc*100).toFixed(1):'N/A';
    const w=a.filter((x,i)=>x>c[i]).length;
    console.log(\`\${d},\${aa.toFixed(2)},\${cc.toFixed(2)},\${pct}%,\${w}/\${a.length}\`);
}
"
```

---

## STEP 8 — Post-benchmark validation

```bash
# Classic-only gates check (ensures classic algos don't use ML features)
node scripts/check_classic_only_gates.js backend/final_results

# QoE sanity
node scripts/validate_qoe_sanity.js

# Publication evidence check
node scripts/validate_publication_evidence.js
```

---

## Docker startup (if daemon is down)

```bash
open -a Docker
# Wait ~10s then test:
docker info | head -5
```

---

## Notes

- SKIP_BUILD=1 uses the prebuilt Docker image (saves time, tests current frontend code)
- GENERATE_TEACHERS=0 skips teacher trajectory generation (not needed for eval)
- If Docker image is stale (after frontend code changes), remove SKIP_BUILD=1
- The classic results (backend/classic_7_42_123_v7/) were generated BEFORE the v8.1 QoE fix. The new full benchmark run (Step 6) will generate fresh classic results under v8.1 QoE automatically.
