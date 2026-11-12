# HPC Job Benchmarks

One entry per Slurm job, newest at the bottom. Entries are appended automatically
when a job submitted from `slurm/` finishes (see `slurm/lib/benchmark_hook.sh`),
or manually with `scripts/record_benchmark.sh <jobid>`. All figures come from
Slurm accounting (`sacct`, `scontrol`). Fill in the "Environment / notes" row by hand.

## 573923 — build_sif (2026-10-29)

| Field | Value |
| --- | --- |
| Command | `sbatch slurm/00_build_sif.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `9af7eb0` |
| Cluster / partition / node(s) | bora / batch / bo33 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 2 CPU, 8G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:17:42 (30% of limit) |
| CPU time | 16:08.902 (46% CPU efficiency) |
| Peak memory (MaxRSS) | 8.00 GiB (100% of request) |
| Disk read / write (max step) | 14.41 GiB / 9.51 GiB |
| Submitted / started / ended | 2026-10-29T10:25:35 / 2026-10-29T10:25:35 / 2026-10-29T10:43:17 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_573923.out`, `logs/*_573923.err` |
| Environment / notes | singularity-ce 4.4.2-1.el9 on host. Input: `g4numi-11.4.2.tar` docker archive (2.7 GiB) → `g4numi_11.4.2.sif` (2.2 GiB). Recorded after the fact; the commit is the HEAD at the time, and `slurm/00_build_sif.slurm` was still untracked. Peak RSS reached the full 8G request, probably from page cache during OCI extraction, but the job did not fail. Request 12–16G for rebuilds to leave headroom. Only 46% CPU efficiency, so the build is I/O-bound and 1–2 CPUs is enough. Harmless xattr ENOTSUP warnings on `/sciclone/pscr`. |

## 573955 — hook_test (2026-10-29)

| Field | Value |
| --- | --- |
| Command | `sbatch /local/scr/aelangovan/TMPDIR/claude-263430/-sciclone-home-aelangovan-pion-production-pipeline/109e53a6-304b-4a70-90c8-431dda38b794/scratchpad/hook_test.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `9af7eb0+dirty` |
| Cluster / partition / node(s) | bora / batch / bo29 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 256M memory, no GPU, 00:02:00 time limit |
| Wall-clock time | 00:00:06 (5% of limit) |
| CPU time | 00:00.036 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-10-29T10:53:56 / 2026-10-29T10:53:56 / 2026-10-29T10:54:02 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_573955.out`, `logs/*_573955.err` |
| Environment / notes | Throwaway test (`sleep 5`, no environment) to check that `slurm/lib/benchmark_hook.sh` queues the recorder job (573956), which appended this entry automatically. |

## 574003 — container_info (2026-10-29)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --job-name=container_info --time=00:10:00 --mem=1G --cpus-per-task=1 --output=logs/container_info_%j.out --error=logs/container_info_%j.err --wrap=bash scripts/00_container_info.sh` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c0eb5bc+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:21 (4% of limit) |
| CPU time | 00:17.559 (86% CPU efficiency) |
| Peak memory (MaxRSS) | 594 MiB (58% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-10-29T13:20:18 / 2026-10-29T13:20:18 / 2026-10-29T13:20:39 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_574003.out`, `logs/*_574003.err` |
| Environment / notes | `g4numi_11.4.2.sif` via singularity-ce 4.4.2-1.el9 on the node; no Conda env. Hashes the 2.7 GiB tarball and the 2.2 GiB SIF, then runs `geant4-config`/`root-config` inside the image to regenerate `documents/container_versions.txt`. Disk I/O shows 0 because sacct does not count reads from `/sciclone/pscr`. 1 CPU and 1G are plenty; the runtime is mostly the two SHA-256 passes. |

## 574006_0 — sim_pC (2026-10-29)

| Field | Value |
| --- | --- |
| Command | `sbatch slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo14 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:08 (0% of limit) |
| CPU time | 00:03.981 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 24 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-10-29T13:39:36 / 2026-10-29T13:39:36 / 2026-10-29T13:39:44 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_574006_0.out`, `logs/*_574006_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (`/sciclone/pscr/aelangovan/pion-pipeline/container/`; Geant4 11.4.2, ROOT 6.38.00), `g4na49` with default physics list (FTFP_BERT). Array task 0 of 3 (energies 31/120/158 GeV): 31 GeV proton on C, N_PROTONS=1000, run ID 1000; output `data/sim/p31GeV_C_N1000.root` (30568 bytes), g4na49 time 7 s (from `.runinfo.txt`). Ran before `slurm/03_simulate.slurm` sourced the benchmark hook (and before the script was committed, so commit unknown); recorded retroactively on 2026-11-11 by task ID. Resources: ~7 s per task against a 30 min / 4G request (peak RSS under 0.1 GiB), so the request is far larger than this 1k-proton test needs; reduce `--time`/`--mem` in `slurm/03_simulate.slurm` after the Week 11 scaling runs. |

## 574006_1 — sim_pC (2026-10-29)

| Field | Value |
| --- | --- |
| Command | `sbatch slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo14 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:07 (0% of limit) |
| CPU time | 00:03.993 (57% CPU efficiency) |
| Peak memory (MaxRSS) | 23 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-10-29T13:39:36 / 2026-10-29T13:39:37 / 2026-10-29T13:39:44 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_574006_1.out`, `logs/*_574006_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (`/sciclone/pscr/aelangovan/pion-pipeline/container/`; Geant4 11.4.2, ROOT 6.38.00), `g4na49` with default physics list (FTFP_BERT). Array task 1 of 3 (energies 31/120/158 GeV): 120 GeV proton on C, N_PROTONS=1000, run ID 1001; output `data/sim/p120GeV_C_N1000.root` (31804 bytes), g4na49 time 7 s (from `.runinfo.txt`). Ran before `slurm/03_simulate.slurm` sourced the benchmark hook (and before the script was committed, so commit unknown); recorded retroactively on 2026-11-11 by task ID. Resources: ~7 s per task against a 30 min / 4G request (peak RSS under 0.1 GiB), so the request is far larger than this 1k-proton test needs; reduce `--time`/`--mem` in `slurm/03_simulate.slurm` after the Week 11 scaling runs. |

## 574006_2 — sim_pC (2026-10-29)

| Field | Value |
| --- | --- |
| Command | `sbatch slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo14 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:07 (0% of limit) |
| CPU time | 00:04.022 (57% CPU efficiency) |
| Peak memory (MaxRSS) | 89 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-10-29T13:39:36 / 2026-10-29T13:39:37 / 2026-10-29T13:39:44 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_574006_2.out`, `logs/*_574006_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (`/sciclone/pscr/aelangovan/pion-pipeline/container/`; Geant4 11.4.2, ROOT 6.38.00), `g4na49` with default physics list (FTFP_BERT). Array task 2 of 3 (energies 31/120/158 GeV): 158 GeV proton on C, N_PROTONS=1000, run ID 1002; output `data/sim/p158GeV_C_N1000.root` (32069 bytes), g4na49 time 7 s (from `.runinfo.txt`). Ran before `slurm/03_simulate.slurm` sourced the benchmark hook (and before the script was committed, so commit unknown); recorded retroactively on 2026-11-11 by task ID. Resources: ~7 s per task against a 30 min / 4G request (peak RSS under 0.1 GiB), so the request is far larger than this 1k-proton test needs; reduce `--time`/`--mem` in `slurm/03_simulate.slurm` after the Week 11 scaling runs. |
