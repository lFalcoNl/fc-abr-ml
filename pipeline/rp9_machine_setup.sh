#!/bin/sh
# Set up a machine for RP9 (Amendment 3; AMENDMENT_RP9_3.md). Operational only and idempotent; about 45-60 minutes.
# - mahimahi from source (github.com/ravinet/mahimahi at f1346c3, as Amendment 1), setuid; the user rp;
# - the Python packages at the versions of machine 0;
# - the media from realplayer/media_rp9_archive (Amendment 1) when the RP9 lock does not match;
# - every lock check; the RP9 rows kept out of git between looks;
# - the harness, gate and Amendment 3 tests on TRAIN-select (open data; its cache is built here if absent).
#
#     sh pipeline/rp9_machine_setup.sh            # from the repository root; prints "RP9 machine setup OK" at the end
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
cd "$R"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq protobuf-compiler libprotobuf-dev autotools-dev dh-autoreconf iptables pkg-config \
  dnsmasq-base apache2-bin apache2-dev libssl-dev ssl-cert libxcb-present-dev libcairo2-dev libpango1.0-dev \
  iproute2 xz-utils > /dev/null
if ! command -v mm-link > /dev/null; then
  src=$(mktemp -d)
  git clone -q https://github.com/ravinet/mahimahi "$src/mahimahi"
  git -C "$src/mahimahi" checkout -q f1346c38c415abfc98626dd82450f49a57033603
  (cd "$src/mahimahi" && ./autogen.sh > /dev/null 2>&1 && ./configure -q && make -j4 -s && make install -s) > /dev/null
  rm -rf "$src"
fi
id rp > /dev/null 2>&1 || useradd -M -s /usr/sbin/nologin rp
pip install -q torch==2.14.1 numpy==2.5.3 scipy==1.18.1 pandas==3.0.5 pyyaml pytest
pip install -q "git+https://github.com/itu-p1203/itu-p1203.git@124b07dc4ffdcb11ea45f995476ddcf92e4dc28a"   # 1.11.0, not on PyPI
if ! python3 pipeline/lock_rp9.py check > /dev/null 2>&1; then
  rm -rf realplayer/media
  cat realplayer/media_rp9_archive/media_rp9.tar.xz.part* | xz -dc | tar -C realplayer -xf -
fi
for l in lock6 lock7 lock8 lock8d lock9 lock_rp9; do python3 "pipeline/$l.py" check; done
# Chromium: every machine plays in machine 0's build (chromium-1194, Chromium 141.0.7390.37), restored from the repo;
# any other chromium-* build is set aside so the harness (stage(): the last /opt/pw-browsers/chromium-*) picks it.
CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
if [ ! -x "$CHROME" ]; then
  mkdir -p /opt/pw-browsers
  cat realplayer/chromium_1194_archive/chromium-1194.tar.xz.part* | xz -dc | tar -C /opt/pw-browsers -xf -
fi
echo "85918a9937192b78da8edb51c38a7af4920ac6bd9ba19939ecb0bb724d5a1a95  $CHROME" | sha256sum -c --quiet -
mkdir -p /opt/pw-browsers-unused
for d in /opt/pw-browsers/chromium-*; do [ "$d" = /opt/pw-browsers/chromium-1194 ] || mv "$d" /opt/pw-browsers-unused/; done
if ! cmp -s /dev/shm/rp/chromium/chrome-linux/chrome "$CHROME"; then rm -rf /dev/shm/rp/chromium; fi
"$CHROME" --version | grep -q "141.0.7390.37"
timeout 60 "$CHROME" --headless --no-sandbox --dump-dom about:blank > /dev/null 2>&1
grep -q "sealed_rp9/rows.jsonl" .git/info/exclude 2> /dev/null ||
  printf 'pipeline/p9_runs/sealed_rp9/rows.jsonl\npipeline/p9_runs/sealed_rp9/rows.jsonl.logs.jsonl.gz\npipeline/p9_runs/rp9_ops/m*/gate_run.log\npipeline/p9_runs/rp9_ops/m*/look_poller.log\n' >> .git/info/exclude
cd abr_v2
[ -f ../datasets/puffer/windows6_train6.npz ] || python3 ../pipeline/puffer6.py build train6
python3 -m pytest -q -p no:warnings ../realplayer9/tests ../pipeline/test_gate_rp9.py ../pipeline/test_gate_rp9_shards.py
pip cache purge > /dev/null 2>&1 || true
echo "RP9 machine setup OK"
