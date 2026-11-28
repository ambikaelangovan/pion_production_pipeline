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
