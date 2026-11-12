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
