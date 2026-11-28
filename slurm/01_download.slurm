#!/bin/bash
#SBATCH --job-name=download
#SBATCH --partition=batch     # override: SBATCH_PARTITION in config/pipeline.env (see README)
#SBATCH --time=00:15:00
#SBATCH --mem=1G
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --output=logs/download_%j.out
#SBATCH --error=logs/download_%j.err
# =============================================================================
# 01_download.slurm -- Stage 1: download the NA49 / NA61 sources from arXiv,
# verify them against data/raw/checksums.sha256 and unpack them.
#
# Compute nodes have internet access (probe job 712554, 2026-11-27), so this
# runs as a job like every other stage. FORCE=1 downloads the sources again.
# Usage (from the repo root):  sbatch slurm/01_download.slurm
# =============================================================================
set -euo pipefail

cd "${SLURM_SUBMIT_DIR:?run this with sbatch from the repo root}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends

args=()
[[ "${FORCE:-0}" == 1 ]] && args+=(--force)
echo "[$(date '+%Y-%m-%d %H:%M:%S')] job ${SLURM_JOB_ID} on $(hostname), FORCE=${FORCE:-0}"
bash scripts/01_download_data.sh "${args[@]}"
echo "[$(date '+%Y-%m-%d %H:%M:%S')] done"
