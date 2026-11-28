#!/usr/bin/env bash
# =============================================================================
# run_pipeline.sh -- submit every stage of the p+C pion pipeline with one command.
#
#   N_PROTONS=1000 bash run_pipeline.sh            # functional test
#   N_PROTONS=1000 bash run_pipeline.sh --dry-run  # print the sbatch commands only
#   FORCE=1 bash run_pipeline.sh                   # redo stages 01-05 (see below)
#   FORCE_SIF=1 bash run_pipeline.sh               # also rebuild the image
#   N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh   # 4 chunks of 2.5e7 per energy
#
# Stages (each a Slurm job, chained with --dependency=afterok so each starts only
# after the previous one succeeded; afterok on the simulate array waits for all
# of its tasks):
#   00 build SIF  slurm/00_build_sif.slurm  skipped if the .sif exists and its
#                                           .sha256 verifies (unless FORCE_SIF=1)
#   01 download   slurm/01_download.slurm   arXiv sources + checksum check
#   02 parse      slurm/02_parse.slurm      data/processed/*.csv
#   03 simulate   slurm/03_simulate.slurm   array, one task per (beam momentum, chunk)
#   04 analyze    slurm/04_analyze.slurm    results/hist/*_N<N>.csv
#   05 compare    slurm/05_compare.slurm    FIG_DIR (scratch), results/benchmarks/
#   06 report     slurm/06_report.slurm     REPORT_DIR (results/report/: figures, summary.md)
#
# Settings (environment): N_PROTONS (default 1000), N_CHUNKS (default 1; N_PROTONS
# must divide by it), FORCE and FORCE_SIF (default 0)
# are passed to every stage. Each stage skips itself when its outputs for this N
# are newer than its inputs, and fails if a required input is missing
# (documents/flow_control.md). FORCE=1 reruns 01-06 regardless; it does not
# rebuild the image (~18 min, 8G), which needs FORCE_SIF=1.
# Other overrides (ENERGIES, SEED_BASE, PHYSICS_LIST, SBATCH_PARTITION, REPORT_DIR) are passed
# through as well, because every job is submitted with --export=ALL.
# A stage that fails cancels the stages after it (--kill-on-invalid-dep=yes).
# =============================================================================
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"
REPO="$(pwd)"

DRY_RUN=0
for arg in "$@"; do
    case "${arg}" in
        --dry-run|-n) DRY_RUN=1 ;;
        -h|--help) sed -n '2,30p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
        *) echo "Unknown option: ${arg} (use --dry-run or --help)" >&2; exit 2 ;;
    esac
done

export N_PROTONS="${N_PROTONS:-1000}"
export FORCE="${FORCE:-0}"
export FORCE_SIF="${FORCE_SIF:-0}"
export N_CHUNKS="${N_CHUNKS:-1}"
[[ "${N_PROTONS}" =~ ^[1-9][0-9]*$ ]] || { echo "ERROR: N_PROTONS must be a positive integer, got '${N_PROTONS}'" >&2; exit 2; }
[[ "${FORCE}" == 0 || "${FORCE}" == 1 ]] || { echo "ERROR: FORCE must be 0 or 1, got '${FORCE}'" >&2; exit 2; }
[[ "${FORCE_SIF}" == 0 || "${FORCE_SIF}" == 1 ]] || { echo "ERROR: FORCE_SIF must be 0 or 1, got '${FORCE_SIF}'" >&2; exit 2; }
[[ "${N_CHUNKS}" =~ ^[1-9][0-9]*$ ]] && (( N_CHUNKS <= 1000 && N_PROTONS % N_CHUNKS == 0 )) \
    || { echo "ERROR: N_CHUNKS must be 1..1000 and divide N_PROTONS=${N_PROTONS}, got '${N_CHUNKS}'" >&2; exit 2; }

# set -a exports everything in pipeline.env, so sbatch sees SBATCH_PARTITION
set -a
source config/pipeline.env
set +a

log() { echo "[$(date '+%H:%M:%S')] $*"; }

# --- checks before submitting ----------------------------------------------------
command -v sbatch >/dev/null || { echo "ERROR: sbatch not found (run this on the cluster)" >&2; exit 1; }
# benchmarks.md and results/ are written by the pipeline itself and are ignored here,
# as in the commit stamp of the benchmark hook and of stages 04/05.
if ! git diff --quiet HEAD -- . ':(exclude)documents/benchmarks.md' ':(exclude)results' 2>/dev/null; then
    echo "WARNING: the git tree has uncommitted changes to tracked files." >&2
    echo "         Outputs and benchmark entries record the commit as '$(git rev-parse --short HEAD)+dirty'," >&2
    echo "         so they cannot be traced to an exact version. Commit first for a reproducible run." >&2
fi
if [[ -n "${VIRTUAL_ENV:-}" ]]; then
    echo "NOTE: VIRTUAL_ENV=${VIRTUAL_ENV} is set; jobs inherit it, but every Python stage activates" >&2
    echo "      pion-pipeline itself and checks 'which python' (documents/AGENTS.md)." >&2
fi
mkdir -p logs

log "repo ${REPO} @ $(git rev-parse --short HEAD 2>/dev/null || echo unknown)"
log "N_PROTONS=${N_PROTONS} N_CHUNKS=${N_CHUNKS} FORCE=${FORCE} FORCE_SIF=${FORCE_SIF} partition=${SBATCH_PARTITION} dry-run=${DRY_RUN}"

# --- simulate resources from the scaling benchmark (documents/performance.md) -----------------
# Measured per task on batch (results/benchmarks/scaling_fit.csv): wall = a + b*N with
# a ~7 s and b = 22-32 us/proton (max 32.2 +- 1.9 us at 120 GeV/c). Estimate with
# a = 10 s, b = 36 us, request twice that, at least 10 min. cgroup memory peak (mostly page
# cache of the output file) was 462-538 MiB up to 1e6 protons per task, ~1.05 GiB at 1e7 and
# ~1.87 GiB at 2.5e7: request 1G / 2G / 3G.
N_CHUNK_PROTONS=$(( N_PROTONS / N_CHUNKS ))
read -r -a _energies <<< "${ENERGIES:-31 120 158}"
N_SIM_TASKS=$(( ${#_energies[@]} * N_CHUNKS ))
sim_est_s=$(awk -v n="${N_CHUNK_PROTONS}" 'BEGIN { printf "%d", 10 + 36e-6 * n }')
sim_time_min=$(( (2 * sim_est_s + 59) / 60 ))
if (( sim_time_min < 10 )); then sim_time_min=10; fi
SIM_RES=(--array="0-$(( N_SIM_TASKS - 1 ))" --time="${sim_time_min}"
         --mem="$( if (( N_CHUNK_PROTONS > 10000000 )); then echo 3G; elif (( N_CHUNK_PROTONS > 1000000 )); then echo 2G; else echo 1G; fi )")
if (( sim_est_s > 2700 )); then
    echo "WARNING: ${N_CHUNK_PROTONS} protons per task is estimated at $(( sim_est_s / 60 )) min, over the" >&2
    echo "         45-min target; raise N_CHUNKS (documents/performance.md)." >&2
fi
# Disk: ROOT output <= 24 MB per 1e6 protons and energy (documents/running_stages.md, "Disk"); need 2x on SIM_DIR.
sim_need_mb=$(( (N_PROTONS / 1000000 + 1) * 24 * ${#_energies[@]} * 2 ))
mkdir -p "${SIM_DIR}"
sim_free_mb=$(df -Pm "${SIM_DIR}" | awk 'NR==2 {print $4}')
if (( sim_free_mb < sim_need_mb )); then
    echo "ERROR: ${SIM_DIR} has ${sim_free_mb} MiB free, the run needs ~${sim_need_mb} MiB" >&2; exit 1
fi
log "simulate: ${N_SIM_TASKS} tasks of ${N_CHUNK_PROTONS} protons, request ${SIM_RES[*]} (estimated ${sim_est_s} s per task)"
log "SIM_DIR ${SIM_DIR}: ${sim_free_mb} MiB free, ~$(( sim_need_mb / 2 )) MiB of ROOT output expected"

# --- submit helper ---------------------------------------------------------------------
# submit <stage label> <dependency job id or ""> <script>; sets SUBMITTED_ID
declare -a JOB_IDS=() JOB_LABELS=()
fake_id=0
# submit <label> <dep> <script> [extra sbatch options...]
submit() {
    local label="$1" dep="$2" script="$3"; shift 3
    local cmd=(sbatch --parsable --export=ALL,N_PROTONS="${N_PROTONS}",N_CHUNKS="${N_CHUNKS}",FORCE="${FORCE}",FORCE_SIF="${FORCE_SIF}")
    [[ -n "${dep}" ]] && cmd+=(--dependency="afterok:${dep}" --kill-on-invalid-dep=yes)
    cmd+=("$@" "${script}")
    if (( DRY_RUN )); then
        fake_id=$((fake_id + 1))
        SUBMITTED_ID="<job${fake_id}>"
        echo "  ${label}: ${cmd[*]}"
    else
        SUBMITTED_ID="$("${cmd[@]}")"
        SUBMITTED_ID="${SUBMITTED_ID%%;*}"      # --parsable may append ";cluster"
        log "${label}: job ${SUBMITTED_ID}  (${cmd[*]})"
    fi
    JOB_IDS+=("${SUBMITTED_ID}"); JOB_LABELS+=("${label}")
}

(( DRY_RUN )) && echo "Dry run: these sbatch commands would be submitted (job IDs are placeholders):"

# --- 00 build SIF (only if needed) -------------------------------------------------------
dep=""
# same skip rule as slurm/00_build_sif.slurm (FORCE alone does not rebuild)
if [[ "${FORCE_SIF}" != 1 && -s "${SIF}" && -s "${SIF}.sha256" && "${SIF}.sha256" -nt "${SIF}" ]] \
   && { [[ ! -e "${IMAGE_TAR}" ]] || [[ "${SIF}" -nt "${IMAGE_TAR}" ]]; } \
   && sha256sum --check --status "${SIF}.sha256"; then
    log "00 build SIF: skipped, ${SIF} exists and matches ${SIF}.sha256"
else
    [[ "${FORCE_SIF}" == 1 ]] && log "00 build SIF: FORCE_SIF=1, rebuilding" \
                              || log "00 build SIF: ${SIF} missing, older than ${IMAGE_TAR} or failed its checksum, building"
    submit "00 build SIF" "" slurm/00_build_sif.slurm; dep="${SUBMITTED_ID}"
fi

# --- 01..05 ------------------------------------------------------------------------------
submit "01 download"  "${dep}"           slurm/01_download.slurm
submit "02 parse"     "${SUBMITTED_ID}"  slurm/02_parse.slurm
submit "03 simulate"  "${SUBMITTED_ID}"  slurm/03_simulate.slurm "${SIM_RES[@]}"
# analyze: 9 s / 19 s / 2.2 min at N = 1e6 / 1e7 / 1e8; peak memory reached 2.0 GiB at 1e8
# (job 713187, batches of 50k interactions plus page cache of the inputs), so 4G above 1e7.
ANA_RES=(); (( N_PROTONS > 10000000 )) && ANA_RES=(--mem=4G --time=00:30:00)
submit "04 analyze"   "${SUBMITTED_ID}"  slurm/04_analyze.slurm "${ANA_RES[@]}"
submit "05 compare"   "${SUBMITTED_ID}"  slurm/05_compare.slurm
submit "06 report"    "${SUBMITTED_ID}"  slurm/06_report.slurm

(( DRY_RUN )) && { echo "Dry run: nothing submitted."; exit 0; }

ids="$(IFS=,; echo "${JOB_IDS[*]}")"
echo
echo "Submitted ${#JOB_IDS[@]} stages:"
for i in "${!JOB_IDS[@]}"; do printf '  %-13s %s\n' "${JOB_LABELS[$i]}" "${JOB_IDS[$i]}"; done
echo
echo "Follow them with:"
echo "  squeue -u \$USER -j ${ids}"
echo "  sacct -j ${ids} --format=JobID,JobName%14,State,ExitCode,Elapsed,NodeList"
echo "Logs: logs/<stage>_<jobid>.out|.err (simulate: logs/sim_<jobid>_<task>.out); each job's"
echo "benchmark entry is appended to documents/benchmarks.md by a bench_<jobid> follow-up job."
