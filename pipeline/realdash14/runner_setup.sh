#!/bin/sh
# One-script setup of a runner / worker machine for the R14 dash.js browser test (W1). Idempotent. Run from the repository root:
#     sh pipeline/realdash14/runner_setup.sh [--no-selfcheck]
# Steps: system packages, mahimahi (prebuilt tarball when present, else source pin f1346c3), user rp, pinned Python packages, the
# exact R14 media (branch r14-media, sha256 against vmaf_table.json; never rebuilt), the pinned dash.js 4.7.4 (verified against
# third_party/dashjs/MANIFEST.json), the Puffer shim build (vendored code verified), then a self-check of all 5 arms
# (short synthetic trace, 8 segments each). Prints "RD14 runner setup OK". No test data is read.
set -e
export PYTHONDONTWRITEBYTECODE=1
trap 'rc=$?; [ "$rc" -ne 0 ] && echo "RD14 runner setup FAILED (exit $rc)"' EXIT
R=$(cd "$(dirname "$0")/../.." && pwd); cd "$R"
export DEBIAN_FRONTEND=noninteractive
LOCK=/tmp/rd14_setup.lock
if [ -e "$LOCK" ] && kill -0 "$(cat "$LOCK" 2>/dev/null)" 2>/dev/null; then echo "another runner_setup.sh (pid $(cat $LOCK)) is running: wait for it"; exit 1; fi
echo $$ > "$LOCK"
rm -f "${RD14_STAMP:-/tmp/rd14_setup_ok}"     # a failed rerun must not leave an old selfcheck stamp behind
# stale servers of an earlier attempt of THIS script: only PIDs from our own pidfile, only if the cmdline matches
PIDF=/tmp/rd14_pids
if [ -f "$PIDF" ]; then
  for p in $(cat "$PIDF"); do
    if [ -r "/proc/$p/cmdline" ] && tr '\0' ' ' < "/proc/$p/cmdline" | grep -qE "server14.py|decider14.py|realplayer13/server.py"; then kill "$p" 2>/dev/null || true; fi
  done
  rm -f "$PIDF"
fi
# leftovers of pre-pidfile runs: whoever listens on :8800 or holds our decider sockets, only if its cmdline is this repo's server/decider
for p in $(ss -ltnp 2>/dev/null | grep ":8800 " | sed -n 's/.*pid=\([0-9]*\).*/\1/p'); do
  if tr '\0' ' ' < "/proc/$p/cmdline" | grep -qE "server14.py|realplayer13/server.py"; then kill "$p" 2>/dev/null || true; sleep 1; fi
done
for p in $(ls /proc | grep -E '^[0-9]+$'); do
  if [ -r "/proc/$p/cmdline" ] && tr '\0' ' ' < "/proc/$p/cmdline" 2>/dev/null | grep -q "realdash14/decider14.py"; then kill "$p" 2>/dev/null || true; fi
done
if ss -ltn | grep -q ":8800 "; then echo "port 8800 is busy (a leftover segment server of an earlier attempt?): find it with ss -ltnp | grep 8800 and kill that PID, then rerun"; exit 1; fi
OUT=${OUT:-/home/user/r14media}
dpkg --configure -a > /dev/null 2>&1 || true
apt-get update -qq || apt-get update -qq
apt-get install -y -qq protobuf-compiler libprotobuf-dev autotools-dev dh-autoreconf iptables pkg-config dnsmasq-base apache2-bin \
  apache2-dev libssl-dev ssl-cert libxcb-present-dev libcairo2-dev libpango1.0-dev iproute2 xz-utils cmake g++ libyaml-cpp-dev \
  nlohmann-json3-dev > /dev/null || { dpkg --configure -a; apt-get install -y -f -qq > /dev/null; apt-get install -y -qq cmake g++ libyaml-cpp-dev nlohmann-json3-dev > /dev/null; }     # no apt mahimahi fallback: the pinned source build below is the only mahimahi
MM_PIN=f1346c38c415abfc98626dd82450f49a57033603
if [ "$(cat /usr/local/share/mahimahi.pin 2>/dev/null)" != "$MM_PIN" ] || ! command -v mm-link > /dev/null; then      # only the pinned source build counts (an apt or other mm-link is rebuilt)
  src=$(mktemp -d)
  for d in 0 20 40 80; do sleep $d; rm -rf "$src/mahimahi"; git clone -q https://github.com/ravinet/mahimahi "$src/mahimahi" && break; done
  [ -d "$src/mahimahi/.git" ] || { echo "mahimahi clone FAILED: FATAL"; exit 1; }
  git -C "$src/mahimahi" checkout -q $MM_PIN
  (cd "$src/mahimahi" && ./autogen.sh > /dev/null 2>&1 && ./configure -q && make -j"$(nproc)" -s && make install -s) > /dev/null || { echo "mahimahi pinned build FAILED"; exit 1; }
  echo "$MM_PIN" > /usr/local/share/mahimahi.pin
  rm -rf "$src"
fi
[ "$(cat /usr/local/share/mahimahi.pin)" = "$MM_PIN" ] && echo "mahimahi pinned build ok ($MM_PIN)"
# tcp_congestion_control must be bbr (the harness asserts it again per session and records it in every log)
sysctl -w net.ipv4.tcp_congestion_control=bbr > /dev/null 2>&1 || true
[ "$(cat /proc/sys/net/ipv4/tcp_congestion_control)" = "bbr" ] || { echo "tcp_congestion_control is $(cat /proc/sys/net/ipv4/tcp_congestion_control), not bbr: FATAL"; exit 1; }
sysctl -w net.ipv4.ip_forward=1 > /dev/null
id rp > /dev/null 2>&1 || useradd -M -s /usr/sbin/nologin rp
pip install -q torch==2.14.1 numpy==2.5.3 scipy==1.18.1 pandas==3.0.5 pyyaml pytest
if [ ! -f "$OUT/vmaf_table.json" ]; then      # media: ONLY the pinned commit, shallow + sparse (45 concurrent full clones were too heavy), 4 tries with backoff 0/20/40/80 s; sha256 verified below
  ok=0
  for d in 0 20 40 80; do
    sleep $d; rm -rf "$OUT.tmp"
    if git init -q "$OUT.tmp" && git -C "$OUT.tmp" remote add origin https://github.com/lFalcoNl/fc-abr-ml.git \
       && git -C "$OUT.tmp" fetch -q --depth 1 --filter=blob:none origin 75084ad75319703b4bb8a512a2f824f8b0f5bfde \
       && git -C "$OUT.tmp" sparse-checkout set --no-cone /media/ && git -C "$OUT.tmp" checkout -q FETCH_HEAD && [ -d "$OUT.tmp/media" ]; then
      mv "$OUT.tmp/media" "$OUT" && rm -rf "$OUT.tmp"; ok=1; break
    fi
    echo "media fetch attempt failed (sleep before the next try)"
  done
  [ $ok = 1 ] || { echo "media fetch FAILED after 4 attempts: FATAL"; exit 1; }
fi
[ "$(sha256sum "$OUT/vmaf_table.json" | cut -d' ' -f1)" = "$(sha256sum pipeline/r14/media/vmaf_table.json | cut -d' ' -f1)" ] || { echo "vmaf_table.json differs from the repo's pipeline/r14/media/vmaf_table.json: FATAL"; exit 1; }     # media pinned to commit 75084ad7 (branch r14-media)
python3 -I -c "
import json,hashlib,sys
t=json.load(open('$OUT/vmaf_table.json'))['sha256'];bad=[f'r{r}/{f}' for r,d in t.items() for f,h in d.items() if hashlib.sha256(open(f'$OUT/r{r}/{f}','rb').read()).hexdigest()!=h]
print('media ok' if not bad else f'SHA MISMATCH {bad[:5]}'); sys.exit(1 if bad else 0)"
cp -f realdash14/media14/media_spec.json "$OUT/media_spec.json"
sh pipeline/r14/browser/fetch_chrome.sh        # Chrome for Testing 141.0.7390.37, sha256-checked (owner-approved pin)
python3 -I -c "
import json,hashlib
m=json.load(open('third_party/dashjs/MANIFEST.json'))
bad=[f['path'] for f in m['files'] if hashlib.sha256(open(f['path'],'rb').read()).hexdigest()!=f['sha256']]
assert not bad, bad; print('dash.js', m['version'], 'ok')"
sha256sum -c pipeline/r14/metrics/MANIFEST.sha256 > /dev/null && echo "scorer ok (MANIFEST.sha256)"     # scorer authority: main pipeline/r14/metrics
python3 pipeline/r14/vendor14.py fetch > /dev/null && python3 pipeline/r14/vendor14.py verify
python3 pipeline/r14/released14.py build > /dev/null
build=third_party/puffer_shim/build/puffer_adapter; "$build" --selftest 2>&1 | tail -3     # a "Model cpp-0.pt does not exist" line here is expected (selftest without the TTP model)
export PYTHONPATH="$R/abr_v2/src:$R/pipeline:$R/pipeline/r14"
if [ "$1" != "--no-selfcheck" ]; then
  rm -rf /tmp/rd14_selfcheck_log
  . pipeline/realdash14/ml_env.sh; export RD14_FCABR_ALLOW_UNFROZEN=1      # selfcheck before the freeze: the fcabr manifest does not exist yet
  (cd abr_v2 && RD14_MEDIA=$OUT RD14_CHECKLOG=/tmp/rd14_selfcheck_log python3 ../realdash14/harness14.py selfcheck &&
   RD14_MEDIA_SPEC=$OUT/media_spec.json python3 ../realdash14/replay_parity.py /tmp/rd14_selfcheck_log)    # must print DISAGREEMENTS 0
fi
ls third_party/puffer-models/puffer-ttp/bbr-20220115-1/cpp-0.pt > /dev/null     # Fugu TTP model (fetched + sha256-verified by vendor14)
[ "$1" != "--no-selfcheck" ] && python3 pipeline/realdash14/launch/gate14.py stamp     # the launch gate refuses to play without this stamp (selfcheck + parity passed at this HEAD)
rm -f "$LOCK"
echo "RD14 runner setup OK"
