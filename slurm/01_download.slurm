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
# runs as a job like every other stage.
# Required inputs: config/data_sources.tsv and data/raw/checksums.sha256 (the
# tracked manifest; restore it with `git checkout data/raw/checksums.sha256`).
# Skipped when every data/raw/extracted/<dataset> directory is newer than both
# (documents/flow_control.md). FORCE=1 downloads the sources again.
# Usage (from the repo root):  sbatch slurm/01_download.slurm
# =============================================================================
set -euo pipefail

cd "${SLURM_SUBMIT_DIR:?run this with sbatch from the repo root}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends
source slurm/lib/flow.sh
FLOW_STAGE="01 download"

flow_log "job ${SLURM_JOB_ID:-?} on $(hostname), FORCE=${FORCE}"
TSV=config/data_sources.tsv
MANIFEST=data/raw/checksums.sha256
flow_require "restore it from git (git checkout ${MANIFEST} ${TSV}); to start a new manifest deliberately run scripts/01_download_data.sh --new-manifest" \
    "${TSV}" "${MANIFEST}"

# outputs: one extracted directory per dataset in the TSV (made after the checksum
# check) and the downloaded archive. The archives keep the server's (2021) dates,
# so only their presence is checked; the extracted directories carry the time.
outputs=(); archives_missing=()
while IFS=$'\t' read -r dataset_id filename _; do
    [[ -z "${dataset_id}" || "${dataset_id}" == \#* ]] && continue
    outputs+=("data/raw/extracted/${dataset_id}")
    [[ -s "data/raw/${filename}" ]] || archives_missing+=("data/raw/${filename}")
done < "${TSV}"
if (( ${#archives_missing[@]} )); then
    flow_log "RUN (${FLOW_STAGE}): archive(s) missing: ${archives_missing[*]}"
else
    flow_skip_if_current --outputs "${outputs[@]}" --inputs "${TSV}" "${MANIFEST}"
fi

args=()
[[ "${FORCE}" == 1 ]] && args+=(--force)
bash scripts/01_download_data.sh "${args[@]}"
echo "[$(date '+%Y-%m-%d %H:%M:%S')] done"
