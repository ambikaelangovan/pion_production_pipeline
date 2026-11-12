#!/bin/bash
# Append a benchmark entry for a finished Slurm job to documents/benchmarks.md,
# using scheduler accounting (sacct/scontrol) rather than estimates.
# Usage (from repo root):  scripts/record_benchmark.sh <jobid> [git-commit]
#                          FORCE=1 scripts/record_benchmark.sh <jobid>   # re-record
# <jobid> may be a plain job, an array task (<array>_<task>, or its raw job ID),
# or an array's parent ID, which records one entry per task.
# FORCE=1 replaces an existing entry in place and keeps its hand-written
# "Environment / notes" row (and its recorded commit, if none is given).
# Normally run automatically by slurm/lib/benchmark_hook.sh after each job ends.
set -euo pipefail
cd "$(dirname "$0")/.."

jobid="${1:?usage: $0 <jobid> [git-commit]}"
commit="${2:-unknown}"
out=documents/benchmarks.md
fmt=JobID,JobName,Cluster,Partition,NodeList,AllocCPUS,ReqMem,ReqTRES,AllocTRES,Timelimit,Elapsed,TotalCPU,MaxRSS,MaxDiskRead,MaxDiskWrite,State,ExitCode,Submit,Start,End,SubmitLine,WorkDir,JobIDRaw

# Accounting can lag a few seconds behind job completion; wait until it is final.
# Array tasks are listed as <array>_<task>; JobIDRaw (field 23) holds each task's
# own job ID, which is what $SLURM_JOB_ID is inside the task.
for _ in $(seq 1 24); do
    rows="$(sacct -j "${jobid}" -n -P --format="${fmt}" 2>/dev/null || true)"
    # Array parent ID: record each task separately. Checked before JobIDRaw
    # because one task's raw ID equals the parent ID.
    tasks="$(awk -F'|' -v id="${jobid}" '$1 ~ ("^" id "_[0-9]+$") {print $1}' <<<"${rows}")"
    if [[ -n "${tasks}" ]]; then
        for task in ${tasks}; do "$0" "${task}" "${commit}"; done
        exit 0
    fi
    state="$(awk -F'|' -v id="${jobid}" '$1==id || $23==id {print $16; exit}' <<<"${rows}")"
    [[ -n "${state}" && ! "${state}" =~ ^(PENDING|RUNNING|REQUEUED|SUSPENDED|COMPLETING) ]] && break
    sleep 5
done
[[ -n "${state:-}" ]] || { echo "ERROR: no accounting data for job ${jobid}" >&2; exit 1; }
# Name the entry by the ID sacct displays (e.g. 574006_1), matching the log file names.
jobid="$(awk -F'|' -v id="${jobid}" '$1==id || $23==id {print $1; exit}' <<<"${rows}")"

# One "key=value" per line: job-level fields plus the step maxima for memory and disk I/O.
summary="$(awk -F'|' -v id="${jobid}" '
    function mib(v,   n, u) {            # sacct sizes (e.g. 8387344K, 8G) -> MiB
        if (v == "") return 0
        n = v + 0; u = substr(v, length(v))
        if (u == "K") return n / 1024; if (u == "M") return n
        if (u == "G") return n * 1024;  if (u == "T") return n * 1048576
        return n / 1048576
    }
    $1 == id && !seen++ {
        print "name="$2; print "cluster="$3; print "partition="$4; print "nodes="$5
        print "cpus="$6; print "reqmem="$7; print "reqtres="$8; print "alloctres="$9
        print "timelimit="$10; print "elapsed="$11; print "totalcpu="$12
        print "state="$16; print "exit="$17; print "submit="$18; print "start="$19
        print "end="$20; print "submitline="$21; print "workdir="$22
    }
    { r = mib($13); if (r > rss) rss = r
      d = mib($14); if (d > rd) rd = d
      w = mib($15); if (w > wr) wr = w }
    END { printf "maxrss_mib=%.0f\nread_mib=%.0f\nwrite_mib=%.0f\n", rss, rd, wr }
' <<<"${rows}")"
get() { sed -n "s/^$1=//p" <<<"${summary}" | head -1; }

secs() {   # [D-]HH:MM:SS[.mmm] or MM:SS[.mmm] -> seconds
    awk -v t="$1" 'BEGIN {
        d = 0; if (index(t, "-")) { split(t, a, "-"); d = a[1]; t = a[2] }
        n = split(t, p, ":"); s = 0; for (i = 1; i <= n; i++) s = s * 60 + p[i]
        printf "%.0f", d * 86400 + s }'
}
human() { awk -v m="$1" 'BEGIN { if (m >= 1024) printf "%.2f GiB", m/1024; else printf "%.0f MiB", m }'; }
pct()   { awk -v a="$1" -v b="$2" 'BEGIN { if (b > 0) printf "%.0f%%", 100*a/b; else print "n/a" }'; }

elapsed_s="$(secs "$(get elapsed)")"
cpu_s="$(secs "$(get totalcpu)")"
cpus="$(get cpus)"
reqmem_mib="$(awk -v v="$(get reqmem)" 'BEGIN {
    n = v + 0; u = substr(v, length(v))
    if (u == "K") n /= 1024; else if (u == "G") n *= 1024; else if (u == "T") n *= 1048576
    print n }')"
maxrss="$(get maxrss_mib)"
gpus="$(grep -o 'gres/gpu[^,]*' <<<"$(get alloctres)" || true)"
wait_s=$(( $(date -d "$(get start)" +%s) - $(date -d "$(get submit)" +%s) ))

node="$(get nodes)"; node="${node%%,*}"
hw="$(scontrol show node "${node}" 2>/dev/null || true)"
node_cpus="$(grep -o 'CPUTot=[0-9]*' <<<"${hw}" | cut -d= -f2)"
node_mem="$(grep -o 'RealMemory=[0-9]*' <<<"${hw}" | cut -d= -f2)"
node_os="$(sed -n 's/^ *OS=\(.*\) #.*/\1/p' <<<"${hw}")"
node_desc="n/a"
[[ -n "${node_cpus}" ]] && node_desc="${node_cpus} CPUs, $(human "${node_mem}") RAM, ${node_os}"

entry="$(cat <<EOF
## ${jobid} — $(get name) ($(date -d "$(get start)" +%F))

| Field | Value |
| --- | --- |
| Command | \`$(get submitline)\` |
| Working dir / commit | \`$(get workdir)\` @ \`${commit}\` |
| Cluster / partition / node(s) | $(get cluster) / $(get partition) / $(get nodes) |
| Node hardware | ${node_desc} |
| Requested | ${cpus} CPU, $(get reqmem) memory, ${gpus:-no} GPU, $(get timelimit) time limit |
| Wall-clock time | $(get elapsed) ($(pct "${elapsed_s}" "$(secs "$(get timelimit)")") of limit) |
| CPU time | $(get totalcpu) ($(pct "${cpu_s}" "$((elapsed_s * cpus))") CPU efficiency) |
| Peak memory (MaxRSS) | $(human "${maxrss}") ($(pct "${maxrss}" "${reqmem_mib}") of request) |
| Disk read / write (max step) | $(human "$(get read_mib)") / $(human "$(get write_mib)") |
| Submitted / started / ended | $(get submit) / $(get start) / $(get end) (queue wait ${wait_s} s) |
| State / exit code | $(get state) / $(get exit) |
| Logs | \`logs/*_${jobid}.out\`, \`logs/*_${jobid}.err\` |
| Environment / notes | _to be completed: container or Conda env, input size, observations_ |
EOF
)"

# Serialise concurrent writers (several jobs may finish at once).
exec 9>>"${out}"
flock 9
if grep -q "^## ${jobid} " "${out}"; then
    [[ "${FORCE:-0}" == 1 ]] || { echo "job ${jobid} already recorded in ${out} (set FORCE=1 to replace it)"; exit 0; }
    # Replace the existing entry in place, keeping its hand-written notes row
    # and, when no commit was passed, its recorded commit.
    tmp="$(mktemp "${out}.XXXXXX")"
    ENTRY="${entry}" awk -v head="## ${jobid} " -v keepcommit="$([[ "${commit}" == unknown ]] && echo 1)" '
        BEGIN { n = split(ENVIRON["ENTRY"], new, "\n") }
        function flush(   i, line) {
            for (i = 1; i <= n; i++) {
                line = new[i]
                if (line ~ /^\| Environment \/ notes \|/ && notes != "") line = notes
                if (line ~ /^\| Working dir \/ commit \|/ && keepcommit && wd != "") line = wd
                print line
            }
            notes = wd = ""
        }
        index($0, head) == 1     { inside = 1; next }
        inside && /^## /         { flush(); print ""; inside = 0 }
        inside && /^\| Environment \/ notes \|/ && !/_to be completed/ { notes = $0 }
        inside && /^\| Working dir \/ commit \|/ { wd = $0 }
        !inside                  { print }
        END { if (inside) flush() }
    ' "${out}" >"${tmp}"
    cat "${tmp}" >"${out}"; rm -f "${tmp}"
    echo "replaced entry for job ${jobid} in ${out}"
else
    printf '\n%s\n' "${entry}" >>"${out}"
    echo "recorded job ${jobid} in ${out}"
fi
