# Analysis plan (stage 04: analyze)

How `scripts/04_analyze.py` turns the g4na49 output (`documents/sim_output.md`) into the
observables published by NA49 (158 GeV/c) and NA61/SHINE (31 GeV/c), plus both forms at
120 GeV/c, where there is no data. Paper line numbers refer to
`data/raw/extracted/na49_pc_158gev/pcpaper.tex` ("NA49") and
`data/raw/extracted/na61shine_pc_31gev/submit.tex` ("NA61").

Decisions taken on 2026-11-12 (see `documents/prompt_action_log.md`):
1. Simulate at the nominal beam **momenta** (done, job 625462; `sim_output.md`, "Beam energy").
2. Normalise **both** papers to hadron-producing ("production") interactions (section 5).
3. NA49 bin edges come from `bin_scheme.eps` under a standing rule (section 4): table bins
   that share a rectangle are excluded; overlapping rectangles are kept as drawn, with their
   errors noted as correlated; any other kind of problem stops the script.

## 1. Inputs and event selection

- One file per momentum, `${SIM_DIR}/p{31,120,158}GeV_C_N<N>.root`, or with `N_CHUNKS`=k the k files `p<p>GeV_C_N<N>_c<i>of<k>.root` per momentum (merged by summing raw counts; `SIM_DIR` is on scratch, `config/pipeline.env`). The beam momentum is
  recovered from `setup.energy` (kinetic energy T) as p_beam = sqrt(T² + 2 T m_p). The script
  stops if p_beam differs from the momentum in the file name by more than 1 MeV/c, which
  catches files from before the momentum fix.
- N_beam = `setup.nof_events`.
- **Interactions (N_int):** `hAinfo` entries whose secondaries were all produced inside the
  target, i.e. every non-`ff` secondary has |z| ≤ 3.5 mm. The `ff` products of π⁰/η decays are
  displaced slightly and are not used for this.
- **Production interactions (N_prod), NA61's definition.** NA61: "The production processes are
  defined as those in which new hadrons are produced. The inelastic processes include in
  addition interactions which result only in disintegration of the target nucleus
  (quasi-elastic interactions)" (NA61:994-999). It also says σ_inel "includes interactions
  with production of new hadrons (production processes) and quasi--elastic interactions which
  lead only to break up of the carbon nucleus" (NA61:1001-1006). Rule applied to each interaction:

  > An interaction is **production** if at least one recorded secondary is a hadron other
  > than a proton (pdg = +2212), a neutron (pdg = +2112) or a nucleus (pdg ≥ 1000000000), **or**
  > any secondary has `ff = true` (a π⁰, η, η′ or Σ⁰ was produced and decayed). Photons
  > (22) and leptons (|pdg| 11–18) are not hadrons. Antiprotons (−2212), antineutrons (−2112)
  > and antinuclei count as new hadrons. Every other interaction is **quasi-elastic**: only
  > nucleons and nuclear fragments of the original p + ¹²C system (and photons) come out.

  The script reports, per energy, the quasi-elastic fraction f_QE = 1 − N_prod/N_int with a
  binomial error. It compares f_QE with NA61's (257.2 − 229.3)/257.2 = 10.8% at 31 GeV/c
  (NA61:1501, 1509; the 27.9 mb is a Glauber-model value, NA61:1041-1044). At N = 1000 there are
  only ~15 interactions per file, so this comparison is not yet meaningful.
- **Pions:** `pdg == 211` (π⁺) and `pdg == -211` (π⁻) in production interactions, all `ff` values
  ("Which secondaries are recorded" in `sim_output.md` explains why both experiments'
  definitions include them). A pion always makes its interaction a production one.
- Four-momenta are converted from MeV to GeV on reading. The stored `xf` branch is not used.

### Known limitation: g4na49 drops events with ≥ 150 secondaries

`src/NA49EventAction.cc:80` writes an event only if it has fewer than 150 stored secondaries.
Larger events are lost from both N_int and the pion counts, and the file does not say how many
there were. The largest `npart` seen in the current N=1000 sample is **53** (158 GeV/c; 42 at
31 and 120 GeV/c; job 625474), far below the cut. The script reports the maximum `npart` and the
number of events with `npart` ≥ 140 for every file, so the loss can be judged at higher
statistics.

## 2. Kinematics

Constants: m_p = 0.938272013 GeV, G4Proton's PDG mass in the image (job 625461), also used by
`slurm/03_simulate.slurm`. E is the stored total energy, so the pion mass is implicit.

### x_F and p_T in the nucleon–nucleon CM frame (158 and 120 GeV/c)

NA49 defines "the longitudinal scaling variable x_F = 2p_L/√s ... in the nucleon-nucleon cms"
(NA49:275-276). The paper does not state the nucleon mass. We use the proton mass, i.e. the p+p
value for a nucleon at rest. That gives the usual √s = 17.27 GeV at 158 GeV/c; the average
nucleon mass would change √s by 0.03%.

```
E_beam = sqrt(p_beam² + m_p²)
s      = 2 m_p² + 2 m_p E_beam          (√s = 17.270 GeV at 158, 15.065 GeV at 120 GeV/c)
β_cm   = p_beam / (E_beam + m_p),   γ_cm = (E_beam + m_p) / √s
p_L*   = γ_cm (p_z − β_cm E),       E* = γ_cm (E − β_cm p_z)
x_F    = 2 p_L* / √s
p_T    = sqrt(p_x² + p_y²)
```

### Lab p and θ (31 and 120 GeV/c)

```
p = |p|,   θ = atan2(p_T, p_z)   in mrad
```

## 3. Observables and how the simulation reproduces them

Each observable is computed with two normalisations:

- **Paper normalisation** (column `value`): σ_norm / N_prod × (bin content) / (bin size). σ_norm is
  the paper's cross section from section 5. At 120 GeV/c, where there is no paper, σ_norm = 1
  and N_ev = N_prod, giving a multiplicity per production interaction.
- **Absolute cross-check** (column `value_absolute`): 1 / (N_beam · n · L) × (bin content) /
  (bin size). Here n = ρ N_A / A = 1.78 g/cm³ × N_A / 12.01 g/mol = 8.925 × 10²² cm⁻³
  (`include/NA49Targets.hh`) and L = 0.7 cm (`src/NA49DetectorConstruction.cc:64`). This is the
  thin-target formula, and beam attenuation (~0.7%) is not corrected. The ratio
  `value_absolute / value` is the same for every bin of a file: σ_G4,prod / σ_norm, where
  σ_G4,prod = N_prod / (N_beam n L) is the production cross section Geant4 realised. The script
  reports this ratio per energy.

### NA49: invariant cross section f(x_F, p_T) = E d³σ/dp³ [mb/(GeV²/c³)]

NA49 measures f_meas = E · (σ_trig / N_ev) · Δn / Δp³ (NA49:636-641). It then corrects the bin
average to the **bin-centre value**: "The correction for finite bin width follows the scheme
developed in [the p+p paper] determining the deviation of the real cross section at the bin
center from the measured one (averaged over the bin) using the local second derivative of the
particle density distribution" (NA49:836-840). `bincor.eps` (Fig. 14, "binning corr. [%]") shows
the size: "typically ... below the ±2% limit, except for x_F ≥ 0.4 and p_T ≥ 1.2 GeV/c"
(NA49:848-849). So the published values are bin-centre values.

The simulation evaluates E d³σ/dp³ in the CM frame (it is Lorentz invariant). For a bin
x_F ∈ [a, b), p_T ∈ [c, d):

```
Δp³ = π (d² − c²) · (√s/2)(b − a)
f   = (σ_norm / N_prod) · Σ_i E*_i / Δp³,     δf = (σ_norm / N_prod) · sqrt(Σ_i E*_i²) / Δp³
```

Weighting each pion by its own E* gives the **bin average** of f. The bin-centre correction is
not applied to the simulation. That is a known difference of up to a few percent in the
high-x_F and high-p_T bins, small next to the current MC statistics.

### NA61: dσ/dp in (p, θ) bins [mb/(GeV/c)]

NA61 tabulates dσ^π/dp for bins p_low ≤ p < p_up, θ_low ≤ θ < θ_up (NA61:1997-2001), from
dσ/dp = σ_trig/(1−ε) · (Δn^I/(N^I Δp) − ...) (NA61:1374-1376). This is **dσ/dp integrated over θ
within each θ bin, not d²σ/dp dθ**: the formula divides by Δp only, so the simulation does not
divide by Δθ.

```
dσ/dp = (σ_norm / N_prod) · n_bin / (p_up − p_low),     δ = (σ_norm / N_prod) · sqrt(n_bin) / (p_up − p_low)
```

## 4. Bin edges

- **NA61:** from `theta_low_mrad, theta_high_mrad, p_low_GeV_c, p_high_GeV_c` in
  `data/processed/na61_31gev_pi_{plus,minus}.csv`, separately for each charge (283 π⁺ and 332 π⁻
  bins; 10 θ bins from 0 to 420 mrad).
- **NA49:** the CSVs only have bin centres, and the text has no numeric edges. The bins are drawn
  only in Fig. 6, `bin_scheme.eps` (NA49:524-529), "with 270 bins per charge" (NA49:537). The text
  says only that they are larger than the p+p reference bins (Δx_F = 0.02, Δp_T = 0.1 GeV/c;
  NA49:844-848), and limited to p_T ≤ 1.8 GeV/c and x_F ≤ 0.5 (NA49:542). Both charges have the
  same 270 centres. `04_analyze.py`:
  1. Reads every filled rectangle (`x y m w X h Y -w X -h Y f`) from the EPS (ROOT 5.08 vector
     output). It calibrates the axes from the tick marks (x_F −0.1 … 0.7 at the bottom, p_T
     0 … 2 GeV/c at the left) and snaps the edges to the plotting resolution, x_F to 0.0025 and
     p_T to 0.025 GeV/c. It stops if any raw edge is further than half a grid step from the grid.
  2. Requires exactly 270 rectangles. The 3 rectangles at x_F 0.525–0.575, p_T 1.55–1.85 GeV/c
     are the legend swatches beside the "1-3 %", "3-10 %" and "> 10 %" labels, outside the
     x_F ≤ 0.5 data region. They must be the only rectangles with no table centre in them.
  3. Requires every one of the 270 table centres to fall inside exactly one rectangle (half-open,
     [low, high)), and every centre not excluded under rule (i) to lie at its rectangle's middle
     (within 10% of the bin width).
  4. Applies the **standing rule** (decided 2026-11-12):
     (i) if a rectangle holds more than one table centre, those bins are **excluded**;
     (ii) if rectangles overlap, they are **kept as drawn**: each simulated value is still the
     average over its own rectangle, but neighbours share the pions in the overlap, so their
     statistical errors are correlated.
     Anything else stops the script with an error: a centre outside every rectangle or inside
     more than one, a centre away from its rectangle's middle, a rectangle count other than 270,
     or unused rectangles other than the 3 legend swatches.
     The script lists every case by name in its log and in the header of the edges file.
  5. Writes `results/hist/na49_158gev_bin_edges.csv`: one row per table centre, with `status`
     (`ok`, `ok_overlapping`, `excluded_shared_box`) and `overlaps_with`.

  **Excluded bins (6 per charge).** At x_F = 0.25, 0.3 and 0.4 the figure draws a single
  rectangle covering p_T 0.05–0.15 GeV/c. The table (NA49:1060-1062) lists separate values at
  p_T = 0.05 **and** 0.1 GeV/c for these columns, so both centres fall in one rectangle and
  neither has unique edges. Leaving them out invents no edges:

  | x_F | p_T [GeV/c] | Shared rectangle |
  | --- | --- | --- |
  | 0.25 | 0.05 | x_F 0.225–0.275, p_T 0.05–0.15 |
  | 0.25 | 0.10 | x_F 0.225–0.275, p_T 0.05–0.15 |
  | 0.3 | 0.05 | x_F 0.275–0.325, p_T 0.05–0.15 |
  | 0.3 | 0.10 | x_F 0.275–0.325, p_T 0.05–0.15 |
  | 0.4 | 0.05 | x_F 0.35–0.45, p_T 0.05–0.15 |
  | 0.4 | 0.10 | x_F 0.35–0.45, p_T 0.05–0.15 |

  This leaves 264 compared bins per charge. Possible Week 11 sensitivity check (option (b) of
  the 2026-11-12 discussion): give these six bins
  the low-p_T edges of the x_F = 0.2 column (p_T 0.025–0.075 and 0.075–0.125 GeV/c) and see
  whether the comparison changes.

  **Overlapping bins, kept as drawn (rule ii; 6 per charge).** In three p_T rows the x_F = 0.125
  rectangle (x_F 0.1125–0.1375) and the x_F = 0.15 rectangle (x_F 0.13–0.17) overlap by
  Δx_F = 0.0075. That is 17 PostScript units against a drawing resolution of ~1 unit, so the
  overlap is in the figure, not a rounding effect. Each centre is at its own rectangle's middle:

  | Bins | p_T rectangle [GeV/c] | Overlap |
  | --- | --- | --- |
  | (0.125, 0.4) and (0.15, 0.4) | 0.35–0.45 | x_F 0.13–0.1375 |
  | (0.125, 0.5) and (0.15, 0.5) | 0.45–0.55 | x_F 0.13–0.1375 |
  | (0.125, 0.6) and (0.15, 0.6) | 0.55–0.65 | x_F 0.13–0.1375 |

  Pions in the overlap are counted in both bins of a pair, so the two simulated values are
  positively correlated. **The Week 11 χ² must include this covariance** (cov = σ_norm² ·
  Σ_overlap E*² / (Δp³_1 Δp³_2) for each pair), or drop one bin of each pair.

## 5. Normalisation

Quoted from the LaTeX sources:

| | NA49, 158 GeV/c | NA61, 31 GeV/c |
| --- | --- | --- |
| Raw normalisation | σ_trig = 210.1 mb (NA49:423); f_meas uses σ_trig/N_ev (NA49:636-641) | σ_trig = 298.1 ± 1.9 ± 7.3 mb (NA49-style procedure, NA61:967-969; value at NA61:987-988 and 1382) used in dσ/dp (NA61:1374-1376) |
| Cross section the results are referred to | "The resulting measured value of the inelastic p+C cross section is 226.3~mb with an estimated systematic error of 2.5\%" (NA49:439-440; table NA49:427). Trigger losses (9% ± 2%, NA49:411-412) are corrected; integrated yields use π/σ_inel (NA49:1415-1418) | "σ_prod = 229.3 ± 1.9 ± 9.0 mb" (NA61:1509); σ_inel = 257.2 ± 1.9 ± 8.9 mb (NA61:1501); dn/dp = (1/σ_prod) dσ/dp (NA61:1407-1410). Model comparisons are normalised "to the mean π± multiplicity in all production interactions" because of "the different treatment of quasi-elastic interactions in models" (NA61:1621-1627) |
| MC normalisation used | σ_norm = 226.3 mb, N_ev = N_prod | σ_norm = 229.3 mb, N_ev = N_prod |
| Normalisation uncertainty | 2.5% (NA49:440) | 2.5% for dσ/dp, 2.3% for dn/dp (NA61:1477-1480) |

**What NA49's "inelastic" includes.** pcpaper.tex never mentions quasi-elastic interactions
(no occurrence of "quasi"). The only related statements are:
- Table 1 subtracts a "contribution from $\sigma_{\textrm{el}}$ & -3.3 mb" (NA49:426).
- The spread of earlier transmission measurements "is partially attributable to the definition
  of the elastic component and to the corresponding uncertainty in the slopes of the
  $t$-distributions used" (NA49:455-459).
- The 225.8 mb literature value is a compilation (Bellettini, Carroll, Bobchenko, Denisov,
  Ashmore; NA49:442, 1750-1754).

Reason for normalising NA49 to production interactions as well: σ_inel for p+C barely changes
between 31 and 158 GeV/c. NA49's 226.3 mb therefore matches NA61's σ_prod (229.3 mb), not its
σ_inel (257.2 mb), so NA49's value must exclude quasi-elastic interactions in NA61's sense.
NA61 itself notes that some earlier p+C values agree with production cross sections only when
read as inelastic minus quasi-elastic (NA61:1512-1524).

**120 GeV/c** has no measurement in this repo. `value` is the multiplicity per production
interaction (E d³n/dp³ in (GeV²/c³)⁻¹ and dn/dp in (GeV/c)⁻¹). `value_absolute` is the absolute
cross section from the interaction rate. Multiplicity per production interaction is also the
unit to use for the 31 → 120 → 158 energy trend, because it needs no external σ.

**Statistics:** N_beam = 1000 gives only 13–18 interactions per file, so most bins are empty.
Filling ~270 NA49 or ~300 NA61 bins with ≲5% MC error needs ~10⁵–10⁶ interactions, i.e.
N_beam ~10⁷–10⁸. Size this from the Week 11 scaling runs.

## 6. Output (`results/hist/`)

| File | Contents |
| --- | --- |
| `sim_158gev_pi_{plus,minus}_na49_N<N>.csv` | E d³σ/dp³ in the 264 placed NA49 bins (6 flagged `ok_overlapping`) |
| `sim_31gev_pi_{plus,minus}_na61_N<N>.csv` | dσ/dp in that charge's NA61 bins |
| `sim_120gev_pi_{plus,minus}_na49_N<N>.csv`, `..._na61_N<N>.csv` | Both binnings at 120 GeV/c (multiplicity + absolute) |
| `na49_158gev_bin_edges.csv` | Edges for all 270 NA49 centres, `status` = `ok` or `excluded_shared_box` |
| `summary_N<N>.csv` | Per momentum: N_beam, N_int, N_prod, f_QE ± error, NA61 reference f_QE, σ_G4,prod, σ_norm, absolute/paper ratio, pion counts, max `npart`, events with `npart` ≥ 140, interactions outside the target |

Histogram columns: the bin edges (`xF_low, xF_high, pT_low_GeV_c, pT_high_GeV_c` or
`theta_low_mrad, theta_high_mrad, p_low_GeV_c, p_high_GeV_c`), `xF, pT_GeV_c` (NA49 table
centre, NA49 binning only), `status` and `overlaps_with` (NA49 binning only, see section 4), `n_pions`, `value`, `stat_uncertainty`, `value_unit`,
`value_absolute`, `stat_uncertainty_absolute`, `value_absolute_unit`. These match the
`data/processed/` column names, so a comparison is a join on the bin columns. `#` header lines
carry the input file and its SHA-256, the beam momentum, the event counts, σ_norm with its
source line, the git commit and the date. Read them with `pandas.read_csv(..., comment="#")`.
Statistical errors are √(Σw²) per bin. The normalisation uncertainty is given in the header and
not added per bin.

## 7. `slurm/04_analyze.slurm`

One single-CPU job:
- explicit `--partition=batch`;
- the benchmark hook right after `cd`;
- the AGENTS.md Python-env check;
- `python -I scripts/04_analyze.py --sim-dir ${SIM_DIR} --data-dir data/processed --out-dir results/hist --n-protons <N> --n-chunks <k>`. Every histogram and summary file name ends in the run tag `_N<N>` (or `_N<N>_c<k>`), so runs never overwrite or mix with each other, and stage 05 reads only the files for its own tag. Chunks are merged before normalising: per bin the pion count, Σw and Σw² (written as `n_pions`, `sum_w`, `sum_w2`), and N_beam, N_int and N_prod are summed over chunks, then divided by N_prod (or N_beam n L). Per-chunk counts are in `chunks_<tag>.csv`. Files are read in batches, so memory does not grow with N.

`N_PROTONS` (default 1000) selects which `p<p>GeV_C_N<N>.root` files are read.

## 8. Comparison (stage 05: `scripts/05_compare.py`, `slurm/05_compare.slurm`)

- **158 GeV/c vs NA49:** E d³σ/dp³ vs p_T (log y) in each of NA49's 25 x_F slices (the
  table's x_F columns), with a sim/data ratio panel. The simulation uses the paper
  normalisation (`value`, 226.3 mb / N_prod).
  - NA49's total systematic uncertainty is **3.8%** ("Total(quadratic sum) & 3.8\%",
    NA49:887; "an rms error of 3.8\% from quadratic summation", NA49:897; the linear upper
    limit is 7.5%, NA49:886).
  - One of its entries is "Normalization & 2.5\%" (NA49:878), common to every point. It is
    treated as **one fully correlated uncertainty** (below).
  - The rest, √(3.8² − 2.5²) = **2.86%**, is treated as uncorrelated per bin and added to the
    table's statistical error (%).
- **31 GeV/c vs NA61:** dσ/dp vs p in each of NA61's 10 θ slices, with a ratio panel. The
  simulation uses `value` (229.3 mb / N_prod).
  - Per-bin errors are the table's Δ_stat and Δ_sys, both uncorrelated here.
  - The 2.5% normalisation is not in Δ_sys ("The overall uncertainty (2.5\%) due to the
    normalization procedure is not included", NA61:2002). It is applied as one fully
    correlated uncertainty.
  - The π⁺ and π⁻ tables have different bins: 283 and 332, of which 272 coincide.
- **120 GeV/c:** simulation only, on both grids, labelled "Geant4 prediction (FTFP_BERT), no
  data". **At 120 GeV/c the figures use the absolute (target-thickness) normalisation
  `value_absolute` = 1/(N_beam n L) per pion, because neither paper gives a cross section at
  120 GeV/c.** Its accuracy rests on the Geant4 cross section; the paper-normalised values at
  31 and 158 GeV/c can be compared with it through `absolute_over_paper` in `summary_N<N>.csv`.
- **Agreement** per energy and charge, in `results/benchmarks/accuracy_test_<tag>.csv`, where
  `<tag>` is `N<N>`, or `N<N>_c<k>` for a run in k chunks. Only bins where both the simulation
  and the data are filled are used. Per bin the uncorrelated variance is
  V_i = data_stat² + data_syst,uncorr² + sim_stat². The normalisation ε = 2.5% enters as one
  nuisance λ shared by all bins of a dataset:
  χ² = min_λ Σ_i (d_i − (1 + ελ) s_i)² / V_i + λ².
  This is the same as using the covariance V + ε² s sᵀ, with the simulated values s in the
  correlated term (d'Agostini). ndf = number of bins used (λ is constrained, not free). Other
  columns of the file:
  - `norm_pull` = best-fit λ, the shift of the data scale in units of ε;
  - `chi2_uncorr_only` = the same χ² without the normalisation term;
  - the mean sim/data ratio over filled bins. It is **biased high** at low N: only bins that
    happened to catch a pion enter, and a bin expecting 0.1 pions that caught one reads ~10×
    too high;
  - `integrated_ratio` = Σ(sim · bin size) / Σ(data · bin size) over **all** placed bins, with
    empty simulated bins counted as 0. Its error is sim stat ⊕ (data stat ⊕ per-bin syst),
    each summed in quadrature over bins; the 2.5% normalisation is quoted separately
    (`norm_rel`);
  - bins used and skipped, split into "simulation empty" and "excluded (no unique NA49
    edges)". The 6 overlapping NA49 bins (section 4) are counted in `n_overlapping_used`;
    their correlation is still **ignored** in χ².
- **Per-slice ratios:** `results/benchmarks/slices_<tag>.csv` gives the same integrated ratio
  per x_F slice (158 GeV/c) and per θ slice (31 GeV/c).
- **Per-bin export:** `results/hist/compare_bins_<tag>.csv` lists every matched bin's data
  value, its stat, uncorrelated-syst and normalisation errors, and the simulated value and
  stat error. It is the input to the statistics study (`scripts/07_statistics.py`, README
  "Statistics and accuracy").
- Every figure is labelled "functional test, N=<N> protons per energy - not a physics result"
  while N is the 1000-proton test size. At that N most bins are empty and χ²/ndf is
  meaningless.
- Output, in `FIG_DIR` (scratch, `config/pipeline.env`):
  `compare_158gev_pi_{plus,minus}_na49_<tag>.{png,pdf}`,
  `compare_31gev_pi_{plus,minus}_na61_<tag>.{png,pdf}` and
  `sim_120gev_pi_{plus,minus}_{na49,na61}grid_<tag>.{png,pdf}`. matplotlib runs with the Agg backend.
