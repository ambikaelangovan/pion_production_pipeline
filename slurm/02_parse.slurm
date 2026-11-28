#!/bin/bash
#SBATCH --job-name=parse
#SBATCH --partition=batch     # override: SBATCH_PARTITION in config/pipeline.env (see README)
#SBATCH --time=00:10:00
#SBATCH --mem=1G
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --output=logs/parse_%j.out
#SBATCH --error=logs/parse_%j.err
# =============================================================================
# 02_parse.slurm -- Stage 2: parse the publication tables in data/raw/extracted/
# into the four CSVs in data/processed/.
# Required inputs: data/raw/extracted/{na49_pc_158gev/pcpaper.tex,
# na61shine_pc_31gev/submit.tex} (from stage 01). Skipped when all four CSVs are
# newer than those and scripts/02_parse_data.py, unless FORCE=1
# (documents/flow_control.md).
# Usage (from the repo root):  sbatch slurm/02_parse.slurm
# =============================================================================
set -euo pipefail

cd "${SLURM_SUBMIT_DIR:?run this with sbatch from the repo root}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends
source slurm/lib/flow.sh
FLOW_STAGE="02 parse"
source config/pipeline.env                 # PIPELINE_CONDA_ENV

flow_log "job ${SLURM_JOB_ID:-?} on $(hostname), FORCE=${FORCE}"
inputs=(data/raw/extracted/na49_pc_158gev/pcpaper.tex data/raw/extracted/na61shine_pc_31gev/submit.tex)
flow_require "run slurm/01_download.slurm first" "${inputs[@]}" scripts/02_parse_data.py
outputs=()
for s in na49_158gev na61_31gev; do for c in plus minus; do outputs+=("data/processed/${s}_pi_${c}.csv"); done; done
outputs+=(data/processed/na49_158gev_integrated.csv data/processed/na49_158gev_multiplicity.csv)
flow_skip_if_current --outputs "${outputs[@]}" --inputs "${inputs[@]}" scripts/02_parse_data.py

# Python environment (documents/AGENTS.md): never rely on the submitting shell's python
module load miniforge3
eval $(conda shell.bash hook)
conda activate "${PIPELINE_CONDA_ENV:-pion-pipeline}"   # config/pipeline.env
[[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] || { echo "ERROR: wrong python: $(which python)" >&2; exit 1; }

echo "[$(date '+%Y-%m-%d %H:%M:%S')] job ${SLURM_JOB_ID} on $(hostname), python $(which python)"
python -I scripts/02_parse_data.py
echo "[$(date '+%Y-%m-%d %H:%M:%S')] done"
