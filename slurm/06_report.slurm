#!/bin/bash
#SBATCH --job-name=report
#SBATCH --partition=batch     # override: SBATCH_PARTITION in config/pipeline.env (see README)
#SBATCH --time=00:10:00
#SBATCH --mem=2G
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --output=logs/report_%j.out
#SBATCH --error=logs/report_%j.err
# =============================================================================
# 06_report.slurm -- Stage 6: the report (how pion production changes from 31 to 158 GeV/c)
#
# Runs scripts/06_report.py on the stage-04/05 outputs of one run and writes five figures and
# summary.md to REPORT_DIR (default results/report/, tracked in git; config/pipeline.env).
#
# Usage (from the repo root):
#   sbatch --export=ALL,N_PROTONS=100000000,N_CHUNKS=4 slurm/06_report.slurm
#   REPORT_DIR=/some/scratch/dir sbatch --export=ALL,N_PROTONS=1000 slurm/06_report.slurm   # tests
#
# Required inputs: results/hist/summary_<tag>.csv and xf_<tag>.csv (stage 04),
# results/benchmarks/accuracy_test_<tag>.csv (stage 05), data/processed/na49_158gev_
# {integrated,multiplicity}.csv (stage 02). Skipped when every output is newer than those and
# scripts/06_report.py and summary.md is for this run tag, unless FORCE=1
# (documents/flow_control.md).
# =============================================================================
set -euo pipefail

cd "${SLURM_SUBMIT_DIR:?run this with sbatch from the repo root}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends

source slurm/lib/flow.sh
FLOW_STAGE="06 report"

source config/pipeline.env                 # REPORT_DIR
N_PROTONS="${N_PROTONS:-1000}"
N_CHUNKS="${N_CHUNKS:-1}"
N="N${N_PROTONS}"; (( N_CHUNKS > 1 )) && N="${N}_c${N_CHUNKS}"     # run tag, as in stage 04
flow_log "job ${SLURM_JOB_ID:-?} on $(hostname), N_PROTONS=${N_PROTONS}, N_CHUNKS=${N_CHUNKS}, tag ${N}, FORCE=${FORCE}, REPORT_DIR=${REPORT_DIR}"

# --- flow control (before loading conda) ----------------------------------------
inputs=("results/hist/summary_${N}.csv" "results/hist/xf_${N}.csv")
flow_require "run slurm/04_analyze.slurm with N_PROTONS=${N_PROTONS} N_CHUNKS=${N_CHUNKS} first" "${inputs[@]}"
flow_require "run slurm/05_compare.slurm with N_PROTONS=${N_PROTONS} N_CHUNKS=${N_CHUNKS} first" \
    "results/benchmarks/accuracy_test_${N}.csv"
flow_require "run slurm/02_parse.slurm first" \
    data/processed/na49_158gev_integrated.csv data/processed/na49_158gev_multiplicity.csv
inputs+=("results/benchmarks/accuracy_test_${N}.csv" data/processed/na49_158gev_integrated.csv
         data/processed/na49_158gev_multiplicity.csv scripts/06_report.py)
outputs=("${REPORT_DIR}/summary.md")
for f in multiplicity_vs_momentum mean_pt_vs_momentum dndxf_pi_plus dndxf_pi_minus ratio_vs_xf; do
    outputs+=("${REPORT_DIR}/${f}.png")
done
# The report has one set of file names, so a report of another run is never "current"
if [[ -f "${REPORT_DIR}/summary.md" ]] && ! grep -q "^Run \`${N}\`:" "${REPORT_DIR}/summary.md"; then
    flow_log "RUN (${FLOW_STAGE}): ${REPORT_DIR}/summary.md is the report of another run"
else
    flow_skip_if_current --outputs "${outputs[@]}" --inputs "${inputs[@]}"
fi

# Python environment (documents/AGENTS.md): never rely on the submitting shell's python
module load miniforge3
eval $(conda shell.bash hook)
conda activate "${PIPELINE_CONDA_ENV:-pion-pipeline}"   # config/pipeline.env
[[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] || { echo "ERROR: wrong python: $(which python)" >&2; exit 1; }

flow_log "python $(which python)"
export MPLBACKEND=Agg MPLCONFIGDIR="${TMPDIR:-/tmp}/mpl_${SLURM_JOB_ID}"   # no display; writable cache
python -I scripts/06_report.py --hist-dir results/hist --bench-dir results/benchmarks --data-dir data/processed \
    --out-dir "${REPORT_DIR}" --n-protons "${N_PROTONS}" --n-chunks "${N_CHUNKS}"
echo "[$(date '+%Y-%m-%d %H:%M:%S')] done"
