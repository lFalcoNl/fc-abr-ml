#!/bin/sh
# keeper_r14.sh - keep machine K's part of the R14 browser test (PREREG_R14) running. Operational only; it reads and
# writes no data and changes no locked file. Successor of rp13_machine_keeper.sh with these differences:
#   - build allowance: while the drawn week is not built (no $WEEK file yet) the stall limit is 3 hours (BUILD_MIN=180),
#     because the first week build takes about an hour; RP10's 45-minute rule once killed the first build;
#   - stall rule: 45 minutes (STALL_MIN=45) without a new row, counted from the moment the week APPEARS (the timer is
#     reset at that moment), because a window takes about 25 minutes on a lane;
#   - restarts are counted without progress: 30 consecutive restarts that added no row end the keeper (a restart that
#     was followed by a new row resets the count);
#   - stale-profile cleanup: every CLEAN_EVERY ticks the browser profiles / work directories in $TMP (rp_profile_*,
#     rp_*) that are older than CLEAN_MIN=180 minutes (no file inside touched since) and not used by a live Chromium
#     are removed (a lane creates one per window and a crash leaves it behind; /tmp filled up in RP10);
#   - a heartbeat file ($OPS/heartbeat, one line, rewritten every tick; LOCAL and untracked: the gate copies a snapshot to
#     $OPS/committed/heartbeat under its git lock when it commits a shard, phase B review M4) so that a coordinator can tell
#     a live keeper from a dead container without a model turn;
#   - before every (re)start (phase B review H1, replacing the HEAD == LAUNCH equality that refused every restart after a
#     pull): HEAD must CONTAIN the LAUNCH commit (git merge-base --is-ancestor) and `lock_r14.py check` must print
#     R14.lock OK (a changed locked file is what it catches); a missing R14.lock (before the freeze) is a refusal;
#   - POSIX sh, no process-table greps (a /proc scan instead), quoted expansions: written to be shellcheck-clean
#     (shellcheck itself was not available when this file was written: not verified with it; `sh -n` and `dash -n` pass).
#
#     sh keeper_r14.sh K                run the keeper for machine K (detached: setsid nohup sh ... &)
#     sh keeper_r14.sh check            post-restart quick check: Chromium sha256, mm-link, the rp user (exit 1 if wrong)
#     sh keeper_r14.sh cleanup          one cleanup of stale browser profiles, then exit
#     sh keeper_r14.sh install-cache [SHA256]   T4: copy the committed week cache (pipeline/p14/week_cache/, built once by the
#                                       coordinator's `gate_r14.py build-cache`) to datasets/puffer/ and verify it against the
#                                       committed sha256 record (and against SHA256, the hash of the LAUNCH message, if given).
#                                       Workers never build the week; the gate and every (re)start check it again.
#     sh keeper_r14.sh --self-test      dry test of the functions with a fake log directory; touches nothing real
#
# Every setting below can be overridden from the environment (that is how --self-test points it at fake paths).

find_repo() {   # the nearest ancestor of this script that holds pipeline/lock_r13.py
  fr_d=$(cd "$(dirname "$0")" 2> /dev/null && pwd)
  while [ -n "$fr_d" ] && [ "$fr_d" != / ]; do
    if [ -f "$fr_d/pipeline/lock_r13.py" ]; then echo "$fr_d"; return 0; fi
    fr_d=$(dirname "$fr_d")
  done
  return 1
}
: "${KEEPER_REPO:=$(find_repo)}"
R=$KEEPER_REPO
: "${GATE_PY:=gate_r14.py}"                                   # the R14 gate (pipeline/gate_r14.py), same CLI as gate_r13.py
: "${KILL_PY:=$R/pipeline/rp14_kill.py}"                      # stops every R14 process (rp14_kill.py)
: "${OPS_ROOT:=$R/pipeline/p14_runs/rp14_ops}"
: "${ROWS:=$R/pipeline/p14_runs/sealed_rp14/rows.jsonl}"
: "${WEEK:=$R/datasets/puffer/windows6_rp14.npz}"
: "${LOOKS:=$R/pipeline/TEST_LOOKS.jsonl}"
: "${FINAL:="\"prereg\": \"PREREG_R14\", \"event\": \"result\", \"kind\": \"rp14\", \"final\": true"}"
: "${TMP:=${TMPDIR:-/tmp}}"
: "${SOCK_GLOB:=rp14_decider*.sock}"   # decider sockets of realplayer14/harness.py (`/tmp/rp14_decider{n}.sock`; self-test 8 checks it)
: "${LANES:=8}"
: "${TICK_S:=120}"           # seconds between checks
: "${STALL_MIN:=45}"         # no new row for this long (counted from when the week appears) -> restart
: "${BUILD_MIN:=180}"        # ... while the week is still being built
: "${CLEAN_MIN:=180}"        # browser profiles older than this are removed
: "${CLEAN_EVERY:=10}"       # cleanup every this many ticks (20 minutes)
: "${FETCH_EVERY:=10}"       # git fetch every this many ticks
: "${MAX_NOPROGRESS:=30}"    # consecutive restarts without a new row before the keeper gives up
: "${DRY:=0}"                # 1: log what would be done, start and kill nothing
: "${CHROME:=/opt/pw-browsers/chromium-1194/chrome-linux/chrome}"
: "${CHROME_SHA:=85918a9937192b78da8edb51c38a7af4920ac6bd9ba19939ecb0bb724d5a1a95}"   # rp10_m0_restore.sh, rp9_machine_setup.sh:40
: "${MIN_FREE_GB:=10}"        # refuse to (re)start below this much free space on $TMP (7.4 of the operations audit)
: "${PREFLIGHT:=1}"          # 0: skip the pre-start checks (self-test only)
: "${MM_BIN:=mm-link}"
: "${RP_USER:=rp}"
: "${CACHE_SRC:=$R/pipeline/p14/week_cache}"                  # T4: the committed week cache and its sha256sum-format record
: "${CACHE_DST:=$(dirname "$WEEK")}"                          # where the gate reads it (datasets/puffer)
: "${CACHE_CHECK:=1}"        # 0: skip the week-cache check (self-test only)
# LOCK_CHECK_CMD (self-test only): stands in for `python3 pipeline/lock_r14.py check`; it must print R14.lock OK as its last line

# --------------------------------------------------------------------------------------------------- primitives
utc() { date -u +%FT%TZ; }
now_s() { date +%s; }

# true if some process command line contains the fixed string $1 (this shell and its subshells never match: their
# command line is the keeper's own). No `ps | grep`, no pgrep -f.
proc_matches() {
  for pd in /proc/[0-9]*; do
    [ "${pd#/proc/}" = "$$" ] && continue
    pc=$(tr '\0' ' ' < "$pd/cmdline" 2> /dev/null) || continue
    case $pc in *"$1"*) return 0 ;; esac
  done
  return 1
}

# script_procs NAME [NEXT] : how many processes run the script NAME, i.e. an interpreter (sh, dash, bash, python*) whose
# argument has the basename NAME (and, with NEXT, is followed by the argument NEXT). A /proc scan on the argument vector,
# not a substring match of the whole command line (L11: a tool's `bash -c "... gate_r14.py shard ..."` that merely carries
# the text is not a running shard). This shell never matches itself.
script_procs() {
  sp_n=0
  for pd in /proc/[0-9]*; do
    [ "${pd#/proc/}" = "$$" ] && continue
    [ -r "$pd/cmdline" ] || continue
    if tr '\0' '\n' < "$pd/cmdline" 2> /dev/null | awk -v n="$1" -v nx="${2:-}" '
        NR == 1 { b = $0; sub(/.*\//, "", b); if (b !~ /^(sh|dash|bash|python3?|python3\.[0-9]+)$/) exit 1; next }
        { b = $0; sub(/.*\//, "", b)
          if (want) { if ($0 == nx) { found = 1; exit } want = 0 }
          if (b == n) { if (nx == "") { found = 1; exit } want = 1 } }
        END { exit found ? 0 : 1 }'; then sp_n=$((sp_n + 1)); fi
  done
  echo "$sp_n"
}
# true if a shard process (`<interpreter> .../gate_r14.py ... shard ...`) of this host runs
shard_running() { [ "$(script_procs "$GATE_PY" shard)" -gt 0 ]; }

# git_lock_file : the gate's lock (gate_r14.py git_lock: <git dir>/r14_git.lock); git_fetch takes it (M4: a fetch outside the
# lock could collide with the gate's own pull on a ref lock)
git_lock_file() { echo "$(git -C "$R" rev-parse --absolute-git-dir 2> /dev/null || echo "$R/.git")/r14_git.lock"; }
git_fetch() { ( flock 9; git -C "$R" fetch -q origin "$BRANCH" ) 2> /dev/null 9> "$(git_lock_file)"; }

rows() { if [ -f "$ROWS" ]; then wc -l < "$ROWS" | tr -d ' '; else echo 0; fi; }

# true once the one final analysis is recorded in the local or the pushed TEST_LOOKS.jsonl
final_recorded() {
  if [ -f "$LOOKS" ] && grep -q -F -e "$FINAL" "$LOOKS"; then return 0; fi
  [ -n "$BRANCH" ] || return 1
  git -C "$R" show "origin/$BRANCH:pipeline/TEST_LOOKS.jsonl" 2> /dev/null | grep -q -F -e "$FINAL"
}

last_exit() { grep "^=== exit" "$LOG" 2> /dev/null | tail -n 1; }

# true if the newest shard run in $LOG (after its last "=== start") reports a lane process that exited
lane_failed() {
  [ -f "$LOG" ] || return 1
  awk '/^=== start/{b=""} {b=b $0 "\n"} END{printf "%s", b}' "$LOG" | grep -q "lane process exited"
}

# lane_class : " (<class> slot <S>)" from the LAST line of $OPS/lane_failures.log, which the harness writes per failed
# attempt as `<UTC> lane L window i attempt a slot S class C` (realplayer14, operations-5); empty if there is none, so
# the committed interruptions.log tells a browser stall from a decider crash from a mahimahi fault.
lane_class() {
  [ -f "$OPS/lane_failures.log" ] || return 0
  lc_line=$(tail -n 1 "$OPS/lane_failures.log" 2> /dev/null)
  lc_slot=$(printf '%s\n' "$lc_line" | sed -n 's/.* slot \([^ ]*\).*/\1/p')
  lc_cls=$(printf '%s\n' "$lc_line" | sed -n 's/.* class \(.*\)$/\1/p')
  [ -n "$lc_cls" ] && [ -n "$lc_slot" ] && printf ' (%s slot %s)' "$lc_cls" "$lc_slot"
  return 0
}

log_ops() { echo "$(utc) $*" >> "$OPS/interruptions.log"; }

# ------------------------------------------------------------------------------------------------- stall decision
# decide RUNNING NOW LAST_T BUILT : prints why the shard must be (re)started, or FINISHED, or nothing.
#   RUNNING 1/0; NOW and LAST_T in epoch seconds (LAST_T = last new row, or the moment the week appeared, or the start);
#   BUILT 1 once $WEEK exists. Uses lane_failed and last_exit for the not-running cases.
decide() {
  d_running=$1; d_now=$2; d_last=$3; d_built=$4
  if [ "$d_running" != 1 ]; then
    if [ "$(last_exit)" = "=== exit 0" ]; then echo FINISHED; return 0; fi
    # gate_r14.py exit 4: "gate changed after pull; restart required" (restart at once, not a failure); exit 5: the
    # gate refused because a shard is still running here ("wait": nothing to restart)
    if [ "$(last_exit)" = "=== exit 4" ]; then echo GATE_CHANGED; return 0; fi
    if [ "$(last_exit)" = "=== exit 5" ]; then echo WAIT; return 0; fi
    echo "shard not running ($(last_exit))"
    return 0
  fi
  if lane_failed; then echo "lane failure$(lane_class)"; return 0; fi
  d_limit=$((STALL_MIN * 60))
  [ "$d_built" = 1 ] || d_limit=$((BUILD_MIN * 60))
  if [ $((d_now - d_last)) -gt "$d_limit" ]; then echo "no new window for $((d_limit / 60)) min"; fi
  return 0
}

# ---------------------------------------------------------------------------------------------- profile cleanup
# cleanup_profiles : remove browser profile / work directories in $TMP that nothing has touched for CLEAN_MIN minutes
# and that no live process uses; prints the number removed.
cleanup_profiles() {
  c_removed=0
  [ -d "$TMP" ] || { echo 0; return 0; }
  c_list=$(find "$TMP" -maxdepth 1 -type d -name 'rp_*' -mmin "+$CLEAN_MIN" 2> /dev/null)
  while IFS= read -r c_dir; do
    [ -n "$c_dir" ] || continue
    [ -z "$(find "$c_dir" -mmin "-$CLEAN_MIN" -print -quit 2> /dev/null)" ] || continue    # a file inside is recent
    proc_matches "user-data-dir=$c_dir" && continue                                      # a live Chromium uses it
    if [ "$DRY" = 1 ]; then echo "$(utc) dry: would remove $c_dir" >> "${OPS:-$TMP}/dry.log"; else rm -rf "$c_dir"; fi
    c_removed=$((c_removed + 1))
  done << EOF
$c_list
EOF
  echo "$c_removed"
}

clean_and_log() {
  cl_n=$(cleanup_profiles)
  if [ "$cl_n" -gt 0 ]; then
    echo "$(utc) removed $cl_n browser profile dirs older than $CLEAN_MIN min; disk: $(df -h "$TMP" 2> /dev/null | tail -n 1 | awk '{print $4" free, "$5" used"}')" >> "$OPS/cleanup.log"
  fi
}

# ---------------------------------------------------------------------------------------- post-restart quick check
# quick_check : sha256 of the pinned Chromium path (the one binary the harness stages and hashes; a missing file refuses,
# no other chrome is accepted), mm-link, rp user. Run it after a container restart BEFORE restarting a keeper
# (a platform step once altered Chromium; the harness would then play on a different browser).
quick_check() {
  if [ ! -f "$CHROME" ]; then echo "Chromium missing: $CHROME - run the machine setup"; return 1; fi
  q_sha=$(sha256sum "$CHROME" | awk '{print $1}')
  if [ "$q_sha" != "$CHROME_SHA" ]; then
    echo "Chromium differs (sha256 $q_sha, expected $CHROME_SHA): run the machine setup (it restores the pinned build)"
    return 1
  fi
  command -v "$MM_BIN" > /dev/null 2>&1 || { echo "$MM_BIN missing: run the machine setup"; return 1; }
  id "$RP_USER" > /dev/null 2>&1 || { echo "user $RP_USER missing: run the machine setup"; return 1; }
  echo "quick check OK: Chromium sha256, $MM_BIN, user $RP_USER"
}

free_kb() { df -Pk "$TMP" 2> /dev/null | awk 'NR==2{print $4}'; }

# preflight : checks before every (re)start: the pinned Chromium, mm-link, the rp user, 10 GB free (after a cleanup).
# A container restart can reset all three and the platform once altered Chromium; playing on a different binary is a
# protocol deviation, so the keeper refuses instead of starting.
preflight() {
  [ "$PREFLIGHT" = 1 ] || return 0
  pf_msg=$(quick_check) || { echo "$pf_msg"; return 1; }
  pf_free=$(free_kb)
  if [ "${pf_free:-0}" -lt $((MIN_FREE_GB * 1048576)) ]; then
    clean_and_log
    pf_free=$(free_kb)
    if [ "${pf_free:-0}" -lt $((MIN_FREE_GB * 1048576)) ]; then echo "only $((${pf_free:-0} / 1024)) MB free on $TMP (< $MIN_FREE_GB GB)"; return 1; fi
  fi
  return 0
}

# ------------------------------------------------------------------------------------------------ start / one tick
# launch_expected : the LAUNCH commit this machine must run (D12): the LAST line of $OPS_ROOT/LAUNCH ("<sha>" or "LAUNCH <sha>";
# a committed amendment that moved LAUNCH appends a new line; the launch checklist COMMITS this file once, before the workers
# exist, so every clone has it), else $LAUNCH from the environment; empty = none recorded.
launch_expected() {
  le_f=$OPS_ROOT/LAUNCH
  if [ -s "$le_f" ]; then
    grep -v '^[[:space:]]*$' "$le_f" | tail -n 1 | sed 's/^[[:space:]]*LAUNCH[[:space:]]*//' | awk '{print $1}'
  else
    echo "${LAUNCH:-}"
  fi
}
head_sha() { git -C "$R" rev-parse --short HEAD 2> /dev/null; }

# lock_check : `python3 pipeline/lock_r14.py check` must print R14.lock OK (the lock covers every runtime file, so a changed
# locked file is caught here). R14.lock does not exist before the freeze: that is a refusal with its own message.
lock_check() {
  if [ -n "${LOCK_CHECK_CMD:-}" ]; then
    lk_out=$($LOCK_CHECK_CMD 2>&1); lk_rc=$?
  else
    [ -f "$R/pipeline/R14.lock" ] || { echo "R14.lock is missing (the lock is written at the freeze): refusing to play without it"; return 1; }
    lk_out=$(cd "$R" && python3 pipeline/lock_r14.py check 2>&1); lk_rc=$?
  fi
  lk_last=$(printf '%s\n' "$lk_out" | tail -n 1)
  if [ "$lk_rc" -ne 0 ] || [ "$lk_last" != "R14.lock OK" ]; then
    echo "lock_r14 check failed: $(printf '%s' "$lk_last" | cut -c1-200)"
    return 1
  fi
  return 0
}

# cache_check : the installed week cache (CACHE_DST/windows6_rp14.{npz,json}) must match the committed sha256 record
# (CACHE_SRC/windows6_rp14.sha256, `sha256sum` format). Missing record or files, or a different hash: refusal. T4: the player
# never builds the week, so a (re)start without the verified cache would fail in the gate anyway; this says why in the ops log.
cache_check() {
  [ "$CACHE_CHECK" = 1 ] || return 0
  cc_rec=$CACHE_SRC/windows6_rp14.sha256
  [ -f "$cc_rec" ] || { echo "week cache record is missing ($cc_rec): the coordinator has not committed the cache; refusing to play"; return 1; }
  cc_out=$(cd "$CACHE_DST" 2> /dev/null && sha256sum -c --quiet "$cc_rec" 2>&1) || {
    echo "week cache differs or is not installed in $CACHE_DST: $(printf '%s' "$cc_out" | head -n 1 | cut -c1-160) (run: sh pipeline/keeper_r14.sh install-cache)"
    return 1
  }
  return 0
}

# install_cache [SHA256] : verify the committed cache against its record (and the npz hash against SHA256 when given), copy
# both files to CACHE_DST (temp name, then rename), verify the copies. Prints "week cache OK sha256 <npz hash>".
install_cache() {
  ic_rec=$CACHE_SRC/windows6_rp14.sha256
  [ -f "$ic_rec" ] || { echo "week cache record is missing ($ic_rec): git pull (the coordinator commits the cache before LAUNCH)"; return 1; }
  ic_want=$(awk '$2 == "windows6_rp14.npz" {print $1}' "$ic_rec")
  if [ -n "${1:-}" ] && [ "$1" != "$ic_want" ]; then
    echo "committed week cache sha256 $ic_want differs from the LAUNCH message's $1: refusing"
    return 1
  fi
  ic_out=$(cd "$CACHE_SRC" && sha256sum -c --quiet "$ic_rec" 2>&1) || { echo "committed week cache differs from its record: $(printf '%s' "$ic_out" | head -n 1 | cut -c1-160)"; return 1; }
  mkdir -p "$CACHE_DST"
  for ic_f in windows6_rp14.npz windows6_rp14.json; do
    cp "$CACHE_SRC/$ic_f" "$CACHE_DST/$ic_f.part" && mv -f "$CACHE_DST/$ic_f.part" "$CACHE_DST/$ic_f" || { echo "cannot install $ic_f into $CACHE_DST"; return 1; }
  done
  cache_check || return 1
  echo "week cache OK sha256 $ic_want"
}

# launch_check : refuse (exit 1, message) unless (a) HEAD CONTAINS the LAUNCH commit (a shard commit, a pull or a push after
# LAUNCH is fine; a prefix of 7 or 12 characters both work) and (b) the lock check passes. H1 of the phase B review: the old
# test HEAD == LAUNCH refused every restart after the first pull or push.
launch_check() {
  lc_want=$(launch_expected)
  if [ -n "$lc_want" ]; then
    if ! git -C "$R" cat-file -e "${lc_want}^{commit}" 2> /dev/null; then
      echo "LAUNCH $lc_want is not a commit of this clone (git pull first)"
      return 1
    fi
    if ! git -C "$R" merge-base --is-ancestor "$lc_want" HEAD 2> /dev/null; then
      echo "HEAD does not contain LAUNCH (HEAD $(head_sha), LAUNCH $lc_want)"
      return 1
    fi
  fi
  lock_check && cache_check
}

start_shard() {
  st_why=$1
  if ! st_msg=$(launch_check); then
    log_ops "machine $K restart refused: $st_msg"
    return 1
  fi
  if ! st_msg=$(preflight); then
    log_ops "machine $K restart refused: $st_msg"
    return 1
  fi
  log_ops "machine $K gate shard (re)started at $(rows) rows ($st_why)"
  echo "=== start $(utc) ($st_why)" >> "$LOG"
  if [ "$DRY" = 1 ]; then echo "$(utc) dry: would stop R14 processes and start $GATE_PY shard --machine $K" >> "$OPS/dry.log"; else
    python3 "$KILL_PY" > /dev/null 2>&1
    sysctl -w net.ipv4.ip_forward=1 > /dev/null
    rm -f "$TMP"/$SOCK_GLOB
    setsid nohup sh -c "cd '$R/abr_v2' && python ../pipeline/$GATE_PY shard --machine $K --lanes $LANES; echo \"=== exit \$?\"" \
      >> "$LOG" 2>&1 < /dev/null &
  fi
  last_rows=$(rows)
  last_t=$(now_s)
  start_rows=$last_rows
}

# tick : one pass of the loop. Sets $verdict to continue / finished / final / gave_up / refused (the loop exits on the
# others; refused = the pre-start checks failed, a human must fix the machine).
tick() {
  verdict=continue
  tick_no=$((tick_no + 1))
  printf '%s rows=%s built=%s restarts_without_progress=%s\n' "$(utc)" "$(rows)" "$built" "$noprog" > "$OPS/heartbeat"
  [ $((tick_no % FETCH_EVERY)) -eq 0 ] && [ -n "$BRANCH" ] && git_fetch
  [ $((tick_no % CLEAN_EVERY)) -eq 0 ] && clean_and_log
  if final_recorded; then
    [ "$DRY" = 1 ] || python3 "$KILL_PY" > /dev/null 2>&1
    log_ops "machine $K stopped: the RP14 analysis is recorded"
    verdict=final
    return 0
  fi
  t_rows=$(rows)
  if [ "$t_rows" != "$last_rows" ]; then last_rows=$t_rows; last_t=$(now_s); fi
  if [ "$t_rows" -gt "$start_rows" ]; then noprog=0; fi
  if [ "$built" = 0 ] && [ -f "$WEEK" ]; then built=1; last_t=$(now_s); fi          # the 45 minutes count from here
  if shard_running; then t_run=1; else t_run=0; fi
  t_why=$(decide "$t_run" "$(now_s)" "$last_t" "$built")
  case $t_why in
    ""|WAIT) ;;
    GATE_CHANGED)
      # a pull brought a new gate/claim14/from_findings14: restart at once; this is no failed restart (noprog unchanged)
      log_ops "machine $K: gate changed after pull; restarting the shard at once"
      start_shard "gate changed after pull" || verdict=refused ;;
    FINISHED)
      log_ops "machine $K finished its windows at $(rows) rows"
      verdict=finished ;;
    *)
      noprog=$((noprog + 1))
      if [ "$noprog" -ge "$MAX_NOPROGRESS" ]; then
        log_ops "machine $K: $MAX_NOPROGRESS restarts without a new row; giving up"
        verdict=gave_up
      else
        start_shard "restart $noprog: $t_why" || verdict=refused
      fi ;;
  esac
  return 0
}

run_keeper() {
  K=$1
  OPS=$OPS_ROOT/m$K
  LOG=$OPS/gate_run.log
  BRANCH=$(git -C "$R" branch --show-current 2> /dev/null)
  mkdir -p "$OPS"
  if final_recorded; then echo "RP14 already has its final analysis"; return 0; fi
  tick_no=0; noprog=0; built=0; start_rows=0
  [ -f "$WEEK" ] && built=1
  if shard_running; then
    last_rows=$(rows); last_t=$(now_s); start_rows=$last_rows
  else
    start_shard "keeper start" || return 1
  fi
  while :; do
    sleep "$TICK_S"
    tick
    [ "$verdict" = continue ] || break
  done
  return 0
}

# -------------------------------------------------------------------------------------------------- self-test
self_test() {
  fake=${KEEPER_SELFTEST_DIR:-$(mktemp -d)}      # any fresh directory (mktemp -d by default)
  [ -d "$fake" ] || mkdir -p "$fake"
  rm -rf "$fake/repo" "$fake/ops" "$fake/tmp" "$fake/chromium"; rm -f "$fake/rows.jsonl" "$fake/week.npz"
  mkdir -p "$fake/ops" "$fake/tmp" "$fake/repo/pipeline" "$fake/chromium"
  OPS_ROOT=$fake/ops; ROWS=$fake/rows.jsonl; WEEK=$fake/week.npz; TMP=$fake/tmp; LOOKS=$fake/repo/pipeline/TEST_LOOKS.jsonl
  R=$fake/repo; DRY=1; BRANCH=""; K=7; OPS=$OPS_ROOT/m$K; LOG=$OPS/gate_run.log; mkdir -p "$OPS"
  STALL_MIN=45; BUILD_MIN=180; CLEAN_MIN=180; MAX_NOPROGRESS=3; FETCH_EVERY=1000; CLEAN_EVERY=1
  GATE_PY=gate_selftest_marker.py; PREFLIGHT=0; CACHE_CHECK=0
  lock_ok() { echo "R14.lock OK"; }
  lock_bad() { echo "R14.lock MISMATCH: realplayer14/harness.py"; return 1; }
  LOCK_CHECK_CMD=lock_ok; LAUNCH=""
  git -C "$R" init -q 2> /dev/null; git -C "$R" config user.name t; git -C "$R" config user.email t@t
  t_fail=0
  check() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1: got '$2' expected '$3'"; t_fail=$((t_fail + 1)); fi; }

  # 1. rows, final_recorded, last_exit, lane_failed
  check "rows without file" "$(rows)" 0
  printf 'a\nb\nc\n' > "$ROWS"
  check "rows with 3 lines" "$(rows)" 3
  : > "$LOOKS"
  final_recorded && r=yes || r=no; check "final absent" "$r" no
  printf '{"prereg": "PREREG_R14", "event": "result", "kind": "rp14", "final": true}\n' >> "$LOOKS"
  final_recorded && r=yes || r=no; check "final present" "$r" yes
  printf '=== start x\nwindow 1\n=== exit 0\n' > "$LOG"
  check "last_exit" "$(last_exit)" "=== exit 0"
  lane_failed && r=yes || r=no; check "lane_failed no" "$r" no
  printf '=== start y\na lane process exited\n' >> "$LOG"
  lane_failed && r=yes || r=no; check "lane_failed yes" "$r" yes
  printf '=== start z\nwindow 2\n' >> "$LOG"
  lane_failed && r=yes || r=no; check "lane_failed only in newest block" "$r" no

  # 2. proc_matches finds a process by a fixed string and does not match itself
  sh -c "while :; do sleep 1; done; : gate_selftest_marker_$$.py shard" > /dev/null 2>&1 &
  marker_pid=$!
  sleep 1
  proc_matches "gate_selftest_marker_$$.py shard" && r=yes || r=no; check "proc_matches live marker" "$r" yes
  proc_matches "no_such_marker_$$" && r=yes || r=no; check "proc_matches absent marker" "$r" no
  kill "$marker_pid" 2> /dev/null; wait "$marker_pid" 2> /dev/null
  proc_matches "gate_selftest_marker_$$.py shard" && r=yes || r=no; check "proc_matches after kill" "$r" no
  # L11: shard_running counts a process whose ARGV holds gate_r14.py followed by shard, not any command line that carries the text
  GATE_PY=gate_selftest_shard.py
  python3 -c 'import time; time.sleep(30)' x/gate_selftest_shard.py shard --machine 7 &
  sp1=$!
  sh -c 'sleep 30; : gate_selftest_shard.py shard' &
  sp2=$!
  sleep 1
  check "L11: script_procs counts the interpreter whose argv names the gate and shard (1), not a sh -c that carries the text" "$(script_procs gate_selftest_shard.py shard)" 1
  shard_running && r=yes || r=no; check "L11: shard_running yes" "$r" yes
  kill "$sp1" "$sp2" 2> /dev/null; wait "$sp1" "$sp2" 2> /dev/null
  shard_running && r=yes || r=no; check "L11: shard_running no after the kill" "$r" no
  GATE_PY=gate_selftest_marker.py

  # 3. decide(): build allowance 3 h, stall rule 45 min after the week appears
  : > "$LOG"
  check "build 100 min, no row: wait" "$(decide 1 6000 0 0)" ""
  check "build 179 min: wait" "$(decide 1 10740 0 0)" ""
  check "build 181 min: restart" "$(decide 1 10860 0 0)" "no new window for 180 min"
  check "built 44 min: wait" "$(decide 1 2640 0 1)" ""
  check "built 46 min: restart" "$(decide 1 2760 0 1)" "no new window for 45 min"
  printf '=== start q\n=== exit 0\n' > "$LOG"
  check "not running, exit 0: finished" "$(decide 0 1 0 1)" FINISHED
  printf '=== start q\n=== exit 3\n' > "$LOG"
  check "not running, exit 3" "$(decide 0 1 0 1)" "shard not running (=== exit 3)"
  printf '=== start q\n=== exit 4\n' > "$LOG"
  check "exit 4 (gate changed after pull): restart at once" "$(decide 0 1 0 1)" GATE_CHANGED
  printf '=== start q\n=== exit 5\n' > "$LOG"
  check "exit 5 (final refused, shard running): wait" "$(decide 0 1 0 1)" WAIT
  printf '=== start q\na lane process exited\n' > "$LOG"
  check "running with a dead lane" "$(decide 1 1 0 1)" "lane failure"

  # 3b. the lane-failure class and slot from the harness's lane_failures.log (last line) join the decision text
  printf '=== start q\na lane process exited\n' > "$LOG"
  check "no lane_failures.log: plain text" "$(decide 1 1 0 1)" "lane failure"
  printf '2026-11-04T01:00:00Z lane 2 window 17 attempt 1 slot 5 class browser_stall\n2026-11-04T02:00:00Z lane 3 window 21 attempt 2 slot 6 class decider_crash\n' > "$OPS/lane_failures.log"
  check "last line of lane_failures.log names class and slot" "$(decide 1 1 0 1)" "lane failure (decider_crash slot 6)"
  rm -f "$OPS/lane_failures.log"

  # 4. the loop in dry mode with an injected clock: week appears late, timer restarts, progress resets the counter
  : > "$LOG"; : > "$LOOKS"; rm -f "$ROWS" "$WEEK"; : > "$OPS/interruptions.log"
  FAKE_NOW=100000
  now_s() { echo "$FAKE_NOW"; }
  shard_running() { [ "$FAKE_RUN" = 1 ]; }
  FAKE_RUN=1; tick_no=0; noprog=0; built=0; start_shard "keeper start"
  FAKE_NOW=$((FAKE_NOW + 170 * 60)); tick; check "tick 170 min of build" "$verdict" continue
  check "no restart within the build allowance" "$(grep -c 'restart 1' "$OPS/interruptions.log")" 0
  : > "$WEEK"                                                    # the week appears at +170 min
  FAKE_NOW=$((FAKE_NOW + 2 * 60)); tick; check "tick that sees the week: built, timer reset" "$built" 1
  FAKE_NOW=$((FAKE_NOW + 44 * 60)); tick; check "44 min after the week appeared: wait (the 45 min count from the week)" "$verdict" continue
  check "still no restart" "$(grep -c 'restart 1' "$OPS/interruptions.log")" 0
  FAKE_NOW=$((FAKE_NOW + 2 * 60)); tick                           # 46 min after the week appeared
  check "restart 46 min after the week appeared" "$(grep -c 'restart 1: no new window for 45 min' "$OPS/interruptions.log")" 1
  printf 'r1\n' > "$ROWS"
  FAKE_NOW=$((FAKE_NOW + 10 * 60)); tick                          # a row arrived: counter resets, timer restarts
  check "progress resets the counter" "$noprog" 0
  for i in 1 2 3; do FAKE_NOW=$((FAKE_NOW + 50 * 60)); tick; done
  check "gives up after MAX_NOPROGRESS restarts without a row" "$verdict" gave_up
  check "give-up logged" "$(grep -c 'restarts without a new row; giving up' "$OPS/interruptions.log")" 1
  check "heartbeat written" "$(cut -d' ' -f2 "$OPS/heartbeat")" "rows=1"
  FAKE_RUN=0; printf '=== start q\n=== exit 0\n' > "$LOG"; noprog=0
  tick; check "finished verdict" "$verdict" finished
  printf '{"prereg": "PREREG_R14", "event": "result", "kind": "rp14", "final": true}\n' > "$LOOKS"
  tick; check "final verdict" "$verdict" final

  # 5. cleanup of stale browser profiles
  proc_matches() {   # restore the real one for the cleanup test, except for one dir that "a live Chromium" uses
    case $1 in "user-data-dir=$TMP/rp_profile_live") return 0 ;; esac
    return 1
  }
  mkdir -p "$TMP/rp_profile_old/Default" "$TMP/rp_profile_new" "$TMP/rp_profile_oldtop" "$TMP/rp_profile_live" "$TMP/other_dir_old" "$TMP/rp_w1_old"
  touch "$TMP/rp_profile_old/Default/f" "$TMP/rp_profile_oldtop/inner" "$TMP/rp_profile_live/f" "$TMP/rp_w1_old/f"
  touch -d '5 hours ago' "$TMP/rp_profile_old/Default/f" "$TMP/rp_profile_old/Default" "$TMP/rp_profile_old" \
    "$TMP/rp_profile_live/f" "$TMP/rp_profile_live" "$TMP/other_dir_old" "$TMP/rp_w1_old/f" "$TMP/rp_w1_old"
  touch -d '5 hours ago' "$TMP/rp_profile_oldtop"             # old top directory, but a fresh file inside
  DRY=0
  check "cleanup removes 2" "$(cleanup_profiles)" 2
  [ -d "$TMP/rp_profile_old" ] && r=kept || r=removed; check "old profile removed" "$r" removed
  [ -d "$TMP/rp_w1_old" ] && r=kept || r=removed; check "old work dir removed" "$r" removed
  [ -d "$TMP/rp_profile_new" ] && r=kept || r=removed; check "fresh profile kept" "$r" kept
  [ -d "$TMP/rp_profile_oldtop" ] && r=kept || r=removed; check "profile with a recent file kept" "$r" kept
  [ -d "$TMP/rp_profile_live" ] && r=kept || r=removed; check "profile of a live Chromium kept" "$r" kept
  [ -d "$TMP/other_dir_old" ] && r=kept || r=removed; check "directory outside rp_* kept" "$r" kept
  check "second cleanup removes 0" "$(cleanup_profiles)" 0
  clean_and_log; check "cleanup log not created for 0" "$([ -f "$OPS/cleanup.log" ] && echo yes || echo no)" no

  # 6. quick check
  printf 'fake chromium\n' > "$fake/chromium/chrome"
  CHROME=$fake/chromium/chrome; CHROME_SHA=$(sha256sum "$CHROME" | awk '{print $1}'); MM_BIN=sh; RP_USER=root
  quick_check > /dev/null && r=ok || r=fail; check "quick_check passes" "$r" ok
  CHROME_SHA=0000; quick_check > /dev/null && r=ok || r=fail; check "quick_check fails on a different Chromium" "$r" fail
  CHROME_SHA=$(sha256sum "$CHROME" | awk '{print $1}'); CHROME=$fake/chromium/not_pinned_path
  check "quick_check refuses when the pinned path is missing" "$(quick_check)" "Chromium missing: $CHROME - run the machine setup"
  CHROME=$fake/chromium/chrome; MM_BIN=no_such_mm_link_binary
  quick_check > /dev/null && r=ok || r=fail; check "quick_check fails without mm-link" "$r" fail
  MM_BIN=sh; RP_USER=no_such_user_zz; quick_check > /dev/null && r=ok || r=fail; check "quick_check fails without the rp user" "$r" fail

  # 7. preflight and the refusal path (a different Chromium, too little disk)
  PREFLIGHT=1; free_kb() { echo 99999999; }
  CHROME_SHA=$(sha256sum "$CHROME" | awk '{print $1}'); MM_BIN=sh; RP_USER=root
  preflight > /dev/null && r=ok || r=fail; check "preflight passes" "$r" ok
  free_kb() { echo 2048; }
  check "preflight refuses on low disk" "$(preflight)" "only 2 MB free on $TMP (< 10 GB)"
  free_kb() { echo 99999999; }
  FAKE_RUN=0; : > "$OPS/interruptions.log"; printf '=== start q\n=== exit 3\n' > "$LOG"; : > "$LOOKS"; noprog=0
  CHROME_SHA=0000; tick
  check "tick refuses to restart on a different Chromium" "$verdict" refused
  check "refusal logged" "$(grep -c 'restart refused: Chromium differs' "$OPS/interruptions.log")" 1
  PREFLIGHT=0
  # H1 (phase B review): HEAD must CONTAIN LAUNCH (not equal it) and the lock check must pass; the last line of LAUNCH wins
  unset -f head_sha; head_sha() { git -C "$R" rev-parse --short HEAD 2> /dev/null; }
  echo a > "$R/a.txt"; git -C "$R" add a.txt; git -C "$R" commit -q -m launch
  LAUNCH_SHA=$(git -C "$R" rev-parse --short HEAD); LAUNCH=""; rm -f "$OPS_ROOT/LAUNCH"
  launch_check > /dev/null && r=ok || r=fail; check "no LAUNCH recorded: no ancestor check, lock check passes" "$r" ok
  LAUNCH=$LAUNCH_SHA; launch_check > /dev/null && r=ok || r=fail; check "HEAD == LAUNCH (env): ok" "$r" ok
  LAUNCH=$(git -C "$R" rev-parse HEAD); launch_check > /dev/null && r=ok || r=fail; check "40-character LAUNCH: ok" "$r" ok
  LAUNCH=$LAUNCH_SHA
  mkdir -p "$R/pipeline/p14_runs/sealed_rp14/shards"; echo s > "$R/pipeline/p14_runs/sealed_rp14/shards/m7.jsonl"
  git -C "$R" add -A pipeline/p14_runs; git -C "$R" commit -q -m "shard commit after LAUNCH"
  launch_check > /dev/null && r=ok || r=fail; check "H1: LAUNCH, then a shard commit, then a restart passes (the old HEAD == LAUNCH refused it)" "$r" ok
  mkdir -p "$R/realplayer14"; echo changed > "$R/realplayer14/harness.py"; git -C "$R" add -A realplayer14; git -C "$R" commit -q -m "locked file changed"
  launch_check > /dev/null && r=ok || r=fail; check "... a commit touching realplayer14/ passes the ancestor test (the lock check is what catches it)" "$r" ok
  LOCK_CHECK_CMD=lock_bad
  check "H1: a changed locked file is refused through the lock check" "$(launch_check)" "lock_r14 check failed: R14.lock MISMATCH: realplayer14/harness.py"
  LOCK_CHECK_CMD=lock_ok
  git -C "$R" checkout -q -b other "$LAUNCH_SHA"; echo o > "$R/o.txt"; git -C "$R" add o.txt; git -C "$R" commit -q -m other
  OTHER_SHA=$(git -C "$R" rev-parse --short HEAD); git -C "$R" checkout -q -
  LAUNCH=$OTHER_SHA; check "HEAD does not contain LAUNCH (a commit on another line): refused with a message" "$(launch_check)" "HEAD does not contain LAUNCH (HEAD $(head_sha), LAUNCH $OTHER_SHA)"
  LAUNCH=deadbee; check "LAUNCH not a commit of this clone: refused (pull first)" "$(launch_check)" "LAUNCH deadbee is not a commit of this clone (git pull first)"
  LAUNCH=""; unset LOCK_CHECK_CMD
  check "R14.lock missing (before the freeze): refusal with a clear message" "$(launch_check)" "R14.lock is missing (the lock is written at the freeze): refusing to play without it"
  LOCK_CHECK_CMD=lock_ok
  printf 'LAUNCH %s\n' "$OTHER_SHA" > "$OPS_ROOT/LAUNCH"; printf 'LAUNCH %s amendment\n' "$LAUNCH_SHA" >> "$OPS_ROOT/LAUNCH"
  launch_check > /dev/null && r=ok || r=fail; check "an amendment line moves LAUNCH (last line wins; the file beats the env)" "$r" ok
  printf 'LAUNCH %s\n' "$OTHER_SHA" > "$OPS_ROOT/LAUNCH"
  FAKE_RUN=0; : > "$OPS/interruptions.log"; printf '=== start q\n=== exit 3\n' > "$LOG"; noprog=0; tick
  check "tick refuses to start when HEAD does not contain LAUNCH" "$verdict $(grep -c 'restart refused: HEAD does not contain LAUNCH' "$OPS/interruptions.log")" "refused 1"
  rm -f "$OPS_ROOT/LAUNCH"; LAUNCH=""
  : > "$OPS/interruptions.log"; LOCK_CHECK_CMD=lock_bad; noprog=0; tick
  check "tick refuses to start on a failed lock check" "$verdict $(grep -c 'restart refused: lock_r14 check failed' "$OPS/interruptions.log")" "refused 1"
  LOCK_CHECK_CMD=lock_ok
  noprog=0
  # M4: the fetch takes the gate's git lock; exit 6 (push pending) is a restart, never FINISHED
  ( flock 9; sleep 3 ) 9> "$(git_lock_file)" &
  lkp=$!
  sleep 1; BRANCH=main; t0=$(date +%s); git_fetch; t1=$(date +%s); BRANCH=""; wait "$lkp"
  [ $((t1 - t0)) -ge 1 ] && r=waited || r=no_wait; check "M4: git_fetch waits for the gate's git lock" "$r" waited
  printf '=== start q\n=== exit 6\n' > "$LOG"
  check "M2: gate exit 6 (the last push failed) is not FINISHED" "$(decide 0 1 0 1)" "shard not running (=== exit 6)"
  # exit 4 of the gate restarts at once and does not count as a restart without progress; exit 5 waits
  CHROME_SHA=$(sha256sum "$CHROME" | awk '{print $1}')
  FAKE_RUN=0; : > "$OPS/interruptions.log"; printf '=== start q\n=== exit 4\n' > "$LOG"; noprog=2; tick
  check "tick: exit 4 restarts at once, noprog unchanged" "$noprog $(grep -c 'gate changed after pull; restarting' "$OPS/interruptions.log")" "2 1"
  FAKE_RUN=0; : > "$OPS/interruptions.log"; printf '=== start q\n=== exit 5\n' > "$LOG"; noprog=2; tick
  check "tick: exit 5 waits (no restart, noprog unchanged)" "$noprog $(grep -c '(re)started' "$OPS/interruptions.log")" "2 0"

  # 7b. T4 week cache: install-cache verifies the committed cache against its record and the LAUNCH message's hash, copies,
  #     and every restart (launch_check) refuses without the installed, matching cache
  CACHE_SRC=$fake/cache_src; CACHE_DST=$fake/cache_dst; CACHE_CHECK=1; mkdir -p "$CACHE_SRC"; rm -rf "$CACHE_DST"
  printf 'fake npz\n' > "$CACHE_SRC/windows6_rp14.npz"; printf '{"fake": 1}\n' > "$CACHE_SRC/windows6_rp14.json"
  check "install-cache without a record refuses" "$(install_cache | cut -c1-40)" "week cache record is missing ($CACHE_SRC/wi"
  (cd "$CACHE_SRC" && sha256sum windows6_rp14.npz windows6_rp14.json > windows6_rp14.sha256)
  cs=$(sha256sum "$CACHE_SRC/windows6_rp14.npz" | awk '{print $1}')
  check "launch_check refuses before the cache is installed" "$(launch_check | cut -c1-37)" "week cache differs or is not installe"
  check "install-cache with a wrong LAUNCH hash refuses" "$(install_cache 0000)" "committed week cache sha256 $cs differs from the LAUNCH message's 0000: refusing"
  check "... and installs nothing" "$([ -e "$CACHE_DST/windows6_rp14.npz" ] && echo yes || echo no)" no
  check "install-cache with the right hash" "$(install_cache "$cs")" "week cache OK sha256 $cs"
  check "the installed npz equals the committed one" "$(cmp -s "$CACHE_SRC/windows6_rp14.npz" "$CACHE_DST/windows6_rp14.npz" && echo same)" same
  check "install-cache is idempotent (no hash given)" "$(install_cache)" "week cache OK sha256 $cs"
  launch_check > /dev/null && r=ok || r=fail; check "launch_check passes with the installed cache" "$r" ok
  printf 'tampered\n' >> "$CACHE_DST/windows6_rp14.npz"
  check "launch_check refuses a changed installed cache" "$(launch_check | cut -c1-37)" "week cache differs or is not installe"
  printf 'tampered\n' >> "$CACHE_SRC/windows6_rp14.json"
  check "install-cache refuses a committed cache that differs from its record" "$(install_cache | cut -c1-48)" "committed week cache differs from its record"
  rm -f "$CACHE_SRC/windows6_rp14.sha256"
  check "launch_check refuses without a committed record" "$(launch_check | cut -c1-30)" "week cache record is missing"
  CACHE_CHECK=0

  # 8. SOCK_GLOB matches the decider socket name of the R14 harness (cleared before every start, so a mismatch leaves
  #    stale sockets from the killed deciders)
  hz=""
  for hc in "$(dirname "$0")/realplayer14/harness.py" "$KEEPER_REPO/realplayer14/harness.py"; do [ -f "$hc" ] && { hz=$hc; break; }; done
  if [ -n "$hz" ]; then
    hs=$(grep -o '/tmp/rp14_decider[^"]*' "$hz" | head -n 1)
    case $hs in /tmp/rp14_decider*.sock) hs_glob=$(basename "$hs" | sed 's/{n}/*/') ;; *) hs_glob="?" ;; esac
    check "SOCK_GLOB equals the harness's socket pattern" "$SOCK_GLOB" "$hs_glob"
  else
    echo "skip SOCK_GLOB comparison (no realplayer14/harness.py next to the keeper)"
  fi

  if [ "$t_fail" -eq 0 ]; then echo "keeper self-test OK (fake directory $fake)"; return 0; fi
  echo "keeper self-test FAILED: $t_fail"
  return 1
}

# ------------------------------------------------------------------------------------------------------- main
case ${1:-} in
  --self-test) self_test; exit $? ;;
  check) BRANCH=""; quick_check; exit $? ;;
  install-cache) install_cache "${2:-}"; exit $? ;;
  cleanup) OPS=$OPS_ROOT/cleanup; mkdir -p "$OPS"; echo "removed $(cleanup_profiles) stale browser profile dirs"; exit 0 ;;
  "") echo "usage: keeper_r14.sh MACHINE | check | cleanup | install-cache [SHA256] | --self-test"; exit 2 ;;
  *) run_keeper "$1"; exit $? ;;
esac
