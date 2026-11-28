#!/bin/bash
# Source near the top of every job script in slurm/ (after `cd "${SLURM_SUBMIT_DIR}"`):
#     source slurm/lib/benchmark_hook.sh
# It queues a tiny follow-up job that starts once this job ends (any outcome,
# including failure, timeout or cancellation) and appends its sacct figures to
# documents/benchmarks.md via scripts/record_benchmark.sh.
# Set NO_BENCHMARK=1 at submission to skip recording.
# The recorder runs on the same partition as the job it records.

if [[ -n "${SLURM_JOB_ID:-}" && "${NO_BENCHMARK:-0}" != 1 ]]; then
    _bench_commit="$(git -C "${SLURM_SUBMIT_DIR}" rev-parse --short HEAD 2>/dev/null || echo unknown)"
    # Ignore the pipeline's own records: earlier jobs' entries in benchmarks.md and
    # files in results/ would otherwise mark every later job of a run "+dirty".
    if ! git -C "${SLURM_SUBMIT_DIR}" diff --quiet HEAD -- . ':(exclude)documents/benchmarks.md' ':(exclude)results' 2>/dev/null; then
        _bench_commit="${_bench_commit}+dirty"
    fi
    # Array tasks: record by <array>_<task>. SLURM_JOB_ID is the task's raw ID,
    # and for one task that equals the array ID, which would record every task.
    # The dependency below still waits on this task alone.
    _bench_id="${SLURM_JOB_ID}"
    if [[ -n "${SLURM_ARRAY_TASK_ID:-}" ]]; then
        _bench_id="${SLURM_ARRAY_JOB_ID}_${SLURM_ARRAY_TASK_ID}"
    fi
    sbatch --quiet --parsable \
        --dependency="afterany:${SLURM_JOB_ID}" \
        --job-name="bench_${SLURM_JOB_ID}" \
        --partition="${SLURM_JOB_PARTITION:-batch}" \
        --time=00:05:00 --mem=256M --cpus-per-task=1 \
        --chdir="${SLURM_SUBMIT_DIR}" \
        --output="logs/bench_%j.out" --error="logs/bench_%j.out" \
        --wrap="scripts/record_benchmark.sh ${_bench_id} ${_bench_commit}" \
        >/dev/null \
        || echo "WARNING: could not queue benchmark recorder for job ${_bench_id}" >&2
    unset _bench_commit _bench_id
fi
