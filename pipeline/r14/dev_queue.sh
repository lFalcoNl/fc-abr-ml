#!/bin/sh
# R14 stage-0 development queue (PLAN.md M3). Open data only (rp9 burned week, trainsel). Sequential, resumable:
# re-running this script skips stages whose .done marker exists; each experiment is itself resumable by (arm, window).
# Runs at nice 19 on the coordinator (plays no RP13 window). Disk guard: waits while free space < 1.5 GB.
R=/home/user/fc-abr-r14/pipeline/r14
Q=$R/dev_queue
mkdir -p $Q $R/results_from_findings $R/results_comparator_hardening $R/results_ssim_bounded
log() { echo "$(date -u +%FT%TZ) $*" >> $Q/queue.log; }
diskok() { [ "$(df -Pk / | awk 'NR==2{print $4}')" -gt 1500000 ]; }
run() { # name dir cmd...
  n=$1; d=$2; shift 2
  [ -f $Q/$n.done ] && return 0
  while ! diskok; do log "$n waiting: disk below 1.5 GB"; sleep 600; done
  log "$n start"
  ( cd $d && nice -n 19 "$@" ) > $Q/$n.log 2>&1 < /dev/null
  rc=$?; log "$n exit $rc"
  [ $rc = 0 ] && touch $Q/$n.done
  return 0
}
log "queue start pid $$"
run D1_from_findings /home/user/fc-abr/abr_v2 python -B $R/exp_from_findings.py --run --stage all --workers 3
run D2_ssim_bounded /home/user/fc-abr/abr_v2 python $R/exp_ssim_bounded.py --full --go --workers 4 --n-sel 1000 --n-eval 3000
run D3_comparator_hardening /home/user/fc-abr-r14/abr_v2 python $R/exp_comparator_hardening.py --full --go --workers 4
run D3s_comparator_score /home/user/fc-abr-r14/abr_v2 python $R/exp_comparator_hardening.py --score full
run D4_tcpinfo_planner /home/user/fc-abr/abr_v2 python $R/exp_tcpinfo_planner.py --full --go --workers 3 --splits rp9
log "queue end"
