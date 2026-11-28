#!/bin/bash
#SBATCH --job-name=test_chunking
#SBATCH --partition=batch     # override: SBATCH_PARTITION in config/pipeline.env (see README)
#SBATCH --time=00:30:00
#SBATCH --mem=4G
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --output=logs/test_chunking_%j.out
#SBATCH --error=logs/test_chunking_%j.err
# =============================================================================
# test_chunking.slurm -- the chunking test (documents/running_stages.md, "Chunking"). Needs stage 04 outputs for
# N_PROTONS with N_CHUNKS=1 (tag N<N>) and with N_CHUNKS=k (tag N<N>_c<k>, simulated with a
# different SEED_BASE so the samples are independent). Analyses each of the k chunks alone
# (04_analyze.py --only-chunk), then runs scripts/test_chunking.py.
# Usage:  sbatch --export=ALL,N_PROTONS=100000,N_CHUNKS=4 slurm/test_chunking.slurm
# =============================================================================
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:?run this with sbatch from the repo root}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends
source slurm/lib/flow.sh
FLOW_STAGE="chunking test"
source config/pipeline.env
N_PROTONS="${N_PROTONS:?set N_PROTONS}"; N_CHUNKS="${N_CHUNKS:?set N_CHUNKS (> 1)}"
flow_log "job ${SLURM_JOB_ID:-?} on $(hostname), N_PROTONS=${N_PROTONS}, N_CHUNKS=${N_CHUNKS}"
flow_require "run stage 04 with N_CHUNKS=1 and N_CHUNKS=${N_CHUNKS} first" \
    "results/hist/summary_N${N_PROTONS}.csv" "results/hist/summary_N${N_PROTONS}_c${N_CHUNKS}.csv"

module load miniforge3
eval $(conda shell.bash hook)
conda activate "${PIPELINE_CONDA_ENV:-pion-pipeline}"   # config/pipeline.env
[[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] || { echo "ERROR: wrong python: $(which python)" >&2; exit 1; }
for ((i = 0; i < N_CHUNKS; i++)); do
    python -I scripts/04_analyze.py --sim-dir "${SIM_DIR}" --data-dir data/processed --out-dir results/hist \
        --n-protons "${N_PROTONS}" --n-chunks "${N_CHUNKS}" --only-chunk "${i}"
done
python -I scripts/test_chunking.py --n-protons "${N_PROTONS}" --n-chunks "${N_CHUNKS}"
flow_log "done"
