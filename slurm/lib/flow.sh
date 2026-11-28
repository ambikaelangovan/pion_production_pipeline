#!/bin/bash
# Flow control shared by the stage scripts in slurm/ (documents/flow_control.md).
# Source it after `cd "${SLURM_SUBMIT_DIR}"`:
#     source slurm/lib/flow.sh
#     FLOW_STAGE="04 analyze"
#     flow_require "run slurm/03_simulate.slurm first" data/sim/p31GeV_C_N1000.root ...
#     flow_skip_if_current --outputs <files...> --inputs <files...>
#
# Rules, applied in this order by every stage:
#   1. Required inputs are checked first. If any is missing or empty, the stage
#      lists every missing file, says how to produce it and exits 1 (so the
#      stages after it in run_pipeline.sh are cancelled). A missing input is an
#      error even if the outputs already exist.
#   2. The stage is skipped (exit 0, "SKIP" in the log) when every output exists,
#      is non-empty and is newer than every input, unless FORCE=1.
#      Otherwise the log says why it runs: FORCE=1, which output is missing, or
#      which input is newer than which output.
# "Newer" compares modification times at full (nanosecond) resolution (bash -nt).

FORCE="${FORCE:-0}"
FLOW_STAGE="${FLOW_STAGE:-stage}"

# Any command that fails under `set -e` is reported with its line, so a stage never
# exits non-zero without a message (download job 712845 did, before this trap).
# -E: the trap also fires inside functions.
set -E
# $? is saved first (a command substitution would reset it). The message goes to fd 2 with
# >&2, never `tee /dev/stderr`: reopening /dev/stderr truncates the job's .err file and
# erased a Python traceback (job 713001).
trap '_flow_rc=$?; _flow_msg="[$(date "+%Y-%m-%d %H:%M:%S")] ERROR (${FLOW_STAGE}): command failed with exit ${_flow_rc} at ${BASH_SOURCE[0]:-?}:${LINENO}: ${BASH_COMMAND}"; echo "${_flow_msg}" >&2; echo "${_flow_msg}"' ERR

flow_log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*"; }

# flow_die <message...>: error to stderr and stdout (both logs), exit 1
flow_die() {
    local msg="[$(date '+%Y-%m-%d %H:%M:%S')] ERROR (${FLOW_STAGE}): $*"
    echo "${msg}" >&2
    echo "${msg}"
    exit 1
}

# flow_require <hint> <path...>: every path must exist and be non-empty
# (a directory must contain at least one entry). Lists all missing paths at once.
flow_require() {
    local hint="$1"; shift
    local missing=() p
    for p in "$@"; do
        if [[ -d "${p}" ]]; then
            [[ -n "$(ls -A "${p}" 2>/dev/null)" ]] || missing+=("${p} (empty directory)")
        elif [[ ! -e "${p}" ]]; then
            missing+=("${p}")
        elif [[ ! -s "${p}" ]]; then
            missing+=("${p} (empty file)")
        fi
    done
    if (( ${#missing[@]} )); then
        local m
        for m in "${missing[@]}"; do echo "  missing required input: ${m}" >&2; echo "  missing required input: ${m}"; done
        flow_die "${#missing[@]} required input(s) missing; ${hint}"
    fi
}

# flow_outputs_current --outputs <o...> --inputs <i...>
# Returns 0 if all outputs exist, are non-empty and are newer than all inputs.
# Sets FLOW_REASON to the first reason they are not.
flow_outputs_current() {
    local outs=() ins=() mode=""
    while (($#)); do
        case "$1" in
            --outputs) mode=o ;;
            --inputs) mode=i ;;
            *) [[ "${mode}" == o ]] && outs+=("$1") || ins+=("$1") ;;
        esac
        shift
    done
    local o i
    # /sciclone/home is NFSv4: stat() (and so -nt) may return attributes this node
    # cached up to ~60 s ago, so a file changed from another node can look old
    # (test analyze_touch_run, job 712651). open() revalidates them (NFS
    # close-to-open consistency), so open every file once before comparing.
    for o in "${outs[@]}" "${ins[@]}"; do
        if [[ -f "${o}" ]]; then : < "${o}"; elif [[ -d "${o}" ]]; then ls -A "${o}" >/dev/null; fi
    done 2>/dev/null
    for o in "${outs[@]}"; do
        if [[ ! -s "${o}" ]]; then FLOW_REASON="output ${o} is missing or empty"; return 1; fi
    done
    for o in "${outs[@]}"; do
        for i in "${ins[@]}"; do
            if [[ ! "${o}" -nt "${i}" ]]; then FLOW_REASON="input ${i} is newer than output ${o}"; return 1; fi
        done
    done
    FLOW_REASON="all ${#outs[@]} outputs are newer than all ${#ins[@]} inputs"
    return 0
}

# flow_skip_if_current --outputs <o...> --inputs <i...>
# Exits 0 with a SKIP line if the outputs are current and FORCE != 1;
# otherwise logs why the stage runs and returns.
flow_skip_if_current() {
    if flow_outputs_current "$@"; then
        if [[ "${FORCE}" == 1 ]]; then
            flow_log "RUN (${FLOW_STAGE}): FORCE=1, rerunning although ${FLOW_REASON}"
            return 0
        fi
        flow_log "SKIP (${FLOW_STAGE}): ${FLOW_REASON}; nothing to do (FORCE=1 to rerun)"
        exit 0
    fi
    flow_log "RUN (${FLOW_STAGE}): ${FLOW_REASON}"
}

# flow_require_space <dir> <MiB>: fail unless the filesystem holding <dir> has at least
# <MiB> free, and (Lustre) the user's block quota, if one is set, leaves that much.
flow_require_space() {
    local dir="$1" need="$2" avail quota_line used limit
    avail=$(df -Pm "${dir}" | awk 'NR==2 {print $4}')
    [[ "${avail}" =~ ^[0-9]+$ ]] || flow_die "cannot read free space of ${dir}"
    (( avail >= need )) || flow_die "only ${avail} MiB free on the filesystem of ${dir}, need ${need} MiB"
    if command -v lfs >/dev/null 2>&1 && quota_line=$(lfs quota -q -u "$(id -un)" "${dir}" 2>/dev/null | head -1); then
        read -r _ used _ limit _ <<< "${quota_line}"
        used="${used%\*}"
        if [[ "${limit}" =~ ^[0-9]+$ && "${limit}" -gt 0 && "${used}" =~ ^[0-9]+$ ]]; then
            (( (limit - used) / 1024 >= need )) || flow_die "Lustre quota leaves $(( (limit - used) / 1024 )) MiB in ${dir}, need ${need} MiB"
        fi
    fi
    flow_log "space check: ${avail} MiB free for ${dir} (need ${need} MiB)"
}
