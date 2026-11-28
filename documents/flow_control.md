# Flow control: rules and tests

Every stage script in `slurm/` uses `slurm/lib/flow.sh` and applies two rules,
in this order:

1. **Required input missing → fail.** The stage lists every missing (or empty)
   required file, names the stage that makes it, and exits 1 (Slurm state
   `FAILED`, exit code `1:0`). `run_pipeline.sh` then cancels the later stages
   (`--kill-on-invalid-dep=yes`). This check comes first, so a missing input is an
   error even when the stage's own outputs exist.
2. **Outputs up to date → skip.** If every output for this N exists, is non-empty
   and is newer than every input, the stage logs `SKIP (<stage>): ...` and exits 0.
   `FORCE=1` overrides this for stages 01–05, and `FORCE_SIF=1` for stage 00.
   When the stage runs, it logs `RUN (<stage>): <reason>`. The reason is FORCE,
   the first missing output, or the first input that is newer than an output.

Inputs and outputs per stage are listed in `documents/running_stages.md` ("Flow control"). The
checks run before Conda or Singularity are loaded, so a skip or a failure takes
2–3 s of job time.

## NFS attribute caching

`/sciclone/home` is NFSv4. A node may answer `stat()` (and so bash's `-nt`)
from attributes it cached up to ~60 s earlier. A file changed from another node
can therefore look older than it is. Test run 1 hit this (`analyze_touch_run`,
job 712651 on bo10):
- the login node touched `data/sim/p120GeV_C_N1000.root` at 22:41:03;
- the outputs had been written at 22:41:01 by the previous job, 712649, also on bo10;
- 712651 still saw the old mtime and skipped.

`flow_outputs_current` now opens each file (and lists each directory) before
comparing them. `open()` makes the NFS client fetch fresh attributes
(close-to-open consistency). Run 2 pins both jobs to the same node to reproduce
the case, and it passes (712725 → 712727, both on bo10).

The login node's own NFS cache can have the same delay after a job creates a
file. In runs 2 and 3, `cmp` on the login node did not yet see the archive that
download job 712698 had just fetched. The job itself had verified the file
(`sha256sum -c` printed `OK`). The file was there seconds later, and its
checksum matches the manifest.

The image directory (`/sciclone/pscr`, Lustre) is cache-coherent.

## Tests

Each case below was run with `bash scripts/test_flow_control.sh` on 2026-11-27,
at commit 97f218a plus the uncommitted flow-control changes (stamped `97f218a+dirty`). Every case is a
real `sbatch --wait` job on the batch partition with N=1000, recorded in
`documents/benchmarks.md`. For "moved aside" cases, the script renames the file
to `<name>.flowtest_aside` and puts it back after the job, including on exit
through an EXIT trap.

Three runs:
- **Run 1** (`logs/flow_control_tests_run1.tsv`, jobs 712612–712666): 23/24.
  `analyze_touch_run` failed for the NFS reason above.
- **Run 2** (`logs/flow_control_tests_run2.tsv`, jobs 712688–712743): 24/24,
  after the open-before-compare fix. The job IDs in the table are from this run.
- **Run 3** (`logs/flow_control_tests.tsv`, jobs 712892–712946): 24/24, with the
  final code, which adds the ERR trap described below. The same outcome and
  log line in every case.

| # | Stage | What was done | Expected | Observed (job, Slurm state) | Key log line |
| --- | --- | --- | --- | --- | --- |
| 1 | 00 build | image and checksum present and valid | skip | SKIP (712688, COMPLETED 0:0) | `SKIP (00 build SIF): …sif exists, is newer than its tarball and matches …sif.sha256` |
| 2 | 00 build | `FORCE=1`, no `FORCE_SIF` | skip (FORCE must not rebuild) | SKIP (712690, COMPLETED 0:0) | same as 1 |
| 3 | 00 build | `.sif.sha256` **and** tarball moved aside (a build is needed but impossible) | fail | FAIL (712692, FAILED 1:0) | `missing required input: …/g4numi-11.4.2.tar` |
| 4 | 01 download | nothing changed | skip | SKIP (712694, COMPLETED 0:0) | `SKIP (01 download): all 2 outputs are newer than all 2 inputs` |
| 5 | 01 download | `data/raw/checksums.sha256` moved aside | fail | FAIL (712696, FAILED 1:0) | `missing required input: data/raw/checksums.sha256` (+ `git checkout` / `--new-manifest` hint) |
| 6 | 01 download | NA49 archive moved aside | run: re-download, verify, re-extract | RUN (712698, COMPLETED 0:0) | `RUN (01 download): archive(s) missing: …`; `sha256sum -c`: OK |
| 7 | 02 parse | after 6 (sources re-extracted, newer) | run | RUN (712701, COMPLETED 0:0) | `input …/pcpaper.tex is newer than output data/processed/na49_158gev_pi_plus.csv` |
| 8 | 02 parse | nothing changed | skip | SKIP (712704, COMPLETED 0:0) | `SKIP (02 parse): all 4 outputs are newer than all 3 inputs` |
| 9 | 02 parse | `data/raw/extracted/` moved aside (raw data missing) | fail | FAIL (712706, FAILED 1:0) | `2 required input(s) missing` (`pcpaper.tex`, `submit.tex`) |
| 10 | 03 simulate | N=1000 outputs newer than the image (3 tasks) | skip | SKIP ×3 (712708, COMPLETED 0:0) | `SKIP (03 simulate task 0 (p=31 GeV/c, N=1000))` etc. |
| 11 | 03 simulate | `FORCE=1`, task 0 | run | RUN (712714, COMPLETED 0:0) | `FORCE=1, rerunning although all 2 outputs are newer` |
| 12 | 03 simulate | image (`.sif`) moved aside | fail | FAIL (712716, FAILED 1:0) | `missing required input: …/g4numi_11.4.2.sif` |
| 13 | 03 simulate | `.sif.sha256` moved aside | fail | FAIL (712719, FAILED 1:0) | `missing required input: …/g4numi_11.4.2.sif.sha256` |
| 14 | 04 analyze | after 11 (31 GeV/c ROOT file newer) | run | RUN (712721, COMPLETED 0:0) | `input data/sim/p31GeV_C_N1000.root is newer than output …summary_N1000.csv` |
| 15 | 04 analyze | nothing changed | skip | SKIP (712723, COMPLETED 0:0) | `SKIP (04 analyze): all 9 outputs are newer than all 9 inputs` |
| 16 | 04 analyze | `FORCE=1` (on bo10) | run | RUN (712725, COMPLETED 0:0) | `FORCE=1, rerunning although …` |
| 17 | 04 analyze | `touch` the 120 GeV/c ROOT file from the login node, rerun on the same node (bo10) | run | RUN (712727, COMPLETED 0:0) | `input data/sim/p120GeV_C_N1000.root is newer than output …` |
| 18 | 04 analyze | `p31GeV_C_N1000.root` moved aside | fail | FAIL (712729, FAILED 1:0) | `missing required input: data/sim/p31GeV_C_N1000.root` |
| 19 | 04 analyze | `p120GeV_C_N1000.root` moved aside | fail | FAIL (712731, FAILED 1:0) | `missing required input: data/sim/p120GeV_C_N1000.root` |
| 20 | 04 analyze | `p158GeV_C_N1000.root` moved aside | fail | FAIL (712734, FAILED 1:0) | `missing required input: data/sim/p158GeV_C_N1000.root` |
| 21 | 05 compare | after 17 (histograms newer than figures) | run | RUN (712736, COMPLETED 0:0) | `input results/hist/sim_158gev_pi_plus_na49_N1000.csv is newer than output …accuracy_test_N1000.csv` |
| 22 | 05 compare | nothing changed | skip | SKIP (712738, COMPLETED 0:0) | `SKIP (05 compare): all 17 outputs are newer than all 13 inputs` |
| 23 | 05 compare | `sim_31gev_pi_minus_na61_N1000.csv` moved aside | fail | FAIL (712741, FAILED 1:0) | `missing required input: results/hist/sim_31gev_pi_minus_na61_N1000.csv` |
| 24 | 05 compare | `N_PROTONS=999` (no histograms for that N) | fail, listing all 8 | FAIL (712743, FAILED 1:0) | `8 required input(s) missing` |

After the run, every moved file was back in place, with no `*.flowtest_aside`
left over. Both archives still matched `checksums.sha256`. `data/processed/` was
byte-identical to git after the re-parse. The regenerated
`accuracy_test_N1000.csv` matched the committed one in every column except date
and commit, so the committed version was restored.

## Unexplained, non-reproducible failure: download job 712845

The first end-to-end `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh` after these
changes failed in stage 01 (job 712845, bo04, FAILED 1:0, 3 s). Stages 02–05
were cancelled, as designed. The job logged its `RUN (01 download): FORCE=1 …`
line and then exited 1 without any message:
- `.err` was empty;
- `scripts/01_download_data.sh` never opened its own log file.

The failure did not come back:
- `bash -x` of the same stage as a job (712852);
- three identical submissions (712855, 712857, 712859);
- the full `FORCE=1` chain (712862–712866);
- test run 3 all succeeded.

**Status: unexplained and not reproducible.** It was accepted as such
(2026-11-27). Because a stage must never fail silently, `flow.sh` now sets an
ERR trap (with `set -E`), so any failing command prints
`ERROR (<stage>): command failed with exit <n> at <file>:<line>: <command>` to
both logs. If the failure happens again, the trap will catch it and show the
command and line that failed.

Not covered by a deliberate test:
- A `.sha256` that names another file or is older than the `.sif`. Stage 03
  checks both with `flow_die`, but no case forces them.
- A checksum mismatch, which is `sha256sum -c` in stage 00 and
  `run_pipeline.sh`, unchanged from before.
