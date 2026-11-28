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
# results/figures/ and results/benchmarks/accuracy_test_N<N>.csv (analysis_plan.md, sec. 8).
#
# Usage (from the repo root):
#   sbatch slurm/05_compare.slurm                            # N_PROTONS=1000 histograms
#   sbatch --export=ALL,N_PROTONS=100000 slurm/05_compare.slurm
#
# Outputs are always rewritten (FORCE has no effect). Resources are sized for
# the N=1000 test histograms; update from sacct if needed.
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
export MPLBACKEND=Agg MPLCONFIGDIR="${TMPDIR:-/tmp}/mpl_${SLURM_JOB_ID}"   # no display; writable cache
python -I scripts/05_compare.py --hist-dir results/hist --data-dir data/processed \
    --fig-dir results/figures --bench-dir results/benchmarks --n-protons "${N_PROTONS}"
echo "[$(date '+%Y-%m-%d %H:%M:%S')] done"
