#!/bin/sh
# Machine 0 of RP10 after a container restart (operational only): point origin back at lFalcoNl/fc-abr-ml (a restart
# resets it to the session's source repository), check Chromium, mahimahi and the rp user, log the restart, and start
# the keeper and the look poller if they are not running.
#
#     sh pipeline/rp10_m0_restore.sh            # from the repository root
R=$(cd "$(dirname "$0")/.." && pwd)
cd "$R" || exit 1
git remote set-url origin https://github.com/lFalcoNl/fc-abr-ml.git
C=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
echo "85918a9937192b78da8edb51c38a7af4920ac6bd9ba19939ecb0bb724d5a1a95  $C" | sha256sum -c --quiet - || { echo "Chromium differs: run rp10_machine_setup.sh"; exit 1; }
command -v mm-delay > /dev/null && id rp > /dev/null 2>&1 || { echo "mahimahi or the rp user missing: run rp10_machine_setup.sh"; exit 1; }
rows=$(wc -l < pipeline/p11_runs/sealed_rp10/rows.jsonl 2>/dev/null || echo 0)
if ! ps -eo args | grep -q "[r]p10_machine_keeper"; then
  echo "$(date -u +%FT%TZ) container restart stopped the keeper and look poller at $rows rows; origin set back to lFalcoNl/fc-abr-ml; Chromium sha256, mahimahi and the rp user checked; keeper and poller restarted" >> pipeline/p11_runs/rp10_ops/m0/interruptions.log
  setsid nohup sh pipeline/rp10_machine_keeper.sh 0 > /dev/null 2>&1 < /dev/null &
fi
ps -eo args | grep -q "[r]p10_look_poller" || setsid nohup sh pipeline/rp10_look_poller.sh > /dev/null 2>&1 < /dev/null &
sleep 2
echo "rows $rows; keeper/poller: $(ps -eo args | grep -cE '[r]p10_machine_keeper|[r]p10_look_poller')"
