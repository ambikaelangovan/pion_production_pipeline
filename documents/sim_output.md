# Simulation output (g4na49 ROOT files)

What is in `${SIM_DIR}/p<E>GeV_C_N<N>.root` (and its chunks `..._c<i>of<k>.root`; `SIM_DIR` is on scratch, see `config/pipeline.env`), what each quantity means, and its units.
Inspected 2026-11-12 on `p158GeV_C_N1000.root` (srun jobs 625389 failed, 625390, 625391; see
`documents/benchmarks.md`). Meanings come from the g4na49 source in the image,
`/opt/src/g4numi/` in `g4numi_11.4.2.sif`. Paths below are relative to that directory.

## Files and trees

Each file holds two TTrees:

| Tree | Entries | Contents |
| --- | --- | --- |
| `setup` | 1 | Run configuration and software versions (one row) |
| `hAinfo` | one per recorded interaction (21 / 13 / 14 at 31 / 120 / 158 GeV, N=1000) | Secondaries produced by the beam proton's inelastic interaction |

Both are written by `src/NA49Analysis.cc` (`book()` and `finish()`); `setup` is built in
`src/NA49Config.cc` (`createTree()`).

### `setup`

| Branch | Type | Value at 158 GeV | Meaning |
| --- | --- | --- | --- |
| `particle` | `std::string` | `proton` | Beam particle (`-p`) |
| `energy` | `double` | `158.0` | Value passed with `-e`, in GeV. **This is kinetic energy** (see "Beam energy" below) |
| `target` | `std::string` | `C` | Target name (`-t`) |
| `A` | `double` | `12.01` | Molar mass, g/mol (from `include/NA49Targets.hh`) |
| `Z` | `int32` | `6` | Atomic number |
| `density` | `double` | `1.78` | g/cm³ |
| `radius` | `double` | `0.3` | Target radius, cm |
| `nof_events` | `int32` | `1000` | **Number of beam protons simulated** (`-n`), not the number of interactions |
| `physics` | `std::string` | `FTFP_BERT` | Geant4 physics list |
| `g4version_number` | `int32` | `1142` | Geant4 11.4.2 |
| `g4version_tag` | `std::string` | `$Name: geant4-11-04-patch-02 [MT]$` | |
| `g4date` | `std::string` | `(12-June-2026)` | |
| `root_version` | `std::string` | `6.38.0` | |
| `root_release_date` | `std::string` | `Nov 27 2025` | |

The target length is not stored. It is hard-coded in `src/NA49DetectorConstruction.cc:64`
(`targetLenght = 0.7*cm*0.5`, a half-length), so the target is a carbon cylinder **7 mm long**
(z from −3.5 to +3.5 mm) of radius 3 mm. It sits in a world volume of `G4_AIR`.

### `hAinfo`

One entry per beam proton that had an inelastic interaction, with one array element per
recorded secondary (`npart` of them).

| Branch | Type (uproot) | Units | Meaning |
| --- | --- | --- | --- |
| `npart` | `int32` | – | Number of recorded secondaries in this interaction (6–48 at 158 GeV) |
| `pdg` | `var * int32` | – | PDG Monte Carlo code of each secondary (`G4ParticleDefinition::GetPDGEncoding()`, `src/NA49EventAction.cc:55`) |
| `x` | `var * 3 * float64` | mm | (x, y, z) position where the secondary was created, i.e. the interaction vertex. Beam along +z |
| `p` | `var * 4 * float64` | MeV/c, MeV | Lab 4-momentum (px, py, pz, **E**). Index 3 is total energy (`GetTotalEnergy()`, `src/NA49EventAction.cc:62`) |
| `xf` | `var * float64` | – | Feynman x computed by g4na49. **Do not use; see below** |
| `pt` | `var * float64` | MeV/c | Transverse momentum, `sqrt(px² + py²)` (exact, checked) |
| `ff` | `var * bool` | – | True if the secondary comes from the decay of a "fast" particle (lifetime < 1e-16 s: π⁰, η, η′, Σ⁰) |

All energies and momenta are in Geant4 internal units (MeV, MeV/c) and lengths in mm.
Divide by 1000 to compare with the GeV/c values in the papers. The momentum units were
checked: for every π± in all three files, `E² − |p|² = m_π²` within 0.08 MeV².

### Particle ID

`pdg` uses the standard PDG numbering: π⁺ = 211, π⁻ = −211, K± = ±321, K⁰_S = 310,
K⁰_L = 130, p = 2212, n = 2112, Λ = 3122, γ = 22. Nuclear fragments use the
`100ZZZAAAI` form (e.g. 1000020040 = ⁴He, 1000050100 = ¹⁰B).
Counts in the 158 GeV file (14 interactions, 407 secondaries):
66 π⁺, 55 π⁻, 151 γ, 47 n, 38 p, 6 K⁺, 6 K⁻, 10 K⁰_L, 2 K⁰_S, 2 Λ, 1 p̄, 1 n̄,
1 e⁺, 1 e⁻, and 20 nuclear fragments.

## Which secondaries are recorded

From `src/NA49TrackingAction.cc` and `src/NA49StackingAction.cc`:

1. A secondary is part of the "primary chain" if it was made by the **beam proton** in a
   `protonInelastic` process (`NA49TrackingAction.cc:85`), or if it is a decay product of a
   fast-decaying particle that is itself in the primary chain.
2. Fast-decaying particles (lifetime < 1e-16 s, `NA49TrackingAction.cc:52`) are **not**
   stored themselves, but their decay products are (with `ff = true`). So π⁰ and η do not
   appear, but their photons and their charged pions do.
3. A particle is stored if it is in the primary chain and is not fast-decaying
   (`NA49StackingAction.cc:56`).

Consequences for the pion analysis:

- **No re-interactions:** secondaries from re-interactions of the products in the target are
  never recorded. This matches the thin-target definition both experiments correct to.
- **No weak-decay feed-down:** K⁰_S, Λ, Σ± (and K±) are stored but are not followed into
  their decay pions. That matches the "primary pion" definitions of both NA49 (feed-down
  corrected) and NA61 (pions "produced ... by strong interaction processes and in the
  electromagnetic decays of produced hadrons", `submit.tex:908-912`).
- **Pions with `ff = true`** come from η/η′ decays (π⁰ → γγ makes no pions). These are
  electromagnetic or strong decays of produced hadrons and are kept.
- Elastic scattering of the beam produces no `protonInelastic` secondaries, so it is not
  recorded.

## Counting interacting protons (normalisation)

- `setup.nof_events` = number of **beam protons** (N_beam).
- `hAinfo.num_entries` = number of **recorded inelastic interactions** (N_int). An entry is
  written only when at least one secondary was stored (`NA49Analysis.cc:147`).

N_int, not N_beam, is the normaliser for "per interaction" yields. Check at N=1000: with
n = ρ N_A / A = 8.93e22 cm⁻³ and L = 0.7 cm, a cross section of ~230 mb gives an
interaction probability of 1.4%, i.e. ~14 per 1000 protons, as seen at 158 GeV.

Caveats for N_int:

1. **Events with ≥ 150 stored secondaries are silently dropped.**
   `src/NA49EventAction.cc:80` only calls `FillNtuple` when `TrackInfoVec.size() < 150`,
   even though the array limit was raised to 2000 (`include/ProdTuple_t.hh`). Such events
   are lost from both N_int and the yields, and nothing in the file records how many there
   were. The source comment says `npart` reached 149 in a 100M-event run, so they are rare,
   but they are the highest-multiplicity events. The analysis should report the `npart`
   distribution near 150.
2. **Quasi-elastic events are included.** An entry is any `protonInelastic` interaction. In
   Geant4 that includes interactions that only break up the nucleus without making new
   hadrons. NA61 separates "inelastic" (including quasi-elastic) from "production" (new
   hadrons made). Whether Geant4's `protonInelastic` cross section for FTFP_BERT is the
   inelastic or the production value has **not been checked**. It can be measured from the
   interaction rate of a large run (σ_G4 = −ln(1 − N_int/N_beam) / (n L)), and
   production-like events can be told apart in the tree (any meson, hyperon or antibaryon
   among the secondaries). See `documents/analysis_plan.md`.
3. **Air interactions:** the beam starts at z = −6.5 mm (`NA49PrimaryGeneratorAction.cc:28`)
   and crosses 3 mm of air before the target and ~10 mm after it. Interactions there would
   also be recorded, at roughly 10⁻³ of the target rate. All vertices in the three files lie
   inside the target (z from −3.06 to +3.46 mm). A cut |z| ≤ 3.5 mm removes air interactions anyway.

## Beam energy: `-e` is kinetic energy

`g4na49.cc:85` sets the gun with `/gun/energy <-e> GeV`. In Geant4 that is **kinetic energy**
T. The first runs (job 574006, `-e` = 31/120/158) therefore did not use the nominal beam momenta of the papers:

| `-e` (T, GeV) | Simulated p_beam (GeV/c) | Paper momentum (GeV/c) | `-e` needed for that momentum |
| --- | --- | --- | --- |
| 31 | 31.92 | 31 (NA61) | 30.0759 |
| 120 | 120.93 | 120 | 119.0654 |
| 158 | 158.94 | 158 (NA49) | 157.0645 |

The confirmation was the largest stored pz at 158 GeV: 158.71 GeV/c, which is above 158. The
offset was 0.6% at 158 GeV but 3% at 31 GeV. **Fixed 2026-11-12:** `slurm/03_simulate.slurm` now
reads `ENERGIES` as momenta and passes T = sqrt(p² + m_p²) − m_p (m_p = 938.272013 MeV,
G4Proton's mass in the image). The N=1000 files were re-made (job 625462), and job 625474
confirmed that `setup.energy` corresponds to p = 31.000000 / 120.000000 / 158.000000 GeV/c and that
the summed p_z of the secondaries in each interaction equals p_beam (to 5 MeV/c in all but one
120 GeV interaction, which is short by 0.56 GeV/c). `.runinfo.txt` records
`beam_momentum_GeV_c` and `kinetic_energy_GeV`.

## The stored `xf` is wrong; recompute it

`NA49Analysis.cc:127-131` computes

```
Ecm  = sqrt(2 m_p² + 2 T m_p)          # T = kinetic energy from the gun
beta = sqrt(T² − m_p²) / (T + m_p)
xf   = 2 γ (pz − β E) / Ecm
```

T is used where the beam's **total** energy E_beam = T + m_p (and p_beam = sqrt(E_beam² − m_p²))
belongs, so √s and β do not match the beam that was actually simulated. Job 625391 confirmed
that the stored `xf` matches this formula to < 1e-6. Compared with the correct values for the
simulated beam, the stored π± `xf` is too large by up to 0.0095 at 31 GeV, 0.0025 at 120 GeV and
0.0018 at 158 GeV. That is comparable to the NA49 binning near x_F = 0, where the bin centres are 0.005–0.01 apart.
**The analysis recomputes x_F from `p`** (formula in `documents/analysis_plan.md`); `pt` can
be used as stored.

## Known issues

- **One 120 GeV/c interaction does not balance momentum.** In every recorded interaction the
  summed momentum of the stored secondaries should equal the beam momentum. In the N=1000 files
  from job 625462 it does, to within 5 MeV/c in p_z and p_T, except for one interaction in
  `p120GeV_C_N1000.root`. That one has Σp_z = 119.44 GeV/c (0.56 GeV/c short) and
  |Σp_T| = 0.75 GeV/c (job 625474). Some secondary carried momentum but was not stored. Possible
  causes (not investigated): the stacking action stores only tracks with status `fAlive`
  (`src/NA49StackingAction.cc`), or the particle was a fast-decaying one whose products were not
  all stored. The effect on pion yields is negligible at this level, but it should be re-checked
  in the larger runs. A per-event Σp_z histogram is a cheap test.
- **≥ 150-secondary events are dropped** (`src/NA49EventAction.cc:80`); see "Counting
  interacting protons". Largest `npart` in the job-625462 files: 42 / 42 / 53 at 31 / 120 /
  158 GeV/c.
- **The stored `xf` is wrong** (see above): recompute it from `p`.
