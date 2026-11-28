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

## 622111 — tree_check (2026-11-11)

| Field | Value |
| --- | --- |
| Command | `srun --job-name=tree_check --partition=batch --ntasks=1 --cpus-per-task=1 --mem=2G --time=00:15:00 bash -s` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `8feab52` |
| Cluster / partition / node(s) | bora / batch / bo06 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:01.605 (40% CPU efficiency) |
| Peak memory (MaxRSS) | 88 MiB (4% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-11T19:21:08 / 2026-11-11T19:41:08 / 2026-11-11T19:41:13 (queue wait 1200 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_622111.out`, `logs/*_622111.err` |
| Environment / notes | Conda env `pion-pipeline` (uproot 5.7.7), run via `srun ... bash -s` from the login node. Read the three 574006 outputs `data/sim/p{31,120,158}GeV_C_N1000.root` (~31 KB each): each has TTree `hAinfo` (21 / 13 / 14 entries at 31 / 120 / 158 GeV; branches npart, pdg, x, p, xf, pt, ff) and `setup` (1 entry). Few entries for 1000 protons, as expected for a thin target; larger N is needed for usable statistics. 2G / 15 min is ample. |

## 622123 — seed_check (2026-11-11)

| Field | Value |
| --- | --- |
| Command | `srun --job-name=seed_check --partition=batch --ntasks=1 --cpus-per-task=1 --mem=2G --time=00:15:00 bash -s` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `8feab52` |
| Cluster / partition / node(s) | bora / batch / bo06 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:18 (2% of limit) |
| CPU time | 00:13.364 (72% CPU efficiency) |
| Peak memory (MaxRSS) | 76 MiB (4% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-11T19:31:28 / 2026-11-11T19:41:08 / 2026-11-11T19:41:26 (queue wait 580 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_622123.out`, `logs/*_622123.err` |
| Environment / notes | `g4numi_11.4.2.sif` (g4na49, default physics list) + Conda env `pion-pipeline` for the comparison, run via `srun ... bash -s`. Seed check: 31 GeV proton on C, N=200, three runs (`-x 5000` twice, `-x 5001`) in node-local `/tmp`, deleted afterwards; 4–7 s each. Same `-x` gave identical tree contents (`hAinfo` 7 entries), different `-x` gave different ones (7 vs 4). With `SINGULARITYENV_TMPDIR` pointing inside the bind, the "unable to make temporary file" error from job 574006 did not appear. |

## 622218_0 — sim_pC (2026-11-11)

| Field | Value |
| --- | --- |
| Command | `sbatch --export=ALL,N_PROTONS=100 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `9b0b3b9` |
| Cluster / partition / node(s) | bora / hima / hi06 |
| Node hardware | 32 CPUs, 251.29 GiB RAM, Linux 5.14.0-687.12.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:07 (0% of limit) |
| CPU time | 00:03.860 (57% CPU efficiency) |
| Peak memory (MaxRSS) | 62 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-11T19:53:43 / 2026-11-11T19:54:10 / 2026-11-11T19:54:17 (queue wait 27 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_622218_0.out`, `logs/*_622218_0.err` |
| Environment / notes | `g4numi_11.4.2.sif` (g4na49, default physics list FTFP_BERT). End-to-end test of `slurm/03_simulate.slurm` at commit `9b0b3b9`: `sbatch --export=ALL,N_PROTONS=100`, entry written automatically by the benchmark hook. Array task 0 of 3: 31 GeV proton on C, N_PROTONS=100, run ID 1000; g4na49 time 5 s. `hAinfo` had 2 entries (job 622232). No "unable to make temporary file" error with the per-task `SINGULARITYENV_TMPDIR`; temp dir removed. Ran on partition **hima** (no partition was requested, and the cluster's all_partitions plugin placed it there), unlike every other job here (batch), so its timings are not directly comparable with the rest; slurm/ scripts now request batch explicitly. Output deleted after the test; logs `logs/sim_622218_0.*` kept. |

## 622218_1 — sim_pC (2026-11-11)

| Field | Value |
| --- | --- |
| Command | `sbatch --export=ALL,N_PROTONS=100 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `9b0b3b9` |
| Cluster / partition / node(s) | bora / hima / hi06 |
| Node hardware | 32 CPUs, 251.29 GiB RAM, Linux 5.14.0-687.12.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:06 (0% of limit) |
| CPU time | 00:03.872 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-11T19:53:43 / 2026-11-11T19:55:10 / 2026-11-11T19:55:16 (queue wait 87 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_622218_1.out`, `logs/*_622218_1.err` |
| Environment / notes | `g4numi_11.4.2.sif` (g4na49, default physics list FTFP_BERT). End-to-end test of `slurm/03_simulate.slurm` at commit `9b0b3b9`: `sbatch --export=ALL,N_PROTONS=100`, entry written automatically by the benchmark hook. Array task 1 of 3: 120 GeV proton on C, N_PROTONS=100, run ID 1001; g4na49 time 4 s. `hAinfo` had 0 entries (job 622232). Empty tree is statistical: thin target gives ~1–2 interactions per 100 protons, and the fixed seed reproduces it. No "unable to make temporary file" error with the per-task `SINGULARITYENV_TMPDIR`; temp dir removed. Ran on partition **hima** (no partition was requested, and the cluster's all_partitions plugin placed it there), unlike every other job here (batch), so its timings are not directly comparable with the rest; slurm/ scripts now request batch explicitly. MaxRSS 0: the ~6 s task ended before the first accounting sample. Output deleted after the test; logs `logs/sim_622218_1.*` kept. |

## 622218_2 — sim_pC (2026-11-11)

| Field | Value |
| --- | --- |
| Command | `sbatch --export=ALL,N_PROTONS=100 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `9b0b3b9` |
| Cluster / partition / node(s) | bora / hima / hi06 |
| Node hardware | 32 CPUs, 251.29 GiB RAM, Linux 5.14.0-687.12.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:06 (0% of limit) |
| CPU time | 00:03.856 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-11T19:53:43 / 2026-11-11T19:56:10 / 2026-11-11T19:56:16 (queue wait 147 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_622218_2.out`, `logs/*_622218_2.err` |
| Environment / notes | `g4numi_11.4.2.sif` (g4na49, default physics list FTFP_BERT). End-to-end test of `slurm/03_simulate.slurm` at commit `9b0b3b9`: `sbatch --export=ALL,N_PROTONS=100`, entry written automatically by the benchmark hook. Array task 2 of 3: 158 GeV proton on C, N_PROTONS=100, run ID 1002; g4na49 time 4 s. `hAinfo` had 1 entries (job 622232). No "unable to make temporary file" error with the per-task `SINGULARITYENV_TMPDIR`; temp dir removed. Ran on partition **hima** (no partition was requested, and the cluster's all_partitions plugin placed it there), unlike every other job here (batch), so its timings are not directly comparable with the rest; slurm/ scripts now request batch explicitly. MaxRSS 0: the ~6 s task ended before the first accounting sample. Output deleted after the test; logs `logs/sim_622218_2.*` kept. |

## 622232 — tree_check_n100 (2026-11-11)

| Field | Value |
| --- | --- |
| Command | `srun --job-name=tree_check_n100 --partition=batch --ntasks=1 --cpus-per-task=1 --mem=2G --time=00:15:00 bash -s` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `9b0b3b9` |
| Cluster / partition / node(s) | bora / batch / bo06 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:01.538 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-11T19:59:39 / 2026-11-11T20:04:31 / 2026-11-11T20:04:35 (queue wait 292 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_622232.out`, `logs/*_622232.err` |
| Environment / notes | Conda env `pion-pipeline` (uproot 5.7.7), via `srun ... bash -s`. Tree check of the job 622218 N=100 outputs: `hAinfo` 2 / 0 / 1 entries at 31 / 120 / 158 GeV, `setup` 1 entry each. |

## 622311_0 — sim_pC (2026-11-11)

| Field | Value |
| --- | --- |
| Command | `sbatch --array=0 --export=ALL,N_PROTONS=100 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `e69492f+dirty` |
| Cluster / partition / node(s) | bora / batch / bo06 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:06 (0% of limit) |
| CPU time | 00:03.859 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 2 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-11T20:10:23 / 2026-11-11T20:26:27 / 2026-11-11T20:26:33 (queue wait 964 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_622311_0.out`, `logs/*_622311_0.err` |
| Environment / notes | `g4numi_11.4.2.sif` (g4na49, default physics list). One-task test of the uncommitted partition + `/usr/bin/time -v` changes: `sbatch --array=0 --export=ALL,N_PROTONS=100 slurm/03_simulate.slurm` (31 GeV, run ID 1000, same settings as 622218_0; identical 12069-byte output). Ran on batch, and the hook's recorder (622372) also ran on batch. `/usr/bin/time` is not installed on compute nodes, so `peak_rss_kib=n/a`; sacct MaxRSS (1.7 MiB, one sample) is not a real peak either. Output deleted; logs kept. |

## 622393 — time_probe (2026-11-11)

| Field | Value |
| --- | --- |
| Command | `srun --partition=batch --ntasks=1 --cpus-per-task=1 --mem=256M --time=00:02:00 --job-name=time_probe bash -c hostname; ls -l /usr/bin/time; rpm -q time 2>&1` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `e69492f+dirty` |
| Cluster / partition / node(s) | bora / batch / bo30 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 256M memory, no GPU, 00:02:00 time limit |
| Wall-clock time | 00:00:01 (1% of limit) |
| CPU time | 00:00.018 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-11T20:26:54 / 2026-11-11T20:27:58 / 2026-11-11T20:27:59 (queue wait 64 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_622393.out`, `logs/*_622393.err` |
| Environment / notes | Probe via `srun`: checked for `/usr/bin/time` on a batch node (bo30). Not installed (`package time is not installed`), unlike on the login node. |

## 622416 — rss_probe (2026-11-11)

| Field | Value |
| --- | --- |
| Command | `srun --partition=batch --ntasks=1 --cpus-per-task=1 --mem=256M --time=00:02:00 --job-name=rss_probe bash -s` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `e69492f+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 256M memory, no GPU, 00:02:00 time limit |
| Wall-clock time | 00:00:02 (2% of limit) |
| CPU time | 00:00.222 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 67 MiB (26% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-11T20:28:12 / 2026-11-11T20:28:22 / 2026-11-11T20:28:24 (queue wait 10 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_622416.out`, `logs/*_622416.err` |
| Environment / notes | Probe via `srun`: alternatives to GNU time on bo10. Not in the image either; cgroup v2 `memory.peak` is readable in the job cgroup; host `python3` on PATH resolved to `~/.conda/envs/flye-env` (a user env leaking into jobs). |

## 625381_0 — sim_pC (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `sbatch --array=0 --export=ALL,N_PROTONS=100 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `e69492f+dirty` |
| Cluster / partition / node(s) | bora / batch / bo18 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:06 (0% of limit) |
| CPU time | 00:03.946 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 66 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T09:39:27 / 2026-11-12T09:39:29 / 2026-11-12T09:39:35 (queue wait 2 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625381_0.out`, `logs/*_625381_0.err` |
| Environment / notes | `g4numi_11.4.2.sif` (g4na49, default physics list). One-task test of the uncommitted cgroup peak-memory change: `sbatch --array=0 --export=ALL,N_PROTONS=100 slurm/03_simulate.slurm` (31 GeV, run ID 1000, same as 622311; identical 12069-byte output). Ran on batch; recorder 625382 also on batch. `.runinfo.txt`: `peak_mem_cgroup_bytes=554659840` (529.0 MiB, from `job_625381/memory.peak`), against sacct MaxRSS 65.6 MiB. Probes 625385/625386 show the cgroup peak is ~86 MiB process memory + ~363 MiB page cache, so it is a safe upper bound for `--mem`. Submitted from a clean environment (no `VIRTUAL_ENV`). Output deleted; logs kept. |

## 625384 — path_probe (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `srun --partition=batch --ntasks=1 --cpus-per-task=1 --mem=256M --time=00:02:00 --job-name=path_probe bash -s` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `e69492f+dirty` |
| Cluster / partition / node(s) | bora / batch / bo18 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 256M memory, no GPU, 00:02:00 time limit |
| Wall-clock time | 00:00:01 (1% of limit) |
| CPU time | 00:00.010 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T09:39:58 / 2026-11-12T09:39:58 / 2026-11-12T09:39:59 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625384.out`, `logs/*_625384.err` |
| Environment / notes | Probe via `srun`: PATH and conda variables inside a job. `python3` resolved to `/usr/bin/python3`, with no `flye-env` and no `CONDA_*`/`VIRTUAL_ENV` set; `.bashrc` is not sourced (non-interactive shell, no `BASH_ENV`). |

## 625385 — memstat_probe (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `srun --partition=batch --ntasks=1 --cpus-per-task=1 --mem=4G --time=00:05:00 --job-name=memstat_probe bash -s` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `e69492f+dirty` |
| Cluster / partition / node(s) | bora / batch / bo18 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:05:00 time limit |
| Wall-clock time | 00:00:05 (2% of limit) |
| CPU time | 00:03.793 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T09:41:00 / 2026-11-12T09:41:00 / 2026-11-12T09:41:05 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625385.out`, `logs/*_625385.err` |
| Environment / notes | Probe via `srun`: g4na49 31 GeV, N=100 in node-local `/tmp` (deleted). Job cgroup `memory.peak` 462.2 MiB; `memory.stat` read after exit is ~0, so it cannot show what made up the peak. |

## 625386 — memstat_probe2 (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `srun --partition=batch --ntasks=1 --cpus-per-task=1 --mem=4G --time=00:05:00 --job-name=memstat_probe2 bash -s` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `e69492f+dirty` |
| Cluster / partition / node(s) | bora / batch / bo18 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:05:00 time limit |
| Wall-clock time | 00:00:06 (2% of limit) |
| CPU time | 00:03.866 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T09:41:18 / 2026-11-12T09:41:18 / 2026-11-12T09:41:24 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625386.out`, `logs/*_625386.err` |
| Environment / notes | Probe via `srun`: same run as 625385 with `memory.stat` sampled every 0.2 s (19 samples). Peak 462.7 MiB; max anon 85.6 MiB, max file (page cache) 363.1 MiB. So the cgroup peak is mostly page cache from the image. |

## 625389 — inspect_sim (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -c 1 --mem=2G -t 00:15:00 -J inspect_sim bash logs/inspect_sim/run.sh` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4` |
| Cluster / partition / node(s) | bora / batch / bo18 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:11 (1% of limit) |
| CPU time | 00:01.278 (9% CPU efficiency) |
| Peak memory (MaxRSS) | 51 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T09:55:24 / 2026-11-12T09:55:24 / 2026-11-12T09:55:35 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_625389.out`, `logs/*_625389.err` |
| Environment / notes | Conda env `pion-pipeline` (miniforge3, `which python` checked; uproot from `envs/environment.lock.yml`) + `g4numi_11.4.2.sif` for the source copy. Interactive `srun` from the login shell (no hook). Input `data/sim/p158GeV_C_N1000.root` (14 `hAinfo` entries). FAILED: my inspection script called `min()` on the string branches of `setup` (numpy `_UFuncNoLoopError`); the `hAinfo` dump had already printed. Fixed and rerun as 625390. Output in `logs/inspect_sim/out.txt` (not the default log names above). |

## 625390 — inspect_sim (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -c 1 --mem=2G -t 00:15:00 -J inspect_sim bash logs/inspect_sim/run.sh` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4` |
| Cluster / partition / node(s) | bora / batch / bo18 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:01.411 (25% CPU efficiency) |
| Peak memory (MaxRSS) | 2 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T09:55:43 / 2026-11-12T09:55:43 / 2026-11-12T09:55:47 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625390.out`, `logs/*_625390.err` |
| Environment / notes | Rerun of 625389 with the string fix. Same env/image. Dumped every branch of `hAinfo` and `setup` in `data/sim/p158GeV_C_N1000.root`, then `singularity exec ... cp -r /opt/src/g4numi` to `logs/inspect_sim/g4numi_src/` (166 files). Output in `logs/inspect_sim/out2.txt`. Results in `documents/sim_output.md`. MaxRSS 2 MiB is below sacct's sampling resolution for a 4 s job; 1 CPU / 2G / 15 min is far more than needed. |

## 625391 — inspect_xf (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -c 1 --mem=2G -t 00:15:00 -J inspect_xf bash logs/inspect_sim/run2.sh` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4` |
| Cluster / partition / node(s) | bora / batch / bo18 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:01.347 (33% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T09:56:52 / 2026-11-12T09:56:52 / 2026-11-12T09:56:55 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625391.out`, `logs/*_625391.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Recomputed x_F and p_T from the stored 4-momenta in all three `data/sim/p{31,120,158}GeV_C_N1000.root` and compared with the stored `xf`/`pt` branches (see `documents/sim_output.md`). Output in `logs/inspect_sim/out3.txt`. 3 s wall time; MaxRSS 1 MiB is below sacct's sampling resolution. |

## 625462_2 — sim_pC (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `sbatch --export=ALL,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4+dirty` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:05 (0% of limit) |
| CPU time | 00:03.876 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T10:13:23 / 2026-11-12T10:13:24 / 2026-11-12T10:13:29 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625462_2.out`, `logs/*_625462_2.err` |
| Environment / notes | `g4numi_11.4.2.sif`, default physics list (FTFP_BERT), N_PROTONS=1000, FORCE=1. First run with momentum → kinetic-energy conversion: p = 158 GeV/c passed as `-e` T (see `.runinfo.txt`), run ID 1002. Replaced `data/sim/p158GeV_C_N1000.root`; beam momentum verified in job 625474. Submitted with a clean environment (no `VIRTUAL_ENV`). |

## 625462_1 — sim_pC (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `sbatch --export=ALL,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4+dirty` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:05 (0% of limit) |
| CPU time | 00:03.901 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T10:13:23 / 2026-11-12T10:13:24 / 2026-11-12T10:13:29 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625462_1.out`, `logs/*_625462_1.err` |
| Environment / notes | `g4numi_11.4.2.sif`, default physics list (FTFP_BERT), N_PROTONS=1000, FORCE=1. First run with momentum → kinetic-energy conversion: p = 120 GeV/c passed as `-e` T (see `.runinfo.txt`), run ID 1001. Replaced `data/sim/p120GeV_C_N1000.root`; beam momentum verified in job 625474. Submitted with a clean environment (no `VIRTUAL_ENV`). |

## 625462_0 — sim_pC (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `sbatch --export=ALL,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4+dirty` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:06 (0% of limit) |
| CPU time | 00:03.876 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 5 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T10:13:23 / 2026-11-12T10:13:23 / 2026-11-12T10:13:29 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625462_0.out`, `logs/*_625462_0.err` |
| Environment / notes | `g4numi_11.4.2.sif`, default physics list (FTFP_BERT), N_PROTONS=1000, FORCE=1. First run with momentum → kinetic-energy conversion: p = 31 GeV/c passed as `-e` T (see `.runinfo.txt`), run ID 1000. Replaced `data/sim/p31GeV_C_N1000.root`; beam momentum verified in job 625474. Submitted with a clean environment (no `VIRTUAL_ENV`). |

## 625457 — seed_src (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -c 1 --mem=2G -t 00:15:00 -J seed_src bash logs/seedcheck/find.sh` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.511 (25% CPU efficiency) |
| Peak memory (MaxRSS) | 142 MiB (7% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T10:11:11 / 2026-11-12T10:11:11 / 2026-11-12T10:11:15 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625457.out`, `logs/*_625457.err` |
| Environment / notes | Interactive `srun` (no hook); image `g4numi_11.4.2.sif`. Searched the image for Geant4 sources (`G4RunMessenger.cc`); none installed, only `/opt/geant4-install` headers and libraries. Script `logs/seedcheck/find.sh`. |

## 625458 — seed_tc (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -c 1 --mem=2G -t 00:15:00 -J seed_tc bash logs/seedcheck/tc.sh` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:01 (0% of limit) |
| CPU time | 00:00.438 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 2 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T10:11:33 / 2026-11-12T10:11:33 / 2026-11-12T10:11:34 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625458.out`, `logs/*_625458.err` |
| Environment / notes | Interactive `srun` (no hook); image `g4numi_11.4.2.sif`. Checked for a compiler: `/usr/bin/g++`, `cmake`, `geant4-config` present. Script `logs/seedcheck/tc.sh`. |

## 625459 — seed_test (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -c 1 --mem=4G -t 00:15:00 -J seed_test bash logs/seedcheck/build_run.sh` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:02.372 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 2 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T10:11:49 / 2026-11-12T10:11:49 / 2026-11-12T10:11:53 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625459.out`, `logs/*_625459.err` |
| Environment / notes | Interactive `srun` (no hook); image `g4numi_11.4.2.sif`. Compiled `logs/seedcheck/seedtest.cc` against Geant4 11.4.2 and applied `/random/setSeeds` with decimal first values: accepted (rc=0), integer part kept (`30.075902`≡`30`, `157.9`≡`157`). So nominal momenta 31/120/158 GeV/c get first seeds 30/119/157. |

## 625460 — seed_check2 (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -c 1 --mem=2G -t 00:15:00 -J seed_check2 bash logs/seedcheck/repro.sh` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:02.205 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T10:12:21 / 2026-11-12T10:12:21 / 2026-11-12T10:12:25 (queue wait 0 s) |
| State / exit code | FAILED / 6:0 |
| Logs | `logs/*_625460.out`, `logs/*_625460.err` |
| Environment / notes | Interactive `srun` (no hook); image `g4numi_11.4.2.sif` + Conda `pion-pipeline`. FAILED (exit 134): bug in my test script, `bash -c` took `-t` as `$0` so g4na49 got malformed arguments and aborted. Fixed and rerun as 625461. |

## 625461 — seed_check2 (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -c 1 --mem=2G -t 00:15:00 -J seed_check2 bash logs/seedcheck/repro.sh` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:19 (2% of limit) |
| CPU time | 00:14.446 (74% CPU efficiency) |
| Peak memory (MaxRSS) | 91 MiB (4% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T10:12:33 / 2026-11-12T10:12:33 / 2026-11-12T10:12:52 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625461.out`, `logs/*_625461.err` |
| Environment / notes | Interactive `srun` (no hook); image `g4numi_11.4.2.sif` + Conda `pion-pipeline` (checked). Same-seed check at T = 30.075902 GeV (31 GeV/c), N=200, node-local `/tmp`: `-x 5000` twice identical (3 entries), `-x 5001` different (5); no refused commands. Also printed G4Proton mass 938.272013 MeV. Output `logs/seedcheck/repro_out.txt`. |

## 625474 — p_check (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -c 1 --mem=2G -t 00:15:00 -J p_check bash logs/seedcheck/pcheck.sh` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:01.261 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T10:15:46 / 2026-11-12T10:15:46 / 2026-11-12T10:15:48 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625474.out`, `logs/*_625474.err` |
| Environment / notes | Interactive `srun`, Conda `pion-pipeline` (checked). Read the 625462 outputs: `setup.energy` (T) gives p_beam = 31.000000/120.000000/158.000000 GeV/c; per-event Σp_z of secondaries 30.995–31.000, 119.44–120.00, 157.998–158.001 GeV/c (one 120 GeV event lacks 0.56 GeV/c). Max npart 42/42/53. Output `logs/seedcheck/pcheck_out.txt`. |

## 625489 — analyze (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `sbatch slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4+dirty` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:09 (1% of limit) |
| CPU time | 00:01.533 (22% CPU efficiency) |
| Peak memory (MaxRSS) | 40 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T10:25:29 / 2026-11-12T10:25:29 / 2026-11-12T10:25:38 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_625489.out`, `logs/*_625489.err` |
| Environment / notes | Conda env `pion-pipeline` (checked in the script). `sbatch slurm/04_analyze.slurm`, first runs of `scripts/04_analyze.py` on the job-625462 N=1000 files. FAILED (exit 1) in the NA49 edge step, a bug in my script: after snapping, the shared box's lower edge is exactly p_T = 0.05, and the strict `lo < c` test put the excluded centre (0.25, 0.05) in no box. Changed to half-open `[lo, hi)` and resubmitted as 625492. |

## 625492 — analyze (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `sbatch slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4+dirty` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:01.636 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T10:25:57 / 2026-11-12T10:25:57 / 2026-11-12T10:26:00 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_625492.out`, `logs/*_625492.err` |
| Environment / notes | Conda env `pion-pipeline` (checked in the script). `sbatch slurm/04_analyze.slurm`, first runs of `scripts/04_analyze.py` on the job-625462 N=1000 files. FAILED (exit 1) on a real check: in `bin_scheme.eps` the x_F = 0.125 boxes (0.1125–0.1375) and x_F = 0.15 boxes (0.13–0.17) overlap by 0.0075 in x_F at p_T 0.35–0.45, 0.45–0.55, 0.55–0.65 GeV/c (17 PostScript units, well above the 1-unit resolution). Waiting for the user's decision; no outputs written beyond the check. 3 s wall time; 2G / 15 min ample. |

## 625494 — analyze (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `sbatch slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `0987ff4+dirty` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:06 (1% of limit) |
| CPU time | 00:04.659 (83% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-12T10:30:17 / 2026-11-12T10:30:17 / 2026-11-12T10:30:23 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625494.out`, `logs/*_625494.err` |
| Environment / notes | Conda env `pion-pipeline` (checked in the script). `sbatch slurm/04_analyze.slurm` on the job-625462 N=1000 files, after the standing NA49 edge rule was added. COMPLETED: 264 NA49 bins placed (6 overlapping, kept), 6 excluded; 10 CSVs in `results/hist/`. f_QE 0.06/0.08/0.07 at 31/120/158 GeV/c; σ_G4,prod 272/192/208 mb. 6 s wall time; 2G / 15 min is ample at this N. |

## 625520 — compare (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `sbatch slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `6795f10` |
| Cluster / partition / node(s) | bora / batch / bo44 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:32 (4% of limit) |
| CPU time | 00:23.857 (75% CPU efficiency) |
| Peak memory (MaxRSS) | 231 MiB (11% of request) |
| Disk read / write (max step) | 88 MiB / 2 MiB |
| Submitted / started / ended | 2026-11-12T10:43:54 / 2026-11-12T10:43:54 / 2026-11-12T10:44:26 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625520.out`, `logs/*_625520.err` |
| Environment / notes | Conda env `pion-pipeline` (checked; matplotlib Agg). `sbatch slurm/05_compare.slurm` on the job-625494 histograms (N=1000): 8 figures (PNG+PDF) in `results/figures/`, `results/benchmarks/accuracy_test_N1000.csv`. ~30 s, mostly matplotlib import and PDF output; 2G / 15 min is ample. First run: completed, but the ratio panels (linear 0–2.5) hid most points and the top margin was too large. Superseded by 625531. |

## 625524 — compare (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `sbatch slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `6795f10+dirty` |
| Cluster / partition / node(s) | bora / batch / bo34 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:32 (4% of limit) |
| CPU time | 00:28.179 (88% CPU efficiency) |
| Peak memory (MaxRSS) | 365 MiB (18% of request) |
| Disk read / write (max step) | 89 MiB / 2 MiB |
| Submitted / started / ended | 2026-11-12T10:45:33 / 2026-11-12T10:45:33 / 2026-11-12T10:46:05 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625524.out`, `logs/*_625524.err` |
| Environment / notes | Conda env `pion-pipeline` (checked; matplotlib Agg). `sbatch slurm/05_compare.slurm` on the job-625494 histograms (N=1000): 8 figures (PNG+PDF) in `results/figures/`, `results/benchmarks/accuracy_test_N1000.csv`. ~30 s, mostly matplotlib import and PDF output; 2G / 15 min is ample. Log-scale ratio axis, figure legend, trimmed margins, and `integrated_ratio` added to the accuracy CSV. Ratio-panel x labels were hidden by the next row. Superseded. |

## 625528 — compare (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `sbatch slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `6795f10+dirty` |
| Cluster / partition / node(s) | bora / batch / bo21 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:45 (5% of limit) |
| CPU time | 00:28.431 (62% CPU efficiency) |
| Peak memory (MaxRSS) | 366 MiB (18% of request) |
| Disk read / write (max step) | 88 MiB / 1 MiB |
| Submitted / started / ended | 2026-11-12T10:46:25 / 2026-11-12T10:46:25 / 2026-11-12T10:47:10 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625528.out`, `logs/*_625528.err` |
| Environment / notes | Conda env `pion-pipeline` (checked; matplotlib Agg). `sbatch slurm/05_compare.slurm` on the job-625494 histograms (N=1000): 8 figures (PNG+PDF) in `results/figures/`, `results/benchmarks/accuracy_test_N1000.csv`. ~30 s, mostly matplotlib import and PDF output; 2G / 15 min is ample. Nested grids so each data/ratio pair has its own x axis. NA61 legend still listed NA49-only entries. Superseded. |

## 625531 — compare (2026-11-12)

| Field | Value |
| --- | --- |
| Command | `sbatch slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `6795f10+dirty` |
| Cluster / partition / node(s) | bora / batch / bo21 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:31 (3% of limit) |
| CPU time | 00:28.470 (90% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 89 MiB / 2 MiB |
| Submitted / started / ended | 2026-11-12T10:47:24 / 2026-11-12T10:47:24 / 2026-11-12T10:47:55 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_625531.out`, `logs/*_625531.err` |
| Environment / notes | Conda env `pion-pipeline` (checked; matplotlib Agg). `sbatch slurm/05_compare.slurm` on the job-625494 histograms (N=1000): 8 figures (PNG+PDF) in `results/figures/`, `results/benchmarks/accuracy_test_N1000.csv`. ~30 s, mostly matplotlib import and PDF output; 2G / 15 min is ample. Final run for this commit: dataset-specific legends. Agreement (functional test only): χ²/ndf 0.64/0.74 (158 π+/π−), 0.84/0.91 (31 π+/π−); all-bins sim/data 0.98±0.15, 1.12±0.18, 1.18±0.23, 1.37±0.26. |

## 712554 — net_probe (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -c 1 --mem=256M -t 00:02:00 -J net_probe bash -c hostname; for u in https://arxiv.org/e-print/1102.0983 https://github.com; do curl -sS -o /dev/null -m 15 -w "%{http_code} %{time_total}s $u\n" -I "$u" ` |
| Working dir / commit | `` @ `0b0d0eb` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 256M memory, no GPU, 00:02:00 time limit |
| Wall-clock time | 00:00:02 (2% of limit) |
| CPU time | 00:00.185 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 8 MiB (3% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:23:24 / 2026-11-27T22:23:24 / 2026-11-27T22:23:26 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712554.out`, `logs/*_712554.err` |
| Environment / notes | Interactive `srun` probe (no hook): compute-node internet access. bo03 reached arxiv.org e-print (HTTP 301, 0.07 s) and github.com (200); `wget --spider` ok. So 01/02 run as Slurm jobs in run_pipeline.sh. |

## 712558 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127` @ `6d32dbc` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.421 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 6 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:25:34 / 2026-11-27T22:25:34 / 2026-11-27T22:25:37 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712558.out`, `logs/*_712558.err` |
| Environment / notes | Run 1 of `N_PROTONS=1000 bash run_pipeline.sh` from a fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127`, commit 6d32dbc). Submitted by run_pipeline.sh with afterok chaining; the hook recorded it in the clone. The clone stamped jobs after the first as `6d32dbc+dirty` because the hook's own benchmark entries made the tree dirty (fixed in 7f24a95). Downloaded both arXiv sources on the compute node; both checksums OK against `data/raw/checksums.sha256`. No Python. |

## 712559 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 --dependency=afterok:712558 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127` @ `6d32dbc` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:07 (1% of limit) |
| CPU time | 00:00.865 (14% CPU efficiency) |
| Peak memory (MaxRSS) | 47 MiB (5% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:25:34 / 2026-11-27T22:25:37 / 2026-11-27T22:25:44 (queue wait 3 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712559.out`, `logs/*_712559.err` |
| Environment / notes | Run 1 of `N_PROTONS=1000 bash run_pipeline.sh` from a fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127`, commit 6d32dbc). Submitted by run_pipeline.sh with afterok chaining; the hook recorded it in the clone. The clone stamped jobs after the first as `6d32dbc+dirty` because the hook's own benchmark entries made the tree dirty (fixed in 7f24a95). Conda env `pion-pipeline` (checked). Regenerated `data/processed/*.csv`, identical to the committed files. |

## 712560_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 --dependency=afterok:712559 --kill-on-invalid-dep=yes slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127` @ `6d32dbc` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:11 (1% of limit) |
| CPU time | 00:03.976 (36% CPU efficiency) |
| Peak memory (MaxRSS) | 29 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:25:34 / 2026-11-27T22:25:44 / 2026-11-27T22:25:55 (queue wait 10 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712560_0.out`, `logs/*_712560_0.err` |
| Environment / notes | Run 1 of `N_PROTONS=1000 bash run_pipeline.sh` from a fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127`, commit 6d32dbc). Submitted by run_pipeline.sh with afterok chaining; the hook recorded it in the clone. The clone stamped jobs after the first as `6d32dbc+dirty` because the hook's own benchmark entries made the tree dirty (fixed in 7f24a95). `g4numi_11.4.2.sif`, FTFP_BERT, N=1000, SEED_BASE 1000. Task 0, p = 31 GeV/c. Tree contents identical to the earlier N=1000 file. |

## 712560_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 --dependency=afterok:712559 --kill-on-invalid-dep=yes slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127` @ `6d32dbc` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:11 (1% of limit) |
| CPU time | 00:03.980 (36% CPU efficiency) |
| Peak memory (MaxRSS) | 15 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:25:34 / 2026-11-27T22:25:44 / 2026-11-27T22:25:55 (queue wait 10 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712560_1.out`, `logs/*_712560_1.err` |
| Environment / notes | Run 1 of `N_PROTONS=1000 bash run_pipeline.sh` from a fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127`, commit 6d32dbc). Submitted by run_pipeline.sh with afterok chaining; the hook recorded it in the clone. The clone stamped jobs after the first as `6d32dbc+dirty` because the hook's own benchmark entries made the tree dirty (fixed in 7f24a95). `g4numi_11.4.2.sif`, FTFP_BERT, N=1000, SEED_BASE 1000. Task 1, p = 120 GeV/c. Tree contents identical to the earlier N=1000 file. |

## 712560_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 --dependency=afterok:712559 --kill-on-invalid-dep=yes slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127` @ `6d32dbc` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:10 (1% of limit) |
| CPU time | 00:04.021 (40% CPU efficiency) |
| Peak memory (MaxRSS) | 92 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:25:34 / 2026-11-27T22:25:44 / 2026-11-27T22:25:54 (queue wait 10 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712560_2.out`, `logs/*_712560_2.err` |
| Environment / notes | Run 1 of `N_PROTONS=1000 bash run_pipeline.sh` from a fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127`, commit 6d32dbc). Submitted by run_pipeline.sh with afterok chaining; the hook recorded it in the clone. The clone stamped jobs after the first as `6d32dbc+dirty` because the hook's own benchmark entries made the tree dirty (fixed in 7f24a95). `g4numi_11.4.2.sif`, FTFP_BERT, N=1000, SEED_BASE 1000. Task 2, p = 158 GeV/c. Tree contents identical to the earlier N=1000 file. |

## 712561 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 --dependency=afterok:712560 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127` @ `6d32dbc` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:22 (2% of limit) |
| CPU time | 00:04.790 (23% CPU efficiency) |
| Peak memory (MaxRSS) | 83 MiB (4% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:25:34 / 2026-11-27T22:25:55 / 2026-11-27T22:26:17 (queue wait 21 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712561.out`, `logs/*_712561.err` |
| Environment / notes | Run 1 of `N_PROTONS=1000 bash run_pipeline.sh` from a fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127`, commit 6d32dbc). Submitted by run_pipeline.sh with afterok chaining; the hook recorded it in the clone. The clone stamped jobs after the first as `6d32dbc+dirty` because the hook's own benchmark entries made the tree dirty (fixed in 7f24a95). Conda env `pion-pipeline` (checked). Wrote `results/hist/*_N1000.csv`; bodies identical to the earlier run. |

## 712562 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 --dependency=afterok:712561 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127` @ `6d32dbc` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:37 (4% of limit) |
| CPU time | 00:28.219 (76% CPU efficiency) |
| Peak memory (MaxRSS) | 247 MiB (12% of request) |
| Disk read / write (max step) | 89 MiB / 2 MiB |
| Submitted / started / ended | 2026-11-27T22:25:34 / 2026-11-27T22:26:17 / 2026-11-27T22:26:54 (queue wait 43 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712562.out`, `logs/*_712562.err` |
| Environment / notes | Run 1 of `N_PROTONS=1000 bash run_pipeline.sh` from a fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone_20261127`, commit 6d32dbc). Submitted by run_pipeline.sh with afterok chaining; the hook recorded it in the clone. The clone stamped jobs after the first as `6d32dbc+dirty` because the hook's own benchmark entries made the tree dirty (fixed in 7f24a95). Conda env `pion-pipeline` (checked). 8 figures (PNG+PDF) and `accuracy_test_N1000.csv`; numbers identical to the earlier run. |

## 712585 — clone_check (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -c 1 --mem=2G -t 00:15:00 -J clone_check bash -c module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `7f24a95` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:06 (1% of limit) |
| CPU time | 00:01.531 (33% CPU efficiency) |
| Peak memory (MaxRSS) | 91 MiB (4% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:27:15 / 2026-11-27T22:27:15 / 2026-11-27T22:27:21 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712585.out`, `logs/*_712585.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Interactive `srun` (`logs/inspect_sim/clonecheck.py`): compared fresh clone 1 with the working copy's earlier N=1000 outputs. The hAinfo/setup trees at 31/120/158 GeV/c, all 8 histogram CSVs, summary, bin edges, accuracy table (minus date/commit) and the 4 processed CSVs were all identical. |

## 712587 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127` @ `7f24a95` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.427 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 10 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:28:16 / 2026-11-27T22:28:17 / 2026-11-27T22:28:19 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712587.out`, `logs/*_712587.err` |
| Environment / notes | Run 2 of `N_PROTONS=1000 bash run_pipeline.sh` from a second fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127`, commit 7f24a95; every stamp clean). The hook recorded it in the clone. Downloaded both arXiv sources on the compute node; both checksums OK against `data/raw/checksums.sha256`. No Python. |

## 712588 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 --dependency=afterok:712587 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127` @ `7f24a95` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:00.827 (20% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:28:16 / 2026-11-27T22:28:19 / 2026-11-27T22:28:24 (queue wait 3 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712588.out`, `logs/*_712588.err` |
| Environment / notes | Run 2 of `N_PROTONS=1000 bash run_pipeline.sh` from a second fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127`, commit 7f24a95; every stamp clean). The hook recorded it in the clone. Conda env `pion-pipeline` (checked). Regenerated `data/processed/*.csv`, identical to the committed files. |

## 712589_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 --dependency=afterok:712588 --kill-on-invalid-dep=yes slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127` @ `7f24a95` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:11 (1% of limit) |
| CPU time | 00:03.951 (36% CPU efficiency) |
| Peak memory (MaxRSS) | 14 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:28:16 / 2026-11-27T22:28:24 / 2026-11-27T22:28:35 (queue wait 8 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712589_0.out`, `logs/*_712589_0.err` |
| Environment / notes | Run 2 of `N_PROTONS=1000 bash run_pipeline.sh` from a second fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127`, commit 7f24a95; every stamp clean). The hook recorded it in the clone. `g4numi_11.4.2.sif`, FTFP_BERT, N=1000, SEED_BASE 1000. Task 0, p = 31 GeV/c. Tree contents identical to the earlier N=1000 file. |

## 712589_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 --dependency=afterok:712588 --kill-on-invalid-dep=yes slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127` @ `7f24a95` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:10 (1% of limit) |
| CPU time | 00:03.981 (40% CPU efficiency) |
| Peak memory (MaxRSS) | 45 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:28:16 / 2026-11-27T22:28:24 / 2026-11-27T22:28:34 (queue wait 8 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712589_1.out`, `logs/*_712589_1.err` |
| Environment / notes | Run 2 of `N_PROTONS=1000 bash run_pipeline.sh` from a second fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127`, commit 7f24a95; every stamp clean). The hook recorded it in the clone. `g4numi_11.4.2.sif`, FTFP_BERT, N=1000, SEED_BASE 1000. Task 1, p = 120 GeV/c. Tree contents identical to the earlier N=1000 file. |

## 712589_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 --dependency=afterok:712588 --kill-on-invalid-dep=yes slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127` @ `7f24a95` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:10 (1% of limit) |
| CPU time | 00:03.975 (40% CPU efficiency) |
| Peak memory (MaxRSS) | 78 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:28:16 / 2026-11-27T22:28:24 / 2026-11-27T22:28:34 (queue wait 8 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712589_2.out`, `logs/*_712589_2.err` |
| Environment / notes | Run 2 of `N_PROTONS=1000 bash run_pipeline.sh` from a second fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127`, commit 7f24a95; every stamp clean). The hook recorded it in the clone. `g4numi_11.4.2.sif`, FTFP_BERT, N=1000, SEED_BASE 1000. Task 2, p = 158 GeV/c. Tree contents identical to the earlier N=1000 file. |

## 712590 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 --dependency=afterok:712589 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127` @ `7f24a95` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:06 (1% of limit) |
| CPU time | 00:04.548 (83% CPU efficiency) |
| Peak memory (MaxRSS) | 40 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:28:16 / 2026-11-27T22:28:35 / 2026-11-27T22:28:41 (queue wait 19 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712590.out`, `logs/*_712590.err` |
| Environment / notes | Run 2 of `N_PROTONS=1000 bash run_pipeline.sh` from a second fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127`, commit 7f24a95; every stamp clean). The hook recorded it in the clone. Conda env `pion-pipeline` (checked). Wrote `results/hist/*_N1000.csv`; bodies identical to the earlier run. |

## 712591 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0 --dependency=afterok:712590 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127` @ `7f24a95` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:36 (4% of limit) |
| CPU time | 00:28.604 (81% CPU efficiency) |
| Peak memory (MaxRSS) | 256 MiB (12% of request) |
| Disk read / write (max step) | 89 MiB / 2 MiB |
| Submitted / started / ended | 2026-11-27T22:28:16 / 2026-11-27T22:28:41 / 2026-11-27T22:29:17 (queue wait 25 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712591.out`, `logs/*_712591.err` |
| Environment / notes | Run 2 of `N_PROTONS=1000 bash run_pipeline.sh` from a second fresh clone (`/sciclone/pscr/aelangovan/pion-pipeline/fresh_clone2_20261127`, commit 7f24a95; every stamp clean). The hook recorded it in the clone. Conda env `pion-pipeline` (checked). 8 figures (PNG+PDF) and `accuracy_test_N1000.csv`; numbers identical to the earlier run. |

## 712602 — clone_check2 (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -c 1 --mem=2G -t 00:15:00 -J clone_check2 bash -c module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `7f24a95` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:01.413 (33% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:29:30 / 2026-11-27T22:29:30 / 2026-11-27T22:29:33 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712602.out`, `logs/*_712602.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Interactive `srun`: the same comparison for fresh clone 2. ALL MATCH. |

## 712612 — build_sif (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/00_build_sif.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 2 CPU, 8G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:09 (0% of limit) |
| CPU time | 00:07.639 (44% CPU efficiency) |
| Peak memory (MaxRSS) | 68 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:38:11 / 2026-11-27T22:38:14 / 2026-11-27T22:38:23 (queue wait 3 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712612.out`, `logs/*_712612.err` |
| Environment / notes | Flow-control test `build_skip`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712615 — build_sif (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 slurm/00_build_sif.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 2 CPU, 8G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:10 (0% of limit) |
| CPU time | 00:07.457 (35% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:38:53 / 2026-11-27T22:38:53 / 2026-11-27T22:39:03 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712615.out`, `logs/*_712615.err` |
| Environment / notes | Flow-control test `build_force_skip`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712619 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:00 (0% of limit) |
| CPU time | 00:00.025 (n/a CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:39:06 / 2026-11-27T22:39:07 / 2026-11-27T22:39:07 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712619.out`, `logs/*_712619.err` |
| Environment / notes | Flow-control test `download_skip`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712617 — build_sif (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/00_build_sif.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 2 CPU, 8G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:01 (0% of limit) |
| CPU time | 00:00.027 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:39:04 / 2026-11-27T22:39:04 / 2026-11-27T22:39:05 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712617.out`, `logs/*_712617.err` |
| Environment / notes | Flow-control test `build_no_tar_fail`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712621 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.024 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:39:08 / 2026-11-27T22:39:10 / 2026-11-27T22:39:13 (queue wait 2 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712621.out`, `logs/*_712621.err` |
| Environment / notes | Flow-control test `download_no_manifest_fail`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712623 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:01 (0% of limit) |
| CPU time | 00:00.242 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:39:18 / 2026-11-27T22:39:19 / 2026-11-27T22:39:20 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712623.out`, `logs/*_712623.err` |
| Environment / notes | bash, wget. Flow-control test `download_no_archive_run`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Re-downloaded the NA49 archive from arXiv; sha256 OK against the manifest; original file restored afterwards. Did the stage's full work. |

## 712625 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.814 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:39:20 / 2026-11-27T22:39:21 / 2026-11-27T22:39:23 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712625.out`, `logs/*_712625.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `parse_run`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712627 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.027 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:39:31 / 2026-11-27T22:39:32 / 2026-11-27T22:39:35 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712627.out`, `logs/*_712627.err` |
| Environment / notes | Flow-control test `parse_skip`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712629 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.025 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:39:41 / 2026-11-27T22:39:42 / 2026-11-27T22:39:44 (queue wait 1 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712629.out`, `logs/*_712629.err` |
| Environment / notes | Flow-control test `parse_no_raw_fail`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712632_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.032 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:39:51 / 2026-11-27T22:39:51 / 2026-11-27T22:39:55 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712632_0.out`, `logs/*_712632_0.err` |
| Environment / notes | Flow-control test `sim_skip`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712632_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.032 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:39:51 / 2026-11-27T22:39:52 / 2026-11-27T22:39:55 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712632_1.out`, `logs/*_712632_1.err` |
| Environment / notes | Flow-control test `sim_skip`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712632_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.034 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:39:51 / 2026-11-27T22:39:52 / 2026-11-27T22:39:54 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712632_2.out`, `logs/*_712632_2.err` |
| Environment / notes | Flow-control test `sim_skip`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712638_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --array=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:07 (0% of limit) |
| CPU time | 00:03.871 (57% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:40:01 / 2026-11-27T22:40:01 / 2026-11-27T22:40:08 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712638_0.out`, `logs/*_712638_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Flow-control test `sim_force_run`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712640_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --array=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.031 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:40:11 / 2026-11-27T22:40:11 / 2026-11-27T22:40:15 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712640_0.out`, `logs/*_712640_0.err` |
| Environment / notes | Flow-control test `sim_no_sif_fail`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712642_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --array=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.030 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:40:22 / 2026-11-27T22:40:22 / 2026-11-27T22:40:26 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712642_0.out`, `logs/*_712642_0.err` |
| Environment / notes | Flow-control test `sim_no_sha_fail`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712644 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:10 (1% of limit) |
| CPU time | 00:04.788 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:40:32 / 2026-11-27T22:40:32 / 2026-11-27T22:40:42 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712644.out`, `logs/*_712644.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `analyze_run`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712646 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:40:42 / 2026-11-27T22:40:42 / 2026-11-27T22:40:44 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712646.out`, `logs/*_712646.err` |
| Environment / notes | Flow-control test `analyze_skip`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712649 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:09 (1% of limit) |
| CPU time | 00:04.757 (56% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:40:52 / 2026-11-27T22:40:52 / 2026-11-27T22:41:01 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712649.out`, `logs/*_712649.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `analyze_force_run`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712651 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:41:03 / 2026-11-27T22:41:04 / 2026-11-27T22:41:07 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712651.out`, `logs/*_712651.err` |
| Environment / notes | Flow-control test `analyze_touch_run`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed SKIP (FAIL). Skipped although the ROOT input had been touched 2 s after the outputs: bo10's NFS attribute cache still held the old mtime (same node as 712649). Fixed in slurm/lib/flow.sh by opening each file before comparing; passes in runs 2 and 3. Flow-control check only: exited before loading Conda/Singularity. |

## 712653 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.025 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:41:13 / 2026-11-27T22:41:14 / 2026-11-27T22:41:18 (queue wait 1 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712653.out`, `logs/*_712653.err` |
| Environment / notes | Flow-control test `analyze_no_31_fail`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712655 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.025 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:41:23 / 2026-11-27T22:41:24 / 2026-11-27T22:41:27 (queue wait 1 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712655.out`, `logs/*_712655.err` |
| Environment / notes | Flow-control test `analyze_no_120_fail`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712657 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.025 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:41:33 / 2026-11-27T22:41:34 / 2026-11-27T22:41:37 (queue wait 1 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712657.out`, `logs/*_712657.err` |
| Environment / notes | Flow-control test `analyze_no_158_fail`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712659 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:33 (4% of limit) |
| CPU time | 00:28.332 (85% CPU efficiency) |
| Peak memory (MaxRSS) | 3 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:41:43 / 2026-11-27T22:41:43 / 2026-11-27T22:42:16 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712659.out`, `logs/*_712659.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `compare_run`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712662 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.028 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:42:26 / 2026-11-27T22:42:26 / 2026-11-27T22:42:30 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712662.out`, `logs/*_712662.err` |
| Environment / notes | Flow-control test `compare_skip`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712664 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:42:36 / 2026-11-27T22:42:36 / 2026-11-27T22:42:40 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712664.out`, `logs/*_712664.err` |
| Environment / notes | Flow-control test `compare_no_hist_fail`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712666 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=999,FORCE=0 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:42:46 / 2026-11-27T22:42:46 / 2026-11-27T22:42:50 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712666.out`, `logs/*_712666.err` |
| Environment / notes | Flow-control test `compare_wrong_n_fail`, run 1 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712688 — build_sif (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/00_build_sif.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 2 CPU, 8G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:10 (0% of limit) |
| CPU time | 00:07.453 (35% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:51:03 / 2026-11-27T22:51:03 / 2026-11-27T22:51:13 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712688.out`, `logs/*_712688.err` |
| Environment / notes | Flow-control test `build_skip`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712690 — build_sif (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 slurm/00_build_sif.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 2 CPU, 8G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:09 (0% of limit) |
| CPU time | 00:07.444 (39% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:51:14 / 2026-11-27T22:51:14 / 2026-11-27T22:51:23 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712690.out`, `logs/*_712690.err` |
| Environment / notes | Flow-control test `build_force_skip`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712692 — build_sif (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/00_build_sif.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 2 CPU, 8G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:51:24 / 2026-11-27T22:51:24 / 2026-11-27T22:51:26 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712692.out`, `logs/*_712692.err` |
| Environment / notes | Flow-control test `build_no_tar_fail`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712694 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.028 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:51:34 / 2026-11-27T22:51:34 / 2026-11-27T22:51:37 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712694.out`, `logs/*_712694.err` |
| Environment / notes | Flow-control test `download_skip`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712696 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.024 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:51:44 / 2026-11-27T22:51:44 / 2026-11-27T22:51:47 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712696.out`, `logs/*_712696.err` |
| Environment / notes | Flow-control test `download_no_manifest_fail`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712698 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:00.247 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 3 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:51:54 / 2026-11-27T22:51:54 / 2026-11-27T22:51:59 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712698.out`, `logs/*_712698.err` |
| Environment / notes | bash, wget. Flow-control test `download_no_archive_run`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Re-downloaded the NA49 archive from arXiv; sha256 OK against the manifest; original file restored afterwards. Did the stage's full work. |

## 712701 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:00.815 (20% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:52:05 / 2026-11-27T22:52:05 / 2026-11-27T22:52:10 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712701.out`, `logs/*_712701.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `parse_run`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712704 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.028 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:52:15 / 2026-11-27T22:52:16 / 2026-11-27T22:52:19 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712704.out`, `logs/*_712704.err` |
| Environment / notes | Flow-control test `parse_skip`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712706 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.025 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:52:25 / 2026-11-27T22:52:26 / 2026-11-27T22:52:29 (queue wait 1 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712706.out`, `logs/*_712706.err` |
| Environment / notes | Flow-control test `parse_no_raw_fail`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712708_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.032 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:52:35 / 2026-11-27T22:52:36 / 2026-11-27T22:52:39 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712708_2.out`, `logs/*_712708_2.err` |
| Environment / notes | Flow-control test `sim_skip`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712708_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.033 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:52:35 / 2026-11-27T22:52:35 / 2026-11-27T22:52:39 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712708_0.out`, `logs/*_712708_0.err` |
| Environment / notes | Flow-control test `sim_skip`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712708_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.035 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:52:35 / 2026-11-27T22:52:36 / 2026-11-27T22:52:38 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712708_1.out`, `logs/*_712708_1.err` |
| Environment / notes | Flow-control test `sim_skip`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712714_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --array=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:08 (0% of limit) |
| CPU time | 00:03.857 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:52:46 / 2026-11-27T22:52:46 / 2026-11-27T22:52:54 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712714_0.out`, `logs/*_712714_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Flow-control test `sim_force_run`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712716_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --array=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.031 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:52:56 / 2026-11-27T22:52:56 / 2026-11-27T22:53:00 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712716_0.out`, `logs/*_712716_0.err` |
| Environment / notes | Flow-control test `sim_no_sif_fail`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712719_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --array=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.031 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:53:06 / 2026-11-27T22:53:06 / 2026-11-27T22:53:10 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712719_0.out`, `logs/*_712719_0.err` |
| Environment / notes | Flow-control test `sim_no_sha_fail`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712721 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:09 (1% of limit) |
| CPU time | 00:04.662 (56% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:53:16 / 2026-11-27T22:53:16 / 2026-11-27T22:53:25 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712721.out`, `logs/*_712721.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `analyze_run`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712723 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:53:26 / 2026-11-27T22:53:26 / 2026-11-27T22:53:28 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712723.out`, `logs/*_712723.err` |
| Environment / notes | Flow-control test `analyze_skip`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712725 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --nodelist=bo10 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:06 (1% of limit) |
| CPU time | 00:04.707 (83% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:53:29 / 2026-11-27T22:53:32 / 2026-11-27T22:53:38 (queue wait 3 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712725.out`, `logs/*_712725.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `analyze_force_run`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712727 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --nodelist=bo10 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:06 (1% of limit) |
| CPU time | 00:04.820 (83% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:53:39 / 2026-11-27T22:53:39 / 2026-11-27T22:53:45 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712727.out`, `logs/*_712727.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `analyze_touch_run`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712729 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.025 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:53:49 / 2026-11-27T22:53:49 / 2026-11-27T22:53:53 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712729.out`, `logs/*_712729.err` |
| Environment / notes | Flow-control test `analyze_no_31_fail`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712731 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.024 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:53:59 / 2026-11-27T22:53:59 / 2026-11-27T22:54:03 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712731.out`, `logs/*_712731.err` |
| Environment / notes | Flow-control test `analyze_no_120_fail`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712734 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.025 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:54:10 / 2026-11-27T22:54:11 / 2026-11-27T22:54:14 (queue wait 1 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712734.out`, `logs/*_712734.err` |
| Environment / notes | Flow-control test `analyze_no_158_fail`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712736 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:32 (4% of limit) |
| CPU time | 00:27.703 (88% CPU efficiency) |
| Peak memory (MaxRSS) | 3 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:54:20 / 2026-11-27T22:54:21 / 2026-11-27T22:54:53 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712736.out`, `logs/*_712736.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `compare_run`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712738 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo08 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:00.033 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:55:02 / 2026-11-27T22:55:02 / 2026-11-27T22:55:07 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712738.out`, `logs/*_712738.err` |
| Environment / notes | Flow-control test `compare_skip`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712741 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo08 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:55:12 / 2026-11-27T22:55:14 / 2026-11-27T22:55:18 (queue wait 2 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712741.out`, `logs/*_712741.err` |
| Environment / notes | Flow-control test `compare_no_hist_fail`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712743 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=999,FORCE=0 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.029 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T22:55:22 / 2026-11-27T22:55:22 / 2026-11-27T22:55:24 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712743.out`, `logs/*_712743.err` |
| Environment / notes | Flow-control test `compare_wrong_n_fail`, run 2 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712756_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:09 (0% of limit) |
| CPU time | 00:04.210 (44% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:01:55 / 2026-11-27T23:01:56 / 2026-11-27T23:02:05 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712756_2.out`, `logs/*_712756_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=10000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712758_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --time=01:00:00 --export=ALL,N_PROTONS=50000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:10 (0% of limit) |
| CPU time | 00:05.540 (60% CPU efficiency) |
| Peak memory (MaxRSS) | 6 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:01:55 / 2026-11-27T23:01:56 / 2026-11-27T23:02:06 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712758_2.out`, `logs/*_712758_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=50000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712756_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:09 (0% of limit) |
| CPU time | 00:04.186 (44% CPU efficiency) |
| Peak memory (MaxRSS) | 70 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:01:55 / 2026-11-27T23:01:56 / 2026-11-27T23:02:05 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712756_1.out`, `logs/*_712756_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=10000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712758_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --time=01:00:00 --export=ALL,N_PROTONS=50000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:10 (0% of limit) |
| CPU time | 00:05.496 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 6 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:01:55 / 2026-11-27T23:01:56 / 2026-11-27T23:02:06 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712758_1.out`, `logs/*_712758_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=50000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712758_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --time=01:00:00 --export=ALL,N_PROTONS=50000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:10 (0% of limit) |
| CPU time | 00:05.116 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 5 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:01:55 / 2026-11-27T23:01:56 / 2026-11-27T23:02:06 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712758_0.out`, `logs/*_712758_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=50000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712757 — sim_seq (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000,FORCE=1 slurm/03_simulate_sequential.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:17 (0% of limit) |
| CPU time | 00:12.435 (71% CPU efficiency) |
| Peak memory (MaxRSS) | 6 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:01:55 / 2026-11-27T23:01:56 / 2026-11-27T23:02:13 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712757.out`, `logs/*_712757.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). `slurm/03_simulate_sequential.slurm`, N=10000, three energies in one job (SIM_DIR=data/sim/sequential), first round, concurrent with 712755-712758. Total 17 s. |

## 712756_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:09 (0% of limit) |
| CPU time | 00:04.112 (44% CPU efficiency) |
| Peak memory (MaxRSS) | 5 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:01:55 / 2026-11-27T23:01:56 / 2026-11-27T23:02:05 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712756_0.out`, `logs/*_712756_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=10000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712755_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:08 (0% of limit) |
| CPU time | 00:03.915 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:01:55 / 2026-11-27T23:01:56 / 2026-11-27T23:02:04 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712755_1.out`, `logs/*_712755_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=1000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712755_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:08 (0% of limit) |
| CPU time | 00:03.903 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:01:55 / 2026-11-27T23:01:56 / 2026-11-27T23:02:04 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712755_2.out`, `logs/*_712755_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=1000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712755_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:08 (0% of limit) |
| CPU time | 00:03.920 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 34 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:01:55 / 2026-11-27T23:01:56 / 2026-11-27T23:02:04 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712755_0.out`, `logs/*_712755_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=1000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712776_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=200000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:12 (1% of limit) |
| CPU time | 00:10.318 (83% CPU efficiency) |
| Peak memory (MaxRSS) | 5 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:02:55 / 2026-11-27T23:02:56 / 2026-11-27T23:03:08 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712776_1.out`, `logs/*_712776_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=200000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712776_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=200000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:11 (1% of limit) |
| CPU time | 00:10.961 (100% CPU efficiency) |
| Peak memory (MaxRSS) | 5 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:02:55 / 2026-11-27T23:02:56 / 2026-11-27T23:03:07 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712776_2.out`, `logs/*_712776_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=200000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712776_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=200000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:11 (1% of limit) |
| CPU time | 00:08.632 (82% CPU efficiency) |
| Peak memory (MaxRSS) | 3 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:02:55 / 2026-11-27T23:02:55 / 2026-11-27T23:03:06 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712776_0.out`, `logs/*_712776_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=200000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712777_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --time=01:00:00 --export=ALL,N_PROTONS=1000000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:30 (1% of limit) |
| CPU time | 00:28.436 (93% CPU efficiency) |
| Peak memory (MaxRSS) | 16 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:02:55 / 2026-11-27T23:02:56 / 2026-11-27T23:03:26 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712777_0.out`, `logs/*_712777_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=1000000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712777_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --time=01:00:00 --export=ALL,N_PROTONS=1000000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:37 (1% of limit) |
| CPU time | 00:34.954 (95% CPU efficiency) |
| Peak memory (MaxRSS) | 463 MiB (11% of request) |
| Disk read / write (max step) | 12 MiB / 18 MiB |
| Submitted / started / ended | 2026-11-27T23:02:55 / 2026-11-27T23:02:56 / 2026-11-27T23:03:33 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712777_1.out`, `logs/*_712777_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=1000000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712777_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --time=01:00:00 --export=ALL,N_PROTONS=1000000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:41 (1% of limit) |
| CPU time | 00:39.246 (95% CPU efficiency) |
| Peak memory (MaxRSS) | 459 MiB (11% of request) |
| Disk read / write (max step) | 12 MiB / 16 MiB |
| Submitted / started / ended | 2026-11-27T23:02:55 / 2026-11-27T23:02:56 / 2026-11-27T23:03:37 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712777_2.out`, `logs/*_712777_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=1000000 per energy, FORCE=1; first round, submitted together with other arrays (9-13 tasks at once on bo07), which raised startup to ~7 s; kept in results/benchmarks/concurrent_batch/ for reference, not used for the main fit. |

## 712789 — count_entries (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -t 5 --mem=2G -c1 -J count_entries bash -c module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:05:00 time limit |
| Wall-clock time | 00:00:03 (1% of limit) |
| CPU time | 00:00.760 (33% CPU efficiency) |
| Peak memory (MaxRSS) | 6 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:03:56 / 2026-11-27T23:03:56 / 2026-11-27T23:03:59 (queue wait 0 s) |
| State / exit code | FAILED / 2:0 |
| Logs | `logs/*_712789.out`, `logs/*_712789.err` |
| Environment / notes | Ad-hoc srun to count tree entries; FAILED (exit 2) because the script was in my node-local scratchpad, which compute nodes cannot see. Not needed: the apparent output-size anomaly it was meant to check was a `du` artefact (ls sizes grow linearly). |

## 712794_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:05 (0% of limit) |
| CPU time | 00:03.892 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:05:20 / 2026-11-27T23:05:21 / 2026-11-27T23:05:26 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712794_1.out`, `logs/*_712794_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=1000 per energy, FORCE=1; clean round (one 3-task array at a time). In results/benchmarks/scaling.csv and the a+b*N fit. |

## 712794_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:05 (0% of limit) |
| CPU time | 00:03.892 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:05:20 / 2026-11-27T23:05:21 / 2026-11-27T23:05:26 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712794_2.out`, `logs/*_712794_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=1000 per energy, FORCE=1; clean round (one 3-task array at a time). In results/benchmarks/scaling.csv and the a+b*N fit. |

## 712794_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:05 (0% of limit) |
| CPU time | 00:03.896 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:05:20 / 2026-11-27T23:05:21 / 2026-11-27T23:05:26 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712794_0.out`, `logs/*_712794_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=1000 per energy, FORCE=1; clean round (one 3-task array at a time). In results/benchmarks/scaling.csv and the a+b*N fit. |

## 712800_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=10000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:08 (0% of limit) |
| CPU time | 00:04.196 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:05:30 / 2026-11-27T23:05:30 / 2026-11-27T23:05:38 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712800_2.out`, `logs/*_712800_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=10000 per energy, FORCE=1; clean round (one 3-task array at a time). In results/benchmarks/scaling.csv and the a+b*N fit. |

## 712800_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=10000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:08 (0% of limit) |
| CPU time | 00:04.232 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:05:30 / 2026-11-27T23:05:30 / 2026-11-27T23:05:38 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712800_1.out`, `logs/*_712800_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=10000 per energy, FORCE=1; clean round (one 3-task array at a time). In results/benchmarks/scaling.csv and the a+b*N fit. |

## 712800_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=10000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:08 (0% of limit) |
| CPU time | 00:04.103 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:05:30 / 2026-11-27T23:05:30 / 2026-11-27T23:05:38 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712800_0.out`, `logs/*_712800_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=10000 per energy, FORCE=1; clean round (one 3-task array at a time). In results/benchmarks/scaling.csv and the a+b*N fit. |

## 712806_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=50000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:10 (1% of limit) |
| CPU time | 00:05.463 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:05:40 / 2026-11-27T23:05:40 / 2026-11-27T23:05:50 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712806_1.out`, `logs/*_712806_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=50000 per energy, FORCE=1; clean round (one 3-task array at a time). In results/benchmarks/scaling.csv and the a+b*N fit. |

## 712806_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=50000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:10 (1% of limit) |
| CPU time | 00:05.494 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 2 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:05:40 / 2026-11-27T23:05:40 / 2026-11-27T23:05:50 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712806_2.out`, `logs/*_712806_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=50000 per energy, FORCE=1; clean round (one 3-task array at a time). In results/benchmarks/scaling.csv and the a+b*N fit. |

## 712806_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=50000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:09 (0% of limit) |
| CPU time | 00:05.062 (56% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:05:40 / 2026-11-27T23:05:40 / 2026-11-27T23:05:49 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712806_0.out`, `logs/*_712806_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=50000 per energy, FORCE=1; clean round (one 3-task array at a time). In results/benchmarks/scaling.csv and the a+b*N fit. |

## 712813_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=200000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:12 (1% of limit) |
| CPU time | 00:10.397 (83% CPU efficiency) |
| Peak memory (MaxRSS) | 5 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:06:22 / 2026-11-27T23:06:23 / 2026-11-27T23:06:35 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712813_2.out`, `logs/*_712813_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=200000 per energy, FORCE=1; clean round (one 3-task array at a time). In results/benchmarks/scaling.csv and the a+b*N fit. |

## 712813_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=200000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:12 (1% of limit) |
| CPU time | 00:10.289 (83% CPU efficiency) |
| Peak memory (MaxRSS) | 5 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:06:22 / 2026-11-27T23:06:23 / 2026-11-27T23:06:35 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712813_1.out`, `logs/*_712813_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=200000 per energy, FORCE=1; clean round (one 3-task array at a time). In results/benchmarks/scaling.csv and the a+b*N fit. |

## 712813_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=200000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:11 (1% of limit) |
| CPU time | 00:08.694 (82% CPU efficiency) |
| Peak memory (MaxRSS) | 68 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:06:22 / 2026-11-27T23:06:22 / 2026-11-27T23:06:33 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712813_0.out`, `logs/*_712813_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=200000 per energy, FORCE=1; clean round (one 3-task array at a time). In results/benchmarks/scaling.csv and the a+b*N fit. |

## 712819_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:29 (2% of limit) |
| CPU time | 00:27.361 (93% CPU efficiency) |
| Peak memory (MaxRSS) | 15 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:07:04 / 2026-11-27T23:07:05 / 2026-11-27T23:07:34 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712819_0.out`, `logs/*_712819_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=1000000 per energy, FORCE=1; clean round. Kept out of the 1k-200k fit to check it (measured 29/39/36 s vs predicted 29.5/34.4/34.4 s), then included in the projection fit. Outputs deleted afterwards (home filesystem 93% full). |

## 712819_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:39 (2% of limit) |
| CPU time | 00:36.789 (95% CPU efficiency) |
| Peak memory (MaxRSS) | 461 MiB (11% of request) |
| Disk read / write (max step) | 12 MiB / 17 MiB |
| Submitted / started / ended | 2026-11-27T23:07:04 / 2026-11-27T23:07:05 / 2026-11-27T23:07:44 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712819_1.out`, `logs/*_712819_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=1000000 per energy, FORCE=1; clean round. Kept out of the 1k-200k fit to check it (measured 29/39/36 s vs predicted 29.5/34.4/34.4 s), then included in the projection fit. Outputs deleted afterwards (home filesystem 93% full). |

## 712819_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:36 (2% of limit) |
| CPU time | 00:35.609 (100% CPU efficiency) |
| Peak memory (MaxRSS) | 468 MiB (11% of request) |
| Disk read / write (max step) | 12 MiB / 18 MiB |
| Submitted / started / ended | 2026-11-27T23:07:04 / 2026-11-27T23:07:05 / 2026-11-27T23:07:41 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712819_2.out`, `logs/*_712819_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=1000000 per energy, FORCE=1; clean round. Kept out of the 1k-200k fit to check it (measured 29/39/36 s vs predicted 29.5/34.4/34.4 s), then included in the projection fit. Outputs deleted afterwards (home filesystem 93% full). |

## 712826_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:08 (0% of limit) |
| CPU time | 00:04.197 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:07:46 / 2026-11-27T23:07:47 / 2026-11-27T23:07:55 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712826_1.out`, `logs/*_712826_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=10000 per energy, FORCE=1; array half of the clean array-vs-sequential comparison, submitted together with 712827. Time to results 9 s. |

## 712826_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:09 (0% of limit) |
| CPU time | 00:04.141 (44% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:07:46 / 2026-11-27T23:07:46 / 2026-11-27T23:07:55 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712826_0.out`, `logs/*_712826_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=10000 per energy, FORCE=1; array half of the clean array-vs-sequential comparison, submitted together with 712827. Time to results 9 s. |

## 712826_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000,FORCE=1 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:08 (0% of limit) |
| CPU time | 00:04.222 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:07:46 / 2026-11-27T23:07:47 / 2026-11-27T23:07:55 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712826_2.out`, `logs/*_712826_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Scaling benchmark, N=10000 per energy, FORCE=1; array half of the clean array-vs-sequential comparison, submitted together with 712827. Time to results 9 s. |

## 712827 — sim_seq (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000,FORCE=1 slurm/03_simulate_sequential.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:17 (0% of limit) |
| CPU time | 00:12.535 (76% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:07:46 / 2026-11-27T23:07:47 / 2026-11-27T23:08:04 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712827.out`, `logs/*_712827.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). `slurm/03_simulate_sequential.slurm`, N=10000, three energies in one job, sequential half of the clean comparison (with array 712826). Total wall 17 s, CPU 12.5 s, time to results 18 s. Outputs in data/sim/sequential/ deleted afterwards. |

## 712845 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.040 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:13:12 / 2026-11-27T23:13:14 / 2026-11-27T23:13:17 (queue wait 2 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712845.out`, `logs/*_712845.err` |
| Environment / notes | Stage 01 of `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh`. FAILED 1:0 with no error message after its `RUN (01 download)` line; `scripts/01_download_data.sh` never opened its log. Not reproducible (712852, 712855, 712857, 712859, 712862 all succeeded); cause unknown. Led to the ERR trap in slurm/lib/flow.sh. Stages 02-05 (712846-712849) cancelled by the dependency. |

## 712852 — download_dbg (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable -p batch -t 5 --mem=1G -J download_dbg -o logs/download_dbg_%j.out -e logs/download_dbg_%j.out --export=ALL,FORCE=1 --wrap bash -x slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:05:00 time limit |
| Wall-clock time | 00:00:03 (1% of limit) |
| CPU time | 00:00.390 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:14:11 / 2026-11-27T23:14:11 / 2026-11-27T23:14:14 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712852.out`, `logs/*_712852.err` |
| Environment / notes | `bash -x slurm/01_download.slurm` with FORCE=1 to debug 712845 (`sbatch --wrap`). COMPLETED: downloaded, verified and extracted normally. |

## 712855 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.385 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:14:55 / 2026-11-27T23:14:56 / 2026-11-27T23:14:58 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712855.out`, `logs/*_712855.err` |
| Environment / notes | Reproduction attempt for 712845: the same `sbatch --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 slurm/01_download.slurm`, now with the ERR trap. COMPLETED. |

## 712857 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:00.386 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:15:05 / 2026-11-27T23:15:05 / 2026-11-27T23:15:10 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712857.out`, `logs/*_712857.err` |
| Environment / notes | Reproduction attempt for 712845: the same `sbatch --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 slurm/01_download.slurm`, now with the ERR trap. COMPLETED. |

## 712859 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:00.388 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:15:15 / 2026-11-27T23:15:15 / 2026-11-27T23:15:20 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712859.out`, `logs/*_712859.err` |
| Environment / notes | Reproduction attempt for 712845: the same `sbatch --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 slurm/01_download.slurm`, now with the ERR trap. COMPLETED. |

## 712862 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.388 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:15:59 / 2026-11-27T23:15:59 / 2026-11-27T23:16:02 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712862.out`, `logs/*_712862.err` |
| Environment / notes | Stage 01 of the end-to-end `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh` with the final code. COMPLETED; accuracy table identical to the committed one except date/commit. |

## 712863 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --dependency=afterok:712862 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:04 (1% of limit) |
| CPU time | 00:00.819 (25% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:15:59 / 2026-11-27T23:16:02 / 2026-11-27T23:16:06 (queue wait 3 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712863.out`, `logs/*_712863.err` |
| Environment / notes | Stage 02 of the end-to-end `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh` with the final code. COMPLETED; accuracy table identical to the committed one except date/commit. |

## 712864_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --dependency=afterok:712863 --kill-on-invalid-dep=yes --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:07 (1% of limit) |
| CPU time | 00:03.897 (57% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:15:59 / 2026-11-27T23:16:06 / 2026-11-27T23:16:13 (queue wait 7 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712864_2.out`, `logs/*_712864_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Stage 03 of the end-to-end FORCE=1 run, first run with the new requests (--time=10 --mem=1G from run_pipeline.sh). g4na49 4.0-4.2 s, cgroup peak 462-464 MiB. |

## 712864_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --dependency=afterok:712863 --kill-on-invalid-dep=yes --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:07 (1% of limit) |
| CPU time | 00:03.909 (57% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:15:59 / 2026-11-27T23:16:06 / 2026-11-27T23:16:13 (queue wait 7 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712864_1.out`, `logs/*_712864_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Stage 03 of the end-to-end FORCE=1 run, first run with the new requests (--time=10 --mem=1G from run_pipeline.sh). g4na49 4.0-4.2 s, cgroup peak 462-464 MiB. |

## 712864_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --dependency=afterok:712863 --kill-on-invalid-dep=yes --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:07 (1% of limit) |
| CPU time | 00:03.887 (57% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:15:59 / 2026-11-27T23:16:06 / 2026-11-27T23:16:13 (queue wait 7 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712864_0.out`, `logs/*_712864_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Stage 03 of the end-to-end FORCE=1 run, first run with the new requests (--time=10 --mem=1G from run_pipeline.sh). g4na49 4.0-4.2 s, cgroup peak 462-464 MiB. |

## 712865 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --dependency=afterok:712864 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:04.729 (62% CPU efficiency) |
| Peak memory (MaxRSS) | 38 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:15:59 / 2026-11-27T23:16:13 / 2026-11-27T23:16:21 (queue wait 14 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712865.out`, `logs/*_712865.err` |
| Environment / notes | Stage 04 of the end-to-end `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh` with the final code. COMPLETED; accuracy table identical to the committed one except date/commit. |

## 712866 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --dependency=afterok:712865 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:32 (4% of limit) |
| CPU time | 00:28.504 (91% CPU efficiency) |
| Peak memory (MaxRSS) | 34 MiB (2% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:15:59 / 2026-11-27T23:16:21 / 2026-11-27T23:16:53 (queue wait 22 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712866.out`, `logs/*_712866.err` |
| Environment / notes | Stage 05 of the end-to-end `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh` with the final code. COMPLETED; accuracy table identical to the committed one except date/commit. |

## 712877 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.031 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:17:21 / 2026-11-27T23:17:21 / 2026-11-27T23:17:23 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712877.out`, `logs/*_712877.err` |
| Environment / notes | Stage 01 of a plain rerun of `N_PROTONS=1000 bash run_pipeline.sh` right after the FORCE=1 run: SKIP as expected (outputs newer than inputs). Flow-control check only: exited before loading Conda/Singularity. |

## 712878 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --dependency=afterok:712877 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:04 (1% of limit) |
| CPU time | 00:00.025 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:17:21 / 2026-11-27T23:17:23 / 2026-11-27T23:17:27 (queue wait 2 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712878.out`, `logs/*_712878.err` |
| Environment / notes | Stage 02 of a plain rerun of `N_PROTONS=1000 bash run_pipeline.sh` right after the FORCE=1 run: SKIP as expected (outputs newer than inputs). Flow-control check only: exited before loading Conda/Singularity. |

## 712879_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --dependency=afterok:712878 --kill-on-invalid-dep=yes --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:04 (1% of limit) |
| CPU time | 00:00.033 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:17:21 / 2026-11-27T23:17:27 / 2026-11-27T23:17:31 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712879_0.out`, `logs/*_712879_0.err` |
| Environment / notes | Stage 03 of a plain rerun of `N_PROTONS=1000 bash run_pipeline.sh` right after the FORCE=1 run: SKIP as expected (outputs newer than inputs). Flow-control check only: exited before loading Conda/Singularity. |

## 712879_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --dependency=afterok:712878 --kill-on-invalid-dep=yes --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:04 (1% of limit) |
| CPU time | 00:00.033 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:17:21 / 2026-11-27T23:17:27 / 2026-11-27T23:17:31 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712879_1.out`, `logs/*_712879_1.err` |
| Environment / notes | Stage 03 of a plain rerun of `N_PROTONS=1000 bash run_pipeline.sh` right after the FORCE=1 run: SKIP as expected (outputs newer than inputs). Flow-control check only: exited before loading Conda/Singularity. |

## 712879_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --dependency=afterok:712878 --kill-on-invalid-dep=yes --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:04 (1% of limit) |
| CPU time | 00:00.034 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:17:21 / 2026-11-27T23:17:27 / 2026-11-27T23:17:31 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712879_2.out`, `logs/*_712879_2.err` |
| Environment / notes | Stage 03 of a plain rerun of `N_PROTONS=1000 bash run_pipeline.sh` right after the FORCE=1 run: SKIP as expected (outputs newer than inputs). Flow-control check only: exited before loading Conda/Singularity. |

## 712880 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --dependency=afterok:712879 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:06 (1% of limit) |
| CPU time | 00:00.027 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:17:21 / 2026-11-27T23:17:31 / 2026-11-27T23:17:37 (queue wait 10 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712880.out`, `logs/*_712880.err` |
| Environment / notes | Stage 04 of a plain rerun of `N_PROTONS=1000 bash run_pipeline.sh` right after the FORCE=1 run: SKIP as expected (outputs newer than inputs). Flow-control check only: exited before loading Conda/Singularity. |

## 712881 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --dependency=afterok:712880 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:06 (1% of limit) |
| CPU time | 00:00.029 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:17:21 / 2026-11-27T23:17:37 / 2026-11-27T23:17:43 (queue wait 16 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712881.out`, `logs/*_712881.err` |
| Environment / notes | Stage 05 of a plain rerun of `N_PROTONS=1000 bash run_pipeline.sh` right after the FORCE=1 run: SKIP as expected (outputs newer than inputs). Flow-control check only: exited before loading Conda/Singularity. |

## 712892 — build_sif (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/00_build_sif.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 2 CPU, 8G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:10 (0% of limit) |
| CPU time | 00:07.682 (40% CPU efficiency) |
| Peak memory (MaxRSS) | 247 MiB (3% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:18:07 / 2026-11-27T23:18:07 / 2026-11-27T23:18:17 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712892.out`, `logs/*_712892.err` |
| Environment / notes | Flow-control test `build_skip`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712894 — build_sif (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 slurm/00_build_sif.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 2 CPU, 8G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:09 (0% of limit) |
| CPU time | 00:07.450 (39% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:18:17 / 2026-11-27T23:18:18 / 2026-11-27T23:18:27 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712894.out`, `logs/*_712894.err` |
| Environment / notes | Flow-control test `build_force_skip`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712896 — build_sif (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/00_build_sif.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 2 CPU, 8G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:00:01 (0% of limit) |
| CPU time | 00:00.028 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:18:28 / 2026-11-27T23:18:29 / 2026-11-27T23:18:30 (queue wait 1 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712896.out`, `logs/*_712896.err` |
| Environment / notes | Flow-control test `build_no_tar_fail`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712899 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.029 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:18:38 / 2026-11-27T23:18:39 / 2026-11-27T23:18:42 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712899.out`, `logs/*_712899.err` |
| Environment / notes | Flow-control test `download_skip`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712901 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:18:48 / 2026-11-27T23:18:48 / 2026-11-27T23:18:52 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712901.out`, `logs/*_712901.err` |
| Environment / notes | Flow-control test `download_no_manifest_fail`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712903 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:00.247 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 3 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:18:59 / 2026-11-27T23:18:59 / 2026-11-27T23:19:04 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712903.out`, `logs/*_712903.err` |
| Environment / notes | bash, wget. Flow-control test `download_no_archive_run`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Re-downloaded the NA49 archive from arXiv; sha256 OK against the manifest; original file restored afterwards. Did the stage's full work. |

## 712905 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:00.819 (20% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:19:09 / 2026-11-27T23:19:09 / 2026-11-27T23:19:14 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712905.out`, `logs/*_712905.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `parse_run`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712907 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.030 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:19:19 / 2026-11-27T23:19:19 / 2026-11-27T23:19:22 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712907.out`, `logs/*_712907.err` |
| Environment / notes | Flow-control test `parse_skip`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712909 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:19:29 / 2026-11-27T23:19:29 / 2026-11-27T23:19:32 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712909.out`, `logs/*_712909.err` |
| Environment / notes | Flow-control test `parse_no_raw_fail`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712912_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.033 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:19:40 / 2026-11-27T23:19:41 / 2026-11-27T23:19:44 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712912_1.out`, `logs/*_712912_1.err` |
| Environment / notes | Flow-control test `sim_skip`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712912_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.034 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:19:40 / 2026-11-27T23:19:41 / 2026-11-27T23:19:43 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712912_2.out`, `logs/*_712912_2.err` |
| Environment / notes | Flow-control test `sim_skip`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712912_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.034 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:19:40 / 2026-11-27T23:19:40 / 2026-11-27T23:19:43 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712912_0.out`, `logs/*_712912_0.err` |
| Environment / notes | Flow-control test `sim_skip`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712918_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --array=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:03.867 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:19:50 / 2026-11-27T23:19:50 / 2026-11-27T23:19:58 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712918_0.out`, `logs/*_712918_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49). Flow-control test `sim_force_run`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712920_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --array=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:04 (1% of limit) |
| CPU time | 00:00.032 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:20:01 / 2026-11-27T23:20:01 / 2026-11-27T23:20:05 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712920_0.out`, `logs/*_712920_0.err` |
| Environment / notes | Flow-control test `sim_no_sif_fail`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712922_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --array=0 slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.032 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:20:11 / 2026-11-27T23:20:12 / 2026-11-27T23:20:15 (queue wait 1 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712922_0.out`, `logs/*_712922_0.err` |
| Environment / notes | Flow-control test `sim_no_sha_fail`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712924 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:09 (1% of limit) |
| CPU time | 00:04.758 (56% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:20:21 / 2026-11-27T23:20:22 / 2026-11-27T23:20:31 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712924.out`, `logs/*_712924.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `analyze_run`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712926 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:01 (0% of limit) |
| CPU time | 00:00.027 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:20:31 / 2026-11-27T23:20:32 / 2026-11-27T23:20:33 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712926.out`, `logs/*_712926.err` |
| Environment / notes | Flow-control test `analyze_skip`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712928 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --nodelist=bo10 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:07 (1% of limit) |
| CPU time | 00:04.574 (71% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:20:34 / 2026-11-27T23:20:35 / 2026-11-27T23:20:42 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712928.out`, `logs/*_712928.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `analyze_force_run`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712931 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 --nodelist=bo10 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo10 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:09 (1% of limit) |
| CPU time | 00:04.582 (56% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:20:44 / 2026-11-27T23:20:44 / 2026-11-27T23:20:53 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712931.out`, `logs/*_712931.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `analyze_touch_run`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712933 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:20:55 / 2026-11-27T23:20:55 / 2026-11-27T23:20:59 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712933.out`, `logs/*_712933.err` |
| Environment / notes | Flow-control test `analyze_no_31_fail`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712935 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:21:05 / 2026-11-27T23:21:05 / 2026-11-27T23:21:09 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712935.out`, `logs/*_712935.err` |
| Environment / notes | Flow-control test `analyze_no_120_fail`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712937 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:21:15 / 2026-11-27T23:21:15 / 2026-11-27T23:21:19 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712937.out`, `logs/*_712937.err` |
| Environment / notes | Flow-control test `analyze_no_158_fail`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712939 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:32 (4% of limit) |
| CPU time | 00:28.341 (88% CPU efficiency) |
| Peak memory (MaxRSS) | 3 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:21:26 / 2026-11-27T23:21:26 / 2026-11-27T23:21:58 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712939.out`, `logs/*_712939.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Flow-control test `compare_run`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected RUN, observed RUN (PASS). Did the stage's full work. |

## 712942 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.031 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:22:08 / 2026-11-27T23:22:09 / 2026-11-27T23:22:12 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712942.out`, `logs/*_712942.err` |
| Environment / notes | Flow-control test `compare_skip`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected SKIP, observed SKIP (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712944 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,FORCE=0,FORCE_SIF=0 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:22:18 / 2026-11-27T23:22:19 / 2026-11-27T23:22:22 (queue wait 1 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712944.out`, `logs/*_712944.err` |
| Environment / notes | Flow-control test `compare_no_hist_fail`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712946 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=999,FORCE=0 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.027 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:22:29 / 2026-11-27T23:22:30 / 2026-11-27T23:22:33 (queue wait 1 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712946.out`, `logs/*_712946.err` |
| Environment / notes | Flow-control test `compare_wrong_n_fail`, run 3 of `scripts/test_flow_control.sh` (N=1000; see documents/flow_control.md): expected FAIL, observed FAIL (PASS). Flow-control check only: exited before loading Conda/Singularity. |

## 712790 — scaling_fit (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable -p batch -t 00:10:00 --mem=2G -c 1 -J scaling_fit -o logs/scaling_fit_%j.out -e logs/scaling_fit_%j.err --wrap=module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.937 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 21 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:04:07 / 2026-11-27T23:04:07 / 2026-11-27T23:04:09 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_712790.out`, `logs/*_712790.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). `python -I scripts/06_scaling.py ...` via `sbatch --wrap` (no hook; recorded manually): reads sacct and task logs, fits, plots. FAILED (my regex counted each peak-memory line twice in the sequential log). |

## 712792 — scaling_fit (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable -p batch -t 00:10:00 --mem=2G -c 1 -J scaling_fit -o logs/scaling_fit_%j.out -e logs/scaling_fit_%j.err --wrap=module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo07 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:06 (1% of limit) |
| CPU time | 00:03.560 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 74 MiB (4% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:04:36 / 2026-11-27T23:04:36 / 2026-11-27T23:04:42 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712792.out`, `logs/*_712792.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). `python -I scripts/06_scaling.py ...` via `sbatch --wrap` (no hook; recorded manually): reads sacct and task logs, fits, plots. superseded (first fit; 1k-200k wall fit under-predicted N=1e6 by 1.4-1.9x because of the concurrent first round). |

## 712835 — scaling_fit (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable -p batch -t 00:10:00 --mem=2G -c 1 -J scaling_fit -o logs/scaling_fit_%j.out -e logs/scaling_fit_%j.err --wrap=module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:07 (1% of limit) |
| CPU time | 00:03.847 (57% CPU efficiency) |
| Peak memory (MaxRSS) | 101 MiB (5% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:08:36 / 2026-11-27T23:08:36 / 2026-11-27T23:08:43 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712835.out`, `logs/*_712835.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). `python -I scripts/06_scaling.py ...` via `sbatch --wrap` (no hook; recorded manually): reads sacct and task logs, fits, plots. FAILED (--compare-array only accepted a job already in --array). |

## 712836 — scaling_fit (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable -p batch -t 00:10:00 --mem=2G -c 1 -J scaling_fit -o logs/scaling_fit_%j.out -e logs/scaling_fit_%j.err --wrap=module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:10 (2% of limit) |
| CPU time | 00:05.751 (60% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:09:00 / 2026-11-27T23:09:01 / 2026-11-27T23:09:11 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712836.out`, `logs/*_712836.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). `python -I scripts/06_scaling.py ...` via `sbatch --wrap` (no hook; recorded manually): reads sacct and task logs, fits, plots. superseded (added projection fit). |

## 712839 — scaling_fit (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable -p batch -t 00:10:00 --mem=2G -c 1 -J scaling_fit -o logs/scaling_fit_%j.out -e logs/scaling_fit_%j.err --wrap=module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:05.903 (75% CPU efficiency) |
| Peak memory (MaxRSS) | 2 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:10:36 / 2026-11-27T23:10:36 / 2026-11-27T23:10:44 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712839.out`, `logs/*_712839.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). `python -I scripts/06_scaling.py ...` via `sbatch --wrap` (no hook; recorded manually): reads sacct and task logs, fits, plots. superseded (plot layout). |

## 712841 — scaling_fit (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable -p batch -t 00:10:00 --mem=2G -c 1 -J scaling_fit -o logs/scaling_fit_%j.out -e logs/scaling_fit_%j.err --wrap=module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:06 (1% of limit) |
| CPU time | 00:05.723 (100% CPU efficiency) |
| Peak memory (MaxRSS) | 2 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:11:18 / 2026-11-27T23:11:19 / 2026-11-27T23:11:25 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712841.out`, `logs/*_712841.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). `python -I scripts/06_scaling.py ...` via `sbatch --wrap` (no hook; recorded manually): reads sacct and task logs, fits, plots. superseded (memory-plot footnote overlap). |

## 712843 — scaling_fit (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable -p batch -t 00:10:00 --mem=2G -c 1 -J scaling_fit -o logs/scaling_fit_%j.out -e logs/scaling_fit_%j.err --wrap=module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo04 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:07 (1% of limit) |
| CPU time | 00:05.620 (86% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:11:43 / 2026-11-27T23:11:43 / 2026-11-27T23:11:50 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712843.out`, `logs/*_712843.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). `python -I scripts/06_scaling.py ...` via `sbatch --wrap` (no hook; recorded manually): reads sacct and task logs, fits, plots. final: wrote results/benchmarks/scaling*.csv, array_vs_sequential.csv, plots, and concurrent_batch/. |

## 712846 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --dependency=afterok:712845 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / none (never started) |
| Node hardware | n/a |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:00 (never started) |
| CPU time | 0 |
| Peak memory (MaxRSS) | n/a |
| Disk read / write (max step) | n/a |
| Submitted / started / ended | 2026-11-27T23:13:12 / never / 2026-11-27T23:13:17 |
| State / exit code | CANCELLED / 0:0 |
| Logs | none |
| Environment / notes | Never started: cancelled by `--kill-on-invalid-dep=yes` when stage 01 (712845) failed in `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh`. Recorded by hand (`scripts/record_benchmark.sh` cannot handle a job with no start time). |

## 712848 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --dependency=afterok:712847 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / none (never started) |
| Node hardware | n/a |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:00 (never started) |
| CPU time | 0 |
| Peak memory (MaxRSS) | n/a |
| Disk read / write (max step) | n/a |
| Submitted / started / ended | 2026-11-27T23:13:12 / never / 2026-11-27T23:13:17 |
| State / exit code | CANCELLED / 0:0 |
| Logs | none |
| Environment / notes | Never started: cancelled by `--kill-on-invalid-dep=yes` when stage 01 (712845) failed in `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh`. Recorded by hand (`scripts/record_benchmark.sh` cannot handle a job with no start time). |

## 712849 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --dependency=afterok:712848 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / none (never started) |
| Node hardware | n/a |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:00 (never started) |
| CPU time | 0 |
| Peak memory (MaxRSS) | n/a |
| Disk read / write (max step) | n/a |
| Submitted / started / ended | 2026-11-27T23:13:12 / never / 2026-11-27T23:13:17 |
| State / exit code | CANCELLED / 0:0 |
| Logs | none |
| Environment / notes | Never started: cancelled by `--kill-on-invalid-dep=yes` when stage 01 (712845) failed in `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh`. Recorded by hand (`scripts/record_benchmark.sh` cannot handle a job with no start time). |

## 712847_[0-2] — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,FORCE=1,FORCE_SIF=0 --dependency=afterok:712846 --kill-on-invalid-dep=yes --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `97f218a+dirty` |
| Cluster / partition / node(s) | bora / batch / none (never started) |
| Node hardware | n/a |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:00 (never started) |
| CPU time | 0 |
| Peak memory (MaxRSS) | n/a |
| Disk read / write (max step) | n/a |
| Submitted / started / ended | 2026-11-27T23:13:12 / never / 2026-11-27T23:13:17 |
| State / exit code | CANCELLED / 0:0 |
| Logs | none |
| Environment / notes | Never started: cancelled by `--kill-on-invalid-dep=yes` when stage 01 (712845) failed in `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh`. Recorded by hand (`scripts/record_benchmark.sh` cannot handle a job with no start time). |

## 712997 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:06 (1% of limit) |
| CPU time | 00:00.394 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 9 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:43:16 / 2026-11-27T23:43:16 / 2026-11-27T23:43:22 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712997.out`, `logs/*_712997.err` |
| Environment / notes | Re-downloaded; checksums OK. Part-2 regression run `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh` (new SIM_DIR on scratch, streaming analyze). |

## 712998 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:712997 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:04 (1% of limit) |
| CPU time | 00:00.873 (25% CPU efficiency) |
| Peak memory (MaxRSS) | 47 MiB (5% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:43:16 / 2026-11-27T23:43:22 / 2026-11-27T23:43:26 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712998.out`, `logs/*_712998.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Part-2 regression run `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh` (new SIM_DIR on scratch, streaming analyze). |

## 712999_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:712998 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:11 (2% of limit) |
| CPU time | 00:03.981 (36% CPU efficiency) |
| Peak memory (MaxRSS) | 12 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:43:16 / 2026-11-27T23:43:26 / 2026-11-27T23:43:37 (queue wait 10 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712999_0.out`, `logs/*_712999_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Part-2 regression run `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh` (new SIM_DIR on scratch, streaming analyze). |

## 712999_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:712998 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:11 (2% of limit) |
| CPU time | 00:04.036 (36% CPU efficiency) |
| Peak memory (MaxRSS) | 113 MiB (11% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:43:16 / 2026-11-27T23:43:26 / 2026-11-27T23:43:37 (queue wait 10 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712999_2.out`, `logs/*_712999_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Part-2 regression run `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh` (new SIM_DIR on scratch, streaming analyze). |

## 712999_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:712998 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:11 (2% of limit) |
| CPU time | 00:03.990 (36% CPU efficiency) |
| Peak memory (MaxRSS) | 13 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:43:16 / 2026-11-27T23:43:26 / 2026-11-27T23:43:37 (queue wait 10 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_712999_1.out`, `logs/*_712999_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Part-2 regression run `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh` (new SIM_DIR on scratch, streaming analyze). |

## 713000 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:712999 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:09 (1% of limit) |
| CPU time | 00:04.684 (56% CPU efficiency) |
| Peak memory (MaxRSS) | 83 MiB (4% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:43:16 / 2026-11-27T23:43:37 / 2026-11-27T23:43:46 (queue wait 21 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713000.out`, `logs/*_713000.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Per-bin n_pions identical to the previous code in all 8 histograms. Part-2 regression run `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh` (new SIM_DIR on scratch, streaming analyze). |

## 713001 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:713000 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:14 (2% of limit) |
| CPU time | 00:09.085 (64% CPU efficiency) |
| Peak memory (MaxRSS) | 67 MiB (3% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:43:16 / 2026-11-27T23:43:46 / 2026-11-27T23:44:00 (queue wait 30 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_713001.out`, `logs/*_713001.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). FAILED: 05_compare.py logged figure paths relative to the repo, which fails for FIG_DIR on scratch; its traceback was erased because the new ERR trap used `tee /dev/stderr`, which truncates the .err file. Both fixed; rerun as 713013. Part-2 regression run `FORCE=1 N_PROTONS=1000 bash run_pipeline.sh` (new SIM_DIR on scratch, streaming analyze). |

## 713013 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:30 (3% of limit) |
| CPU time | 00:28.411 (93% CPU efficiency) |
| Peak memory (MaxRSS) | 3 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:44:52 / 2026-11-27T23:44:53 / 2026-11-27T23:45:23 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713013.out`, `logs/*_713013.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Stage 05 rerun for N=1000 after the fixes: COMPLETED; integrated ratios unchanged (0.976/1.120/1.181/1.371). |

## 713020 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:01 (0% of limit) |
| CPU time | 00:00.031 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:49 / 2026-11-27T23:46:50 / 2026-11-27T23:46:51 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713020.out`, `logs/*_713020.err` |
| Environment / notes | Stage skipped (outputs up to date); flow-control check only. Chunking test, N=1e5 as 1 chunk (SEED_BASE=1000). |

## 713021 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713020 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:04 (1% of limit) |
| CPU time | 00:00.025 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:49 / 2026-11-27T23:46:51 / 2026-11-27T23:46:55 (queue wait 2 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713021.out`, `logs/*_713021.err` |
| Environment / notes | Stage skipped (outputs up to date); flow-control check only. Chunking test, N=1e5 as 1 chunk (SEED_BASE=1000). |

## 713029 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.029 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:46:58 / 2026-11-27T23:47:00 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713029.out`, `logs/*_713029.err` |
| Environment / notes | Stage skipped (outputs up to date); flow-control check only. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713030 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713029 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:00 / 2026-11-27T23:47:03 (queue wait 3 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713030.out`, `logs/*_713030.err` |
| Environment / notes | Stage skipped (outputs up to date); flow-control check only. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713031_3 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713030 --kill-on-invalid-dep=yes --array=0-11 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:04.460 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:03 / 2026-11-27T23:47:11 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713031_3.out`, `logs/*_713031_3.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713031_6 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713030 --kill-on-invalid-dep=yes --array=0-11 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:10 (2% of limit) |
| CPU time | 00:04.935 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:03 / 2026-11-27T23:47:13 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713031_6.out`, `logs/*_713031_6.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713031_11 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713030 --kill-on-invalid-dep=yes --array=0-11 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:04.782 (62% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:03 / 2026-11-27T23:47:11 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713031_11.out`, `logs/*_713031_11.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713031_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713030 --kill-on-invalid-dep=yes --array=0-11 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:09 (2% of limit) |
| CPU time | 00:04.518 (56% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:03 / 2026-11-27T23:47:12 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713031_1.out`, `logs/*_713031_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713031_8 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713030 --kill-on-invalid-dep=yes --array=0-11 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:09 (2% of limit) |
| CPU time | 00:04.757 (56% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:03 / 2026-11-27T23:47:12 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713031_8.out`, `logs/*_713031_8.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713031_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713030 --kill-on-invalid-dep=yes --array=0-11 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:09 (2% of limit) |
| CPU time | 00:04.461 (44% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:03 / 2026-11-27T23:47:12 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713031_2.out`, `logs/*_713031_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713031_5 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713030 --kill-on-invalid-dep=yes --array=0-11 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:09 (2% of limit) |
| CPU time | 00:04.672 (56% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:03 / 2026-11-27T23:47:12 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713031_5.out`, `logs/*_713031_5.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713032 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713031 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:10 (1% of limit) |
| CPU time | 00:05.783 (60% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:13 / 2026-11-27T23:47:23 (queue wait 16 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713032.out`, `logs/*_713032.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Merged 4 chunks per energy. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713031_7 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713030 --kill-on-invalid-dep=yes --array=0-11 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:09 (2% of limit) |
| CPU time | 00:04.741 (56% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:03 / 2026-11-27T23:47:12 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713031_7.out`, `logs/*_713031_7.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713031_4 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713030 --kill-on-invalid-dep=yes --array=0-11 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:09 (2% of limit) |
| CPU time | 00:04.651 (56% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:03 / 2026-11-27T23:47:12 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713031_4.out`, `logs/*_713031_4.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713031_10 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713030 --kill-on-invalid-dep=yes --array=0-11 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:04.723 (62% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:03 / 2026-11-27T23:47:11 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713031_10.out`, `logs/*_713031_10.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713031_9 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713030 --kill-on-invalid-dep=yes --array=0-11 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:04.730 (62% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:03 / 2026-11-27T23:47:11 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713031_9.out`, `logs/*_713031_9.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713022_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713021 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:16 (3% of limit) |
| CPU time | 00:07.514 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 3 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:49 / 2026-11-27T23:46:55 / 2026-11-27T23:47:11 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713022_2.out`, `logs/*_713022_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 1 chunk (SEED_BASE=1000). |

## 713022_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713021 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:16 (3% of limit) |
| CPU time | 00:07.107 (44% CPU efficiency) |
| Peak memory (MaxRSS) | 3 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:49 / 2026-11-27T23:46:55 / 2026-11-27T23:47:11 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713022_1.out`, `logs/*_713022_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 1 chunk (SEED_BASE=1000). |

## 713023 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713022 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:32 (4% of limit) |
| CPU time | 00:04.963 (16% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:49 / 2026-11-27T23:47:11 / 2026-11-27T23:47:43 (queue wait 22 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713023.out`, `logs/*_713023.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Chunking test, N=1e5 as 1 chunk (SEED_BASE=1000). |

## 713031_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713030 --kill-on-invalid-dep=yes --array=0-11 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:04.456 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:03 / 2026-11-27T23:47:11 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713031_0.out`, `logs/*_713031_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713022_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713021 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:15 (2% of limit) |
| CPU time | 00:06.439 (40% CPU efficiency) |
| Peak memory (MaxRSS) | 2 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:46:49 / 2026-11-27T23:46:55 / 2026-11-27T23:47:10 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713022_0.out`, `logs/*_713022_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. Chunking test, N=1e5 as 1 chunk (SEED_BASE=1000). |

## 713033 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713032 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:34 (4% of limit) |
| CPU time | 00:29.920 (88% CPU efficiency) |
| Peak memory (MaxRSS) | 201 MiB (10% of request) |
| Disk read / write (max step) | 89 MiB / 2 MiB |
| Submitted / started / ended | 2026-11-27T23:46:57 / 2026-11-27T23:47:23 / 2026-11-27T23:47:57 (queue wait 26 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713033.out`, `logs/*_713033.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Chunking test, N=1e5 as 4 chunks of 25k (SEED_BASE=5000, RUN_IDs 5000-8002, independent of the 1-chunk run). |

## 713024 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713023 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:34 (4% of limit) |
| CPU time | 00:29.945 (88% CPU efficiency) |
| Peak memory (MaxRSS) | 196 MiB (10% of request) |
| Disk read / write (max step) | 89 MiB / 2 MiB |
| Submitted / started / ended | 2026-11-27T23:46:49 / 2026-11-27T23:47:43 / 2026-11-27T23:48:17 (queue wait 54 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713024.out`, `logs/*_713024.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Chunking test, N=1e5 as 1 chunk (SEED_BASE=1000). |

## 713071 — test_chunking (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable --export=ALL,N_PROTONS=100000,N_CHUNKS=4 slurm/test_chunking.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:00:27 (2% of limit) |
| CPU time | 00:17.620 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 41 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:48:24 / 2026-11-27T23:48:25 / 2026-11-27T23:48:52 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713071.out`, `logs/*_713071.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). `slurm/test_chunking.slurm`: analysed each of the 4 chunks alone, then `scripts/test_chunking.py`: 58/58 checks PASS (exact merge of counts; normalised after merging; 1 vs 4 chunks chi2/ndf = 1503/1532, p = 0.70). |

## 713075 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.030 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:49:27 / 2026-11-27T23:49:27 / 2026-11-27T23:49:29 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713075.out`, `logs/*_713075.err` |
| Environment / notes | Stage skipped (outputs up to date); flow-control check only. Statistics study, N=1e6 per energy, 1 chunk. |

## 713076 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713075 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:04 (1% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:49:27 / 2026-11-27T23:49:29 / 2026-11-27T23:49:33 (queue wait 2 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713076.out`, `logs/*_713076.err` |
| Environment / notes | Stage skipped (outputs up to date); flow-control check only. Statistics study, N=1e6 per energy, 1 chunk. |

## 713084 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.029 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:49:35 / 2026-11-27T23:49:36 / 2026-11-27T23:49:38 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713084.out`, `logs/*_713084.err` |
| Environment / notes | Stage skipped (outputs up to date); flow-control check only. Statistics study, N=1e7 per energy, 1 chunk. |

## 713085 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713084 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.027 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:49:35 / 2026-11-27T23:49:38 / 2026-11-27T23:49:41 (queue wait 3 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713085.out`, `logs/*_713085.err` |
| Environment / notes | Stage skipped (outputs up to date); flow-control check only. Statistics study, N=1e7 per energy, 1 chunk. |

## 713077_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713076 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:37 (6% of limit) |
| CPU time | 00:27.894 (76% CPU efficiency) |
| Peak memory (MaxRSS) | 15 MiB (1% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:49:27 / 2026-11-27T23:49:33 / 2026-11-27T23:50:10 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713077_0.out`, `logs/*_713077_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 37-45 s per task. Statistics study, N=1e6 per energy, 1 chunk. |

## 713077_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713076 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:45 (8% of limit) |
| CPU time | 00:36.453 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 463 MiB (45% of request) |
| Disk read / write (max step) | 13 MiB / 18 MiB |
| Submitted / started / ended | 2026-11-27T23:49:27 / 2026-11-27T23:49:33 / 2026-11-27T23:50:18 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713077_2.out`, `logs/*_713077_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 37-45 s per task. Statistics study, N=1e6 per energy, 1 chunk. |

## 713077_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713076 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:44 (7% of limit) |
| CPU time | 00:35.707 (82% CPU efficiency) |
| Peak memory (MaxRSS) | 462 MiB (45% of request) |
| Disk read / write (max step) | 13 MiB / 17 MiB |
| Submitted / started / ended | 2026-11-27T23:49:27 / 2026-11-27T23:49:33 / 2026-11-27T23:50:17 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713077_1.out`, `logs/*_713077_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 37-45 s per task. Statistics study, N=1e6 per energy, 1 chunk. |

## 713078 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713077 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:09 (1% of limit) |
| CPU time | 00:06.246 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:49:27 / 2026-11-27T23:50:18 / 2026-11-27T23:50:27 (queue wait 51 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713078.out`, `logs/*_713078.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). 9 s. Statistics study, N=1e6 per energy, 1 chunk. |

## 713079 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713078 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:34 (4% of limit) |
| CPU time | 00:30.483 (88% CPU efficiency) |
| Peak memory (MaxRSS) | 202 MiB (10% of request) |
| Disk read / write (max step) | 89 MiB / 2 MiB |
| Submitted / started / ended | 2026-11-27T23:49:27 / 2026-11-27T23:50:27 / 2026-11-27T23:51:01 (queue wait 60 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713079.out`, `logs/*_713079.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Statistics study, N=1e6 per energy, 1 chunk. |

## 713086_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713085 --kill-on-invalid-dep=yes --array=0-2 --time=13 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:13:00 time limit |
| Wall-clock time | 00:04:08 (32% of limit) |
| CPU time | 03:58.195 (96% CPU efficiency) |
| Peak memory (MaxRSS) | 968 MiB (47% of request) |
| Disk read / write (max step) | 13 MiB / 144 MiB |
| Submitted / started / ended | 2026-11-27T23:49:35 / 2026-11-27T23:49:41 / 2026-11-27T23:53:49 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713086_0.out`, `logs/*_713086_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 240/339/327 s at 31/120/158 GeV/c; cgroup peak 0.98-1.06 GiB (output-file page cache). Statistics study, N=1e7 per energy, 1 chunk. |

## 713086_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713085 --kill-on-invalid-dep=yes --array=0-2 --time=13 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:13:00 time limit |
| Wall-clock time | 00:05:47 (44% of limit) |
| CPU time | 05:33.930 (96% CPU efficiency) |
| Peak memory (MaxRSS) | 1018 MiB (50% of request) |
| Disk read / write (max step) | 13 MiB / 198 MiB |
| Submitted / started / ended | 2026-11-27T23:49:35 / 2026-11-27T23:49:41 / 2026-11-27T23:55:28 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713086_1.out`, `logs/*_713086_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 240/339/327 s at 31/120/158 GeV/c; cgroup peak 0.98-1.06 GiB (output-file page cache). Statistics study, N=1e7 per energy, 1 chunk. |

## 713086_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713085 --kill-on-invalid-dep=yes --array=0-2 --time=13 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:13:00 time limit |
| Wall-clock time | 00:05:34 (43% of limit) |
| CPU time | 05:24.175 (97% CPU efficiency) |
| Peak memory (MaxRSS) | 1000 MiB (49% of request) |
| Disk read / write (max step) | 13 MiB / 200 MiB |
| Submitted / started / ended | 2026-11-27T23:49:35 / 2026-11-27T23:49:41 / 2026-11-27T23:55:15 (queue wait 6 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713086_2.out`, `logs/*_713086_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 240/339/327 s at 31/120/158 GeV/c; cgroup peak 0.98-1.06 GiB (output-file page cache). Statistics study, N=1e7 per energy, 1 chunk. |

## 713087 — analyze (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713086 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:19 (2% of limit) |
| CPU time | 00:16.930 (89% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:49:35 / 2026-11-27T23:55:28 / 2026-11-27T23:55:47 (queue wait 353 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713087.out`, `logs/*_713087.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). 19 s. Statistics study, N=1e7 per energy, 1 chunk. |

## 713088 — compare (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=10000000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713087 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:31 (3% of limit) |
| CPU time | 00:29.443 (94% CPU efficiency) |
| Peak memory (MaxRSS) | 184 MiB (9% of request) |
| Disk read / write (max step) | 89 MiB / 3 MiB |
| Submitted / started / ended | 2026-11-27T23:49:35 / 2026-11-27T23:55:47 / 2026-11-27T23:56:18 (queue wait 372 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713088.out`, `logs/*_713088.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Statistics study, N=1e7 per energy, 1 chunk. |

## 713117 — download (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.031 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:53 / 2026-11-27T23:56:55 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713117.out`, `logs/*_713117.err` |
| Environment / notes | Stage skipped (outputs up to date); flow-control check only. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713118 — parse (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713117 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.026 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:55 / 2026-11-27T23:56:58 (queue wait 2 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713118.out`, `logs/*_713118.err` |
| Environment / notes | Stage skipped (outputs up to date); flow-control check only. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713119_0 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713118 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:10:11 (33% of limit) |
| CPU time | 09:57.509 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.63 GiB (82% of request) |
| Disk read / write (max step) | 13 MiB / 370 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:58 / 2026-11-28T00:07:09 (queue wait 5 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713119_0.out`, `logs/*_713119_0.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 12 tasks, 10-18 min each (all on bo13); cgroup peak 1.68-1.87 GiB of 2G (mostly page cache) -> request raised to 3G above 1e7 per task. 6.2 GB of ROOT output. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713119_3 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713118 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:10:20 (33% of limit) |
| CPU time | 10:03.340 (97% CPU efficiency) |
| Peak memory (MaxRSS) | 1.61 GiB (81% of request) |
| Disk read / write (max step) | 13 MiB / 356 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:58 / 2026-11-28T00:07:18 (queue wait 5 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713119_3.out`, `logs/*_713119_3.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 12 tasks, 10-18 min each (all on bo13); cgroup peak 1.68-1.87 GiB of 2G (mostly page cache) -> request raised to 3G above 1e7 per task. 6.2 GB of ROOT output. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713119_1 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713118 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:10:19 (33% of limit) |
| CPU time | 10:05.334 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.61 GiB (80% of request) |
| Disk read / write (max step) | 13 MiB / 357 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:58 / 2026-11-28T00:07:17 (queue wait 5 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713119_1.out`, `logs/*_713119_1.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 12 tasks, 10-18 min each (all on bo13); cgroup peak 1.68-1.87 GiB of 2G (mostly page cache) -> request raised to 3G above 1e7 per task. 6.2 GB of ROOT output. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713119_2 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713118 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:10:24 (34% of limit) |
| CPU time | 10:08.504 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.60 GiB (80% of request) |
| Disk read / write (max step) | 13 MiB / 356 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:58 / 2026-11-28T00:07:22 (queue wait 5 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713119_2.out`, `logs/*_713119_2.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 12 tasks, 10-18 min each (all on bo13); cgroup peak 1.68-1.87 GiB of 2G (mostly page cache) -> request raised to 3G above 1e7 per task. 6.2 GB of ROOT output. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713119_10 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713118 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:13:32 (44% of limit) |
| CPU time | 13:15.613 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.77 GiB (88% of request) |
| Disk read / write (max step) | 13 MiB / 528 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:58 / 2026-11-28T00:10:30 (queue wait 5 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713119_10.out`, `logs/*_713119_10.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 12 tasks, 10-18 min each (all on bo13); cgroup peak 1.68-1.87 GiB of 2G (mostly page cache) -> request raised to 3G above 1e7 per task. 6.2 GB of ROOT output. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713119_7 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713118 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:13:41 (44% of limit) |
| CPU time | 13:21.404 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.78 GiB (89% of request) |
| Disk read / write (max step) | 13 MiB / 513 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:58 / 2026-11-28T00:10:39 (queue wait 5 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713119_7.out`, `logs/*_713119_7.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 12 tasks, 10-18 min each (all on bo13); cgroup peak 1.68-1.87 GiB of 2G (mostly page cache) -> request raised to 3G above 1e7 per task. 6.2 GB of ROOT output. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713119_6 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713118 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:13:56 (45% of limit) |
| CPU time | 13:37.511 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.76 GiB (88% of request) |
| Disk read / write (max step) | 13 MiB / 514 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:58 / 2026-11-28T00:10:54 (queue wait 5 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713119_6.out`, `logs/*_713119_6.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 12 tasks, 10-18 min each (all on bo13); cgroup peak 1.68-1.87 GiB of 2G (mostly page cache) -> request raised to 3G above 1e7 per task. 6.2 GB of ROOT output. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713119_8 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713118 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:14:01 (45% of limit) |
| CPU time | 13:44.077 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.77 GiB (89% of request) |
| Disk read / write (max step) | 13 MiB / 528 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:58 / 2026-11-28T00:10:59 (queue wait 5 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713119_8.out`, `logs/*_713119_8.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 12 tasks, 10-18 min each (all on bo13); cgroup peak 1.68-1.87 GiB of 2G (mostly page cache) -> request raised to 3G above 1e7 per task. 6.2 GB of ROOT output. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713119_5 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713118 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:14:25 (47% of limit) |
| CPU time | 14:06.728 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.76 GiB (88% of request) |
| Disk read / write (max step) | 13 MiB / 509 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:58 / 2026-11-28T00:11:23 (queue wait 5 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713119_5.out`, `logs/*_713119_5.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 12 tasks, 10-18 min each (all on bo13); cgroup peak 1.68-1.87 GiB of 2G (mostly page cache) -> request raised to 3G above 1e7 per task. 6.2 GB of ROOT output. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713119_4 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713118 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:14:49 (48% of limit) |
| CPU time | 14:33.887 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.77 GiB (88% of request) |
| Disk read / write (max step) | 13 MiB / 510 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:58 / 2026-11-28T00:11:47 (queue wait 5 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713119_4.out`, `logs/*_713119_4.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 12 tasks, 10-18 min each (all on bo13); cgroup peak 1.68-1.87 GiB of 2G (mostly page cache) -> request raised to 3G above 1e7 per task. 6.2 GB of ROOT output. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713119_11 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713118 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:13:32 (44% of limit) |
| CPU time | 13:16.219 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.77 GiB (89% of request) |
| Disk read / write (max step) | 13 MiB / 530 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:58 / 2026-11-28T00:10:30 (queue wait 5 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713119_11.out`, `logs/*_713119_11.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 12 tasks, 10-18 min each (all on bo13); cgroup peak 1.68-1.87 GiB of 2G (mostly page cache) -> request raised to 3G above 1e7 per task. 6.2 GB of ROOT output. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713119_9 — sim_pC (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713118 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=2G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:17:50 (58% of limit) |
| CPU time | 17:35.762 (99% CPU efficiency) |
| Peak memory (MaxRSS) | 1.80 GiB (90% of request) |
| Disk read / write (max step) | 13 MiB / 538 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-27T23:56:58 / 2026-11-28T00:14:48 (queue wait 5 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713119_9.out`, `logs/*_713119_9.err` |
| Environment / notes | Singularity image `g4numi_11.4.2.sif` (Geant4 11.4.2, g4na49); output to SIM_DIR on /sciclone/pscr. 12 tasks, 10-18 min each (all on bo13); cgroup peak 1.68-1.87 GiB of 2G (mostly page cache) -> request raised to 3G above 1e7 per task. 6.2 GB of ROOT output. Statistics study, N=1e8 per energy in 4 chunks of 2.5e7 (`N_CHUNKS=4 bash run_pipeline.sh`). |

## 713120 — analyze (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713119 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:01:01 (7% of limit) |
| CPU time | 00:53.020 (87% CPU efficiency) |
| Peak memory (MaxRSS) | 1.64 GiB (82% of request) |
| Disk read / write (max step) | 3.72 GiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:56:53 / 2026-11-28T00:14:48 / 2026-11-28T00:15:49 (queue wait 1075 s) |
| State / exit code | OUT_OF_MEMORY / 0:125 |
| Logs | `logs/*_713120.out`, `logs/*_713120.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Stage 04 for N=1e8 (4 chunks): OUT_OF_MEMORY at 2G after the 31 GeV/c energy: read batches of 200k interactions were too large. Default batch cut to 50k; run_pipeline.sh now requests 4G/30 min above N=1e7. Compare 713121 cancelled by the dependency. |

## 713187 — analyze (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:02:09 (14% of limit) |
| CPU time | 02:04.777 (97% CPU efficiency) |
| Peak memory (MaxRSS) | 2.00 GiB (100% of request) |
| Disk read / write (max step) | 17.28 GiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:16:26 / 2026-11-28T00:16:26 / 2026-11-28T00:18:35 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713187.out`, `logs/*_713187.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Stage 04 rerun for N=1e8 (4 chunks, --step 50000), manual sbatch: COMPLETED in 2:09, MaxRSS 2.0 GiB (at the 2G request -> 4G above 1e7). |

## 713188 — compare (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --dependency=afterok:713187 --kill-on-invalid-dep=yes --export=ALL,N_PROTONS=100000000,N_CHUNKS=4 slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:36 (4% of limit) |
| CPU time | 00:30.188 (83% CPU efficiency) |
| Peak memory (MaxRSS) | 246 MiB (12% of request) |
| Disk read / write (max step) | 89 MiB / 2 MiB |
| Submitted / started / ended | 2026-11-28T00:16:26 / 2026-11-28T00:18:35 / 2026-11-28T00:19:11 (queue wait 129 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713188.out`, `logs/*_713188.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Stage 05 for N=1e8 (tag N100000000_c4). |

## 713012 — compare_dbg (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `srun -p batch -t 10 --mem=2G -c1 -J compare_dbg bash -c module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:06.894 (88% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:44:21 / 2026-11-27T23:44:22 / 2026-11-27T23:44:30 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713012.out`, `logs/*_713012.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Interactive srun of 05_compare.py to see the error hidden in 713001 (ValueError from Path.relative_to for FIG_DIR on scratch). |

## 713135 — statistics (2026-11-27)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable -p batch -t 00:10:00 --mem=2G -c 1 -J statistics -o logs/statistics_%j.out -e logs/statistics_%j.err --wrap=module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo13 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:04.002 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-27T23:56:59 / 2026-11-27T23:56:59 / 2026-11-27T23:57:04 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713135.out`, `logs/*_713135.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). `scripts/07_statistics.py N1000000 N10000000` via sbatch --wrap (no hook; recorded manually): preview, superseded by 713199. |

## 713199 — statistics (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --wait --parsable -p batch -t 00:10:00 --mem=2G -c 1 -J statistics -o logs/statistics_%j.out -e logs/statistics_%j.err --wrap=module load miniforge3; eval $(conda shell.bash hook); conda activate pion-pipeline; [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] ` |
| Working dir / commit | `` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:04.109 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 2 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:19:55 / 2026-11-28T00:19:55 / 2026-11-28T00:20:00 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713199.out`, `logs/*_713199.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). `python -I scripts/07_statistics.py N1000000 N10000000 N100000000_c4` via sbatch --wrap (no hook; recorded manually): wrote statistics.csv, statistics_projection.csv, accuracy.csv, accuracy_slices.csv and plots. 1e8 meets the 90% criterion. |

## 713121 — compare (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=0,FORCE_SIF=0 --dependency=afterok:713120 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `374ca2c+dirty` |
| Cluster / partition / node(s) | bora / batch / none (never started) |
| Node hardware | n/a |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:00 (never started) |
| CPU time | 0 |
| Peak memory (MaxRSS) | n/a |
| Disk read / write (max step) | n/a |
| Submitted / started / ended | 2026-11-27T23:56:53 / never / 2026-11-28T00:15:49 |
| State / exit code | CANCELLED / 0:0 |
| Logs | none |
| Environment / notes | Never started: cancelled by `--kill-on-invalid-dep=yes` after analyze 713120 ran out of memory. Recorded by hand. |

## 713241 — download (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.388 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:41:01 / 2026-11-28T00:41:01 / 2026-11-28T00:41:03 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713241.out`, `logs/*_713241.err` |
| Environment / notes | No Conda (bash). Stage-06 development: N=1000 FORCE=1 end-to-end test of `run_pipeline.sh` with stage 06 added (REPORT_DIR=/sciclone/pscr/.../report_test_N1000). Archives present, verified and re-extracted. |

## 713242 — parse (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:713241 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:00.820 (20% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:41:01 / 2026-11-28T00:41:03 / 2026-11-28T00:41:08 (queue wait 2 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713242.out`, `logs/*_713242.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). N=1000 stage-06 test chain: parse now also writes `na49_158gev_integrated.csv` (40 rows) and `na49_158gev_multiplicity.csv` (2 rows); the four spectra files unchanged. |

## 713243_1 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:713242 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:03.908 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:41:01 / 2026-11-28T00:41:08 / 2026-11-28T00:41:16 (queue wait 7 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713243_1.out`, `logs/*_713243_1.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. N=1000 stage-06 test chain, FORCE=1, 120 GeV/c. |

## 713243_0 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:713242 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:03.957 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 65 MiB (6% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:41:01 / 2026-11-28T00:41:08 / 2026-11-28T00:41:16 (queue wait 7 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713243_0.out`, `logs/*_713243_0.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. N=1000 stage-06 test chain, FORCE=1, 31 GeV/c. |

## 713243_2 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:713242 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:11 (2% of limit) |
| CPU time | 00:03.933 (36% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:41:01 / 2026-11-28T00:41:08 / 2026-11-28T00:41:19 (queue wait 7 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713243_2.out`, `logs/*_713243_2.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. N=1000 stage-06 test chain, FORCE=1, 158 GeV/c. |

## 713244 — analyze (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:713243 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:04.594 (62% CPU efficiency) |
| Peak memory (MaxRSS) | 10 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:41:01 / 2026-11-28T00:41:19 / 2026-11-28T00:41:27 (queue wait 18 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713244.out`, `logs/*_713244.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). N=1000 test chain, first run of the new x_F histogram (`xf_N1000.csv`). |

## 713245 — compare (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:713244 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:32 (4% of limit) |
| CPU time | 00:28.139 (88% CPU efficiency) |
| Peak memory (MaxRSS) | 3 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:41:01 / 2026-11-28T00:41:27 / 2026-11-28T00:41:59 (queue wait 26 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713245.out`, `logs/*_713245.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). N=1000 test chain; agreement table identical to the committed one apart from date/commit. |

## 713246 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1,FORCE_SIF=0 --dependency=afterok:713245 --kill-on-invalid-dep=yes slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:02.151 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:41:01 / 2026-11-28T00:41:59 / 2026-11-28T00:42:02 (queue wait 58 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_713246.out`, `logs/*_713246.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). FAILED (bug in my new code): 06_report.py read `n_pi_plus_na49win` from the summary, which 04 did not write yet. Fixed in 04 (count added to summary_<tag>.csv). |

## 713264 — analyze (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=1 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:06.420 (75% CPU efficiency) |
| Peak memory (MaxRSS) | 60 MiB (3% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:42:16 / 2026-11-28T00:42:17 / 2026-11-28T00:42:25 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713264.out`, `logs/*_713264.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Analyze N=1e6 FORCE=1 (existing ROOT files) with the new x_F histogram; per-bin agreement tables afterwards identical to the committed ones. |

## 713261 — analyze (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:07 (1% of limit) |
| CPU time | 00:04.852 (71% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:42:16 / 2026-11-28T00:42:16 / 2026-11-28T00:42:23 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713261.out`, `logs/*_713261.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Rerun of analyze N=1000 FORCE=1 after adding n_pi_<c>_na49win to the summary. |

## 713265 — compare (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=1 --dependency=afterok:713264 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:31 (3% of limit) |
| CPU time | 00:30.235 (97% CPU efficiency) |
| Peak memory (MaxRSS) | 202 MiB (10% of request) |
| Disk read / write (max step) | 89 MiB / 2 MiB |
| Submitted / started / ended | 2026-11-28T00:42:16 / 2026-11-28T00:42:25 / 2026-11-28T00:42:56 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713265.out`, `logs/*_713265.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Compare N=1e6 FORCE=1 (chain 713264-713266). |

## 713266 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=1 --dependency=afterok:713265 --kill-on-invalid-dep=yes slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:02.278 (40% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:42:16 / 2026-11-28T00:42:56 / 2026-11-28T00:43:01 (queue wait 40 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_713266.out`, `logs/*_713266.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). FAILED (same rel_tol bug as 713263). |

## 713262 — compare (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1 --dependency=afterok:713261 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:34 (4% of limit) |
| CPU time | 00:28.687 (85% CPU efficiency) |
| Peak memory (MaxRSS) | 3 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:42:16 / 2026-11-28T00:42:24 / 2026-11-28T00:42:58 (queue wait 8 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713262.out`, `logs/*_713262.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Compare N=1000 FORCE=1 (chain 713261-713263). |

## 713263 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1 --dependency=afterok:713262 --kill-on-invalid-dep=yes slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:02.187 (25% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:42:16 / 2026-11-28T00:42:58 / 2026-11-28T00:43:06 (queue wait 42 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_713263.out`, `logs/*_713263.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). FAILED (bug): <p_T> cross-check against summary_<tag>.csv used rel_tol 1e-6, but the summary is printed with 6 significant digits. Tolerance set to 1e-5. |

## 713276 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1 slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.804 (33% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:43:21 / 2026-11-28T00:43:21 / 2026-11-28T00:43:24 (queue wait 0 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_713276.out`, `logs/*_713276.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). FAILED (syntax error I introduced in 06_report.py with sed; cancelled/failed at start). report test, REPORT_DIR on scratch. |

## 713277 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=1 slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.804 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:43:21 / 2026-11-28T00:43:22 / 2026-11-28T00:43:24 (queue wait 1 s) |
| State / exit code | FAILED / 1:0 |
| Logs | `logs/*_713277.out`, `logs/*_713277.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). FAILED (same syntax error as 713276). report test, REPORT_DIR on scratch. |

## 713280 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1 slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:07 (1% of limit) |
| CPU time | 00:03.925 (57% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:43:28 / 2026-11-28T00:43:28 / 2026-11-28T00:43:35 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713280.out`, `logs/*_713280.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). First complete report, N=1000. report test, REPORT_DIR on scratch. |

## 713281 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=1 slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:07 (1% of limit) |
| CPU time | 00:03.938 (57% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:43:28 / 2026-11-28T00:43:28 / 2026-11-28T00:43:35 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713281.out`, `logs/*_713281.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). First complete report, N=1e6. Captions then reworded (claims made conditional on the numbers), layout fixed. report test, REPORT_DIR on scratch. |

## 713289 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=1 slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:03.789 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:45:06 / 2026-11-28T00:45:07 / 2026-11-28T00:45:12 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713289.out`, `logs/*_713289.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Report N=1e6 after caption/layout changes. report test, REPORT_DIR on scratch. |

## 713288 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1 slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:03.713 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:45:06 / 2026-11-28T00:45:06 / 2026-11-28T00:45:11 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713288.out`, `logs/*_713288.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Report N=1000 after caption/layout changes. report test, REPORT_DIR on scratch. |

## 713295 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000000,N_CHUNKS=1,FORCE=1 slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:03.726 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:45:24 / 2026-11-28T00:45:25 / 2026-11-28T00:45:30 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713295.out`, `logs/*_713295.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Report N=1e6 with computed open-issue note; superseded only by a stamp-wrap tweak. report test, REPORT_DIR on scratch. |

## 713294 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=1 slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `c764911+dirty` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:03.687 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:45:24 / 2026-11-28T00:45:24 / 2026-11-28T00:45:29 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713294.out`, `logs/*_713294.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Report N=1000 with computed open-issue note. report test, REPORT_DIR on scratch. |

## 713301 — download (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:04 (0% of limit) |
| CPU time | 00:00.390 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:08 / 2026-11-28T00:47:12 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713301.out`, `logs/*_713301.err` |
| Environment / notes | No Conda (bash). Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: archives verified, re-extracted. |

## 713302 — parse (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713301 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:00.823 (20% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:12 / 2026-11-28T00:47:17 (queue wait 4 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713302.out`, `logs/*_713302.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: six data/processed CSVs rewritten, content unchanged. |

## 713303_3 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713302 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=3G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 3G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:10:04 (32% of limit) |
| CPU time | 09:51.890 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.64 GiB (55% of request) |
| Disk read / write (max step) | 13 MiB / 373 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:17 / 2026-11-28T00:57:21 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713303_3.out`, `logs/*_713303_3.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 31 GeV/c chunk 3/4, 2.5e7 protons; all 12 tasks ran together on bo03. |

## 713303_1 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713302 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=3G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 3G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:10:08 (33% of limit) |
| CPU time | 09:58.834 (99% CPU efficiency) |
| Peak memory (MaxRSS) | 1.62 GiB (54% of request) |
| Disk read / write (max step) | 13 MiB / 357 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:17 / 2026-11-28T00:57:25 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713303_1.out`, `logs/*_713303_1.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 31 GeV/c chunk 1/4, 2.5e7 protons; all 12 tasks ran together on bo03. |

## 713303_2 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713302 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=3G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 3G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:10:16 (33% of limit) |
| CPU time | 10:03.748 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.61 GiB (54% of request) |
| Disk read / write (max step) | 13 MiB / 356 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:17 / 2026-11-28T00:57:33 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713303_2.out`, `logs/*_713303_2.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 31 GeV/c chunk 2/4, 2.5e7 protons; all 12 tasks ran together on bo03. |

## 713303_0 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713302 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=3G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 3G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:10:14 (33% of limit) |
| CPU time | 10:03.978 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.61 GiB (54% of request) |
| Disk read / write (max step) | 13 MiB / 357 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:17 / 2026-11-28T00:57:31 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713303_0.out`, `logs/*_713303_0.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 31 GeV/c chunk 0/4, 2.5e7 protons; all 12 tasks ran together on bo03. |

## 713303_4 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713302 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=3G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 3G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:13:30 (44% of limit) |
| CPU time | 13:19.078 (99% CPU efficiency) |
| Peak memory (MaxRSS) | 1.74 GiB (58% of request) |
| Disk read / write (max step) | 13 MiB / 497 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:17 / 2026-11-28T01:00:47 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713303_4.out`, `logs/*_713303_4.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 120 GeV/c chunk 0/4, 2.5e7 protons; all 12 tasks ran together on bo03. |

## 713303_5 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713302 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=3G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 3G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:13:31 (44% of limit) |
| CPU time | 13:20.683 (99% CPU efficiency) |
| Peak memory (MaxRSS) | 1.73 GiB (58% of request) |
| Disk read / write (max step) | 13 MiB / 496 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:17 / 2026-11-28T01:00:48 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713303_5.out`, `logs/*_713303_5.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 120 GeV/c chunk 1/4, 2.5e7 protons; all 12 tasks ran together on bo03. |

## 713303_8 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713302 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=3G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 3G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:13:41 (44% of limit) |
| CPU time | 13:25.754 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.80 GiB (60% of request) |
| Disk read / write (max step) | 13 MiB / 541 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:17 / 2026-11-28T01:00:58 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713303_8.out`, `logs/*_713303_8.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 158 GeV/c chunk 0/4, 2.5e7 protons; all 12 tasks ran together on bo03. |

## 713303_6 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713302 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=3G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 3G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:13:44 (44% of limit) |
| CPU time | 13:33.463 (99% CPU efficiency) |
| Peak memory (MaxRSS) | 1.77 GiB (59% of request) |
| Disk read / write (max step) | 13 MiB / 514 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:17 / 2026-11-28T01:01:01 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713303_6.out`, `logs/*_713303_6.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 120 GeV/c chunk 2/4, 2.5e7 protons; all 12 tasks ran together on bo03. |

## 713303_9 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713302 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=3G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 3G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:13:49 (45% of limit) |
| CPU time | 13:37.925 (99% CPU efficiency) |
| Peak memory (MaxRSS) | 1.79 GiB (60% of request) |
| Disk read / write (max step) | 13 MiB / 538 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:17 / 2026-11-28T01:01:06 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713303_9.out`, `logs/*_713303_9.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 158 GeV/c chunk 1/4, 2.5e7 protons; all 12 tasks ran together on bo03. |

## 713303_7 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713302 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=3G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 3G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:13:48 (45% of limit) |
| CPU time | 13:32.177 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.77 GiB (59% of request) |
| Disk read / write (max step) | 13 MiB / 513 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:17 / 2026-11-28T01:01:05 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713303_7.out`, `logs/*_713303_7.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 120 GeV/c chunk 3/4, 2.5e7 protons; all 12 tasks ran together on bo03. |

## 713303_10 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713302 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=3G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 3G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:17:49 (57% of limit) |
| CPU time | 17:35.227 (99% CPU efficiency) |
| Peak memory (MaxRSS) | 1.80 GiB (60% of request) |
| Disk read / write (max step) | 13 MiB / 541 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:17 / 2026-11-28T01:05:06 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713303_10.out`, `logs/*_713303_10.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 158 GeV/c chunk 2/4, 2.5e7 protons; all 12 tasks ran together on bo03. Straggler: 17.8 min vs 13.5-13.8 min for the other 120/158 GeV/c tasks (node shared by 12 tasks). |

## 713303_11 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713302 --kill-on-invalid-dep=yes --array=0-11 --time=31 --mem=3G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 3G memory, no GPU, 00:31:00 time limit |
| Wall-clock time | 00:13:47 (44% of limit) |
| CPU time | 13:30.418 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 1.80 GiB (60% of request) |
| Disk read / write (max step) | 13 MiB / 544 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T00:47:17 / 2026-11-28T01:01:04 (queue wait 9 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713303_11.out`, `logs/*_713303_11.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 158 GeV/c chunk 3/4, 2.5e7 protons; all 12 tasks ran together on bo03. |

## 713304 — analyze (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713303 --kill-on-invalid-dep=yes --mem=4G --time=00:30:00 slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 4G memory, no GPU, 00:30:00 time limit |
| Wall-clock time | 00:02:09 (7% of limit) |
| CPU time | 02:06.804 (98% CPU efficiency) |
| Peak memory (MaxRSS) | 680 MiB (17% of request) |
| Disk read / write (max step) | 17.21 GiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T01:05:06 / 2026-11-28T01:07:15 (queue wait 1078 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713304.out`, `logs/*_713304.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: 12 chunk files (6.1 GB) merged; counts identical to the earlier 374ca2c+dirty run (713187). Now also writes xf_N100000000_c4.csv. |

## 713305 — compare (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713304 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:31 (3% of limit) |
| CPU time | 00:29.576 (97% CPU efficiency) |
| Peak memory (MaxRSS) | 203 MiB (10% of request) |
| Disk read / write (max step) | 89 MiB / 3 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T01:07:15 / 2026-11-28T01:07:46 (queue wait 1207 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713305.out`, `logs/*_713305.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: accuracy and slice tables identical to the earlier run apart from date/commit. |

## 713306 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=100000000,N_CHUNKS=4,FORCE=1,FORCE_SIF=0 --dependency=afterok:713305 --kill-on-invalid-dep=yes slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/home/aelangovan/pion_production_pipeline` @ `888be28` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:06 (1% of limit) |
| CPU time | 00:03.741 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T00:47:08 / 2026-11-28T01:07:46 / 2026-11-28T01:07:52 (queue wait 1238 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713306.out`, `logs/*_713306.err` |
| Environment / notes | Conda env `pion-pipeline` (checked). Full run `FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from clean tree 888be28: report written to results/report/ (5 PNG + summary.md). |

## 713372 — conda_env (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch -p batch -t 01:00:00 --mem=8G -c 2 -J conda_env -o logs/conda_env_%j.out -e logs/conda_env_%j.err --wrap=module load miniforge3; eval "$(conda shell.bash hook)"; conda env create -f envs/environment.lock.yml -p /sciclone/pscr/aelangovan/repro_test_20261128/env` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_test_20261128/pion_production_pipeline` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 2 CPU, 8G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:05:39 (9% of limit) |
| CPU time | 01:26.897 (13% CPU efficiency) |
| Peak memory (MaxRSS) | 4.53 GiB (57% of request) |
| Disk read / write (max step) | 3.05 GiB / 2.49 GiB |
| Submitted / started / ended | 2026-11-28T01:18:58 / 2026-11-28T01:18:58 / 2026-11-28T01:24:37 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713372.out`, `logs/*_713372.err` |
| Environment / notes | miniforge3 conda (base). README step 2 in the reproducibility test: `conda env create -f envs/environment.lock.yml -p /sciclone/pscr/aelangovan/repro_test_20261128/env` via sbatch --wrap from the fresh clone (no hook; recorded manually). Env built in 5 min 39 s; deleted after the test. |

## 713379 — download (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_test_20261128/pion_production_pipeline` @ `293dd4a` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:03 (0% of limit) |
| CPU time | 00:00.425 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 5 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:25:17 / 2026-11-28T01:25:17 / 2026-11-28T01:25:20 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713379.out`, `logs/*_713379.err` |
| Environment / notes | No Conda (bash). Reproducibility test (documents/reproducibility.md): fresh clone of 293dd4a in /sciclone/pscr/aelangovan/repro_test_20261128, README step 4 run literally: both arXiv archives downloaded fresh, checksums OK. |

## 713380 — parse (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713379 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_test_20261128/pion_production_pipeline` @ `293dd4a` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:04 (1% of limit) |
| CPU time | 00:00.881 (25% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:25:17 / 2026-11-28T01:25:20 / 2026-11-28T01:25:24 (queue wait 3 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713380.out`, `logs/*_713380.err` |
| Environment / notes | Conda env /sciclone/pscr/aelangovan/repro_test_20261128/env (fresh from envs/environment.lock.yml via PIPELINE_CONDA_ENV; checked). Reproducibility test (documents/reproducibility.md): fresh clone of 293dd4a in /sciclone/pscr/aelangovan/repro_test_20261128, README step 4 run literally: data/processed identical to the committed files. |

## 713381_1 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713380 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_test_20261128/pion_production_pipeline` @ `293dd4a` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:03.923 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:25:17 / 2026-11-28T01:25:24 / 2026-11-28T01:25:32 (queue wait 7 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713381_1.out`, `logs/*_713381_1.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Reproducibility test (documents/reproducibility.md): fresh clone of 293dd4a in /sciclone/pscr/aelangovan/repro_test_20261128, README step 4 run literally: 120 GeV/c, N=1000. |

## 713381_2 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713380 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_test_20261128/pion_production_pipeline` @ `293dd4a` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:03.934 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:25:17 / 2026-11-28T01:25:24 / 2026-11-28T01:25:32 (queue wait 7 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713381_2.out`, `logs/*_713381_2.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Reproducibility test (documents/reproducibility.md): fresh clone of 293dd4a in /sciclone/pscr/aelangovan/repro_test_20261128, README step 4 run literally: 158 GeV/c, N=1000. |

## 713381_0 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713380 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_test_20261128/pion_production_pipeline` @ `293dd4a` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:03.925 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:25:17 / 2026-11-28T01:25:24 / 2026-11-28T01:25:32 (queue wait 7 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713381_0.out`, `logs/*_713381_0.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. Reproducibility test (documents/reproducibility.md): fresh clone of 293dd4a in /sciclone/pscr/aelangovan/repro_test_20261128, README step 4 run literally: 31 GeV/c, N=1000, SIM_DIR /sciclone/pscr/aelangovan/repro_test_20261128/scratch/sim. |

## 713382 — analyze (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713381 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_test_20261128/pion_production_pipeline` @ `293dd4a` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:05.055 (62% CPU efficiency) |
| Peak memory (MaxRSS) | 2 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:25:17 / 2026-11-28T01:25:32 / 2026-11-28T01:25:40 (queue wait 15 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713382.out`, `logs/*_713382.err` |
| Environment / notes | Conda env /sciclone/pscr/aelangovan/repro_test_20261128/env (fresh from envs/environment.lock.yml via PIPELINE_CONDA_ENV; checked). Reproducibility test (documents/reproducibility.md): fresh clone of 293dd4a in /sciclone/pscr/aelangovan/repro_test_20261128, README step 4 run literally: histogram data rows identical to the working copy's N=1000 run; only the ROOT sha256s in chunks_N1000.csv differ (ROOT header timestamps). |

## 713383 — compare (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713382 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_test_20261128/pion_production_pipeline` @ `293dd4a` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:33 (4% of limit) |
| CPU time | 00:28.465 (85% CPU efficiency) |
| Peak memory (MaxRSS) | 5 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:25:17 / 2026-11-28T01:25:40 / 2026-11-28T01:26:13 (queue wait 23 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713383.out`, `logs/*_713383.err` |
| Environment / notes | Conda env /sciclone/pscr/aelangovan/repro_test_20261128/env (fresh from envs/environment.lock.yml via PIPELINE_CONDA_ENV; checked). Reproducibility test (documents/reproducibility.md): fresh clone of 293dd4a in /sciclone/pscr/aelangovan/repro_test_20261128, README step 4 run literally: accuracy_test_N1000.csv and slices_N1000.csv identical to the committed ones apart from date/commit. |

## 713384 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713383 --kill-on-invalid-dep=yes slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_test_20261128/pion_production_pipeline` @ `293dd4a` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:06 (1% of limit) |
| CPU time | 00:03.956 (67% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:25:17 / 2026-11-28T01:26:13 / 2026-11-28T01:26:19 (queue wait 56 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713384.out`, `logs/*_713384.err` |
| Environment / notes | Conda env /sciclone/pscr/aelangovan/repro_test_20261128/env (fresh from envs/environment.lock.yml via PIPELINE_CONDA_ENV; checked). Reproducibility test (documents/reproducibility.md): fresh clone of 293dd4a in /sciclone/pscr/aelangovan/repro_test_20261128, README step 4 run literally: report written to REPORT_DIR=/sciclone/pscr/aelangovan/repro_test_20261128/scratch/report_N1000. |

## 713404 — conda_env (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch -p batch -t 01:00:00 --mem=8G -c 2 -J conda_env -o logs/conda_env_%j.out -e logs/conda_env_%j.err --wrap=module load miniforge3; eval "$(conda shell.bash hook)"; conda env create -f envs/environment.lock.yml -p /sciclone/pscr/aelangovan/repro_github_20261128/env` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_github_20261128/pion_production_pipeline` @ `unknown` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 2 CPU, 8G memory, no GPU, 01:00:00 time limit |
| Wall-clock time | 00:02:31 (4% of limit) |
| CPU time | 00:52.587 (18% CPU efficiency) |
| Peak memory (MaxRSS) | 1.91 GiB (24% of request) |
| Disk read / write (max step) | 1.98 GiB / 1.09 GiB |
| Submitted / started / ended | 2026-11-28T01:35:09 / 2026-11-28T01:35:09 / 2026-11-28T01:37:40 (queue wait 0 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713404.out`, `logs/*_713404.err` |
| Environment / notes | miniforge3 conda (base). README step 2 of the GitHub fresh-clone check: the README's sbatch command with `-p /sciclone/pscr/aelangovan/repro_github_20261128/env` added (no hook; recorded manually). Env built in 2 min 31 s; deleted after the test. |

## 713408 — download (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 slurm/01_download.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_github_20261128/pion_production_pipeline` @ `cee1619` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:02 (0% of limit) |
| CPU time | 00:00.409 (0% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:38:07 / 2026-11-28T01:38:08 / 2026-11-28T01:38:10 (queue wait 1 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713408.out`, `logs/*_713408.err` |
| Environment / notes | No Conda (bash). GitHub fresh-clone check (documents/reproducibility.md): clone of origin/main cee1619 in /sciclone/pscr/aelangovan/repro_github_20261128, README step 4 run as written: both arXiv archives downloaded fresh, checksums OK. |

## 713409 — parse (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713408 --kill-on-invalid-dep=yes slurm/02_parse.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_github_20261128/pion_production_pipeline` @ `cee1619` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:00.835 (20% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:38:07 / 2026-11-28T01:38:10 / 2026-11-28T01:38:15 (queue wait 3 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713409.out`, `logs/*_713409.err` |
| Environment / notes | Conda env /sciclone/pscr/aelangovan/repro_github_20261128/env (fresh from envs/environment.lock.yml via PIPELINE_CONDA_ENV; checked). GitHub fresh-clone check (documents/reproducibility.md): clone of origin/main cee1619 in /sciclone/pscr/aelangovan/repro_github_20261128, README step 4 run as written: data/processed identical to the committed files. |

## 713410_0 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713409 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_github_20261128/pion_production_pipeline` @ `cee1619` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:03.903 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 0 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:38:07 / 2026-11-28T01:38:15 / 2026-11-28T01:38:23 (queue wait 8 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713410_0.out`, `logs/*_713410_0.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. GitHub fresh-clone check (documents/reproducibility.md): clone of origin/main cee1619 in /sciclone/pscr/aelangovan/repro_github_20261128, README step 4 run as written: 31 GeV/c, N=1000. |

## 713410_2 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713409 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_github_20261128/pion_production_pipeline` @ `cee1619` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:03.908 (50% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:38:07 / 2026-11-28T01:38:15 / 2026-11-28T01:38:23 (queue wait 8 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713410_2.out`, `logs/*_713410_2.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. GitHub fresh-clone check (documents/reproducibility.md): clone of origin/main cee1619 in /sciclone/pscr/aelangovan/repro_github_20261128, README step 4 run as written: 158 GeV/c, N=1000. |

## 713410_1 — sim_pC (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713409 --kill-on-invalid-dep=yes --array=0-2 --time=10 --mem=1G slurm/03_simulate.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_github_20261128/pion_production_pipeline` @ `cee1619` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 1G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:07 (1% of limit) |
| CPU time | 00:03.908 (57% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:38:07 / 2026-11-28T01:38:15 / 2026-11-28T01:38:22 (queue wait 8 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713410_1.out`, `logs/*_713410_1.err` |
| Environment / notes | Singularity g4numi_11.4.2.sif. GitHub fresh-clone check (documents/reproducibility.md): clone of origin/main cee1619 in /sciclone/pscr/aelangovan/repro_github_20261128, README step 4 run as written: 120 GeV/c, N=1000. |

## 713411 — analyze (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713410 --kill-on-invalid-dep=yes slurm/04_analyze.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_github_20261128/pion_production_pipeline` @ `cee1619` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:08 (1% of limit) |
| CPU time | 00:05.028 (62% CPU efficiency) |
| Peak memory (MaxRSS) | 2 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:38:07 / 2026-11-28T01:38:23 / 2026-11-28T01:38:31 (queue wait 16 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713411.out`, `logs/*_713411.err` |
| Environment / notes | Conda env /sciclone/pscr/aelangovan/repro_github_20261128/env (fresh from envs/environment.lock.yml via PIPELINE_CONDA_ENV; checked). GitHub fresh-clone check (documents/reproducibility.md): clone of origin/main cee1619 in /sciclone/pscr/aelangovan/repro_github_20261128, README step 4 run as written: histogram data rows identical to the working copy's N=1000 run; only ROOT sha256s in chunks_N1000.csv differ (header timestamps). |

## 713412 — compare (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713411 --kill-on-invalid-dep=yes slurm/05_compare.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_github_20261128/pion_production_pipeline` @ `cee1619` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:15:00 time limit |
| Wall-clock time | 00:00:34 (4% of limit) |
| CPU time | 00:28.773 (85% CPU efficiency) |
| Peak memory (MaxRSS) | 4 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:38:07 / 2026-11-28T01:38:31 / 2026-11-28T01:39:05 (queue wait 24 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713412.out`, `logs/*_713412.err` |
| Environment / notes | Conda env /sciclone/pscr/aelangovan/repro_github_20261128/env (fresh from envs/environment.lock.yml via PIPELINE_CONDA_ENV; checked). GitHub fresh-clone check (documents/reproducibility.md): clone of origin/main cee1619 in /sciclone/pscr/aelangovan/repro_github_20261128, README step 4 run as written: accuracy_test_N1000.csv and slices_N1000.csv identical to the committed ones apart from date/commit. |

## 713413 — report (2026-11-28)

| Field | Value |
| --- | --- |
| Command | `sbatch --parsable --export=ALL,N_PROTONS=1000,N_CHUNKS=1,FORCE=0,FORCE_SIF=0 --dependency=afterok:713412 --kill-on-invalid-dep=yes slurm/06_report.slurm` |
| Working dir / commit | `/sciclone/pscr/aelangovan/repro_github_20261128/pion_production_pipeline` @ `cee1619` |
| Cluster / partition / node(s) | bora / batch / bo03 |
| Node hardware | 20 CPUs, 125.16 GiB RAM, Linux 5.14.0-687.15.1.el9_8.x86_64 |
| Requested | 1 CPU, 2G memory, no GPU, 00:10:00 time limit |
| Wall-clock time | 00:00:05 (1% of limit) |
| CPU time | 00:03.983 (80% CPU efficiency) |
| Peak memory (MaxRSS) | 1 MiB (0% of request) |
| Disk read / write (max step) | 0 MiB / 0 MiB |
| Submitted / started / ended | 2026-11-28T01:38:07 / 2026-11-28T01:39:05 / 2026-11-28T01:39:10 (queue wait 58 s) |
| State / exit code | COMPLETED / 0:0 |
| Logs | `logs/*_713413.out`, `logs/*_713413.err` |
| Environment / notes | Conda env /sciclone/pscr/aelangovan/repro_github_20261128/env (fresh from envs/environment.lock.yml via PIPELINE_CONDA_ENV; checked). GitHub fresh-clone check (documents/reproducibility.md): clone of origin/main cee1619 in /sciclone/pscr/aelangovan/repro_github_20261128, README step 4 run as written: report written to REPORT_DIR=/sciclone/pscr/aelangovan/repro_github_20261128/scratch/report_N1000. |
