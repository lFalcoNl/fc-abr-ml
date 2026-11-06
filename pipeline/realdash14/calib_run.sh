#!/bin/sh
# R15 browser calibration slice (calib300: burned rp13/rp9 windows, observe-only), slice K of N. Wrapper so the job is one fixed command.
#   sh pipeline/realdash14/calib_run.sh K N
set -u
LIST=calib300 WEEKS="rp13 rp9" TAGP=calib exec sh "$(dirname "$0")/fcabr_run.sh" "$1" "$2"
