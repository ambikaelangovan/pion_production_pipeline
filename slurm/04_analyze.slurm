#!/bin/bash
#SBATCH --job-name=analyze
#SBATCH --partition=batch     # override: SBATCH_PARTITION in config/pipeline.env (see README)
#SBATCH --time=00:15:00
#SBATCH --mem=2G
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --output=logs/analyze_%j.out
#SBATCH --error=logs/analyze_%j.err
# =============================================================================
# 04_analyze.slurm -- Stage 4: g4na49 output -> NA49 / NA61 pion observables
#
# Runs scripts/04_analyze.py on ${SIM_DIR}/p{31,120,158}GeV_C_N<N>.root (or, with
# N_CHUNKS=k > 1, the k files ..._N<N>_c<i>of<k>.root per energy, merged by summing raw
# counts) and writes CSV histograms, summary_<tag>.csv and chunks_<tag>.csv to
# results/hist/, where <tag> is N<N> (N_CHUNKS=1) or N<N>_c<k> (documents/analysis_plan.md).
#
# Usage (from the repo root):
#   sbatch slurm/04_analyze.slurm                            # N_PROTONS=1000 files
#   sbatch --export=ALL,N_PROTONS=100000 slurm/04_analyze.slurm
#
# Required inputs: every simulation file of all three energies (all chunks), the four
# data/processed/ CSVs and the NA49 bin_scheme.eps. Skipped when every
# results/hist/*_N<N>.csv output is newer than those and scripts/04_analyze.py,
# unless FORCE=1 (documents/flow_control.md). Resources are sized for the
# N=1000 test files; update from sacct for large N.
# =============================================================================
set -euo pipefail

cd "${SLURM_SUBMIT_DIR:?run this with sbatch from the repo root}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends

source slurm/lib/flow.sh
FLOW_STAGE="04 analyze"

source config/pipeline.env                 # SIM_DIR
N_PROTONS="${N_PROTONS:-1000}"
N_CHUNKS="${N_CHUNKS:-1}"
TAG="N${N_PROTONS}"; (( N_CHUNKS > 1 )) && TAG="${TAG}_c${N_CHUNKS}"
flow_log "job ${SLURM_JOB_ID:-?} on $(hostname), N_PROTONS=${N_PROTONS}, N_CHUNKS=${N_CHUNKS}, tag ${TAG}, FORCE=${FORCE}, SIM_DIR=${SIM_DIR}"

# --- flow control (before loading conda, so a skip or a missing file is quick) ---
roots=()
for p in 31 120 158; do
    if (( N_CHUNKS == 1 )); then roots+=("${SIM_DIR}/p${p}GeV_C_N${N_PROTONS}.root")
    else for ((c = 0; c < N_CHUNKS; c++)); do roots+=("${SIM_DIR}/p${p}GeV_C_N${N_PROTONS}_c${c}of${N_CHUNKS}.root"); done
    fi
done
flow_require "run slurm/03_simulate.slurm with N_PROTONS=${N_PROTONS} N_CHUNKS=${N_CHUNKS} for all three momenta first" "${roots[@]}"
data_in=()
for s in na49_158gev na61_31gev; do for c in plus minus; do data_in+=("data/processed/${s}_pi_${c}.csv"); done; done
flow_require "run slurm/01_download.slurm and slurm/02_parse.slurm first" \
    "${data_in[@]}" data/raw/extracted/na49_pc_158gev/bin_scheme.eps
outputs=("results/hist/summary_${TAG}.csv" "results/hist/chunks_${TAG}.csv" "results/hist/xf_${TAG}.csv")
for c in plus minus; do
    outputs+=("results/hist/sim_158gev_pi_${c}_na49_${TAG}.csv"
              "results/hist/sim_120gev_pi_${c}_na49_${TAG}.csv"
              "results/hist/sim_120gev_pi_${c}_na61_${TAG}.csv"
              "results/hist/sim_31gev_pi_${c}_na61_${TAG}.csv")
done
flow_skip_if_current --outputs "${outputs[@]}" \
    --inputs "${roots[@]}" "${data_in[@]}" data/raw/extracted/na49_pc_158gev/bin_scheme.eps scripts/04_analyze.py

# Python environment (documents/AGENTS.md): never rely on the submitting shell's python
module load miniforge3
eval $(conda shell.bash hook)
conda activate "${PIPELINE_CONDA_ENV:-pion-pipeline}"   # config/pipeline.env
[[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] || { echo "ERROR: wrong python: $(which python)" >&2; exit 1; }

flow_log "python $(which python)"
python -I scripts/04_analyze.py --sim-dir "${SIM_DIR}" --data-dir data/processed \
    --out-dir results/hist --n-protons "${N_PROTONS}" --n-chunks "${N_CHUNKS}"
echo "[$(date '+%Y-%m-%d %H:%M:%S')] done"
