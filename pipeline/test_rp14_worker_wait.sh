#!/bin/sh
# test_rp14_worker_wait.sh - dry run of the worker wait command of RP14_WORKER.md against a fake log (no sleep of 60 s:
# the command's `sleep 60` and the 600 s heartbeat limit are shortened by sed; everything else runs as written).
#     sh pipeline/test_rp14_worker_wait.sh
here=$(cd "$(dirname "$0")" && pwd)
doc=$here/RP14_WORKER.md
d=$(mktemp -d); K=7
mkdir -p "$d/pipeline/p14_runs/rp14_ops/m$K"; cd "$d" || exit 1
L=pipeline/p14_runs/rp14_ops/m$K/interruptions.log; H=pipeline/p14_runs/rp14_ops/m$K/heartbeat
cmd=$(awk '/WAIT-BEGIN/{f=1;next} /WAIT-END/{f=0} f && !/^```/' "$doc" | sed "s/mK/m$K/g; s/sleep 60/sleep 1/; s/-gt 600/-gt 5/")
[ -n "$cmd" ] || { echo "FAIL: wait command not found in RP14_WORKER.md"; exit 1; }
fail=0
check() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1: got '$2' expected '$3'"; fail=$((fail + 1)); fi; }
touch_hb() { date -u +%FT%TZ > "$H"; }

# 1. an OLD finished line before the wait starts must be ignored; a new one afterwards ends it
printf '2026-11-04T00:00:00Z machine 7 finished its windows at 120 rows\n2026-11-04T00:01:00Z machine 7 gate shard (re)started at 0 rows (restart 1: x)\n' > "$L"
touch_hb
( while :; do touch_hb; sleep 1; done ) & hbp=$!
sh -c "$cmd" > "$d/out1" 2>&1 & w=$!
sleep 3
check "old 'finished' line is not seen; the wait still runs" "$(kill -0 "$w" 2> /dev/null && echo running || echo ended)" running
printf '2026-11-04T01:00:00Z machine 7 restart refused: x\n' >> "$L"
for i in 1 2 3 4 5 6 7 8; do kill -0 "$w" 2> /dev/null || break; sleep 1; done
check "a new 'restart refused' line ends the wait" "$(kill -0 "$w" 2> /dev/null && echo running || echo ended)" ended
check "it prints the last line" "$(grep -c 'restart refused: x' "$d/out1")" 1
# 2. a new 'finished' line
sh -c "$cmd" > "$d/out2" 2>&1 & w=$!
sleep 2; printf '2026-11-04T02:00:00Z machine 7 finished its windows at 120 rows\n' >> "$L"
for i in 1 2 3 4 5 6 7 8; do kill -0 "$w" 2> /dev/null || break; sleep 1; done
check "a new 'finished' line ends the wait" "$(grep -c 'finished its windows' "$d/out2")" 1
kill "$hbp" 2> /dev/null; wait "$hbp" 2> /dev/null
# 3. a dead keeper: the heartbeat stops
touch -d '1 minute ago' "$H"
sh -c "$cmd" > "$d/out3" 2>&1 & w=$!
for i in 1 2 3 4 5 6 7 8 9 10; do kill -0 "$w" 2> /dev/null || break; sleep 1; done
check "a stale heartbeat ends the wait with KEEPER DEAD" "$(grep -c 'KEEPER DEAD' "$d/out3")" 1
check "KEEPER DEAD also prints the last log line" "$(grep -c 'finished its windows' "$d/out3")" 1
# 4. no heartbeat file at all: counted from the start of the wait
rm -f "$H"
sh -c "$cmd" > "$d/out4" 2>&1 & w=$!
for i in 1 2 3 4 5 6 7 8 9 10; do kill -0 "$w" 2> /dev/null || break; sleep 1; done
check "a missing heartbeat ends the wait after the limit" "$(grep -c 'KEEPER DEAD' "$d/out4")" 1
# 4b. T4: the pre-LAUNCH wait (RP14_WORKER.md section 2) against a local bare origin; `sleep 120` shortened to 1 s
lcmd=$(awk '/LAUNCH-POLL-BEGIN/{f=1;next} /LAUNCH-POLL-END/{f=0} f && !/^```/' "$doc" | sed "s/sleep 120/sleep 1/")
[ -n "$lcmd" ] || { echo "FAIL: LAUNCH wait command not found in RP14_WORKER.md"; fail=$((fail + 1)); }
git init -q --bare "$d/origin.git" 2> /dev/null; git clone -q "$d/origin.git" "$d/seed" 2> /dev/null
( cd "$d/seed" && git config user.name t && git config user.email t@t && git checkout -q -b main 2> /dev/null && echo a > a.txt && git add a.txt && git commit -q -m one && git push -q origin main 2> /dev/null )
git clone -q -b main "$d/origin.git" "$d/wk" 2> /dev/null
( cd "$d/wk" && sh -c "$lcmd" > "$d/outl" 2>&1 ) & w=$!
sleep 3
check "T4: the LAUNCH wait keeps waiting while the LAUNCH file is absent" "$(kill -0 "$w" 2> /dev/null && echo running || echo ended)" running
( cd "$d/seed" && mkdir -p pipeline/p14_runs/rp14_ops && printf 'LAUNCH aaaaaaa WEEKCACHE %s\n\nLAUNCH bbbbbbb WEEKCACHE cccc\n' dddd > pipeline/p14_runs/rp14_ops/LAUNCH \
  && git add -f pipeline/p14_runs/rp14_ops/LAUNCH && git commit -q -m launch && git push -q origin main 2> /dev/null )
for i in 1 2 3 4 5 6 7 8; do kill -0 "$w" 2> /dev/null || break; sleep 1; done
check "T4: the LAUNCH file ends the wait" "$(kill -0 "$w" 2> /dev/null && echo running || echo ended)" ended
check "T4: it prints the LAST non-empty line" "$(cat "$d/outl")" "LAUNCH bbbbbbb WEEKCACHE cccc"
# 5. the document gives the model pin and the stop rule
check "model pin stated" "$(grep -c 'claude-haiku-5-5' "$doc")" 1
check "workers never commit is stated in the Never section and the setup section" "$(grep -c 'not yours to commit' "$doc")" 2
rm -rf "$d"
if [ "$fail" -eq 0 ]; then echo "worker wait test OK"; exit 0; fi
echo "worker wait test FAILED: $fail"; exit 1
