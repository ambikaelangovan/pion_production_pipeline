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
# Runs scripts/04_analyze.py on data/sim/p{31,120,158}GeV_C_N<N>.root and writes
# CSV histograms plus summary_N<N>.csv to results/hist/, all named *_N<N>.csv
# (documents/analysis_plan.md).
#
# Usage (from the repo root):
#   sbatch slurm/04_analyze.slurm                            # N_PROTONS=1000 files
#   sbatch --export=ALL,N_PROTONS=100000 slurm/04_analyze.slurm
#
# Outputs are always rewritten (FORCE has no effect). Resources are sized for
# the N=1000 test files; update from sacct for large N.
# =============================================================================
set -euo pipefail

cd "${SLURM_SUBMIT_DIR:?run this with sbatch from the repo root}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends

N_PROTONS="${N_PROTONS:-1000}"

# Python environment (documents/AGENTS.md): never rely on the submitting shell's python
module load miniforge3
eval $(conda shell.bash hook)
conda activate pion-pipeline
[[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] || { echo "ERROR: wrong python: $(which python)" >&2; exit 1; }

echo "[$(date '+%Y-%m-%d %H:%M:%S')] job ${SLURM_JOB_ID} on $(hostname), python $(which python), N_PROTONS=${N_PROTONS}"
python -I scripts/04_analyze.py --sim-dir data/sim --data-dir data/processed \
    --out-dir results/hist --n-protons "${N_PROTONS}"
echo "[$(date '+%Y-%m-%d %H:%M:%S')] done"
