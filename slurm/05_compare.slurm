#!/bin/bash
#SBATCH --job-name=compare
#SBATCH --partition=batch     # override: SBATCH_PARTITION in config/pipeline.env (see README)
#SBATCH --time=00:15:00
#SBATCH --mem=2G
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --output=logs/compare_%j.out
#SBATCH --error=logs/compare_%j.err
# =============================================================================
# 05_compare.slurm -- Stage 5: simulation vs NA49 / NA61 data, figures and agreement
#
# Runs scripts/05_compare.py on the stage-04 CSVs in results/hist/ and writes figures to
# FIG_DIR (scratch, config/pipeline.env), results/benchmarks/accuracy_test_<tag>.csv and
# slices_<tag>.csv (analysis_plan.md, sec. 8); <tag> = N<N> or N<N>_c<k>.
#
# Usage (from the repo root):
#   sbatch slurm/05_compare.slurm                            # N_PROTONS=1000 histograms
#   sbatch --export=ALL,N_PROTONS=100000 slurm/05_compare.slurm
#
# Required inputs: the eight stage-04 histograms results/hist/sim_*_N<N>.csv and
# the four data/processed/ CSVs. Skipped when every figure (PNG and PDF) and
# accuracy_test_N<N>.csv are newer than those and scripts/05_compare.py, unless
# FORCE=1 (documents/flow_control.md). Resources are sized for the N=1000 test
# histograms; update from sacct if needed.
# =============================================================================
set -euo pipefail

cd "${SLURM_SUBMIT_DIR:?run this with sbatch from the repo root}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends

source slurm/lib/flow.sh
FLOW_STAGE="05 compare"

source config/pipeline.env                 # FIG_DIR
N_PROTONS="${N_PROTONS:-1000}"
N_CHUNKS="${N_CHUNKS:-1}"
N="N${N_PROTONS}"; (( N_CHUNKS > 1 )) && N="${N}_c${N_CHUNKS}"     # run tag, as in stage 04
flow_log "job ${SLURM_JOB_ID:-?} on $(hostname), N_PROTONS=${N_PROTONS}, N_CHUNKS=${N_CHUNKS}, tag ${N}, FORCE=${FORCE}, FIG_DIR=${FIG_DIR}"

# --- flow control (before loading conda) ----------------------------------------
hists=(); outputs=("results/benchmarks/accuracy_test_${N}.csv" "results/benchmarks/slices_${N}.csv")
for c in plus minus; do
    hists+=("results/hist/sim_158gev_pi_${c}_na49_${N}.csv" "results/hist/sim_31gev_pi_${c}_na61_${N}.csv"
            "results/hist/sim_120gev_pi_${c}_na49_${N}.csv" "results/hist/sim_120gev_pi_${c}_na61_${N}.csv")
    for f in "compare_158gev_pi_${c}_na49" "compare_31gev_pi_${c}_na61" \
             "sim_120gev_pi_${c}_na49grid" "sim_120gev_pi_${c}_na61grid"; do
        outputs+=("${FIG_DIR}/${f}_${N}.png" "${FIG_DIR}/${f}_${N}.pdf")
    done
done
flow_require "run slurm/04_analyze.slurm with N_PROTONS=${N_PROTONS} N_CHUNKS=${N_CHUNKS} first" "${hists[@]}"
data_in=()
for s in na49_158gev na61_31gev; do for c in plus minus; do data_in+=("data/processed/${s}_pi_${c}.csv"); done; done
flow_require "run slurm/02_parse.slurm first" "${data_in[@]}"
flow_skip_if_current --outputs "${outputs[@]}" --inputs "${hists[@]}" "${data_in[@]}" scripts/05_compare.py

# Python environment (documents/AGENTS.md): never rely on the submitting shell's python
module load miniforge3
eval $(conda shell.bash hook)
conda activate "${PIPELINE_CONDA_ENV:-pion-pipeline}"   # config/pipeline.env
[[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] || { echo "ERROR: wrong python: $(which python)" >&2; exit 1; }

flow_log "python $(which python)"
export MPLBACKEND=Agg MPLCONFIGDIR="${TMPDIR:-/tmp}/mpl_${SLURM_JOB_ID}"   # no display; writable cache
python -I scripts/05_compare.py --hist-dir results/hist --data-dir data/processed \
    --fig-dir "${FIG_DIR}" --bench-dir results/benchmarks --n-protons "${N_PROTONS}" --n-chunks "${N_CHUNKS}"
echo "[$(date '+%Y-%m-%d %H:%M:%S')] done"
