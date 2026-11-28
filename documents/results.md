# Results: full run, statistics and accuracy

Detail moved from the README. The report of the full run is `results/report/summary.md`.

## Full run (N = 10⁸ per momentum)

`FORCE=1 N_PROTONS=100000000 N_CHUNKS=4 bash run_pipeline.sh` from a clean tree at `888be28`
(2026-11-28, jobs 713301–713306, batch partition, all on bo03). `FORCE=1` was needed because
the earlier N = 10⁸ outputs looked current but were stamped `374ca2c+dirty`. Every output and
benchmark entry is now stamped `888be28`, with no `+dirty`. The event counts, pion counts and
agreement tables are identical to that earlier run, which used the same seeds.

| Stage | Wall time |
| --- | --- |
| 01 download, 02 parse | 4 s, 5 s |
| 03 simulate (12 tasks of 2.5·10⁷, in parallel) | 10.1–10.3 min (31 GeV/c), 13.5–13.8 min (120, 158), one 158 task 17.8 min |
| 04 analyze | 2 min 9 s (MaxRSS 680 MiB) |
| 05 compare, 06 report | 31 s, 6 s |
| **Submit → report done** | **20 min 44 s** |

The simulate stage dominates. Its last task ended 4 min after the others, so the stage took
17.8 min. Disk:
- **Scratch:** 6.10 GB, of which 6.097 GB is ROOT output in `SIM_DIR` (1.56 / 2.20 / 2.33 GB
  at 31 / 120 / 158 GeV/c) and 2.5 MB is figures in `FIG_DIR`.
- **Repository:** 0.6 MB of histograms in `results/hist/`, 0.4 MB of report and 1.9 MB of
  PNGs in `results/figures/final/`.
- **Logs:** 11 MB in `logs/`.

The report is in `results/report/` (see `summary.md`), and the eight comparison figures of this
run are in `results/figures/final/`. The PDFs stay on scratch.

## Statistics and accuracy vs N

Runs (2026-11-27/28, batch partition): N = 10⁶ and 10⁷ per energy as one task each
(jobs 713075–713079 and 713084–713088), and N = 10⁸ as 4 chunks of 2.5·10⁷ (713117–713119, then
analyze 713187 and compare 713188). `scripts/07_statistics.py` (job 713199) combined them into
`results/benchmarks/`:

| File | Contents |
| --- | --- |
| `statistics.csv` | statistics criterion per N, energy and charge |
| `statistics_projection.csv` | N needed per energy and charge, from 1/√N scaling |
| `statistics_fraction_vs_N.png` | criterion fraction vs N |
| `accuracy.csv` | χ²/ndf and integrated sim/data per N, energy and charge |
| `accuracy_slices.csv` | integrated sim/data per slice and N |
| `accuracy_slices_{158,31}gev.png` | per-slice ratio plots |

**Statistics.** For every data bin, the criterion is that the simulation's statistical error is
smaller than half the data's total error (stat ⊕ per-bin syst ⊕ normalisation).

| N per energy | 31 GeV/c π⁺ | 31 GeV/c π⁻ | 158 GeV/c π⁺ | 158 GeV/c π⁻ |
| --- | --- | --- | --- | --- |
| 10⁶ | 0.4% | 0% | 0% | 0% |
| 10⁷ | 61% | 10% | 27% | 20% |
| **10⁸** | **95%** | **97%** | **100%** | **99%** |

- Median simulated relative stat error at 10⁸: 1.2–1.5% at 31 GeV/c and ~1.0% at 158 GeV/c.
  The data's median total errors are 9–10% and ~5%.
- **N = 10⁸ per energy is the smallest tested N that meets the ≥ 90% criterion for both
  charges at 31 and 158 GeV/c.** Scaling each bin's error as 1/√N gives the N actually
  needed: 2.8·10⁷ (158 π⁺) to 5.4·10⁷ (31 π⁻). The projection from the 10⁷ run agreed, so
  1/√N holds.
- The criterion against the per-bin (uncorrelated) error alone gives the same choice
  (94–100% at 10⁸).
- **Chosen N for the full run: 10⁸ per energy, in 4 chunks of 2.5·10⁷.**
  - Cost: each task takes 10–18 min, so the run takes ~18 min of wall time on an empty queue.
  - Disk: 6.2 GB on scratch.
  - Analyze takes 2.2 min with 4G; its peak was 2.0 GiB.
  - A smaller N such as 5·10⁷ would just pass, with no margin.
  - The 120 GeV/c run has no data to compare with. It gets the same statistics.

**Accuracy** at N = 10⁸, from `accuracy.csv`. χ² includes the 2.5% normalisation as one
correlated nuisance; the pull is the fitted normalisation shift in units of 2.5%.

| | 158 GeV/c π⁺ | 158 GeV/c π⁻ | 31 GeV/c π⁺ | 31 GeV/c π⁻ |
| --- | --- | --- | --- | --- |
| Integrated sim/data | 1.097 ± 0.004 | 1.236 ± 0.004 | 1.36 ± 0.01 | 1.50 ± 0.01 |
| χ²/ndf | 4657/264 = 17.6 | 1914/264 = 7.3 | 4085/283 = 14.4 | 3278/332 = 9.9 |
| Normalisation pull | −7.0 | −9.1 | −15.1 | −13.2 |

- The integrated ratios are stable from 10⁶ to 10⁸ (for example 1.093, 1.098, 1.097 for
  158 GeV/c π⁺), so they are not statistical.
- χ²/ndf grows with N (π⁺ at 158 GeV/c: 3.9 → 12.3 → 17.6) because the simulation's
  error shrinks while the shape difference stays. The data's errors alone cannot absorb
  that difference.
- The normalisation pulls, 7–15σ, say the same: a 2.5% scale cannot explain 10–50%.

Where Geant4 FTFP_BERT agrees or disagrees (`accuracy_slices_*.png`):
- **158 GeV/c π⁺:** agrees to within 0–7% at 0.1 ≤ x_F ≤ 0.15. It is 15–35% high near
  x_F = 0 and falls to 0.54 at x_F = 0.5, too few forward π⁺.
- **158 GeV/c π⁻:** ~20–35% high and roughly flat in x_F (1.1–1.4). The two narrow slices
  at x_F = ±0.025 are within 0–7%.
- **31 GeV/c π⁺:** 30% high at 0–20 mrad, 9–19% high at 20–100 mrad, rising to 37–65% high
  above 100 mrad.
- **31 GeV/c π⁻:** a nearly flat ~1.45–1.55 at all angles (1.70 at 0–20 mrad).

> **Open issue, not yet a physics conclusion.** Inside NA49's x_F range Geant4 FTFP_BERT makes
> more pions than NA49 measures at 158 GeV/c: 4.10 π⁺ and 3.77 π⁻ per production interaction for
> −0.1 ≤ x_F < 0.5, against NA49's 3.279 and 2.909 (pcpaper.tex Sect. 9), i.e. **1.25× and 1.29×**
> (`results/report/summary.md`).
>
> An earlier version of this note compared NA49's numbers with the simulation's total over all
> x_F (4.84 and 4.42, 1.47× and 1.52×). NA49 quotes them for −0.1 < x_F < 0.5 only, so that
> mixed two ranges: of the 1.56 extra π⁺ per interaction, 0.73 lie at x_F < −0.1 (outside NA49's
> range) and 0.82 inside it.
>
> The like-for-like 1.25×/1.29× is larger than the stage-05 integrated ratios (1.10/1.24), because
> those integrate F = ∫ f dp_T², which weights each pion by its c.m. energy. The shape (Geant4 /
> NA49 dn/dx_F, Table 6):
> - **π⁺:** 1.36 at x_F = 0, 0.65 at x_F = 0.4.
> - **π⁻:** 1.27–1.32 throughout.
> - **π⁻/π⁺:** Geant4 stays at 0.83 at 0.3 ≤ x_F < 0.4, where NA49 falls to 0.42–0.53.
>
> Checks that passed:
> - the parsed data match the papers' tables;
> - no feed-down or re-interaction pions are stored;
> - per-interaction momentum balance held to 5 MeV/c at N=1000, so pions are not stored twice;
> - chunked and unchunked runs agree;
> - NA49's Table 6 integrated over −0.05..0.5 is consistent with its quoted total.
>
> Whether the excess is genuine FTFP_BERT behaviour in Geant4 11.4.2, or comes from how g4na49
> selects the "primary chain" of secondaries, is not established. **The cause is left as future
> work.** The project's goal is a pipeline that runs end to end, not agreement with data, so these
> ratios are reported as measured and should not be used as a physics result until this is
> resolved.
