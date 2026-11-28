#!/bin/bash
#SBATCH --job-name=sim_seq
#SBATCH --partition=batch     # override: SBATCH_PARTITION in config/pipeline.env (see README)
#SBATCH --time=00:10:00
#SBATCH --mem=1G
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --output=logs/sim_seq_%j.out
#SBATCH --error=logs/sim_seq_%j.err
# =============================================================================
# 03_simulate_sequential.slurm -- benchmark variant of stage 3: one job that
# simulates the energies one after another instead of as an array.
#
# Used for the array-vs-sequential comparison (documents/performance.md). For each
# energy it runs slurm/03_simulate.slurm as a plain script with
# SLURM_ARRAY_TASK_ID set, so the simulation itself is identical; the inner runs
# set NO_BENCHMARK=1 so only this job is recorded. Outputs go to SEQ_SIM_DIR
# (default <SIM_DIR from config/pipeline.env>/sequential, so a concurrent array run
# is not overwritten).
# The cgroup memory peak in each .runinfo.txt is the job's peak so far (the
# runs share one cgroup), so only the last one is the job-wide peak.
#
# Usage (from the repo root):
#   sbatch --export=ALL,N_PROTONS=10000,FORCE=1 slurm/03_simulate_sequential.slurm
# =============================================================================
set -euo pipefail

cd "${SLURM_SUBMIT_DIR:?run this with sbatch from the repo root}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends

source config/pipeline.env
read -r -a ENERGIES <<< "${ENERGIES:-31 120 158}"
export SIM_DIR="${SEQ_SIM_DIR:-${SIM_DIR}/sequential}" N_CHUNKS=1
export SLURM_ARRAY_JOB_ID="${SLURM_JOB_ID}"     # names the per-run temp dirs and the runinfo job field
log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*"; }

log "job ${SLURM_JOB_ID} on $(hostname): ${#ENERGIES[@]} energies in sequence, N_PROTONS=${N_PROTONS:-1000}, SIM_DIR=${SIM_DIR}"
for i in "${!ENERGIES[@]}"; do
    t0=$(date +%s.%N)
    NO_BENCHMARK=1 SLURM_ARRAY_TASK_ID="${i}" bash slurm/03_simulate.slurm
    log "energy ${ENERGIES[$i]} GeV/c finished in $(awk -v a="${t0}" -v b="$(date +%s.%N)" 'BEGIN { printf "%.2f", b - a }') s (task wall time incl. container start)"
done
log "all ${#ENERGIES[@]} energies done"
