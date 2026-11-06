# sourced by every run script: the ML arm is W6's fcabr at an EXPLICIT frozen config (no fallback, DECISIONS audit R3 D5). Override only by naming another config file.
REPO=$(cd "$(dirname "${BASH_SOURCE:-$0}")/../.." && pwd)
export RD14_ML=fcabr
export RD14_FCABR_CONFIG=${RD14_FCABR_CONFIG:-$REPO/pipeline/r14/fcabr/fcabr/configs/srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch.json}
