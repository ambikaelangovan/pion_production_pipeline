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
#                          FORCE=1 sbatch slurm/00_build_sif.slurm   # rebuild
set -euo pipefail
cd "${SLURM_SUBMIT_DIR}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends
source config/pipeline.env

command -v singularity >/dev/null || module load singularity   # adjust module name if needed
echo "singularity: $(singularity --version)"
echo "host: $(hostname)  date: $(date)"

[[ -f "${IMAGE_TAR}" ]] || { echo "ERROR: image tarball not found: ${IMAGE_TAR}" >&2; exit 1; }
if [[ -f "${SIF}" && "${FORCE:-0}" != 1 ]]; then
    echo "SIF already exists: ${SIF} (set FORCE=1 to rebuild)"; exit 0
fi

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
