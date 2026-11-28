#!/usr/bin/env python3
"""Statistics and accuracy vs N: combine the stage-05 outputs of several runs (documents/results.md).

For each run tag (N<N> or N<N>_c<k>) it reads results/hist/compare_bins_<tag>.csv,
results/benchmarks/accuracy_test_<tag>.csv and slices_<tag>.csv, and writes to results/benchmarks/:
  statistics.csv            per (N, energy, charge): fraction of data bins whose simulated stat
                            error is < half the data's total error (stat + uncorrelated syst +
                            normalisation), and the same against the per-bin (uncorrelated) error
  statistics_projection.csv N needed for the 90% criterion, scaling each bin's sim error as 1/sqrt(N)
                            from the largest run
  statistics_fraction_vs_N.png/.pdf
  accuracy.csv              chi2/ndf (correlated normalisation), integrated sim/data per energy and charge
  accuracy_slices.csv       per-slice integrated sim/data ratios
  accuracy_slices_158gev.png/.pdf, accuracy_slices_31gev.png/.pdf

Only 31 GeV/c (NA61) and 158 GeV/c (NA49) have data. Bins: every data bin with a placed
simulation bin (the 6 NA49 bins without unique edges are excluded); an empty simulated bin fails.
"""

from __future__ import annotations

import argparse
import datetime as dt
import math
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
THRESHOLD = 0.90          # fraction of bins required
FACTOR = 0.5              # sim stat error < FACTOR x data total error
COLORS = {"pi_plus": "#2a78d6", "pi_minus": "#eb6834"}          # dataviz reference slots 1-2
N_COLORS = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#6250d6"]
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e4e3df"


def n_of(tag: str) -> int:
    m = re.fullmatch(r"N(\d+)(?:_c(\d+))?", tag)
    if not m:
        raise SystemExit(f"ERROR: bad run tag {tag}")
    return int(m.group(1))


def read(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise SystemExit(f"ERROR: missing {path.relative_to(ROOT)} (run stage 05 for this tag)")
    return pd.read_csv(path, comment="#")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("tags", nargs="+", help="run tags, e.g. N1000000 N10000000 N100000000_c4")
    ap.add_argument("--hist-dir", type=Path, default=ROOT / "results/hist")
    ap.add_argument("--bench-dir", type=Path, default=ROOT / "results/benchmarks")
    args = ap.parse_args()
    tags = sorted(args.tags, key=n_of)
    today = dt.date.today().isoformat()

    stat_rows, bins_by_tag, acc, sl = [], {}, [], []
    for tag in tags:
        b = read(args.hist_dir / f"compare_bins_{tag}.csv")
        b = b[(b.skip != "excluded_no_unique_edges") & b.beam_momentum_GeV_c.isin([31, 158])]
        bins_by_tag[tag] = b
        for (p, part), g in b.groupby(["beam_momentum_GeV_c", "particle"]):
            ok_tot = g.sim_stat.notna() & (g.n_pions > 0) & (g.sim_stat < FACTOR * g.data_total)
            ok_unc = g.sim_stat.notna() & (g.n_pions > 0) & (g.sim_stat < FACTOR * g.data_uncorr)
            stat_rows.append(dict(run_tag=tag, n_protons=n_of(tag), beam_momentum_GeV_c=p, particle=part,
                                  dataset=g.dataset.iloc[0], n_bins=len(g), n_sim_empty=int((g.n_pions <= 0).sum()),
                                  n_pass_total=int(ok_tot.sum()), fraction_total=float(ok_tot.mean()),
                                  n_pass_uncorr=int(ok_unc.sum()), fraction_uncorr=float(ok_unc.mean()),
                                  median_sim_rel_stat=float(g.sim_rel_stat.replace(np.inf, np.nan).median()),
                                  median_data_total_rel=float((g.data_total / g.data).median())))
        a = read(args.bench_dir / f"accuracy_test_{tag}.csv"); a.insert(2, "run_tag", tag); acc.append(a)
        s = read(args.bench_dir / f"slices_{tag}.csv"); s.insert(3, "n_protons", n_of(tag)); sl.append(s)
    st = pd.DataFrame(stat_rows)
    st["meets_90pct"] = st.fraction_total >= THRESHOLD

    # projection from the largest run: bin i passes once N > N_ref * (sim_stat_ref / (FACTOR*data_total))^2
    ref = tags[-1]
    b = bins_by_tag[ref]
    proj = []
    for (p, part), g in b.groupby(["beam_momentum_GeV_c", "particle"]):
        need = np.where(g.n_pions > 0, n_of(ref) * (g.sim_stat / (FACTOR * g.data_total)) ** 2, np.inf)
        need_u = np.where(g.n_pions > 0, n_of(ref) * (g.sim_stat / (FACTOR * g.data_uncorr)) ** 2, np.inf)
        proj.append(dict(beam_momentum_GeV_c=p, particle=part, reference_tag=ref, n_bins=len(g),
                         n_sim_empty_at_ref=int((g.n_pions <= 0).sum()),
                         n_needed_90pct_total=float(np.quantile(need, THRESHOLD)),
                         n_needed_90pct_uncorr=float(np.quantile(need_u, THRESHOLD)),
                         n_needed_all_bins_total=float(np.max(need))))
    pj = pd.DataFrame(proj)
    meets = st.groupby("run_tag").meets_90pct.all()
    chosen = next((t for t in tags if meets.get(t, False)), None)

    out = args.bench_dir
    with (out / "statistics.csv").open("w") as f:
        f.write(f"# Statistics study, {today}. fraction_total: share of data bins with sim_stat < {FACTOR} x data total "
                f"error (stat (+) uncorrelated syst (+) normalisation); fraction_uncorr: same against stat (+) "
                f"uncorrelated syst only. Empty simulated bins fail. Criterion: fraction_total >= {THRESHOLD} for "
                f"pi+ and pi- at 31 and 158 GeV/c. Smallest run meeting it: {chosen or 'none of ' + ' '.join(tags)}.\n")
        st.to_csv(f, index=False, float_format="%.6g")
    with (out / "statistics_projection.csv").open("w") as f:
        f.write(f"# N needed per energy and charge so that {THRESHOLD:.0%} of bins meet the criterion, scaling each "
                f"bin's sim stat error as 1/sqrt(N) from run {ref} (bins empty there count as never passing), {today}.\n")
        pj.to_csv(f, index=False, float_format="%.4g")
    pd.concat(acc, ignore_index=True).to_csv(out / "accuracy.csv", index=False, float_format="%.6g")
    S = pd.concat(sl, ignore_index=True)
    S.to_csv(out / "accuracy_slices.csv", index=False, float_format="%.6g")

    plots(st, pj, S, tags, out)
    print(st.to_string(index=False))
    print(pj.to_string(index=False))
    print(f"smallest N meeting the {THRESHOLD:.0%} criterion at 31 and 158 GeV/c: {chosen}")
    return 0


def plots(st, pj, S, tags, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED})

    # ---- fraction vs N ----
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2), sharey=True)
    for ax, (p, label) in zip(axes, ((31, "31 GeV/c vs NA61"), (158, "158 GeV/c vs NA49"))):
        for part in ("pi_plus", "pi_minus"):
            g = st[(st.beam_momentum_GeV_c == p) & (st.particle == part)].sort_values("n_protons")
            c = COLORS[part]
            ax.plot(g.n_protons, g.fraction_total, "o-", color=c, lw=2, ms=8, mec="white", mew=1.5)
            ax.plot(g.n_protons, g.fraction_uncorr, "s--", color=c, lw=1, ms=6, mfc="none")
            r = pj[(pj.beam_momentum_GeV_c == p) & (pj.particle == part)].iloc[0]
            if np.isfinite(r.n_needed_90pct_total) and r.n_needed_90pct_total > g.n_protons.max():
                ax.plot([g.n_protons.max(), r.n_needed_90pct_total], [g.fraction_total.iloc[-1], THRESHOLD],
                        ":", color=c, lw=1.5)
                ax.plot([r.n_needed_90pct_total], [THRESHOLD], "*", color=c, ms=11)
        ax.axhline(THRESHOLD, color=MUTED, lw=1, ls="--")
        ax.text(ax.get_xlim()[0] if False else 1.1e6, THRESHOLD + 0.01, "90% criterion", fontsize=8, color=INK)
        ax.set_xscale("log"); ax.set_ylim(0, 1.02)
        ax.set_title(label, fontsize=10, loc="left"); ax.set_xlabel("protons per energy, N")
        ax.grid(True, which="major", color=GRID, lw=0.6)
    axes[0].set_ylabel(f"fraction of data bins with\nsim stat error < {FACTOR} × data error")
    h = [Line2D([], [], color=COLORS["pi_plus"], lw=2, marker="o", mec="white", label="π⁺"),
         Line2D([], [], color=COLORS["pi_minus"], lw=2, marker="o", mec="white", label="π⁻"),
         Line2D([], [], color=MUTED, lw=2, marker="o", mec="white", label="vs total data error"),
         Line2D([], [], color=MUTED, lw=1, ls="--", marker="s", mfc="none", label="vs per-bin (uncorrelated) error"),
         Line2D([], [], color=MUTED, ls=":", marker="*", ms=10, label="projected N (error ∝ 1/√N)")]
    fig.legend(handles=h, loc="lower center", ncol=5, fontsize=8, frameon=False, bbox_to_anchor=(0.5, -0.06))
    fig.suptitle("Simulation statistics vs N: share of data bins where Geant4's statistical error is "
                 "below half the data error", fontsize=10, x=0.01, ha="left")
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(out / f"statistics_fraction_vs_N.{ext}", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # ---- per-slice ratios ----
    for p, var, xlabel in ((158, "xF", "x_F slice (NA49)"), (31, "theta_mrad", "θ slice [mrad] (NA61)")):
        fig, axes = plt.subplots(2, 1, figsize=(9, 6.4), sharex=True)
        for ax, part, lab in zip(axes, ("pi_plus", "pi_minus"), ("π⁺", "π⁻")):
            g = S[(S.beam_momentum_GeV_c == p) & (S.particle == part)]
            ax.axhspan(1 - 0.025, 1 + 0.025, color=GRID, lw=0, label="data normalisation ±2.5%")
            ax.axhline(1, color=MUTED, lw=1)
            ns = sorted(g.n_protons.unique())
            for j, n in enumerate(ns):
                h = g[g.n_protons == n].sort_values("slice_low")
                x = (h.slice_low + h.slice_high) / 2 if var == "theta_mrad" else h.slice_low
                dx = (j - (len(ns) - 1) / 2) * (0.004 if var == "xF" else 3.0)
                ax.errorbar(x + dx, h.ratio, yerr=h.ratio_err, fmt="o", color=N_COLORS[j % len(N_COLORS)],
                            ms=5, mec="white", mew=1, elinewidth=1.2, capsize=0, label=f"N = {n:.0e}")
            ax.set_ylabel(f"{lab}: sim / data\n(integral over slice)")
            ax.grid(True, axis="y", color=GRID, lw=0.6)
            ax.text(0.99, 0.95, lab, transform=ax.transAxes, ha="right", va="top", fontsize=11, color=INK)
        axes[0].legend(fontsize=8, frameon=False, ncol=len(ns) + 1, loc="lower left", bbox_to_anchor=(0, 1.0))
        axes[1].set_xlabel(xlabel)
        fig.suptitle(f"p+C at {p} GeV/c: Geant4 FTFP_BERT / data per slice", fontsize=10, x=0.01, ha="left", y=1.02)
        fig.text(0.01, -0.03, "Error bars: simulation stat ⊕ data stat ⊕ per-bin syst (quadrature over the slice's "
                 "bins). Grey band: the data's correlated 2.5% normalisation. Points offset slightly per N.",
                 fontsize=7, color=MUTED)
        fig.tight_layout()
        for ext in ("png", "pdf"):
            fig.savefig(out / f"accuracy_slices_{p}gev.{ext}", dpi=150, bbox_inches="tight")
        plt.close(fig)


if __name__ == "__main__":
    sys.exit(main())
