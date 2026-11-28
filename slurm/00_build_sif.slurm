#!/bin/bash

#SBATCH --job-name=build_sif
#SBATCH --partition=batch     # override: SBATCH_PARTITION in config/pipeline.env (see README)
#SBATCH --time=01:00:00
#SBATCH --mem=8G
#SBATCH --cpus-per-task=2
#SBATCH --output=logs/build_sif_%j.out
#SBATCH --error=logs/build_sif_%j.err
# Build the Singularity image (.sif) from the docker-archive tarball.
# Usage (from repo root):  sbatch slurm/00_build_sif.slurm
#                          FORCE_SIF=1 sbatch slurm/00_build_sif.slurm   # rebuild
# Skipped when the .sif and its .sha256 exist, the .sha256 is newer than the
# .sif and verifies, and the .sif is newer than the tarball (if the tarball is
# present). FORCE=1 does NOT rebuild (it reruns stages 01-05); FORCE_SIF=1 does.
# A build needs the tarball; if it is missing the job fails.
set -euo pipefail
cd "${SLURM_SUBMIT_DIR}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends
source slurm/lib/flow.sh
FLOW_STAGE="00 build SIF"
source config/pipeline.env

FORCE_SIF="${FORCE_SIF:-0}"
flow_log "job ${SLURM_JOB_ID:-?} on $(hostname), FORCE_SIF=${FORCE_SIF} (FORCE=${FORCE:-0} has no effect here)"

# --- skip if the image is present, verified and up to date -----------------------
if [[ "${FORCE_SIF}" != 1 && -s "${SIF}" && -s "${SIF}.sha256" && "${SIF}.sha256" -nt "${SIF}" ]] \
   && { [[ ! -e "${IMAGE_TAR}" ]] || [[ "${SIF}" -nt "${IMAGE_TAR}" ]]; }; then
    if sha256sum --check --status "${SIF}.sha256"; then
        flow_log "SKIP (${FLOW_STAGE}): ${SIF} exists, is newer than its tarball and matches ${SIF}.sha256 (FORCE_SIF=1 to rebuild)"
        exit 0
    fi
    flow_log "RUN (${FLOW_STAGE}): ${SIF} does not match ${SIF}.sha256, rebuilding"
elif [[ "${FORCE_SIF}" == 1 ]]; then
    flow_log "RUN (${FLOW_STAGE}): FORCE_SIF=1, rebuilding"
else
    flow_log "RUN (${FLOW_STAGE}): ${SIF} or ${SIF}.sha256 missing, or older than ${IMAGE_TAR}"
fi
flow_require "copy the docker-archive tarball to IMAGE_TAR (config/pipeline.env, README 'Reproduce', step 3)" "${IMAGE_TAR}"

command -v singularity >/dev/null || module load singularity   # adjust module name if needed
echo "singularity: $(singularity --version)"

# Singularity unpacks into /tmp by default, which is often too small on compute nodes
export SINGULARITY_TMPDIR="${CONTAINER_DIR}/tmp"
export SINGULARITY_CACHEDIR="${CONTAINER_DIR}/cache"
mkdir -p "${SINGULARITY_TMPDIR}" "${SINGULARITY_CACHEDIR}"

echo "input:  $(sha256sum "${IMAGE_TAR}")"
partial="${SIF%.sif}.partial.sif"
rm -f "${partial}"
singularity build "${partial}" "docker-archive://${IMAGE_TAR}"
mv "${partial}" "${SIF}"                 # only a finished build gets the real name

sha256sum "${SIF}" | tee "${SIF}.sha256"
rm -rf "${SINGULARITY_TMPDIR}"
echo "done: ${SIF} ($(du -h "${SIF}" | cut -f1))"
