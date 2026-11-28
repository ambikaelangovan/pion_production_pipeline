# Reproducibility test: fresh clone, README followed literally

**Date:** 2026-11-28. **Commit tested:** `293dd4a`. **Result: passed.** One README bug was
found and fixed, and one gap was found by reading.

## What was done

Everything ran in `/sciclone/pscr/aelangovan/repro_test_20261128/` (scratch). The clone,
the env and the outputs were deleted afterwards.

| README step | What was run | Jobs | Result |
| --- | --- | --- | --- |
| 1. Clone | `git clone <repo> pion_production_pipeline` | — | ok |
| 2. Python env | the README's `sbatch ... conda env create -f envs/environment.lock.yml`, with `-p <scratch>/env` (the README's option for a separate env) | 713372 (5 min 39 s) | ok; the existing `pion-pipeline` env untouched |
| 3. Configure | `export PIPELINE_SCRATCH=<scratch>/scratch PIPELINE_CONDA_ENV=<scratch>/env`; `CONTAINER_DIR` left at the default (the existing image) | — | ok |
| 4. Functional test | `export REPORT_DIR=<scratch>/scratch/report_N1000`, then `N_PROTONS=1000 bash run_pipeline.sh --dry-run` and `N_PROTONS=1000 bash run_pipeline.sh` | 713379–713384 | all COMPLETED, 62 s from first start to last end |
| 4. Check | the README's `diff`/`git diff` commands | — | `accuracy_test_N1000`, `slices_N1000`: identical; `data/processed`: identical |

**Further checks, beyond the README:**
- **Env actually used:** every Python stage's log shows `python <scratch>/env/bin/python`, so
  the lock-file env was the one tested.
- **Data:** both arXiv archives were downloaded fresh, and their SHA-256 matched
  `data/raw/checksums.sha256`.
- **Stamps:** outputs are stamped `293dd4a`, with no `+dirty`.
- **Histograms:** the data rows of all 12 `results/hist/*_N1000.csv` match the working copy's
  N = 1000 run. The only difference is the ROOT files' SHA-256 in `chunks_N1000.csv`, because
  ROOT file headers hold a timestamp (README, step 4). The event contents are identical, as the
  identical histograms show.
- **Outputs:** 16 comparison figures (8 PNG and 8 PDF) and the report (5 PNG figures and
  `summary.md`) were written to scratch.

The jobs' entries were copied from the clone's `documents/benchmarks.md` into this repo's, with
notes. 713372 was recorded with `scripts/record_benchmark.sh`.

## Deviations and README bugs

| # | What | Kind | Fix |
| --- | --- | --- | --- |
| 1 | Step 3 said to export overrides "before step 5", but the functional test in step 4 needs them too. | README bug (hit) | Now "the shell you use for steps 4 and 5", with an example `export` block. |
| 2 | The defaults in `config/pipeline.env` are the maintainer's directories. Another user cannot write to them, and the README did not say which settings must change. Not hit here, because the test ran as the maintainer. | README gap (found by reading) | Step 3 now says another user must set `PIPELINE_SCRATCH` and `CONTAINER_DIR`. |
| 3 | The clone was made from the local repository path, not the GitHub URL. The commit under test was not pushed yet, because the instructions were to push only after checks pass. | planned deviation | None needed. The clone held exactly commit `293dd4a`. |

## Changes made before the test, so it could be run as asked

These were made before the test and are part of `293dd4a`. They were not found by it.
- **Configurable env:** every stage script used to hard-code `conda activate pion-pipeline`.
  A test env under another name or prefix would therefore never have been used, and the jobs
  would silently have run in the existing env. The scripts now activate `PIPELINE_CONDA_ENV`
  (`config/pipeline.env`, default `pion-pipeline`), and `02_parse.slurm` now sources
  `config/pipeline.env`.
- **Env creation as a job:** the README now creates the env in a batch job, because it takes
  about 6 min (AGENTS.md: nothing over 30 s on the login node).
- **`CONTAINER_DIR`:** it can now be overridden from the shell, like the other settings.

## Not covered

- **Image build (`slurm/00_build_sif.slurm`):** not exercised. The test used the existing,
  checksum-verified SIF. The build was last run in job 573923 (`documents/benchmarks.md`).
- **Full run:** the N = 10⁸ run was not repeated from the clone. It was run from a clean commit
  in part 1 (jobs 713301–713306, `documents/results.md`).

# Second check: fresh clone from GitHub

**Date:** 2026-11-28. **Commit tested:** `cee1619`. **Result: passed, no README bugs found.**

The first test cloned the local repository. This one cloned from GitHub, after the README
fixes above and the "Benchmarks in brief" section had been pushed. Everything ran in
`/sciclone/pscr/aelangovan/repro_github_20261128/` and was deleted afterwards.

| Step | What was run | Jobs | Result |
| --- | --- | --- | --- |
| 1. Clone | `git clone https://github.com/ambikaelangovan/pion_production_pipeline.git` | — | HEAD = `origin/main` = `git ls-remote origin main` = `cee1619` |
| 2. Python env | the README's `sbatch ... conda env create -f envs/environment.lock.yml`, with `-p <scratch>/env` | 713404 (2 min 31 s) | ok |
| 3. Configure | the README's example `export` block: `CONTAINER_DIR` as given, `PIPELINE_SCRATCH` set to a directory inside the test area, `PIPELINE_CONDA_ENV=<scratch>/env` | — | ok |
| 4. Functional test | `export REPORT_DIR=...`, then `N_PROTONS=1000 bash run_pipeline.sh --dry-run` and `N_PROTONS=1000 bash run_pipeline.sh` | 713408–713413 | all COMPLETED, 62 s from first start to last end |
| 4. Check | the README's `diff`/`git diff` commands | — | `accuracy_test_N1000`, `slices_N1000`: identical; `data/processed`: identical |

The other checks gave the same results as the first test:
- **Env actually used:** all four Python stages ran `<scratch>/env/bin/python`.
- **Data:** both archives were downloaded fresh, and their checksums were OK.
- **Stamps:** outputs are stamped `cee1619`, with no `+dirty`.
- **Histograms:** all 12 `results/hist/*_N1000.csv` match the working copy's N = 1000 run,
  apart from the ROOT-file SHA-256 values in `chunks_N1000.csv`.
- **Outputs:** 16 comparison figures and 6 report files were written.

The only choice beyond the literal README was to put `PIPELINE_SCRATCH` inside the test
directory instead of the example `/sciclone/pscr/$USER/pion-pipeline`. That example is the
maintainer's real scratch area, and using it would have overwritten the working copy's
N = 1000 outputs. The README presents the block as an example, so this is not a README bug.
The jobs were recorded in `documents/benchmarks.md` (713404 by hand, the rest copied from the
clone's file, with notes).
