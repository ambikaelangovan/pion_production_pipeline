# Simulation container

The simulation stage runs Geant4 inside a Singularity image, so the exact
same software runs on every node and for anyone reproducing the results.
Python analysis uses a separate conda environment (`envs/`).

## Source
- Image: `g4numi:11.4.2`, provided as a docker-archive tarball
  (`g4numi-11.4.2.tar`) by Professor Kordosky.
- Tarball SHA-256: `bb915ddfa80a6f14473250e2d46235df136f0effb764c8c84d4bd4a445d6c882`
- The tarball is not stored in this repo (size:`2.7` GB). Its location on
  the cluster is set in `config/pipeline.env`.

## Building the .sif
    mkdir -p logs
    sbatch slurm/00_build_sif.slurm	# ~18 min, 8 GiB peak memory (job 573923)

The job checks the tarball exists, builds to a temporary name, and writes
`<sif>.sha256` on success. Set `FORCE=1` to rebuild. Peak memory reached the
full 8G request on the first build; see `documents/benchmarks.md`.


## Contents
| Component | Version |
|---|---|
| Singularity used to build the SIF (compute node bo33) | singularity-ce 4.4.2-1.el9 |
| Singularity on the login node (`bora`) | singularity-ce 4.1.2-1.el9 |
| Base OS | "Ubuntu 25.10" |
| Geant4 | 11.4.2 |
| ROOT | 6.38.00 |
| SIF SHA-256 | `108b49c99e10a457b7c9e018f6d46384e6d2ffb1bdf3bdd72f89cb1f8f0083f6` |

Full record: `documents/container_versions.txt`
(regenerate with `bash scripts/00_container_info.sh`).

## The simulation executable: g4na49
Thin-target hadron production: a proton beam on a thin target, recording
every secondary particle.
- Location in image: `/opt/build/g4numi/g4na49` (source: `/opt/src/g4numi/`)
- Environment needed: `LD_LIBRARY_PATH=/opt/build/g4numi:$LD_LIBRARY_PATH`


| Flag | Meaning | Value used in this pipeline |
|---|---|---|
| `-t` | target | carbon |
| `-p` | beam particle | proton |
| `-e` | beam **kinetic** energy T (GeV): g4na49 passes it to `/gun/energy` (`g4na49.cc:85`), which Geant4 reads as kinetic energy | T = sqrt(p² + m_p²) − m_p for p = 31, 120, 158 GeV/c, computed in `slurm/03_simulate.slurm` (30.075924, 119.065396, 157.064514; m_p = 938.272013 MeV, G4Proton's mass in this image) |
| `-n` | number of events | 1000 (test) |
| `-l` | Geant4 physics list|not set (default `FTFP_BERT`) |
| `-y` | interactive y/n checking configuration | always set |
| `-f` | output ROOT file name | `p<E>GeV_C_N<N>.root` (e.g. `p31GeV_C_N1000.root`), or `p<E>GeV_C_N<N>_c<i>of<k>.root` for chunk i of k (written as `.partial.root`, renamed on success) |
| `-k` | Directory to write the output file into | `/sim` inside the container = `SIM_DIR` on scratch (`config/pipeline.env`), bound with `--bind ${SIM_DIR}:/sim` |
| `-x` | Run number; also the 2nd random seed (`/random/setSeeds <energy> <run number>` in `g4na49.cc`), so the same `-e`/`-x` reproduces a run exactly and a different `-x` gives an independent one. Verified 2026-11-11 (job 622123: 31 GeV, N=200, `-x 5000` twice gave identical trees, `-x 5001` differed). Files are not byte-identical (ROOT header metadata), so compare contents, not checksums. The 1st seed is the `-e` string: `/random/setSeeds` accepts a decimal value and keeps its integer part (job 625459: `30.075902` and `30` give the same engine state), so the three momenta get seeds 30, 119, 157. Same-seed check repeated at T = 30.075902 GeV (job 625461): `-x 5000` twice identical, `-x 5001` different | `SEED_BASE + e + 1000·c` for energy index e and chunk c (see "Seeds" below); g4na49 default 1 |


## Known issues
- Momenta and p_T in the output tree are in MeV (Geant4 internal units); the value
  given with -e is kinetic energy in GeV, and `setup.energy` stores that same T.
  Runs before 2026-11-12 (job 574006) passed the momentum itself as -e, so they
  simulated p = 31.92 / 120.93 / 158.94 GeV/c; they were replaced by job 625462
- ROOT's interpreter (Cling, `/opt/root/lib/libCling.so`), loaded by g4na49 at
  startup, needs a writable `TMPDIR`. Singularity passes the host `TMPDIR` into
  the container, and the host path (e.g. `/local/scr/...`) is not visible there,
  so ROOT printed `error: unable to make temporary file` (job 574006; the run
  itself still completed). `slurm/03_simulate.slurm` now sets
  `SINGULARITYENV_TMPDIR` to a per-task directory
  `${SIM_TMP_DIR}/tmp_<jobid>_<task>/` on scratch (bound as `/simtmp`), created
  before the run and removed when the task ends. Do the same when running g4na49 by hand.


## Citations
- Geant4: S. Agostinelli et al., *Nucl. Instrum. Meth. A* 506 (2003) 250;
  J. Allison et al., *IEEE Trans. Nucl. Sci.* 53 (2006) 270;
  J. Allison et al., *Nucl. Instrum. Meth. A* 835 (2016) 186.
- Singularity: G. M. Kurtzer, V. Sochat, M. W. Bauer, *PLoS ONE* 12 (2017) e0177459.
- g4numi: M. Kordosky

## Seeds

`slurm/03_simulate.slurm` gives every task a fixed seed pair, not a job-ID-based one, so a
rerun reproduces its events exactly:

- **1st seed:** the integer part of `-e`, the kinetic energy in GeV: 30, 119 and 157 for
  31, 120 and 158 GeV/c.
- **2nd seed (`-x`):** `RUN_ID = SEED_BASE + e + 1000·c`, where `e` is the energy index
  in `ENERGIES` (0, 1, 2) and `c` is the chunk index (0 … `N_CHUNKS`−1). The script
  allows `N_CHUNKS` ≤ 1000, so within one run every (energy, chunk) gets a different
  `RUN_ID`. With `N_CHUNKS=1` it is `SEED_BASE + e`, the same as before chunking.

With the default `SEED_BASE=1000`:

| Energy (GeV/c) | 1st seed | `-x` for chunk 0 | chunk 1 | chunk 2 | chunk 3 |
| --- | --- | --- | --- | --- | --- |
| 31 | 30 | 1000 | 2000 | 3000 | 4000 |
| 120 | 119 | 1001 | 2001 | 3001 | 4001 |
| 158 | 157 | 1002 | 2002 | 3002 | 4002 |

Each chunk simulates `N_PROTONS / N_CHUNKS` protons; the chunk index and count are written
to the file name (`p<p>GeV_C_N<N>_c<c>of<k>.root`) and `.runinfo.txt`.

**Runs with the same seeds share events.** A run's first events depend only on its seed
pair, so two runs that use the same pair start with identical events:
- With `N_CHUNKS=1`, the N=10⁶ run is the first 10⁶ protons of the N=10⁷ run, for every
  energy.
- Chunk `c` of two chunked runs with the same `SEED_BASE` likewise shares its leading
  events.

This is acceptable for convergence studies, where results at larger N contain those at
smaller N. Do not treat such runs as independent. To get an independent sample, change
`SEED_BASE` by at least 1000 × `N_CHUNKS`, so that no `RUN_ID` repeats. The chunking test
(documents/running_stages.md, "Chunking") uses `SEED_BASE=5000` for the 4-chunk run for this reason.
