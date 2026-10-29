#!/bin/bash
# Source near the top of every job script in slurm/ (after `cd "${SLURM_SUBMIT_DIR}"`):
#     source slurm/lib/benchmark_hook.sh
# It queues a tiny follow-up job that starts once this job ends (any outcome,
# including failure, timeout or cancellation) and appends its sacct figures to
# documents/benchmarks.md via scripts/record_benchmark.sh.
# Set NO_BENCHMARK=1 at submission to skip recording.

if [[ -n "${SLURM_JOB_ID:-}" && "${NO_BENCHMARK:-0}" != 1 ]]; then
    _bench_commit="$(git -C "${SLURM_SUBMIT_DIR}" rev-parse --short HEAD 2>/dev/null || echo unknown)"
    if ! git -C "${SLURM_SUBMIT_DIR}" diff --quiet HEAD 2>/dev/null; then
        _bench_commit="${_bench_commit}+dirty"
    fi
    sbatch --quiet --parsable \
        --dependency="afterany:${SLURM_JOB_ID}" \
        --job-name="bench_${SLURM_JOB_ID}" \
        --time=00:05:00 --mem=256M --cpus-per-task=1 \
        --chdir="${SLURM_SUBMIT_DIR}" \
        --output="logs/bench_%j.out" --error="logs/bench_%j.out" \
        --wrap="scripts/record_benchmark.sh ${SLURM_JOB_ID} ${_bench_commit}" \
        >/dev/null \
        || echo "WARNING: could not queue benchmark recorder for job ${SLURM_JOB_ID}" >&2
    unset _bench_commit
fi
