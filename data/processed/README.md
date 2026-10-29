# Processed pion-production tables

Generate these CSVs with:

```bash
python3 scripts/02_parse_data.py
```

All four files share the same header. `value` has units in `value_unit`; absolute
uncertainties use their corresponding `*_uncertainty_unit` column. NA49 reports
only a relative statistical uncertainty (`stat_uncertainty_percent`), while NA61
reports absolute statistical and systematic uncertainties. Blank kinematic or
uncertainty fields are not applicable to that source.

| File | Source | Observable |
| --- | --- | --- |
| `na49_158gev_pi_plus.csv`, `na49_158gev_pi_minus.csv` | NA49, 158 GeV/c | Invariant cross section vs. `xF` and `pT_GeV_c` in mb/(GeV^2/c^3) |
| `na61_31gev_pi_plus.csv`, `na61_31gev_pi_minus.csv` | NA61/SHINE, 31 GeV/c | dσ/dp in laboratory momentum/angle bins, mb/(GeV/c) |
