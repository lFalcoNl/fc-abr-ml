cd /tmp/claude-0/kit931
export PYTHONDONTWRITEBYTECODE=1
IDT=realdash14/lists/A8_IDENTITY_51de5ef0.json
EARLY=/tmp/claude-0/calib_final/browser.scored.jsonl
D=/tmp/claude-0/sv
{ echo "HEAD=$(git rev-parse HEAD)"; echo "== 1 primary report"; python3 realdash14/screen_report.py --set primary --out $D/DIR1 --identity-table $IDT; echo "rc=$?"; } > $D/console_1_primary_report.log 2>&1
{ echo "HEAD=$(git rev-parse HEAD)"; echo "== 2 secondary report"; python3 realdash14/screen_report.py --set secondary --out $D/DIR2 --identity-table $IDT --earlier-r15 $EARLY; echo "rc=$?"; } > $D/console_2_secondary_report.log 2>&1
{ echo "HEAD=$(git rev-parse HEAD)"; python3 realdash14/sim_prepare.py --profile final --out $D/sim_final.json; echo "rc=$?"; python3 realdash14/sim_prepare.py --profile none --out $D/sim_none.json; echo "rc=$?"; } > $D/console_3_sim.log 2>&1
{ echo "HEAD=$(git rev-parse HEAD)"; python3 realdash14/screen_verdict.py $D/DIR1 $D/DIR2 --sim $D/sim_final.json --earlier-r15 $EARLY --desc c1b,c4 --out $D/verdict.json; echo "rc=$?"; } > $D/console_4_verdict.log 2>&1
echo done > $D/ALL_DONE
