# Pion Production in p+C

How does pion production in proton–carbon (p+C) interactions change as the proton beam
momentum increases from 31 to 120 to 158 GeV/c? This repository answers that with a Geant4
simulation run as a Slurm pipeline. It compares the simulation with the NA49 (158 GeV/c)
and NA61/SHINE (31 GeV/c) measurements. Pion production in thin targets is the input that
neutrino-beam simulations (for example NuMI) are corrected to.

A plain-language summary with the key figures is in [`docs/index.html`](docs/index.html),
served on GitHub Pages at <https://ambikaelangovan.github.io/pion_production_pipeline/>
once Pages is enabled.

## Answer in brief

From the full run (10⁸ protons per momentum, Geant4 11.4.2 FTFP_BERT; numbers from
[`results/report/summary.md`](results/report/summary.md)):

| Per production interaction | 31 GeV/c | 120 GeV/c | 158 GeV/c | NA49, 158 GeV/c |
| --- | --- | --- | --- | --- |
| π⁺, all x_F | 2.97 | 4.52 | 4.84 | |
| π⁻, all x_F | 2.54 | 4.10 | 4.42 | |
| π⁺ / π⁻, −0.1 ≤ x_F < 0.5 | 2.35 / 2.02 | 3.79 / 3.46 | 4.10 / 3.77 | 3.279 / 2.909 |
| mean p_T, π⁺ [GeV/c] | 0.285 | 0.309 | 0.312 | |

- **Simulation:**
  - Pion multiplicity rises by 63% (π⁺) and 74% (π⁻) from 31 to 158 GeV/c, most of it
    between 31 and 120 GeV/c.
  - Mean p_T rises by 8–9%.
  - The π⁻/π⁺ ratio rises from 0.86 to 0.91.
- **Against data:**
  - Geant4 FTFP_BERT makes 25–29% more pions than NA49 within NA49's x_F range at 158 GeV/c.
  - Integrated over the measured bins, it is 10–24% high against NA49 and 36–50% high
    against NA61 at 31 GeV/c.
  - It has too few π⁺ going forward, and its π⁻/π⁺ ratio does not fall forward as the
    data's does.
- **Open issue:** whether this is the model or the way g4na49 stores secondaries is not
  established. The cause is left as future work. Details and checks are in
  [`documents/results.md`](documents/results.md).

## Pipeline

```mermaid
flowchart LR
    tsv[config/data_sources.tsv] --> S01
    tar[(g4numi-11.4.2.tar)] --> S00
    S00["00 build image<br/>Singularity SIF"] --> S03
    S01["01 download<br/>arXiv sources"] --> S02["02 parse<br/>data/processed/*.csv"]
    S02 --> S03["03 simulate<br/>Slurm array<br/>3 momenta × N_CHUNKS"]
    S03 -->|ROOT files on scratch| S04["04 analyze<br/>results/hist/"]
    S02 --> S04
    S04 --> S05["05 compare<br/>figures, χ², sim/data"]
    S02 --> S05
    S05 --> S06["06 report<br/>results/report/"]
    S04 --> S06
    S03 & S04 & S05 & S06 -.-> B["benchmark hook<br/>documents/benchmarks.md"]
```

`run_pipeline.sh` submits stages 01–06, each as a Slurm job that starts only after the
previous one succeeds (`--dependency=afterok`). It submits 00 too when the image is missing
or fails its checksum. Every stage skips itself when its outputs are newer than its inputs.
It stops with a message when an input is missing. These rules and their tests are described
in [`documents/running_stages.md`](documents/running_stages.md#flow-control) and
[`documents/flow_control.md`](documents/flow_control.md).

| Stage | Script | Inputs | Outputs |
| --- | --- | --- | --- |
| 00 build image | `slurm/00_build_sif.slurm` | `IMAGE_TAR` (docker archive) | `SIF`, `SIF.sha256` |
| 01 download | `slurm/01_download.slurm` → `scripts/01_download_data.sh` | `config/data_sources.tsv`, `data/raw/checksums.sha256` | `data/raw/*.tar.gz`, `data/raw/extracted/` |
| 02 parse | `slurm/02_parse.slurm` → `scripts/02_parse_data.py` | `pcpaper.tex`, `submit.tex` | `data/processed/*.csv` (spectra, NA49 integrated table and totals) |
| 03 simulate | `slurm/03_simulate.slurm` (array: momentum × chunk) | `SIF`, `ENERGIES`, `N_PROTONS`, `N_CHUNKS` | `${SIM_DIR}/p<p>GeV_C_N<N>[_c<i>of<k>].root`, `.runinfo.txt` |
| 04 analyze | `slurm/04_analyze.slurm` → `scripts/04_analyze.py` | the run's ROOT files, `data/processed/`, NA49 `bin_scheme.eps` | `results/hist/`: 8 histograms, `xf_`, `summary_`, `chunks_<tag>.csv`, NA49 bin edges |
| 05 compare | `slurm/05_compare.slurm` → `scripts/05_compare.py` | `results/hist/*_<tag>.csv`, `data/processed/` | `${FIG_DIR}/*_<tag>.{png,pdf}`, `results/benchmarks/accuracy_test_<tag>.csv`, `slices_<tag>.csv` |
| 06 report | `slurm/06_report.slurm` → `scripts/06_report.py` | `summary_`, `xf_<tag>.csv`, `accuracy_test_<tag>.csv`, NA49 integrated CSVs | `${REPORT_DIR}/`: 5 PNG figures, `summary.md` |

`<tag>` is `N<N>`, or `N<N>_c<k>` for k chunks. Logs are `logs/<stage>_<jobid>.out/.err`.
Every job also queues a `bench_<id>` job that appends its Slurm accounting to
`documents/benchmarks.md`.

## Software versions

| Tool | Version | Where recorded |
| --- | --- | --- |
| Geant4 | 11.4.2, physics list FTFP_BERT (g4na49 default) | `documents/container_versions.txt` |
| ROOT | 6.38.00 | same |
| g4numi / g4na49 | as built into the `g4numi:11.4.2` image (`/opt/build/g4numi/g4na49`, source in `/opt/src/g4numi`, no VCS revision in the image); upstream <https://github.com/NuSoftHEP/g4numi> | `documents/container.md` |
| Container base OS | Ubuntu 25.10 | `documents/container_versions.txt` |
| Singularity | singularity-ce 4.4.2-1.el9 (build and compute nodes), 4.1.2-1.el9 (bora login node) | `documents/container.md` |
| Image checksums | tarball `bb915dd…c882`, SIF `108b49c…3f6` (SHA-256) | `documents/container_versions.txt` |
| Python | 3.11.18 | `envs/environment.lock.yml` |
| numpy, pandas, scipy | 2.4.6, 3.1.0, 1.17.1 | same |
| matplotlib | 3.11.2 | same |
| uproot, awkward | 5.7.7, 2.14.0 | same |
| Slurm cluster | W&M bora, `batch` partition | `documents/benchmarks.md` |

## Benchmarks in brief

- **Runtime:** a simulate task costs ~7 s fixed (container, Geant4 and Slurm start-up) plus
  22–32 µs per proton, so start-up dominates below ~2·10⁵ protons.
- **Memory:** flat with N, because events are written as they are made. g4na49 uses ~86 MiB;
  the job peak (0.5 GiB, 1.6–1.8 GiB at 2.5·10⁷) is mostly file cache.
- **Array vs sequential:** the CPU cost is the same. One task per momentum returns results 2–3×
  sooner for a few seconds of extra Slurm overhead each, so the array is the default.
- **Why 10⁸ in 4 chunks:** 10⁸ protons is the first N where the simulation's error is below
  half the data error in ≥90% of bins (95–100%). One 10⁸ task would need ~50 min, near the 1-h
  limit, so each momentum runs as 4 exactly merged chunks of 2.5·10⁷: 21 min and 6.1 GB in total.
- **Accuracy:** Geant4 FTFP_BERT is high in both datasets. It is 1.10× (π⁺) and 1.24× (π⁻)
  NA49 at 158 GeV/c, and 1.36× and 1.50× NA61 at 31 GeV/c. χ²/ndf is 7–18, and the shape
  differs too, which the 2.5% normalisation cannot absorb.

Details: [`documents/performance.md`](documents/performance.md) and
[`documents/results.md`](documents/results.md).

## Reproduce

Run everything from the repository root on the cluster's login node. Every step that takes
more than a few seconds runs as a Slurm job (`documents/AGENTS.md`: nothing over 30 s on
the login node).

**1. Clone.**

```bash
git clone https://github.com/ambikaelangovan/pion_production_pipeline.git
cd pion_production_pipeline
```

**2. Create the Python environment** from the pinned lock file, as a batch job (it takes a
few minutes). Never run `conda init`.

```bash
sbatch -p batch -t 01:00:00 --mem=8G -c 2 -J conda_env -o logs/conda_env_%j.out -e logs/conda_env_%j.err \
    --wrap='module load miniforge3; eval "$(conda shell.bash hook)"; conda env create -f envs/environment.lock.yml'
```

This creates the env `pion-pipeline`. To use another name or a location such as scratch,
add `-n <name>` or `-p <path>` to `conda env create`, and set `PIPELINE_CONDA_ENV` to that
name or path in step 3. The stage scripts activate the env themselves and check
`which python`, so you never need to activate it before submitting. Check the job with
`sacct -j <jobid>`; record it with `scripts/record_benchmark.sh <jobid>` (it is not a
pipeline stage, so no hook records it).

**3. Configure.** `config/pipeline.env` holds every site setting. Each one can be
overridden by exporting it in the shell you use for steps 4 and 5. That keeps the git tree
clean, so outputs are stamped with a clean commit. You can also edit the file and commit the
change. The defaults are the maintainer's paths on bora. Another user must at least set
`PIPELINE_SCRATCH` to a writable directory and `CONTAINER_DIR` to where the image tarball is.
For example:

```bash
export PIPELINE_SCRATCH=/sciclone/pscr/$USER/pion-pipeline      # large outputs
export CONTAINER_DIR=/sciclone/pscr/$USER/pion-pipeline/container
export PIPELINE_CONDA_ENV=pion-pipeline                         # or the -n name / -p path of step 2
```

| Variable | Default | Meaning |
| --- | --- | --- |
| `CONTAINER_DIR` | `/sciclone/pscr/aelangovan/pion-pipeline/container` | holds the image tarball `g4numi-11.4.2.tar` and the built SIF |
| `SBATCH_PARTITION` | `batch` | Slurm partition for every job |
| `PIPELINE_SCRATCH` | `/sciclone/pscr/aelangovan/pion-pipeline` | base of `SIM_DIR`, `SIM_TMP_DIR`, `FIG_DIR` (large outputs) |
| `REPORT_DIR` | `results/report` | stage-06 output (tracked in git: use scratch for tests) |
| `PIPELINE_CONDA_ENV` | `pion-pipeline` | conda env name or prefix used by every Python stage |

The image tarball (2.7 GB, not in git) comes from the maintainer. Put it in
`CONTAINER_DIR`; `run_pipeline.sh` then builds the SIF (~18 min, 8 GiB) the first time.
Details are in [`documents/container.md`](documents/container.md).

**4. Functional test (N = 1000).** Point the report at scratch, so the tracked full-run
report is not overwritten:

```bash
export REPORT_DIR=/sciclone/pscr/$USER/pion-pipeline/report_N1000   # any writable path
N_PROTONS=1000 bash run_pipeline.sh --dry-run    # print the sbatch commands only
N_PROTONS=1000 bash run_pipeline.sh              # submit 01-06 (and 00 if needed)
```

The script prints the job IDs and an `sacct` command to follow them. The chain takes 1–2 min
on an empty queue. Then check that the result matches the committed one. The same seeds give
the same events, so only the date and commit columns may differ:

```bash
for f in accuracy_test_N1000 slices_N1000; do
    diff <(git show HEAD:results/benchmarks/$f.csv | cut -d, -f3-) <(cut -d, -f3- results/benchmarks/$f.csv) \
        && echo "$f: identical"
done
git diff --quiet HEAD -- data/processed && echo "data/processed: identical"
```

N = 1000 has ~15 interactions per momentum. It tests the machinery, not the physics, and its
figures are labelled "functional test". What it produces:
- **Simulation:** `${SIM_DIR}/p{31,120,158}GeV_C_N1000.root` and their `.runinfo.txt`.
- **Histograms:** `results/hist/*_N1000.csv`.
- **Figures:** 8 comparison figures (PNG and PDF) in `${FIG_DIR}`.
- **Agreement:** `results/benchmarks/{accuracy_test,slices}_N1000.csv`.
- **Report:** in `REPORT_DIR`.
- **Job records:** one entry per job in `documents/benchmarks.md`.

**5. Full run (N = 10⁸ per momentum).** Run it from a clean, committed tree, so every output
records a clean commit. Leave `REPORT_DIR` unset, so the report goes to `results/report/`.

```bash
unset REPORT_DIR
N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh        # add FORCE=1 to redo existing outputs
```

This takes ~21 min on an empty queue (12 simulation tasks of 10–18 min) and writes 6.1 GB of
ROOT files to scratch. Timings, disk and the comparison with data are in
[`documents/results.md`](documents/results.md). The comparison figures of the run used here
are copied to `results/figures/final/`. `FORCE=1` reruns stages 01–06, and `FORCE_SIF=1`
rebuilds the image.

Running single stages, chunking, the disk layout and every setting are covered in
[`documents/running_stages.md`](documents/running_stages.md).

## Repository layout

| Path | Contents |
| --- | --- |
| `run_pipeline.sh` | submits the whole chain |
| `config/` | `pipeline.env` (site settings), `data_sources.tsv` (what to download) |
| `slurm/` | one job script per stage; `lib/flow.sh` (flow control), `lib/benchmark_hook.sh` |
| `scripts/` | the stage programs, plus `06_scaling.py`, `07_statistics.py` (benchmark studies) and tests |
| `envs/` | `environment.yml` (direct dependencies), `environment.lock.yml` (pinned) |
| `data/` | `raw/` (checksums and sources; downloads not tracked), `processed/` (parsed tables, tracked) |
| `results/` | `report/`, `figures/final/`, `benchmarks/` tracked; `hist/` regenerated |
| `docs/` | the public summary page (GitHub Pages) |
| `documents/` | detailed documentation (below) |

| Document | Contents |
| --- | --- |
| [`documents/running_stages.md`](documents/running_stages.md) | flow control, each stage in detail, report, disk, chunking |
| [`documents/results.md`](documents/results.md) | full run, statistics and accuracy vs N, the open issue |
| [`documents/performance.md`](documents/performance.md) | simulate-stage scaling, array vs sequential, how jobs are recorded |
| [`documents/analysis_plan.md`](documents/analysis_plan.md) | selection, kinematics, binning, normalisation, χ² definition |
| [`documents/sim_output.md`](documents/sim_output.md) | the g4na49 output tree and its known issues |
| [`documents/container.md`](documents/container.md) | image, g4na49 options, seeds |
| [`documents/flow_control.md`](documents/flow_control.md) | flow-control tests |
| [`documents/reproducibility.md`](documents/reproducibility.md) | fresh-clone test of these instructions |
| [`documents/benchmarks.md`](documents/benchmarks.md) | one record per Slurm job |
| [`documents/AGENTS.md`](documents/AGENTS.md) | rules for AI agents working in this repo |

## Citations

- **NA49:** C. Alt et al., "Inclusive production of charged pions in p+C collisions at
  158 GeV/c beam momentum", *Eur. Phys. J. C* 49 (2007) 897, arXiv:hep-ex/0606028.
- **NA61/SHINE:** N. Abgrall et al., "Measurements of cross sections and charged pion spectra
  in proton-carbon interactions at 31 GeV/c", *Phys. Rev. C* 84 (2011) 034604,
  arXiv:1102.0983.
- **Geant4:**
  - S. Agostinelli et al., *Nucl. Instrum. Meth. A* 506 (2003) 250;
  - J. Allison et al., *IEEE Trans. Nucl. Sci.* 53 (2006) 270;
  - J. Allison et al., *Nucl. Instrum. Meth. A* 835 (2016) 186.
- **g4numi:** NuMI Geant4 simulation (NuSoftHEP), <https://github.com/NuSoftHEP/g4numi>.
  The `g4na49` thin-target program was used as built into the `g4numi:11.4.2` image
  (Geant4 11.4.2, ROOT 6.38.00) provided by M. Kordosky; no source revision is recorded in
  the image.
- **Singularity:** G. M. Kurtzer, V. Sochat, M. W. Bauer, *PLoS ONE* 12 (2017) e0177459.
- **ROOT:** R. Brun and F. Rademakers, *Nucl. Instrum. Meth. A* 389 (1997) 81.
- **uproot:** J. Pivarski et al., <https://github.com/scikit-hep/uproot5>.
- **awkward:** J. Pivarski et al., <https://github.com/scikit-hep/awkward>.

## AI assistance

Most of the code and documentation was written with AI coding assistants working on the
user's requests: OpenAI Codex (GPT-5) at the start (13 log entries) and then Claude Code
(`claude-opus-5-5`). Every request and every change,
with its date and model, is logged in
[`documents/prompt_action_log.md`](documents/prompt_action_log.md). The rules the assistant
followed (login-node limits, conda use, job recording, stopping on failed checks) are in
[`documents/AGENTS.md`](documents/AGENTS.md). The physics choices and decisions at each step
were the user's.
