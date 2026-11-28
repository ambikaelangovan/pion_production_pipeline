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
  submits that build automatically when the `.sif` is missing or fails its
  checksum. Details are in `documents/container.md`.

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
  check fails;
- submits each stage with `--dependency=afterok` on the previous one. A failed
  stage cancels the rest (`--kill-on-invalid-dep=yes`);
- prints the job IDs plus a `squeue` and an `sacct` command to follow them.

It warns if the git tree has uncommitted changes, because outputs and benchmark
entries record the commit.

`N_PROTONS` (default 1000) and `FORCE` (default 0) are passed to every stage.
`FORCE=1` does the following:
- rebuilds the image (~18 min);
- downloads the sources again;
- re-simulates even if the ROOT files exist.

Stages 02, 04 and 05 always rewrite their outputs. Other settings such as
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

If `data/raw/checksums.sha256` is missing or empty, the run creates it
automatically from the downloaded archives (there is no separate flag for this).
Review those first downloads independently before committing the manifest.
Every later run invokes `sha256sum -c data/raw/checksums.sha256` and stops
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
sbatch slurm/00_build_sif.slurm          # builds the .sif and its .sha256; FORCE=1 to rebuild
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
