# Performance: simulate-stage scaling and job benchmarks

Detail moved from the README. The per-job records are in `documents/benchmarks.md`.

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

Chunking is implemented with `N_CHUNKS` (`documents/running_stages.md`, "Chunking").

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
each `${SIM_DIR}/*.runinfo.txt`. This is the job cgroup's `memory.peak`: the whole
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
