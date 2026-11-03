# Tiebreak operations-5
Verdict: holds, severity low.
Verified: rp13_machine_keeper.sh:58 labels every lane death "lane failure"; .git/info/exclude excludes rp13_ops/m*/gate_run.log and rp10_ops/m*/gate_run.log; git ls-files lists 0 gate_run.log... (grep -c = 0); only machine 0 logs exist on disk.
Interruption counts by keeper category (lane failure / shard not running / no new window) ARE reproducible from committed interruptions.log (grep -c "lane failure" gives 5,5,1,1,4,1,5,5,5,0 = report's 32).
PARTB8_REPORT.md:1028-1029 gives the fetch/timeout split only qualitatively, scoped to inspected machines (0,1,3,7,8), no counts -> nothing claimed that is irreproducible numerically; gap is that the sub-class split cannot be audited from committed data. Medium overstated; low.
