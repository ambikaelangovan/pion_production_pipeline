# Pion Production in p+C

## Question

How does pion production in proton--carbon (p+C) interactions change as the proton beam momentum increases from 31 to 120 to 158 GeV/c?

## Workflow

The analysis proceeds through the following pipeline:

```text
download data -> build environment -> simulate (SLURM array) -> analyze -> compare -> report
```

| Step | Inputs | Outputs |
| --- | --- | --- |
| Download data | Beam momenta (31, 120, and 158 GeV/c); dataset/source definitions | Raw experimental data and associated metadata in `data/` |
| Build environment | Environment specification and required simulation/analysis dependencies | Reproducible runtime environment, recorded under `envs/` |
| Simulate (SLURM array) | Built environment; physics configuration; beam momentum; array job configuration | Per-job simulation outputs and scheduler logs in `results/` and `logs/` |
| Analyze | Raw data and simulation outputs; analysis configuration | Processed observables, plots, and analysis products in `results/` |
| Compare | Experimental observables and simulated observables for all three momenta | Momentum-dependent comparisons, including agreement and differences between data and simulation |
| Report | Comparison figures, derived results, and analysis notes | A documented conclusion addressing the change in pion production from 31 to 120 to 158 GeV/c |

## Directory roles

- `data/`: downloaded experimental data and metadata.
- `envs/`: environment specifications.
- `scripts/`: download, simulation, analysis, and reporting commands.
- `slurm/`: SLURM array-job submissions and configuration.
- `logs/`: scheduler and workflow logs.
- `results/`: simulation, analysis, comparison, and report products.

## Download experimental data

Bootstrap checksums only after independently reviewing the first downloads:

```bash
scripts/download_data.sh --record
```

Later runs verify every SHA-256 before extracting. Add `--force` to fetch the
sources again. The tab-separated `config/data_sources.tsv` has exactly five
columns per dataset; supported archive types are `tar.gz`, `gz`, and `none`.
Each run writes a timestamped log under `logs/`.

The first successful run creates `data/raw/checksums.sha256` from the configured
archive files. Commit that manifest. Every later run invokes
`sha256sum -c data/raw/checksums.sha256` and stops before extraction if a digest
or expected manifest entry differs.

## Parse publication tables

Generate normalized experimental CSVs after downloading the raw sources:

```bash
python3 scripts/02_parse_data.py
```

The command writes four CSVs to `data/processed/`; their shared schema and units
are documented in `data/processed/README.md`.
