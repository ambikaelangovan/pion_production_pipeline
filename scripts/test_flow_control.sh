#!/usr/bin/env bash
# =============================================================================
# test_flow_control.sh -- exercise the skip / run / fail rules of every stage
# (documents/flow_control.md). Run from the repo root on the login node; every
# case is a real `sbatch --wait` job on the batch partition (recorded by the
# benchmark hook), so the login node only waits.
#
#   bash scripts/test_flow_control.sh [case ...]      # default: all cases
#
# WARNING: the failure cases temporarily MOVE real inputs aside (the image, its
# .sha256 and tarball, the raw-data manifest, extracted sources, ROOT files,
# histograms) and move them back afterwards, also on Ctrl-C (EXIT trap). Do not
# run it while other pipeline jobs are queued or running.
# Prints one line per case: name, expected, observed, job ID, key log line.
# =============================================================================
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
set -a; source config/pipeline.env; set +a      # SIF, IMAGE_TAR, SBATCH_PARTITION
N=1000
RESULTS="${RESULTS:-logs/flow_control_tests.tsv}"
mkdir -p logs

if squeue -h -u "${USER}" -o '%j' | grep -Eq '^(sim_pC|analyze|compare|parse|download|build_sif)$'; then
    echo "ERROR: pipeline jobs are queued or running; wait for them first" >&2; exit 1
fi

# --- move files aside and always restore them --------------------------------
declare -a MOVED=()
aside() { local f; for f in "$@"; do mv "${f}" "${f}.flowtest_aside" && MOVED+=("${f}"); done; }
restore() {
    local f
    for f in "${MOVED[@]}"; do
        if [[ -e "${f}.flowtest_aside" ]]; then
            rm -rf "${f}"                 # a stage may have re-created it (e.g. a re-download)
            mv "${f}.flowtest_aside" "${f}"
        fi
    done
    MOVED=()
}
trap restore EXIT

# --- run one stage job and classify it ------------------------------------------
# run_case <name> <expected SKIP|RUN|FAIL> <sbatch args...>
run_case() {
    local name="$1" expect="$2"; shift 2
    local out id rc state log observed key
    out="$(sbatch --wait --parsable "$@" 2>&1)"; rc=$?
    id="$(echo "${out}" | grep -Eo '^[0-9]+' | head -1)"
    state="$(sacct -X -n -P -j "${id}" -o State,ExitCode | sort -u | tr '\n' ' ')"
    log="$(ls logs/*_"${id}"*.out 2>/dev/null | grep -v bench_ | sort)"
    if grep -hq 'ERROR' ${log} 2>/dev/null && (( rc != 0 )); then observed=FAIL
    elif grep -hq 'SKIP (' ${log} 2>/dev/null && ! grep -hq 'RUN (' ${log}; then observed=SKIP
    elif grep -hq 'RUN (' ${log} 2>/dev/null && (( rc == 0 )); then observed=RUN
    else observed="?(rc=${rc})"
    fi
    key="$(grep -h -E 'SKIP \(|RUN \(|ERROR|missing required' ${log} 2>/dev/null | sed 's/^\[[^]]*\] //' | sort -u | head -4 | paste -sd'|')"
    local verdict=PASS; [[ "${observed}" == "${expect}" ]] || verdict=FAIL
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "${name}" "${expect}" "${observed}" "${verdict}" "${id}" "${state}" "${key}" \
        | tee -a "${RESULTS}"
}

S=(--export=ALL,N_PROTONS=${N},FORCE=0,FORCE_SIF=0)
SF=(--export=ALL,N_PROTONS=${N},FORCE=1,FORCE_SIF=0)
# analyze_force_run and analyze_touch_run run on the same node, so the second job
# sees that node's NFS attribute cache from the first (the case that failed in 712651)
PIN=(--nodelist="${FLOW_TEST_NODE:-bo10}")
ALL_CASES=(
  build_skip build_force_skip build_no_tar_fail
  download_skip download_no_manifest_fail download_no_archive_run
  parse_run parse_skip parse_no_raw_fail
  sim_skip sim_force_run sim_no_sif_fail sim_no_sha_fail
  analyze_run analyze_skip analyze_force_run analyze_touch_run
  analyze_no_31_fail analyze_no_120_fail analyze_no_158_fail
  compare_run compare_skip compare_no_hist_fail compare_wrong_n_fail
)
cases=("$@"); (( ${#cases[@]} )) || cases=("${ALL_CASES[@]}")
printf 'case\texpected\tobserved\tverdict\tjob\tstate\tlog\n' | tee -a "${RESULTS}"

for c in "${cases[@]}"; do
  case "${c}" in
    build_skip)          run_case "$c" SKIP "${S[@]}"  slurm/00_build_sif.slurm ;;
    build_force_skip)    run_case "$c" SKIP "${SF[@]}" slurm/00_build_sif.slurm ;;   # FORCE=1 must not rebuild
    build_no_tar_fail)   aside "${SIF}.sha256" "${IMAGE_TAR}"                         # forces a build, which needs the tarball
                         run_case "$c" FAIL "${S[@]}" slurm/00_build_sif.slurm; restore ;;
    download_skip)       run_case "$c" SKIP "${S[@]}" slurm/01_download.slurm ;;
    download_no_manifest_fail) aside data/raw/checksums.sha256
                         run_case "$c" FAIL "${S[@]}" slurm/01_download.slurm; restore ;;
    download_no_archive_run) aside data/raw/na49_pc_158gev_hep-ex-0606028.tar.gz      # re-downloads, verifies, re-extracts
                         run_case "$c" RUN "${S[@]}" slurm/01_download.slurm
                         cmp data/raw/na49_pc_158gev_hep-ex-0606028.tar.gz{,.flowtest_aside} && echo "  re-download identical"
                         restore ;;
    parse_run)           run_case "$c" RUN  "${S[@]}" slurm/02_parse.slurm ;;          # extracted sources newer
    parse_skip)          run_case "$c" SKIP "${S[@]}" slurm/02_parse.slurm ;;
    parse_no_raw_fail)   aside data/raw/extracted
                         run_case "$c" FAIL "${S[@]}" slurm/02_parse.slurm; restore ;;
    sim_skip)            run_case "$c" SKIP "${S[@]}"  slurm/03_simulate.slurm ;;
    sim_force_run)       run_case "$c" RUN  "${SF[@]}" --array=0 slurm/03_simulate.slurm ;;
    sim_no_sif_fail)     aside "${SIF}"
                         run_case "$c" FAIL "${S[@]}" --array=0 slurm/03_simulate.slurm; restore ;;
    sim_no_sha_fail)     aside "${SIF}.sha256"
                         run_case "$c" FAIL "${S[@]}" --array=0 slurm/03_simulate.slurm; restore ;;
    analyze_run)         run_case "$c" RUN  "${S[@]}"  slurm/04_analyze.slurm ;;
    analyze_skip)        run_case "$c" SKIP "${S[@]}"  slurm/04_analyze.slurm ;;
    analyze_force_run)   run_case "$c" RUN  "${SF[@]}" "${PIN[@]}" slurm/04_analyze.slurm ;;
    analyze_touch_run)   touch "${SIM_DIR}/p120GeV_C_N${N}.root"                          # input newer than outputs
                         run_case "$c" RUN  "${S[@]}"  "${PIN[@]}" slurm/04_analyze.slurm ;;
    analyze_no_31_fail|analyze_no_120_fail|analyze_no_158_fail)
                         p="${c#analyze_no_}"; p="${p%_fail}"; aside "${SIM_DIR}/p${p}GeV_C_N${N}.root"
                         run_case "$c" FAIL "${S[@]}" slurm/04_analyze.slurm; restore ;;
    compare_run)         run_case "$c" RUN  "${S[@]}" slurm/05_compare.slurm ;;
    compare_skip)        run_case "$c" SKIP "${S[@]}" slurm/05_compare.slurm ;;
    compare_no_hist_fail) aside results/hist/sim_31gev_pi_minus_na61_N${N}.csv
                         run_case "$c" FAIL "${S[@]}" slurm/05_compare.slurm; restore ;;
    compare_wrong_n_fail) run_case "$c" FAIL --export=ALL,N_PROTONS=999,FORCE=0 slurm/05_compare.slurm ;;  # no N=999 histograms
    *) echo "unknown case ${c}" >&2 ;;
  esac
done
