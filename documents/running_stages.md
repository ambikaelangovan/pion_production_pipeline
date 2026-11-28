# Running and configuring the stages

Detail moved from the README. The README has the overview and the reproduce steps.

## Flow control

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
| 04 analyze | every simulation file of the run (3 energies × `N_CHUNKS`), `data/processed/*.csv`, `bin_scheme.eps` | the 8 histograms, `summary_<tag>.csv`, `chunks_<tag>.csv` | `scripts/04_analyze.py` |
| 05 compare | the 8 `results/hist/sim_*_N<N>.csv`, `data/processed/*.csv` | 16 figures (PNG+PDF) and `accuracy_test_N<N>.csv` | `scripts/05_compare.py` |
| 06 report | `summary_<tag>.csv`, `xf_<tag>.csv`, `accuracy_test_<tag>.csv`, the two NA49 integrated CSVs | the 5 figures and `summary.md` in `REPORT_DIR`; also reruns if `summary.md` is for another run tag | `scripts/06_report.py` |

Settings that are not part of a file name (`SEED_BASE`, `PHYSICS_LIST`, `TARGET`,
`ENERGIES` order) are not compared; after changing one, run with `FORCE=1`.
The raw-data manifest is no longer created automatically: if it is missing,
restore it with `git checkout data/raw/checksums.sha256`, or run
`scripts/01_download_data.sh --new-manifest` to create a new one on purpose.
Every rule was tested by moving files aside, touching inputs and using `FORCE`
(`scripts/test_flow_control.sh`); the results are in `documents/flow_control.md`.

Every job also queues a `bench_<id>` follow-up job (log `logs/bench_<id>.out`).
It appends the job's Slurm accounting to `documents/benchmarks.md`.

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
sbatch slurm/04_analyze.slurm       # reads ${SIM_DIR}/p<p>GeV_C_N<N>.root, writes results/hist/*_N<N>.csv
sbatch --export=ALL,N_PROTONS=100000 slurm/04_analyze.slurm   # analyse a larger run
sbatch slurm/05_compare.slurm       # figures in ${FIG_DIR}, agreement tables in results/benchmarks/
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

## Report (stage 06)

`slurm/06_report.slurm` runs `scripts/06_report.py` after compare and answers the project
question from the simulation, with data overlaid where they exist. It writes to `REPORT_DIR`
(`config/pipeline.env`, default `results/report/`, tracked in git):

| File | Contents |
| --- | --- |
| `multiplicity_vs_momentum.png` | π⁺ and π⁻ per production interaction vs beam momentum, over all x_F and over −0.1 ≤ x_F < 0.5, with NA49's 3.279 / 2.909 (which cover only that range) at 158 GeV/c |
| `mean_pt_vs_momentum.png` | mean p_T vs beam momentum, over all x_F and over −0.05 ≤ x_F ≤ 0.5 with NA49 (same trapezoid rule on NA49's Table 6 points for both) |
| `dndxf_pi_plus.png`, `dndxf_pi_minus.png` | dn/dx_F for the three momenta, NA49 Table 6 at 158 GeV/c |
| `ratio_vs_xf.png` | π⁻/π⁺ vs x_F for the three momenta, NA49 at 158 GeV/c |
| `summary.md` | the numbers, a one-line caption per figure, the stage-05 agreement table and the open-issue note |

Its inputs come from two additions upstream:
- **Stage 02** also parses NA49's p_T-integrated Table 6 (`tab:integr`: F, dn/dx_F, ⟨p_T⟩, ⟨p_T²⟩
  vs x_F) and the total multiplicities of Sect. 9 into `data/processed/na49_158gev_integrated.csv`
  and `na49_158gev_multiplicity.csv`.
- **Stage 04** also writes `results/hist/xf_<tag>.csv`: a full-phase-space x_F histogram (0.005 bins
  from −1 to 1, plus under- and overflow) of every π± of the production interactions, with Σp_T and
  Σp_T². `summary_<tag>.csv` gains the mean multiplicity per production interaction over all x_F
  and over −0.1 ≤ x_F < 0.5, its error from the per-interaction spread, and the mean p_T.

The NA61/SHINE paper gives only (p, θ) spectra, so there is no data overlay at 31 GeV/c in the
report; that comparison is in stage 05. Figures are labelled "functional test" below N = 10⁷.
The report has one set of file names, so a test run overwrites the tracked one. Point it
elsewhere for tests (`REPORT_DIR=/sciclone/pscr/... N_PROTONS=1000 bash run_pipeline.sh`), or
restore it with `git checkout results/report`.

## Disk: large outputs on scratch

The home filesystem has a 50 GB quota (47.3 GB used on 2026-11-27), so large outputs go
to scratch (`/sciclone/pscr`, Lustre, no user quota, 272 TB free). Set the locations in
`config/pipeline.env`:

| Variable | Default | Contents |
| --- | --- | --- |
| `PIPELINE_SCRATCH` | `/sciclone/pscr/aelangovan/pion-pipeline` | base of the three below |
| `SIM_DIR` | `${PIPELINE_SCRATCH}/sim` | ROOT files and `.runinfo.txt` (stage 03 → 04) |
| `SIM_TMP_DIR` | `${PIPELINE_SCRATCH}/tmp` | per-task `TMPDIR` for g4na49, removed after each task |
| `FIG_DIR` | `${PIPELINE_SCRATCH}/figures` | stage-05 comparison figures, per run |

Only `results/hist/`, `results/benchmarks/`, `results/report/` and `results/figures/final/` stay in the repo. Inputs (`data/raw/`,
`data/processed/`) and `logs/` stay where they were.

**ROOT output size** per 10⁶ protons, measured from the N = 2·10⁵, 10⁶ and 10⁷ runs:

| Beam momentum | 31 GeV/c | 120 GeV/c | 158 GeV/c |
| --- | --- | --- | --- |
| Per 10⁶ protons | 16 MB | 22 MB | 23 MB |
| N = 10⁸ | 1.6 GB | 2.2 GB | 2.3 GB |

Space checks:
- `run_pipeline.sh` checks free space on `SIM_DIR` before submitting. It assumes 24 MB per
  10⁶ protons and energy and requires twice that.
- Each simulate task checks again for its own chunk (`flow_require_space`: `df`, plus the
  Lustre user quota if one is set).
- A shortfall stops the run with an error.

## Chunking

`N_CHUNKS=k` (default 1) splits each energy into k tasks of `N_PROTONS / k` protons. The
array becomes energies × chunks; `run_pipeline.sh` submits `--array=0-(3k−1)`. A
directly submitted `03_simulate.slurm` fails if its array size does not match.

- **Seeds:** each (energy, chunk) gets its own `-x = SEED_BASE + e + 1000·c`. With k = 1
  this is unchanged. The seed table, and how runs with the same seeds share events, are in
  `documents/container.md` ("Seeds").
- **File names:** chunked files are `p<p>GeV_C_N<N>_c<i>of<k>.root`. Stage 04/05 outputs
  carry the run tag `N<N>_c<k>`, so a chunked and an unchunked run of the same N never mix.
- **Merging:** `04_analyze.py` merges chunks by summing raw counts per bin (pions, Σw, Σw²)
  and N_beam, N_int and N_prod, and normalises only after that. It never averages
  normalised histograms. Files are read in batches, so memory stays flat: analyze took 19 s
  and <1 GiB at N = 10⁷.

```bash
N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh        # 4 x 2.5e7 per energy, 12 tasks
```

**Test** (2026-11-27). N = 10⁵ was run as 1 chunk (`SEED_BASE=1000`, jobs 713020–713024) and
as 4 chunks (`SEED_BASE=5000`, an independent sample, jobs 713029–713033).
`slurm/test_chunking.slurm` (job 713071) then analysed each chunk alone and ran
`scripts/test_chunking.py`. **58/58 checks passed:**
- **Merge is exact:** per-bin pion counts of the merged histograms equal the sum of the 4
  single-chunk analyses in every bin of all 8 histograms. So do N_beam, N_int, N_prod and
  the pion totals. Σw and Σw² agree to <10⁻⁹, the CSV print precision.
- **Normalised after merging:** value · bin size / Σw = σ / N_prod(total) and
  1 / (N_beam(total) n L) in every non-empty bin.
- **Consistent within statistics:** 1 chunk vs 4 chunks give χ²/ndf = 1503/1532 over all
  bins with ≥10 pions (p = 0.70). Every histogram has p > 0.09, and N_prod/N_beam and the
  pion totals agree within 2.3σ.
