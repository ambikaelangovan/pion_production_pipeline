# Pion Production in p+C

## Question

How does pion production in proton--carbon (p+C) interactions change as the proton beam momentum increases from 31 to 120 to 158 GeV/c?

## Workflow

The analysis proceeds through the following pipeline:

```text
download data -> build environment -> simulate (SLURM array) -> analyze -> compare -> benchmark -> report
```

| Step | Inputs | Outputs |
| --- | --- | --- |
| Download data | Beam momenta (31, 120, and 158 GeV/c); dataset/source definitions | Raw experimental data and associated metadata in `data/` |
| Build environment | Environment specification and required simulation/analysis dependencies | Reproducible runtime environment, recorded under `envs/` |
| Simulate (SLURM array) | Built environment; physics configuration; beam momenta `ENERGIES` (GeV/c, default 31 120 158; converted to the kinetic energy g4na49's `-e` expects); array job configuration | One `p<E>GeV_C_N<N>.root` file plus `.runinfo.txt` (beam momentum and kinetic energy) per beam momentum in `data/sim/`; scheduler logs in `logs/` |
| Analyze | Raw data and simulation outputs; analysis configuration | Processed observables, plots, and analysis products in `results/` |
| Compare | Experimental observables and simulated observables for all three momenta | Momentum-dependent comparisons, including agreement and differences between data and simulation |
| Benchmark | Slurm accounting (`sacct`, `scontrol`) for every finished pipeline job | One entry per job in `documents/benchmarks.md` (runtime, CPU, peak memory, node, resources requested), written by `scripts/record_benchmark.sh` |
| Report | Comparison figures, derived results, and analysis notes | A documented conclusion addressing the change in pion production from 31 to 120 to 158 GeV/c |

## Directory roles

- `data/`: downloaded experimental data and metadata.
- `envs/`: environment specifications.
- `scripts/`: download, simulation, analysis, and reporting commands.
- `slurm/`: SLURM array-job submissions and configuration.
- `logs/`: scheduler and workflow logs.
- `results/`: simulation, analysis, comparison, and report products.

## Requirements

- **Cluster access** with Slurm (`sbatch`, `squeue`, `sacct`). The scripts were
  developed on W&M's bora cluster (`batch` partition). Compute nodes need internet
  access for the download stage; bora's do.
- **Conda via the `miniforge3` module.** Load it with
  `module load miniforge3; eval $(conda shell.bash hook)`. Never run `conda init`
  (`documents/AGENTS.md`).
- **Singularity** (`singularity-ce`; the jobs run `module load singularity` if it
  is not already on PATH).
- **The simulation image.** It is built from the `g4numi-11.4.2.tar`
  docker-archive tarball (2.7 GB, not in git; ask the maintainer for a copy) by
  `slurm/00_build_sif.slurm`, which takes ~18 min and 8 GiB. `run_pipeline.sh`
  submits that build automatically when the `.sif` is missing, older than the
  tarball or fails its checksum (or when `FORCE_SIF=1`). Details are in `documents/container.md`.

## Setup

```bash
git clone https://github.com/ambikaelangovan/pion_production_pipeline.git
cd pion_production_pipeline

module load miniforge3
eval $(conda shell.bash hook)
conda env create -f envs/environment.lock.yml      # creates "pion-pipeline"
```

Then edit `config/pipeline.env`:
- `CONTAINER_DIR` is where the tarball lives and where the image is built.
- `IMAGE_TAR` and `SIF` follow from `CONTAINER_DIR`.
- `SBATCH_PARTITION` is the Slurm partition for every job.

The Slurm scripts activate `pion-pipeline` themselves, so you do not need to
activate it before submitting.

## Run the test

From the repository root:

```bash
N_PROTONS=1000 bash run_pipeline.sh --dry-run   # show the sbatch commands only
N_PROTONS=1000 bash run_pipeline.sh             # submit the whole chain
```

`run_pipeline.sh` runs on the login node and does the following:
- sources `config/pipeline.env` with `set -a`;
- checks the image against its `.sha256` (~8 s) and submits a build only if the
  check fails or `FORCE_SIF=1`;
- submits each stage with `--dependency=afterok` on the previous one. A failed
  stage cancels the rest (`--kill-on-invalid-dep=yes`);
- prints the job IDs plus a `squeue` and an `sacct` command to follow them.

It warns if the git tree has uncommitted changes, because outputs and benchmark
entries record the commit.

`N_PROTONS` (default 1000), `FORCE` and `FORCE_SIF` (default 0) are passed to
every stage:
- `FORCE=1` reruns stages 01–05 even when their outputs are up to date
  (downloads the sources again, re-parses, re-simulates, re-analyses,
  redraws). It does **not** rebuild the image.
- `FORCE_SIF=1` rebuilds the image (~18 min, 8 GiB). Combine both
  (`FORCE=1 FORCE_SIF=1`) to redo everything.

A rebuilt image is newer than the ROOT files, so the simulate stage reruns after
it even without `FORCE=1` (see "Flow control" below). Other settings such as
`ENERGIES`, `SEED_BASE` and `PHYSICS_LIST` are passed through from the
environment. The N=1000 chain finished in 1–1.5 min of wall time on an empty queue (fresh-clone tests, jobs 712558–712562 and 712587–712591).

### Stages

| Stage | Script | Inputs | Outputs | Log |
| --- | --- | --- | --- | --- |
| 00 build image | `slurm/00_build_sif.slurm` | `IMAGE_TAR` | `SIF`, `SIF.sha256` | `logs/build_sif_<id>.out/.err` |
| 01 download | `slurm/01_download.slurm` → `scripts/01_download_data.sh` | `config/data_sources.tsv`, `data/raw/checksums.sha256` | `data/raw/*.tar.gz`, `data/raw/extracted/` | `logs/download_<id>.out/.err`, `logs/download_<date>.log` |
| 02 parse | `slurm/02_parse.slurm` → `scripts/02_parse_data.py` | `data/raw/extracted/` | `data/processed/{na49_158gev,na61_31gev}_pi_{plus,minus}.csv` | `logs/parse_<id>.out/.err` |
| 03 simulate | `slurm/03_simulate.slurm` (array, one task per momentum) | `SIF`, `ENERGIES`, `N_PROTONS` | `data/sim/p<p>GeV_C_N<N>.root`, `.runinfo.txt` | `logs/sim_<array>_<task>.out/.err` |
| 04 analyze | `slurm/04_analyze.slurm` → `scripts/04_analyze.py` | `data/sim/*_N<N>.root`, `data/processed/`, NA49 `bin_scheme.eps` | `results/hist/*_N<N>.csv`, `summary_N<N>.csv`, `na49_158gev_bin_edges.csv` | `logs/analyze_<id>.out/.err` |
| 05 compare | `slurm/05_compare.slurm` → `scripts/05_compare.py` | `results/hist/*_N<N>.csv`, `data/processed/` | `results/figures/*_N<N>.{png,pdf}`, `results/benchmarks/accuracy_test_N<N>.csv` | `logs/compare_<id>.out/.err` |

### Flow control

Every stage applies the same two rules (`slurm/lib/flow.sh`), in this order:

1. **Missing required input → fail.** The stage lists every missing file, says
   which stage produces it, and exits 1, so `run_pipeline.sh` cancels the stages
   after it. This happens even if the stage's own outputs exist.
2. **Up-to-date outputs → skip.** If every output for this N exists, is
   non-empty and is newer than every input, the stage logs a `SKIP (...)` line
   and exits 0, unless `FORCE=1` (`FORCE_SIF=1` for stage 00). Otherwise it logs
   a `RUN (...)` line saying why: FORCE, a missing output, or which input is newer.

| Stage | Required inputs (missing → error) | Outputs compared (for this N) | Also newer than |
| --- | --- | --- | --- |
| 00 build image | tarball `IMAGE_TAR` (only when a build is needed) | `SIF`, `SIF.sha256` (and the checksum must verify) | `IMAGE_TAR` |
| 01 download | `config/data_sources.tsv`, `data/raw/checksums.sha256` | `data/raw/extracted/<dataset>/` (plus each archive must exist) | both inputs |
| 02 parse | `pcpaper.tex`, `submit.tex` in `data/raw/extracted/` | the four `data/processed/*.csv` | `scripts/02_parse_data.py` |
| 03 simulate | `SIF` and `SIF.sha256` (which must name the SIF and be newer than it) | `p<p>GeV_C_N<N>.root`, `.runinfo.txt` per task | `SIF` |
| 04 analyze | all three `data/sim/p{31,120,158}GeV_C_N<N>.root`, `data/processed/*.csv`, `bin_scheme.eps` | the 8 histograms and `summary_N<N>.csv` | `scripts/04_analyze.py` |
| 05 compare | the 8 `results/hist/sim_*_N<N>.csv`, `data/processed/*.csv` | 16 figures (PNG+PDF) and `accuracy_test_N<N>.csv` | `scripts/05_compare.py` |

Settings that are not part of a file name (`SEED_BASE`, `PHYSICS_LIST`, `TARGET`,
`ENERGIES` order) are not compared; after changing one, run with `FORCE=1`.
The raw-data manifest is no longer created automatically: if it is missing,
restore it with `git checkout data/raw/checksums.sha256`, or run
`scripts/01_download_data.sh --new-manifest` to create a new one on purpose.
Every rule was tested by moving files aside, touching inputs and using `FORCE`
(`scripts/test_flow_control.sh`); the results are in `documents/flow_control.md`.

Every job also queues a `bench_<id>` follow-up job (log `logs/bench_<id>.out`).
It appends the job's Slurm accounting to `documents/benchmarks.md`.

### What to expect

After the N=1000 run, beyond the logs and the benchmark entries, you should have:
- **Simulation:** `data/sim/p{31,120,158}GeV_C_N1000.root` (~30 KB each, 13–18
  inelastic interactions per file) and their `.runinfo.txt`.
- **Histograms:** 8 histogram CSVs, `summary_N1000.csv` and
  `na49_158gev_bin_edges.csv` in `results/hist/`.
- **Figures:** 8 figures in `results/figures/`, each as PNG and PDF:
  158 GeV/c vs NA49, 31 GeV/c vs NA61 and the 120 GeV/c prediction, for π⁺ and π⁻.
- **Agreement:** `results/benchmarks/accuracy_test_N1000.csv`.

**N=1000 is a functional test, not a physics result.** With ~15 interactions
per momentum, most bins are empty and χ²/ndf is meaningless. The figures are
labelled "functional test, N=1000". The same seeds give the same tree
contents on every run. The ROOT files are not byte-identical because their
headers hold a timestamp. Physics results need N of about 10⁷–10⁸
(`documents/analysis_plan.md`).

## Download experimental data

```bash
scripts/01_download_data.sh
```

Later runs verify every SHA-256 before extracting. Add `--force` to fetch the
sources again. The tab-separated `config/data_sources.tsv` has exactly five
columns per dataset; supported archive types are `tar.gz`, `gz`, and `none`.
Each run writes a timestamped log under `logs/`.

If `data/raw/checksums.sha256` is missing or empty, the run stops with an error
(the manifest is tracked in git; restore it with `git checkout`). To start a new
manifest on purpose, run `scripts/01_download_data.sh --new-manifest`, which
creates it from the downloaded archives; review those downloads independently
before committing it. Extracted files are stamped with the extraction time
(`tar -m`), so the parse stage sees a re-extraction as new input. Every run with
a manifest invokes `sha256sum -c data/raw/checksums.sha256` and stops
before extraction if a digest or expected manifest entry differs.

## Parse publication tables

Generate normalized experimental CSVs after downloading the raw sources:

```bash
python3 scripts/02_parse_data.py
```

The command writes four CSVs to `data/processed/`; their shared schema and units
are documented in `data/processed/README.md`.

## Analysis environment

Python analysis runs in the `pion-pipeline` Conda environment. Create it from
the pinned lock file so every package version matches:

```bash
module load miniforge3
eval $(conda shell.bash hook)
conda env create -f envs/environment.lock.yml
conda activate pion-pipeline
```

`envs/environment.yml` lists only the direct dependencies (Python 3.11, numpy,
pandas, scipy, matplotlib, uproot, awkward); `envs/environment.lock.yml` pins
the full resolved set from conda-forge. After changing `environment.yml`,
re-solve and regenerate the lock with
`conda env export -n pion-pipeline --no-builds | grep -v '^prefix:' > envs/environment.lock.yml`.

## Simulation container

Geant4 simulations run inside a Singularity image built from the
`g4numi-11.4.2.tar` docker archive. Image locations are set in
`config/pipeline.env`; the images themselves are not stored in git.

```bash
sbatch slurm/00_build_sif.slurm          # builds the .sif and its .sha256; FORCE_SIF=1 to rebuild
sbatch --output=logs/container_info_%j.out \
    --wrap="bash scripts/00_container_info.sh"   # regenerates documents/container_versions.txt
```

Verify an existing image with `sha256sum -c <sif>.sha256`. Software versions,
checksums, and `g4na49` usage are documented in `documents/container.md`.

## Simulate, analyze and compare (stage by stage)

`run_pipeline.sh` runs all of these for you. To run single stages:

```bash
sbatch slurm/03_simulate.slurm      # p = 31, 120, 158 GeV/c (ENERGIES are beam momenta)
sbatch slurm/04_analyze.slurm       # reads data/sim/p<p>GeV_C_N<N>.root, writes results/hist/*_N<N>.csv
sbatch --export=ALL,N_PROTONS=100000 slurm/04_analyze.slurm   # analyse a larger run
sbatch slurm/05_compare.slurm       # figures in results/figures/, agreement table in results/benchmarks/
```

`03_simulate.slurm` converts each momentum to the kinetic energy that g4na49's
`-e` expects. `04_analyze.slurm` runs `scripts/04_analyze.py` in the
`pion-pipeline` environment and writes:
- CSV histograms in the NA49 (x_F, p_T) binning (158 and 120 GeV/c) and the NA61
  (p, θ) binning (31 and 120 GeV/c), each with a paper-normalised and an
  absolute value;
- the NA49 bin edges read from the paper's binning figure;
- `summary_N<N>.csv` (event counts, quasi-elastic fraction, Geant4 production
  cross section).

Every histogram name ends in `_N<N>`, so runs with different N don't mix.

`05_compare.slurm` runs `scripts/05_compare.py`, which overlays the simulation on
the data and writes:
- NA49 at 158 GeV/c in x_F slices and NA61 at 31 GeV/c in θ slices, each with
  sim/data ratio panels;
- the 120 GeV/c Geant4 prediction on both grids, with absolute normalisation;
- `results/benchmarks/accuracy_test_N<N>.csv`: χ²/ndf, the mean and all-bins
  sim/data ratios, and bins used and skipped.

While N is small, the figures are labelled as a functional test.

The output tree is described in `documents/sim_output.md`, and the method and
the column definitions in `documents/analysis_plan.md`.

## Benchmarks: simulate-stage scaling

Simulate-stage tasks were run on the batch partition (1 CPU each) at
N = 10³, 10⁴, 5·10⁴ and 2·10⁵ protons per energy. One more run at N = 10⁶ was
kept out of the first fit to check its prediction. Each N was submitted as its
own 3-task array, one after another (jobs 712794, 712800, 712806, 712813 and
712819). The data and plots are in `results/benchmarks/`:

| File | Contents |
| --- | --- |
| `scaling.csv` | one row per task: sacct wall time, CPU time, cgroup peak memory, g4na49's own time, queue wait |
| `scaling_fit.csv` | `time = a + b·N` fits per energy and the projections |
| `array_vs_sequential.csv` | the array-vs-sequential comparison below |
| `scaling_time.png`, `scaling_memory.png` (and `.pdf`) | log-log time and memory vs N |

Regenerate them with `scripts/06_scaling.py`; the command is in the script's
docstring and in `documents/benchmarks.md`.

`results/benchmarks/concurrent_batch/` holds a first round (712755–712758,
712776, 712777) that put 9–13 tasks on one node at once. Their simultaneous
startups contended for the 2.2 GiB image and raised the fixed cost from ~4 s to
~7 s per task. A fit to 1k–200k from that round under-predicted N = 10⁶ by
1.4–1.9×. That round is kept for reference; the numbers below come from the
clean round.

**Per-proton cost.** Fit of sacct wall time, `time = a + b·N`, over all five N:

| Beam momentum | a (fixed) | b (per proton) | CPU fit b | N=10⁶ check | Peak memory |
| --- | --- | --- | --- | --- | --- |
| 31 GeV/c | 6.8 ± 0.7 s | 22.2 ± 1.6 µs | 24.1 µs | 29 s measured vs 29.5 s predicted | 462–538 MiB |
| 120 GeV/c | 6.7 ± 0.9 s | 32.2 ± 1.9 µs | 32.0 µs | 39 s vs 34.4 s | 462–517 MiB |
| 158 GeV/c | 6.9 ± 0.9 s | 29.1 ± 1.9 µs | 32.7 µs | 36 s vs 34.4 s | 462–522 MiB |

The "N=10⁶ check" column is the prediction of the fit to 1k–200k only.

- The fixed cost of ~7 s splits into ~3.9 s of CPU (container start, Geant4
  geometry and physics tables, ROOT start) and 1–4 s of Slurm job start/stop.
  g4na49 alone takes 3.85–3.97 s at N = 1000.
- Per proton, 31 GeV/c is ~30% cheaper, presumably because fewer secondaries
  are produced per interaction.
- The target is thin (0.7 cm carbon), so only ~1.5% of protons interact. The
  cost per proton is therefore small, and the fixed cost dominates up to
  N ≈ 2·10⁵.
- At N = 10⁶ the CPU efficiency is 97–98%.
- sacct wall time is in whole seconds. The 1k–200k wall fit alone constrains b
  only to ±45%. The CPU-time fit (millisecond resolution) gives b to <1% and
  agrees with it.

**Memory.** The cgroup peak (`memory.peak`, the quantity `--mem` is enforced
on) is flat at 462–538 MiB from N = 10³ to 10⁶. Most of it is page cache from
reading the image; g4na49 itself is ~86 MiB (job 625385). Events are written
out as they are made, so memory does not grow with N. sacct MaxRSS samples every
30 s and reads 0.4–70 MiB for these short tasks, so it is not useful here.

**Array vs sequential** (N = 10⁴, 3 energies, submitted together: array 712826,
sequential job `slurm/03_simulate_sequential.slurm` 712827, both on bo04):

| | Array (3 tasks) | Sequential (1 job) |
| --- | --- | --- |
| Total wall (sum over tasks) | 25 s | 17 s |
| Total CPU | 12.6 s | 12.5 s |
| Queue wait | ≤1 s | 1 s |
| Time to results (submit → last end) | **9 s** | **18 s** |

- The CPU work is the same. The array pays the 1–4 s Slurm start/stop overhead
  three times, so it uses ~50% more allocated core-seconds at this N.
- The array delivers results 2× sooner, and ~3× sooner once the per-energy work
  dominates. With an empty queue the queue wait is negligible either way; a
  busy queue would mainly delay the array, which needs three slots.
- For N ≥ 10⁶ the overhead is <10% of a task, so the array is the better
  choice. Keep it as the default.

**Projected wall time per energy** (one task, from the fit above):

| N per energy | 31 GeV/c | 120 GeV/c | 158 GeV/c | Output per energy |
| --- | --- | --- | --- | --- |
| 10⁶ | 29 s | 39 s | 36 s | 16–24 MB (measured) |
| 10⁷ | 3.8 min | 5.5 min | 5.0 min | ~0.2 GB |
| 10⁸ | 37 min | 54 min | 49 min | 1.6–2.4 GB |

**Recommendation.**
- **10⁶ and 10⁷:** run one task per energy. No splitting is needed;
  `run_pipeline.sh` requests `--time` = 2 × (10 s + 36 µs·N), at least 10 min,
  and 1G (2G above N = 10⁶, where memory was not measured).
- **10⁸:** a single task would take 49–54 min at 120/158 GeV/c, too close to
  the 1-hour limit for a 100× extrapolation. Split each energy into **4 chunks
  of 2.5·10⁷**. Each chunk then takes ~10–14 min (2 chunks is the minimum that
  keeps every task under 45 min), and the 12 tasks finish in about a quarter of
  the time. For N above ~7.5·10⁷, `run_pipeline.sh` prints a warning to chunk.

Chunking is not implemented yet. It needs:
- a distinct seed per chunk (`RUN_ID` is now `SEED_BASE` + energy index);
- chunk numbers in the output names;
- an analyze stage that merges the chunks. It now reads one file per energy
  into memory, so its memory request must be sized for ~2 GB inputs.

**Requests changed from these numbers:**
- `slurm/03_simulate.slurm`: `--time` 00:30:00 → 00:10:00 and `--mem` 4G → 1G.
  `run_pipeline.sh` raises `--time` and `--mem` with N, as above.
- The full `FORCE=1` chain ran with the new requests (jobs 712862–712866). The
  agreement table was identical to the committed one.

## HPC job benchmarks

Every job script in `slurm/` requests `#SBATCH --partition=batch`; without it the
cluster may place a job on any partition, so timings would not be comparable.
To use another partition, set `SBATCH_PARTITION` in `config/pipeline.env` and
export it in the submitting shell (sbatch gives it priority over `#SBATCH`), or
pass `--partition` on the command line:

```bash
set -a; source config/pipeline.env; set +a
sbatch slurm/03_simulate.slurm
```

Every job script in `slurm/` sources `slurm/lib/benchmark_hook.sh`. When the job
ends (any outcome), a small `bench_<jobid>` follow-up job appends its runtime,
CPU, memory, disk I/O and node details from `sacct` to `documents/benchmarks.md`.
The recorder job runs on the same partition as the job it records. `sacct`
samples memory every 30 s, so very short jobs can show MaxRSS 0; the simulate
stage therefore also writes `peak_mem_cgroup_bytes` / `peak_mem_cgroup_mib` to
each `data/sim/*.runinfo.txt`. This is the job cgroup's `memory.peak`: the whole
task's peak including page cache, the quantity Slurm checks `--mem` against, so
use it to size `--mem`. It is a safe upper bound: page cache is reclaimed before
an out-of-memory kill, and sacct's MaxRSS is closer to the process memory alone.
It is `n/a` if the node does not expose `memory.peak`.
Array jobs get one entry per task, headed `<array>_<task>` (for example
`574006_1`) to match the `logs/` file names. Set `NO_BENCHMARK=1` at submission
to skip this. To record a job manually:

```bash
scripts/record_benchmark.sh <jobid>          # FORCE=1 to replace an existing entry
```

`<jobid>` can be a plain job ID, an array task (`<array>_<task>` or its raw job
ID), or an array's parent ID, which records every task. `FORCE=1` rewrites the
entry in place and keeps its hand-written "Environment / notes" row.
