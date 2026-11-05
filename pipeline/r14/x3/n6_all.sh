#!/bin/bash
# N6 end to end (LEDGER_X3 N6): wait for W3's 32 R15-0 shard branches -> lens + seeds 0,1 subsample -> train + OOF map + E for N6A1, N6A2;
# REF (W3 R15-0 nets s0,s1 placed in $X3_OUT/models/REF by hand or by REFSRC) -> pre-filter (slow cal pinball <= 0.98 x REF) -> D300 K76 screen.
X3=/home/user/fc-abr-ml/pipeline/r14/x3; export X3_OUT=/home/user/x3out; L=$X3_OUT/logs; R=$X3_OUT/r15
until [ $(git -C $X3 ls-remote origin 'refs/heads/r14-w3-r15b-*' | grep -c "r15b-r[12]-") -ge 24 ]; do sleep 120; done
[ -f $R/lens.json ] || nice python3 -I $X3/x3r15.py lens > $L/n6_lens.log 2>&1 || { echo LENS_FAIL; exit 1; }
[ -f $R/sub_s1.npz ] || nice python3 -I $X3/x3r15.py sub 0,1 > $L/n6_sub.log 2>&1 || { echo SUB_FAIL; exit 1; }
$X3/n6.sh N6A1 prefilter > $L/n6_A1.log 2>&1 &
$X3/n6.sh N6A2 prefilter > $L/n6_A2.log 2>&1 &
wait
mkdir -p $X3_OUT/models/REF
for k in 0 1; do                                                 # W3 R15-0 final nets (branches r14-w3-r15m-sK, models/r150/rc8_lc_sK.pt)
  until git -C $X3 fetch -q origin r14-w3-r15m-s$k 2>/dev/null && git -C $X3 show FETCH_HEAD:pipeline/r14/w3/progF/lc/models/r150/rc8_lc_s$k.pt > $X3_OUT/models/REF/rc8_lc_s$k.pt 2>/dev/null; do sleep 120; done
done
for k in 2 3 4; do cp $X3_OUT/models/REF/rc8_lc_s$((k % 2)).pt $X3_OUT/models/REF/rc8_lc_s$k.pt; done   # instance k -> net seed k mod 2
$X3/n6.sh REF prefilter > $L/n6_REF.log 2>&1
python3 - > $L/n6_prefilter.txt <<PY
import json
r = json.load(open("$X3_OUT/models/REF/eval_E.json"))["cal_slow"]["pinball"]
for v in ("N6A1", "N6A2"):
    p = json.load(open(f"$X3_OUT/models/{v}/eval_E.json"))["cal_slow"]["pinball"]
    print(v, f"{p:.5f}", f"REF {r:.5f}", f"rel {p / r - 1:+.4f}", "PASS" if p <= 0.98 * r else "FAIL")
PY
cat $L/n6_prefilter.txt
if grep -q PASS $L/n6_prefilter.txt; then
  $X3/n6.sh REF > $L/n6_REF.log 2>&1
  for v in $(grep PASS $L/n6_prefilter.txt | cut -d' ' -f1); do $X3/n6.sh $v > $L/n6_$v.screen.log 2>&1; done
fi
echo N6_ALL_DONE
