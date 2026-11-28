# Codex Agent Guidelines

## Login-node safety

- Never run a command on the login node that is expected to take more than 30 seconds on a single CPU core.
- Before running potentially expensive work, use an appropriate batch, interactive-compute, or scheduler allocation instead of the login node.

## Conda

- Never run `conda init`.
- Conda is provided by the `miniforge3` module. Load that module whenever Conda is needed:

  ```bash
  module load miniforge3
  eval $(conda shell.bash hook)
  ```

- Use `eval $(conda shell.bash hook)` to enable Conda for the current shell; do not modify the user's shell startup files (including `.bashrc`).
- Every SLURM script (or `srun`/`--wrap` command) that runs Python must load `miniforge3`, activate `pion-pipeline` explicitly (the stage scripts use `PIPELINE_CONDA_ENV` from `config/pipeline.env`, default `pion-pipeline`), and check that `which python` points into that environment before running anything, failing otherwise:

  ```bash
  module load miniforge3
  eval $(conda shell.bash hook)
  conda activate pion-pipeline
  [[ "$(which python)" == "${CONDA_PREFIX}"/bin/python ]] || { echo "ERROR: wrong python: $(which python)" >&2; exit 1; }
  ```

  Jobs inherit the submitting shell's environment (`sbatch`/`srun` default to `--export=ALL`), so a plain `python3` can silently resolve to whatever environment was active at submission (jobs 622218 and 622311 inherited `VIRTUAL_ENV=~/.conda/envs/flye-env`).

## Prompt and action log

- Maintain `prompt_action_log.md`.
- Add an entry whenever the user makes a request and whenever the agent makes a change. If a request results in several changes, record both the request and a concise summary of the completed changes.
- Every entry must include the date, the model version, and a brief description of the prompt or action. Use the most specific model identifier available; if only the model family is known, record that fact rather than guessing a more specific version.
- Do not place secrets, credentials, or sensitive data in the log.

## Failed checks

- If any check the user asked for fails (or cannot be completed), report it with the evidence and wait for the user's go-ahead before committing or pushing, even if the request also asked for a commit or push. This applies even when the failure looks harmless or expected.

## README maintenance

- Update `README.md` automatically when a change affects installation, environment setup, dependencies, configuration, commands, workflows, outputs, or user-visible behavior.
- Keep README changes focused and accurate. Do not make unrelated documentation edits when no README update is warranted.

## HPC job benchmarks

- Update `documents/benchmarks.md` every time a job is run on an HPC system (batch, array, or interactive allocation), including failed or cancelled jobs.
- Recording is automatic for job scripts that source `slurm/lib/benchmark_hook.sh`: it queues a small dependent job that runs `scripts/record_benchmark.sh <jobid>` after the job ends. Every new script in `slurm/` must source this hook right after `cd "${SLURM_SUBMIT_DIR}"`.
- For jobs run without the hook (interactive allocations, ad-hoc `sbatch`), run `scripts/record_benchmark.sh <jobid>` yourself after the job ends.
- After any job, complete its "Environment / notes" row by hand; the recorder cannot fill it in.
- Record the details after the job finishes, using scheduler accounting (for example `sacct -j <jobid> --format=JobID,JobName,Partition,NodeList,AllocCPUS,ReqMem,MaxRSS,Elapsed,TotalCPU,State,ExitCode`) rather than estimates.
- Each entry must include:
  - Date, job ID, job name, and the script or command that was run.
  - Cluster, partition, and node(s) used.
  - Requested resources: CPUs, memory, GPUs (if any), and time limit.
  - Actual usage: wall-clock time, CPU time, and peak memory (`MaxRSS`).
  - Software environment: container image or Conda environment, and key module versions.
  - Input size or dataset processed, final state and exit code, and any notes (bottlenecks, failures, or recommended resource changes for future runs).
