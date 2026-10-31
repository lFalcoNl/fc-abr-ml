cd /home/user/fc-abr-ml/abr_v2
for g in bba mpc robustmpc bola pensieve_puffer ml; do WORKERS=3 python3 ../pipeline/r13.py play rp9 $g; done
echo DONE
