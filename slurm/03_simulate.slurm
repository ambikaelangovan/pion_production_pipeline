#!/bin/bash
#SBATCH --job-name=sim_pC
#SBATCH --partition=batch     # override: SBATCH_PARTITION in config/pipeline.env (see README)
#SBATCH --array=0-2
#SBATCH --time=00:10:00       # sized for N <= ~1e6; run_pipeline.sh scales it with N (README "Benchmarks")
#SBATCH --mem=1G             # cgroup peak 462-538 MiB for N = 1e3-1e6 (results/benchmarks/scaling.csv)
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --output=logs/sim_%A_%a.out
#SBATCH --error=logs/sim_%A_%a.err
# =============================================================================
# 03_simulate.slurm -- Stage 3: simulate p + C -> X with g4na49 (Geant4)
#
# One array task per beam momentum. Task i runs ENERGIES[i] (default 31 120 158),
# read as beam MOMENTUM in GeV/c. g4na49's -e is Geant4 kinetic energy, so each
# momentum p is converted to T = sqrt(p^2 + m_p^2) - m_p before it is passed on
# (see documents/container.md). Each task writes one ROOT file plus a small
# run-info file to SIM_DIR.
#
# Usage (from the repo root):
#   mkdir -p logs
#   sbatch slurm/03_simulate.slurm                          # 1000 protons/energy
#   sbatch --export=ALL,N_PROTONS=10000 slurm/03_simulate.slurm
#   sbatch --time=00:30:00 --export=ALL,N_PROTONS=10000000 slurm/03_simulate.slurm  # larger N: raise --time
#   sbatch --export=ALL,FORCE=1 slurm/03_simulate.slurm     # overwrite outputs
#
# Flow control: fails if the image or its .sha256 is missing; skips a task whose
# .root and .runinfo.txt for this N exist and are newer than the image, unless
# FORCE=1 (documents/flow_control.md).
# =============================================================================
set -euo pipefail

# --- setup --------------------------------------------------------------------
cd "${SLURM_SUBMIT_DIR:?run this with sbatch from the repo root}"
source slurm/lib/benchmark_hook.sh   # records this job in documents/benchmarks.md when it ends
PROJECT_DIR="$(pwd)"
source config/pipeline.env                 # provides SIF (and optional overrides)

# Settings: each can be overridden in config/pipeline.env or with --export
read -r -a ENERGIES <<< "${ENERGIES:-31 120 158}"   # beam momenta, GeV/c, one per array task
N_PROTONS="${N_PROTONS:-1000}"             # beam protons per energy
TARGET="${TARGET:-C}"                      # g4na49 predefined target (carbon)
PARTICLE="${PARTICLE:-proton}"
SEED_BASE="${SEED_BASE:-1000}"             # run ID = SEED_BASE + task index
PHYSICS_LIST="${PHYSICS_LIST:-}"           # empty = g4na49 default (FTFP_BERT)
SIM_DIR="${SIM_DIR:-data/sim}"             # relative to repo root
FORCE="${FORCE:-0}"
G4NA49_DIR="${G4NA49_DIR:-/opt/build/g4numi}"   # inside the image (documents/container.md)

TASK="${SLURM_ARRAY_TASK_ID:?this script must be submitted as an array job}"
(( TASK < ${#ENERGIES[@]} )) || {
    echo "ERROR: array task ${TASK} has no energy (ENERGIES has ${#ENERGIES[@]} entries)" >&2
    exit 1
}
E="${ENERGIES[$TASK]}"                     # beam momentum p [GeV/c]; also the file-name tag
# Kinetic energy for -e. M_PROTON_GEV is G4Proton's PDG mass in the image
# (938.272013 MeV, printed by a test program on 2026-11-12), so Geant4 turns T
# back into exactly p. T is rounded to 1e-6 GeV (momentum error < 1e-6 GeV/c).
M_PROTON_GEV=0.938272013
T_KIN=$(awk -v p="${E}" -v m="${M_PROTON_GEV}" 'BEGIN { printf "%.6f", sqrt(p*p + m*m) - m }')
# Fixed (not job-ID based) so re-running the pipeline gives identical results.
# -x is g4na49's 2nd random seed. The 1st is the -e value: Geant4's
# /random/setSeeds keeps only its integer part (30, 119, 157 for 31/120/158 GeV/c),
# so the three momenta still get different seeds; see documents/container.md.
RUN_ID=$(( SEED_BASE + TASK ))

TAG="p${E}GeV_${TARGET}_N${N_PROTONS}"
OUT="${SIM_DIR}/${TAG}.root"
PARTIAL="${TAG}.partial.root"              # g4na49 writes here; renamed on success
INFO="${SIM_DIR}/${TAG}.runinfo.txt"

mkdir -p "${SIM_DIR}"

log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*"; }

log "task ${TASK}/${#ENERGIES[@]}: ${PARTICLE} on ${TARGET} at p = ${E} GeV/c (T = ${T_KIN} GeV), N=${N_PROTONS}, run ID ${RUN_ID}"
log "job ${SLURM_ARRAY_JOB_ID:-?}_${TASK} on $(hostname)"

# --- flow control (documents/flow_control.md) ------------------------------------
# Required: the image and its checksum file. The full sha256 check (~8 s for
# 2.2 GiB) is done by run_pipeline.sh and slurm/00_build_sif.slurm, not here,
# because reading the whole image would add ~2.2 GiB of page cache to this
# task's cgroup memory peak. Here: both files exist, the .sha256 names this .sif
# and is newer than it (a rebuilt image without a new checksum fails).
source slurm/lib/flow.sh
FLOW_STAGE="03 simulate task ${TASK} (p=${E} GeV/c, N=${N_PROTONS})"
flow_require "build the image with slurm/00_build_sif.slurm (or run_pipeline.sh)" "${SIF}" "${SIF}.sha256"
[[ "$(awk '{print $2}' "${SIF}.sha256")" == "${SIF}" ]] \
    || flow_die "${SIF}.sha256 does not name ${SIF}; regenerate it with slurm/00_build_sif.slurm (FORCE_SIF=1)"
[[ "${SIF}.sha256" -nt "${SIF}" ]] \
    || flow_die "${SIF}.sha256 is older than ${SIF} (image changed after its checksum); rebuild with FORCE_SIF=1"
# Skip if both outputs exist and are newer than the image. Settings that are not
# in the file name (SEED_BASE, PHYSICS_LIST, TARGET, PARTICLE) are not compared:
# after changing them, submit with FORCE=1.
flow_skip_if_current --outputs "${OUT}" "${INFO}" --inputs "${SIF}"

command -v singularity >/dev/null || module load singularity   # match 00_build_sif.slurm

# --- build the g4na49 command -------------------------------------------------
# Flags: see documents/container.md
#   -t target  -p beam particle  -e kinetic energy [GeV]  -n events  -y no prompt
#   -f output file name  -k output directory  -x run ID  -l physics list
g4_args=( -t "${TARGET}" -p "${PARTICLE}" -e "${T_KIN}" -n "${N_PROTONS}" -y
          -f "${PARTIAL}" -k "/work/${SIM_DIR}" -x "${RUN_ID}" )
[[ -n "${PHYSICS_LIST}" ]] && g4_args+=( -l "${PHYSICS_LIST}" )

log "command: g4na49 ${g4_args[*]}"
rm -f "${SIM_DIR}/${PARTIAL}"

# --- per-task temp directory -------------------------------------------------
# ROOT's interpreter (Cling, loaded by g4na49) needs a writable TMPDIR. The
# host TMPDIR (e.g. /local/scr/...) is not visible inside the container, which
# caused "error: unable to make temporary file", so give each task its own
# directory inside the bound repo and remove it when the task ends.
TASK_TMP="${SIM_DIR}/.tmp_${SLURM_ARRAY_JOB_ID:-${SLURM_JOB_ID:-local}}_${TASK}"
mkdir -p "${TASK_TMP}"
trap 'rm -rf "${TASK_TMP:?}"' EXIT

# --- run ----------------------------------------------------------------------
# --bind repo -> /work so the container can write into SIM_DIR
# </dev/null: if g4na49 ever asks a question anyway, it fails instead of hanging
start=$(date +%s.%N)
# Inside the container: add g4na49's library folder to LD_LIBRARY_PATH, then
# run it. $0 = G4NA49_DIR, "$@" = the g4na49 arguments (passed safely, no quoting issues).
SINGULARITYENV_TMPDIR="/work/${TASK_TMP}" \
singularity exec --bind "${PROJECT_DIR}:/work" --pwd /work "${SIF}" \
    bash -c 'export LD_LIBRARY_PATH="$0:${LD_LIBRARY_PATH:-}"; exec "$0/g4na49" "$@"' \
    "${G4NA49_DIR}" "${g4_args[@]}" < /dev/null
elapsed=$(awk -v a="${start}" -v b="$(date +%s.%N)" 'BEGIN { printf "%.2f", b - a }')   # g4na49 wall time, s

# --- peak memory ----------------------------------------------------------------
# memory.peak of this job's cgroup (cgroup v2) is the whole task's peak memory:
# every process (bash, singularity, g4na49) plus page cache, e.g. pages read
# from the .sif. That total is what Slurm checks --mem against, so it is the
# right number for sizing --mem (a safe upper bound: the kernel reclaims page
# cache before an out-of-memory kill; job 625381 peaked at ~529 MiB while
# g4na49's own memory was ~86 MiB). It is exact even for tasks shorter than sacct's
# 30 s sampling interval (where MaxRSS can read 0), but it is not g4na49's own
# RSS. Reads the job_<id> cgroup (where the --mem limit applies), else this
# task's own; if neither is readable, records n/a and carries on.
peak_mem_bytes=n/a; peak_mem_mib=n/a
cg="$(awk -F: '$1 == "0" {print $3}' /proc/self/cgroup 2>/dev/null || true)"
cg_candidates=()
[[ "${cg}" =~ ^(.*/job_[0-9]+)(/|$) ]] && cg_candidates+=("/sys/fs/cgroup${BASH_REMATCH[1]}")
[[ -n "${cg}" ]] && cg_candidates+=("/sys/fs/cgroup${cg}")
for d in "${cg_candidates[@]}"; do
    if [[ -r "${d}/memory.peak" ]]; then
        peak_mem_bytes="$(< "${d}/memory.peak")"
        peak_mem_mib="$(awk -v b="${peak_mem_bytes}" 'BEGIN { printf "%.1f", b / 1048576 }')"
        log "peak memory ${peak_mem_mib} MiB from ${d}/memory.peak"
        break
    fi
done
[[ "${peak_mem_bytes}" != n/a ]] || log "WARNING: cgroup memory.peak not found; recording peak memory as n/a"

# --- check the output and finish -----------------------------------------------
[[ -s "${SIM_DIR}/${PARTIAL}" ]] || {
    log "ERROR: g4na49 finished but ${SIM_DIR}/${PARTIAL} is missing or empty"
    exit 1
}
mv "${SIM_DIR}/${PARTIAL}" "${OUT}"

# small provenance file next to the output, read by later stages
cat > "${INFO}" <<EOF
beam_momentum_GeV_c=${E}
kinetic_energy_GeV=${T_KIN}
proton_mass_GeV=${M_PROTON_GEV}
n_protons=${N_PROTONS}
target=${TARGET}
particle=${PARTICLE}
run_id=${RUN_ID}
physics_list=${PHYSICS_LIST:-default}
sif=${SIF}
job=${SLURM_ARRAY_JOB_ID:-?}_${TASK}
host=$(hostname)
date=$(date '+%Y-%m-%d %H:%M:%S')
elapsed_s=${elapsed}
peak_mem_cgroup_bytes=${peak_mem_bytes}
peak_mem_cgroup_mib=${peak_mem_mib}
output=${OUT}
output_bytes=$(stat -c %s "${OUT}")
EOF

log "done in ${elapsed}s (peak memory ${peak_mem_mib} MiB) -> ${OUT} ($(du -h "${OUT}" | cut -f1))"
