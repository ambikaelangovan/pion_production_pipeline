# Pion production in p+C at 31, 120 and 158 GeV/c: report

Run `N100000000_c4`: 1e+08 beam protons per momentum in 4 chunk(s), Geant4 11.4.2 FTFP_BERT (g4na49), 0.7 cm carbon target. Git `888be28`, 2026-11-28. Written by `scripts/06_report.py` from `results/hist/summary_N100000000_c4.csv`, `results/hist/xf_N100000000_c4.csv`, `results/benchmarks/accuracy_test_N100000000_c4.csv` and `data/processed/na49_158gev_{integrated,multiplicity}.csv`.

**Question:** how does pion production in p+C change as the beam momentum rises from 31 to 120 to 158 GeV/c? The answer below is the simulation's; data exist only at 158 GeV/c (NA49, x_F-integrated quantities) and 31 GeV/c (NA61/SHINE, (p, θ) spectra only, compared in stage 05).

## Numbers

Per production interaction. Geant4 errors are statistical; NA49 quotes no uncertainty on its multiplicities. NA49's ⟨p_T⟩ over −0.05 ≤ x_F ≤ 0.5 is the dn/dx_F-weighted trapezoid integral of its Table 6, and the Geant4 value in that column uses the same rule on the same 20 x_F points.

| | 31 GeV/c | 120 GeV/c | 158 GeV/c | NA49 158 GeV/c |
| --- | --- | --- | --- | --- |
| √s per nucleon pair [GeV] | 7.74 | 15.06 | 17.27 | 17.27 |
| production interactions N_prod | 1384704 | 1415701 | 1420679 | |
| ⟨n_π⁺⟩, all x_F | 2.9655 ± 0.0013 | 4.5176 ± 0.0019 | 4.8364 ± 0.0020 | |
| ⟨n_π⁺⟩, −0.1 ≤ x_F < 0.5 | 2.3508 ± 0.0012 | 3.7945 ± 0.0017 | 4.1026 ± 0.0018 | 3.279 |
| ⟨n_π⁻⟩, all x_F | 2.5441 ± 0.0013 | 4.1018 ± 0.0019 | 4.4244 ± 0.0020 | |
| ⟨n_π⁻⟩, −0.1 ≤ x_F < 0.5 | 2.0217 ± 0.0012 | 3.4565 ± 0.0017 | 3.7667 ± 0.0018 | 2.909 |
| ⟨p_T⟩ π⁺ [GeV/c], all x_F | 0.2854 ± 0.0001 | 0.3090 ± 0.0001 | 0.3116 ± 0.0001 | |
| ⟨p_T⟩ π⁺ [GeV/c], −0.05 ≤ x_F ≤ 0.5 | 0.2678 | 0.2885 | 0.2913 | 0.3197 |
| ⟨p_T⟩ π⁻ [GeV/c], all x_F | 0.2905 ± 0.0001 | 0.3120 ± 0.0001 | 0.3142 ± 0.0001 | |
| ⟨p_T⟩ π⁻ [GeV/c], −0.05 ≤ x_F ≤ 0.5 | 0.2723 | 0.2918 | 0.2944 | 0.3145 |
| π⁻/π⁺ total | 0.8579 | 0.9079 | 0.9148 | 0.8872 (−0.1..0.5) |

Geant4 / NA49 at 158 GeV/c for −0.1 ≤ x_F < 0.5: π⁺ 1.251, π⁻ 1.295. Over all x_F (not what NA49 quotes): π⁺ 1.475, π⁻ 1.521.

## Figures

**Figure 1. Pion multiplicity vs beam momentum** (`multiplicity_vs_momentum.png`). Pions per production interaction from 31 to 120 to 158 GeV/c: π⁺ 2.97 → 4.52 → 4.84 (rises), π⁻ 2.54 → 4.10 → 4.42 (rises). Inside NA49's range −0.1 ≤ x_F < 0.5 Geant4 gives 4.10 π⁺ and 3.77 π⁻ at 158 GeV/c; NA49 measures 3.279 and 2.909 (1.25× and 1.29×).

![Pion multiplicity vs beam momentum](multiplicity_vs_momentum.png)

**Figure 2. Mean p_T vs beam momentum** (`mean_pt_vs_momentum.png`). The pions' mean transverse momentum over all x_F rises from 0.285 to 0.312 GeV/c for π⁺ (+9%) and from 0.291 to 0.314 GeV/c for π⁻ (+8%) between 31 and 158 GeV/c. In NA49's range Geant4 gives 0.291 (π⁺) and 0.294 (π⁻) GeV/c at 158 GeV/c; NA49 measures 0.320 and 0.315.

![Mean p_T vs beam momentum](mean_pt_vs_momentum.png)

**Figure 3. dn/dx_F, π⁺** (`dndxf_pi_plus.png`). How the π⁺ are spread in x_F, the fraction of the c.m. momentum they carry along the beam: the central peak (|x_F| < 0.01) rises from 15.3 to 32.4 to 37.4 per unit x_F. At 158 GeV/c Geant4 gives 38.3 at x_F = 0 and 0.48 at x_F = 0.3; NA49 measures 28.1 and 0.60.

![dn/dx_F, π⁺](dndxf_pi_plus.png)

**Figure 4. dn/dx_F, π⁻** (`dndxf_pi_minus.png`). How the π⁻ are spread in x_F, the fraction of the c.m. momentum they carry along the beam: the central peak (|x_F| < 0.01) rises from 13.4 to 30.0 to 34.8 per unit x_F. At 158 GeV/c Geant4 gives 35.7 at x_F = 0 and 0.39 at x_F = 0.3; NA49 measures 27.4 and 0.32.

![dn/dx_F, π⁻](dndxf_pi_minus.png)

**Figure 5. π⁻/π⁺ vs x_F** (`ratio_vs_xf.png`). π⁻ per π⁺: over all x_F Geant4 gives 0.86 → 0.91 → 0.91 at 31, 120, 158 GeV/c; near x_F = 0 0.88 → 0.92 → 0.93 and at 0.3 ≤ x_F < 0.4 0.67 → 0.82 → 0.83. NA49 at 158 GeV/c falls from 0.97 at x_F = 0 to 0.53 at 0.3 and 0.31 at 0.5.

![π⁻/π⁺ vs x_F](ratio_vs_xf.png)

## Agreement with data (stage 05)

Inside the experiments' bins, from `accuracy_test_N100000000_c4.csv`. χ² includes the 2.5% normalisation as one correlated nuisance; integrated ratio = Σ sim / Σ data over all placed bins.

| Dataset | Integrated sim/data | χ²/ndf | normalisation pull |
| --- | --- | --- | --- |
| NA49 158 GeV/c π⁺ | 1.097 ± 0.003 | 4657/264 = 17.6 | -7.0 |
| NA49 158 GeV/c π⁻ | 1.236 ± 0.004 | 1914/264 = 7.3 | -9.1 |
| NA61 31 GeV/c π⁺ | 1.361 ± 0.010 | 4085/283 = 14.4 | -15.1 |
| NA61 31 GeV/c π⁻ | 1.499 ± 0.008 | 3278/332 = 9.9 | -13.2 |

## Open issue

Earlier notes compared the simulation's total multiplicity at 158 GeV/c (4.84 π⁺, 4.42 π⁻ per production interaction) with NA49's 3.279 and 2.909, a ratio of 1.47 and 1.52. NA49 quotes those numbers for −0.1 < x_F < 0.5 only (pcpaper.tex Sect. 9), so that comparison mixed two ranges. Of the 1.56 extra π⁺ (1.52 π⁻) per interaction, 0.73 (0.65) lie at x_F < −0.1 and 0.005 (0.004) at x_F ≥ 0.5, both outside what NA49 integrates, and 0.82 (0.86) inside it. Compared over the same range, Geant4 FTFP_BERT is 1.25× (π⁺) and 1.29× (π⁻) NA49 at 158 GeV/c.

That in-range excess is the open issue. It is larger than the stage-05 integrated ratios in the table above (1.10, 1.24), which integrate F = ∫ f dp_T² and so weight each pion by its c.m. energy, giving forward pions more weight. Its shape, Geant4 / NA49 for dn/dx_F at 158 GeV/c: π⁺ 1.36 at x_F = 0, 0.89 at x_F = 0.2, 0.65 at x_F = 0.4; π⁻ 1.31 at x_F = 0, 1.27 at x_F = 0.2, 1.32 at x_F = 0.4. π⁻/π⁺ at 0.3 ≤ x_F < 0.4: Geant4 0.83, NA49 0.53 (x_F = 0.3) and 0.42 (x_F = 0.4). Whether this is genuine FTFP_BERT behaviour in Geant4 11.4.2 or comes from how g4na49 selects the stored secondaries is not established and is left as future work. The trends with beam momentum above are the model's prediction and should not be read as measurements.
