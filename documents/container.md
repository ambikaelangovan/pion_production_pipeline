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
| `-e` | beam energy (GeV) | 31, 120, 158 |
| `-n` | number of events | 1000 (test) |
| `-l` | Geant4 physics list|not set (default `FTFP_BERT`) |
| `-y` | interactive y/n checking configuration | always set |
| `-f` | output ROOT file name | `p<E>GeV_C_N<N>.root` (e.g. `p31GeV_C_N1000.root`) |
| `-k` | Directory to write the output file into | `data/sim/` |
| `-x` | Run number / ID, recorded in the output | (default=1) |


## Known issues
- Momenta and p_T in the output tree are in MeV (Geant4 internal units); the beam
  energy given with -e is in GeV


## Citations
- Geant4: S. Agostinelli et al., *Nucl. Instrum. Meth. A* 506 (2003) 250;
  J. Allison et al., *IEEE Trans. Nucl. Sci.* 53 (2006) 270;
  J. Allison et al., *Nucl. Instrum. Meth. A* 835 (2016) 186.
- Singularity: G. M. Kurtzer, V. Sochat, M. W. Bauer, *PLoS ONE* 12 (2017) e0177459.
- g4numi: M. Kordosky
