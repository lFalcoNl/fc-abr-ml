#!/bin/bash
# Local equivalent of .github/workflows/real10.yml "Run the requested stage(s)": reads
# real10_jobs/job.json and runs each stage in order, writing real10_stage.log. Used while GitHub
# Actions is unavailable; outputs land in evidence/real10/ exactly as in CI, then are committed by hand.
cd "$(dirname "$0")"
PY=../.venv-ml/bin/python
$PY - > real10_steps.txt <<'PY'
import json
j = json.load(open('real10_jobs/job.json'))
for s in j.get('stages', [j]):
    print(s.get('script', 'scripts_real10.py'), s['stage'], s.get('arg', ''))
PY
: > real10_stage.log
while read -r SCRIPT STAGE ARG; do
  echo "=== $SCRIPT $STAGE $ARG $(date '+%F %T')" | tee -a real10_stage.log
  OMP_NUM_THREADS=1 PYTHONPATH=src $PY $SCRIPT $STAGE $ARG < /dev/null 2>&1 | grep -v "O21 has no scores" | tee -a real10_stage.log
  echo "=== exit ${PIPESTATUS[0]} $(date '+%F %T')" | tee -a real10_stage.log
done < real10_steps.txt
echo "ALL STAGES DONE $(date '+%F %T')" >> real10_stage.log
