# Prompt / Action Log

| Date | Model version | Type | Details |
| --- | --- | --- | --- |
| 2026-10-28 | GPT-5 (Codex) | Prompt | Requested repository-wide Codex guidelines: login-node limits, safe Conda activation, prompt/action logging with model versions, and automatic README maintenance where appropriate. |
| 2026-10-28 | GPT-5 (Codex) | Action | Created `AGENTS.md` with the requested agent guidelines and initialized this log. |
| 2026-10-28 | GPT-5 (Codex) | Prompt | Requested `documents/README.md` covering the p+C pion-production question, the download-to-report workflow, and inputs and outputs for each step. |
| 2026-10-28 | GPT-5 (Codex) | Action | Created `documents/README.md` with the requested question, workflow, per-step input/output table, and directory roles. |
| 2026-10-28 | GPT-5 (Codex) | Prompt | Requested hardening of the data downloader: explicit checksum recording, archive validation and gzip handling, force/re-extract support, logging, retries, and manifest validation. |
| 2026-10-28 | GPT-5 (Codex) | Action | Updated the downloader with those integrity, extraction, logging, and manifest safeguards; documented the revised commands. |
| 2026-10-28 | GPT-5 (Codex) | Prompt | Requested downloading of the two configured NA49 and NA61/SHINE datasets. |
| 2026-10-28 | GPT-5 (Codex) | Action | Downloaded, archive-validated, SHA-256 recorded, extracted, and subsequently checksum-verified both configured arXiv source bundles. |
| 2026-10-28 | GPT-5 (Codex) | Prompt | Requested a committed first-download SHA-256 manifest and `sha256sum -c` verification on later runs. |
| 2026-10-28 | GPT-5 (Codex) | Action | Updated the downloader to create and verify repository-relative archive checksums with `sha256sum -c`. |
| 2026-10-28 | GPT-5 (Codex) | Action | Regenerated `data/raw/checksums.sha256` with repository-relative archive paths, verified it with `sha256sum -c`, and committed that checksum manifest as `3948c2a`. |
| 2026-10-28 | GPT-5 (Codex) | Prompt | Requested a parser to turn raw NA49 and NA61/SHINE tables into clean, consistently named CSV data. |
| 2026-10-28 | GPT-5 (Codex) | Action | Added `scripts/02_parse_data.py`, generated four normalized pion-spectrum CSVs, and documented their shared schema and units. |
| 2026-10-29 | claude-opus-5-5 (Claude Code) | Prompt | Asked the agent to read `documents/AGENTS.md` for hard instructions before doing anything else. |
| 2026-10-29 | claude-opus-5-5 (Claude Code) | Prompt | Requested a new AGENTS.md rule: update `documents/benchmarks.md` after every HPC job with runtime, memory, and system requirements. |
| 2026-10-29 | claude-opus-5-5 (Claude Code) | Action | Added the "HPC job benchmarks" section to `documents/AGENTS.md` listing the required fields for each entry and the `sacct` command to collect them. |
| 2026-10-29 | claude-opus-5-5 (Claude Code) | Prompt | Requested a `documents/benchmarks.md` entry for job 573923 and automatic benchmark updates for every future job. |
| 2026-10-29 | claude-opus-5-5 (Claude Code) | Action | Added `scripts/record_benchmark.sh` (sacct-based entry writer) and `slurm/lib/benchmark_hook.sh` (queues an `afterany` recorder job); sourced the hook in `slurm/00_build_sif.slurm`; recorded job 573923 and hook test job 573955; updated AGENTS.md and README. |
| 2026-10-29 | not recorded (logged retroactively by claude-opus-5-5) | Action | Built `g4numi_11.4.2.sif` from the `g4numi-11.4.2.tar` docker archive with `slurm/00_build_sif.slurm` (job 573923), added `config/pipeline.env`, `scripts/00_container_info.sh`, `documents/container.md` and `documents/container_versions.txt`; committed as `6b6dde5`. |
| 2026-10-29 | not recorded (logged retroactively by claude-opus-5-5) | Action | Created the `pion-pipeline` Conda environment from `envs/environment.yml` and exported the pinned package set to `envs/environment.lock.yml`. |
| 2026-10-29 | claude-opus-5-5 (Claude Code) | Prompt | Asked the agent to check that the environment, version lock, container documentation and SIF build were done correctly. |
| 2026-10-29 | claude-opus-5-5 (Claude Code) | Action | Verified SIF and tarball SHA-256s, lock file against the live environment, package imports, and the `g4na49` path in the image; reported seven issues and made no changes. |
| 2026-10-29 | claude-opus-5-5 (Claude Code) | Prompt | Requested fixes for those issues, README additions, a commit of all work so far, and that `documents/benchmarks.md` hold only HPC job data. |
| 2026-10-29 | claude-opus-5-5 (Claude Code) | Action | `scripts/00_container_info.sh` now records both the host and the build Singularity versions; regenerated `documents/container_versions.txt` on a compute node (job 574003), fixing the placeholder `g4na49` path; filled the build-time placeholder and Singularity versions in `documents/container.md`; added environment and container sections to README (restoring the data sections dropped in `6b6dde5`); recorded job 574003 in `documents/benchmarks.md` and confirmed every entry there is a Slurm job on bora. |
| 2026-11-11 | claude-opus-5-5 (Claude Code) | Prompt | Requested renaming `scripts/download_data.sh` to `scripts/01_download_data.sh` and updating every reference to it. |
| 2026-11-11 | claude-opus-5-5 (Claude Code) | Action | Renamed the script with `git mv`; updated references in README, `data/raw/SOURCES.md`, the script's own usage text and generated SOURCES header, and the error message in `scripts/02_parse_data.py`. Earlier log rows keep the old name. |
| 2026-11-11 | claude-opus-5-5 (Claude Code) | Prompt | Approved untracking the files covered by `.gitignore`; requested a check that nothing still refers to `scripts/download_data.sh`, five logical commits (no push), then compute-node `srun` checks of the ROOT trees and of whether `g4na49 -x` controls the random seed. |
| 2026-11-11 | claude-opus-5-5 (Claude Code) | Action | Ran `git rm -r --cached` on the two raw archives, `data/raw/extracted/` and three old download logs (76 files; still on disk). No tracked file is still ignored, and only earlier log rows mention `scripts/download_data.sh`. |
