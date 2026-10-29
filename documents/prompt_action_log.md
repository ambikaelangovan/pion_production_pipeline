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
