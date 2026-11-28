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
# into the four CSVs in data/processed/ (always regenerated; FORCE has no effect).
# Usage (from the repo root):  sbatch slurm/02_parse.slurm
# =============================================================================
set -euo pipefail

cd "${SLURM_SUBMIT_DIR:?run this with sbatch from the repo root}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends

# Python environment (documents/AGENTS.md): never rely on the submitting shell's python
module load miniforge3
eval $(conda shell.bash hook)
conda activate pion-pipeline
[[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] || { echo "ERROR: wrong python: $(which python)" >&2; exit 1; }

echo "[$(date '+%Y-%m-%d %H:%M:%S')] job ${SLURM_JOB_ID} on $(hostname), python $(which python)"
python -I scripts/02_parse_data.py
echo "[$(date '+%Y-%m-%d %H:%M:%S')] done"
