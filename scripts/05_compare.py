#!/usr/bin/env python3
"""Stage 05: compare the stage-04 simulation histograms with NA49 and NA61/SHINE data.

Makes the figures in results/figures/ and the agreement table
results/benchmarks/accuracy_test_N<N>.csv (documents/analysis_plan.md, section 8):
  * 158 GeV/c: Geant4 vs NA49, E d3sigma/dp3 vs p_T in NA49's x_F slices, ratio panels
  * 31 GeV/c:  Geant4 vs NA61, dsigma/dp vs p in NA61's theta slices, ratio panels
  * 120 GeV/c: Geant4 alone on both grids, absolute (target-thickness) normalisation

Agreement uses only bins where both simulation and data are filled. Per bin the uncorrelated
variance is V_i = data_stat^2 + data_syst_uncorr^2 + sim_stat^2; each paper's normalisation
uncertainty eps (2.5%, NA49 pcpaper.tex:878 inside its 3.8% total; NA61 submit.tex:2002) is one
fully correlated nuisance lambda shared by all bins of a dataset:
  chi2 = min_lambda  sum_i (data_i - (1 + eps*lambda) sim_i)^2 / V_i + lambda^2
(equivalent to the covariance V + eps^2 sim sim^T), ndf = bins used. Also written: chi2 without
the normalisation term, the best-fit lambda, integrated sim/data ratios over all placed bins and
per slice (x_F at 158, theta at 31 GeV/c), and per-bin values for the statistics study
(results/hist/compare_bins_<tag>.csv). Any failed check exits with status 1.
"""

from __future__ import annotations

import argparse
import datetime as dt
import math
import re
import subprocess
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]

# NA49 systematic uncertainty: "Total(quadratic sum) & 3.8\%" (pcpaper.tex:887, Table 3;
# "an rms error of 3.8\% from quadratic summation", pcpaper.tex:897). One of its entries is
# "Normalization & 2.5\%" (pcpaper.tex:878), common to all points; it is treated as one fully
# correlated uncertainty, and the rest, sqrt(3.8^2 - 2.5^2) = 2.86%, as uncorrelated per bin.
NA49_SYST_REL = 0.038
NA49_NORM_REL = 0.025
NA49_UNCORR_REL = math.sqrt(NA49_SYST_REL ** 2 - NA49_NORM_REL ** 2)
NA49_SYST_SRC = ("NA49 syst 3.8% (pcpaper.tex:887) = 2.5% normalisation (correlated, pcpaper.tex:878) "
                 "+ 2.86% per bin")
# NA61: per-bin syst_uncertainty from the table (uncorrelated here); the 2.5% normalisation is
# NOT included in it (submit.tex:2002) and is applied as one correlated uncertainty.
NA61_NORM_REL = 0.025
NA61_NORM_SRC = "NA61 2.5% normalisation, correlated (submit.tex:2002)"
NA61_SYST_SRC = "NA61 per-bin Delta_sys from the table (2.5% normalisation not included, submit.tex:2002)"

CHARGES = {"plus": r"$\pi^+$", "minus": r"$\pi^-$"}
SIM_STYLE = dict(color="tab:red", marker="s", ms=3.5, lw=0, elinewidth=1, capsize=0)
DATA_STYLE = dict(color="black", marker="o", ms=3.5, lw=0, elinewidth=1, capsize=0, mfc="none")
TOL = 1e-6


class CompareError(RuntimeError):
    """A consistency check failed."""


def log(msg: str) -> None:
    print(f"[{dt.datetime.now():%Y-%m-%d %H:%M:%S}] {msg}", flush=True)


def read_hist(path: Path) -> tuple[pd.DataFrame, dict]:
    """Stage-04 CSV plus the numbers parsed from its '#' header."""
    if not path.exists():
        raise CompareError(f"missing {path.relative_to(ROOT)} (run slurm/04_analyze.slurm first)")
    head = "".join(l for l in path.open() if l.startswith("#"))
    meta = {}
    for key, pat in (("n_beam", r"N_beam (\d+)"), ("n_prod", r"N_prod (\d+)"),
                     ("physics", r"physics list (\S+)"), ("p_beam", r"p_beam = ([\d.]+)")):
        m = re.search(pat, head)
        if not m:
            raise CompareError(f"{path.name}: header has no '{key}'")
        meta[key] = m.group(1)
    meta["n_beam"], meta["n_prod"], meta["p_beam"] = int(meta["n_beam"]), int(meta["n_prod"]), float(meta["p_beam"])
    return pd.read_csv(path, comment="#"), meta


def match_na49(sim: pd.DataFrame, data: pd.DataFrame) -> pd.DataFrame:
    """All 270 NA49 data bins with the simulated value where a placed bin exists."""
    d = data.assign(k_xf=data.xF.round(6), k_pt=data.pT_GeV_c.round(6))
    s = sim.assign(k_xf=sim.xF.round(6), k_pt=sim.pT_GeV_c.round(6))
    if s.duplicated(["k_xf", "k_pt"]).any():
        raise CompareError("duplicate NA49 bins in the simulation histogram")
    m = d.merge(s[["k_xf", "k_pt", "status", "n_pions", "value", "stat_uncertainty",
                   "xF_low", "xF_high", "pT_low_GeV_c", "pT_high_GeV_c"]],
                on=["k_xf", "k_pt"], how="left", suffixes=("_data", "_sim"))
    # bin volume up to a constant (sqrt(s)/2), for the all-bins integral; NaN for excluded bins
    m["binsize"] = math.pi * (m.pT_high_GeV_c ** 2 - m.pT_low_GeV_c ** 2) * (m.xF_high - m.xF_low)
    if m.status.isna().sum() != len(d) - len(s) or len(m) != len(d):
        raise CompareError("NA49 simulation bins do not match the data table centres")
    m["data"] = m.value_data
    m["data_stat"] = m.value_data * m.stat_uncertainty_percent / 100
    m["data_syst"] = m.value_data * NA49_UNCORR_REL          # uncorrelated part only
    m["norm_rel"] = NA49_NORM_REL
    m["sim"], m["sim_stat"] = m.value_sim, m.stat_uncertainty_sim
    m["slice"], m["x"] = m.xF, m.pT_GeV_c
    m["xerr_lo"] = m["xerr_hi"] = np.nan
    m["skip"] = np.where(m.status.isna(), "excluded_no_unique_edges",
                         np.where(m.n_pions.fillna(0) > 0, "", "sim_empty"))
    m["overlapping"] = m.status == "ok_overlapping"
    return m


def match_na61(sim: pd.DataFrame, data: pd.DataFrame) -> pd.DataFrame:
    keys = ["theta_low_mrad", "theta_high_mrad", "p_low_GeV_c", "p_high_GeV_c"]
    m = data.merge(sim[keys + ["n_pions", "value", "stat_uncertainty"]], on=keys, how="left",
                   suffixes=("_data", "_sim"))
    if len(m) != len(data) or m.n_pions.isna().any():
        raise CompareError("NA61 simulation bins do not match the data table bins")
    m["data"], m["data_stat"], m["data_syst"] = m.value_data, m.stat_uncertainty_data, m.syst_uncertainty
    m["norm_rel"] = NA61_NORM_REL
    m["sim"], m["sim_stat"] = m.value_sim, m.stat_uncertainty_sim
    m["slice"] = list(zip(m.theta_low_mrad, m.theta_high_mrad))
    m["x"] = (m.p_low_GeV_c + m.p_high_GeV_c) / 2
    m["xerr_lo"] = m["xerr_hi"] = (m.p_high_GeV_c - m.p_low_GeV_c) / 2
    m["skip"] = np.where(m.n_pions > 0, "", "sim_empty")
    m["overlapping"] = False
    m["binsize"] = m.p_high_GeV_c - m.p_low_GeV_c
    return m


def integral_ratio(a: pd.DataFrame) -> dict:
    """sum(sim*binsize)/sum(data*binsize) over placed bins a (empty sim bins count as 0).
    Errors: sim stat and data stat+uncorrelated syst, each in quadrature over bins; the
    correlated normalisation is not included (it is norm_rel of the ratio)."""
    a = a[a.binsize.notna()]
    S = float((a.sim.fillna(0) * a.binsize).sum())
    D = float((a.data * a.binsize).sum())
    es = math.sqrt(float(((a.sim_stat.fillna(0) * a.binsize) ** 2).sum()))
    ed = math.sqrt(float(((np.hypot(a.data_stat, a.data_syst) * a.binsize) ** 2).sum()))
    r = S / D if D else math.nan
    return dict(ratio=r, ratio_err_sim=r * es / S if S else math.nan, ratio_err_data=r * ed / D if D else math.nan,
                ratio_err=r * math.hypot(es / S, ed / D) if S and D else math.nan,
                n_bins=len(a), n_pions=int(a.n_pions.fillna(0).sum()))


def agreement(m: pd.DataFrame) -> dict:
    if (m.data <= 0).any() or m[["data_stat", "data_syst"]].isna().any().any():
        raise CompareError("data table has non-positive values or missing errors")
    u = m[m.skip == ""]
    eps = float(m.norm_rel.iloc[0])
    V = (u.data_stat ** 2 + u.data_syst ** 2 + u.sim_stat ** 2).to_numpy()
    d, t = u.data.to_numpy(), u.sim.to_numpy()
    chi2_uncorr = float(((t - d) ** 2 / V).sum())
    # nuisance lambda: data_i compared with (1 + eps*lambda) sim_i, penalty lambda^2
    a_i, r_i = eps * t, d - t
    lam = float((r_i * a_i / V).sum() / (1 + (a_i ** 2 / V).sum())) if len(u) else math.nan
    chi2 = float(((r_i - a_i * lam) ** 2 / V).sum() + lam ** 2) if len(u) else math.nan
    r = u.sim / u.data
    n = len(u)
    integ = integral_ratio(m)
    return dict(n_bins_total=len(m), n_bins_used=n, n_bins_skipped=len(m) - n,
                n_skipped_sim_empty=int((m.skip == "sim_empty").sum()),
                n_skipped_excluded=int((m.skip == "excluded_no_unique_edges").sum()),
                n_overlapping_used=int(u.overlapping.sum()),
                chi2=chi2, ndf=n, chi2_ndf=chi2 / n if n else math.nan,
                norm_rel=eps, norm_pull=lam, norm_shift=eps * lam,
                chi2_uncorr_only=chi2_uncorr, chi2_uncorr_only_ndf=chi2_uncorr / n if n else math.nan,
                mean_ratio=float(r.mean()) if n else math.nan,
                mean_ratio_err=float(r.std(ddof=1) / math.sqrt(n)) if n > 1 else math.nan,
                integrated_ratio=integ["ratio"], integrated_ratio_err=integ["ratio_err"],
                integrated_ratio_err_sim=integ["ratio_err_sim"], integrated_ratio_err_data=integ["ratio_err_data"],
                n_pions_in_bins=integ["n_pions"])


def slice_ratios(m: pd.DataFrame, slice_name: str) -> list[dict]:
    rows = []
    for sl, g in m.groupby("slice", sort=True):
        ir = integral_ratio(g)
        lo, hi = (sl, sl) if not isinstance(sl, tuple) else sl
        u = g[g.skip == ""]
        rows.append(dict(slice_variable=slice_name, slice_low=lo, slice_high=hi,
                         n_bins=ir["n_bins"], n_bins_filled=len(u), n_pions=ir["n_pions"],
                         ratio=ir["ratio"], ratio_err=ir["ratio_err"], ratio_err_sim=ir["ratio_err_sim"],
                         ratio_err_data=ir["ratio_err_data"]))
    return rows


def bin_table(m: pd.DataFrame) -> pd.DataFrame:
    """Per data bin: value and errors of data and simulation (statistics study)."""
    out = pd.DataFrame(dict(slice=[str(x) for x in m.slice], x=m.x, data=m.data, data_stat=m.data_stat,
                            data_syst_uncorr=m.data_syst, data_norm=m.data * m.norm_rel,
                            sim=m.sim, sim_stat=m.sim_stat, n_pions=m.n_pions, skip=m.skip))
    out["data_total"] = np.sqrt(out.data_stat ** 2 + out.data_syst_uncorr ** 2 + out.data_norm ** 2)
    out["data_uncorr"] = np.hypot(out.data_stat, out.data_syst_uncorr)
    out["sim_rel_stat"] = np.where(out.n_pions.fillna(0) > 0, out.sim_stat / out.sim, np.inf)
    return out


# --- plotting ------------------------------------------------------------------------------
def grid(n_slices: int, ncols: int, ratio: bool, title: str, figw: float = 3.4):
    nrows = math.ceil(n_slices / ncols)
    fig = plt.figure(figsize=(figw * ncols, (3.9 if ratio else 2.6) * nrows + 0.9))
    outer = fig.add_gridspec(nrows, ncols, hspace=0.38, wspace=0.3)
    axes = []
    for i in range(n_slices):
        r, c = divmod(i, ncols)
        if ratio:   # data panel and ratio panel touch; pairs are separated by `outer` hspace
            inner = outer[r, c].subgridspec(2, 1, height_ratios=[3, 1], hspace=0.0)
            top = fig.add_subplot(inner[0])
            bot = fig.add_subplot(inner[1], sharex=top)
            plt.setp(top.get_xticklabels(), visible=False)
        else:
            top, bot = fig.add_subplot(outer[r, c]), None
        axes.append((top, bot))
    fig.suptitle(title, fontsize=12, y=0.995)
    fig.subplots_adjust(top=1 - 0.55 / fig.get_figheight(), bottom=0.75 / fig.get_figheight(),
                        left=0.05, right=0.99)
    return fig, axes


def stamp(fig, lines: list[str]) -> None:
    fig.text(0.5, 0.005, "   |   ".join(lines), ha="center", va="bottom", fontsize=8, color="0.3")


def draw_slice(top, bot, g: pd.DataFrame, label: str, xlabel: str, ylabel: str, with_data: bool,
               sim_col="sim", sim_err="sim_stat") -> None:
    filled = g[(g.n_pions.fillna(0) > 0)]
    xerr = None if g.xerr_lo.isna().all() else [filled.xerr_lo, filled.xerr_hi]
    if with_data:
        for sub, style, lab in ((g[g.skip != "excluded_no_unique_edges"], DATA_STYLE, "data (stat + per-bin syst)"),
                                (g[g.skip == "excluded_no_unique_edges"], dict(DATA_STYLE, color="0.6"),
                                 "data, bin excluded")):
            if len(sub):
                dx = None if sub.xerr_lo.isna().all() else [sub.xerr_lo, sub.xerr_hi]
                top.errorbar(sub.x, sub.data, yerr=np.hypot(sub.data_stat, sub.data_syst), xerr=dx,
                             label=lab, **style)
    if len(filled):
        top.errorbar(filled.x, filled[sim_col], yerr=filled[sim_err], xerr=xerr, label="Geant4", **SIM_STYLE)
    top.set_yscale("log")
    top.text(0.96, 0.92, label, transform=top.transAxes, ha="right", va="top", fontsize=9)
    top.set_ylabel(ylabel, fontsize=8)
    top.tick_params(labelsize=7)
    if bot is None:
        top.set_xlabel(xlabel, fontsize=8)
        return
    u = g[g.skip == ""]
    if len(u):
        r = u.sim / u.data
        rerr = r * np.sqrt((u.sim_stat / u.sim) ** 2 + (u.data_stat ** 2 + u.data_syst ** 2) / u.data ** 2)
        bot.errorbar(u.x, r, yerr=rerr, xerr=None if u.xerr_lo.isna().all() else [u.xerr_lo, u.xerr_hi],
                     **SIM_STYLE)
        ov = u[u.overlapping]
        if len(ov):
            bot.plot(ov.x, ov.sim / ov.data, "o", mfc="none", mec="tab:blue", ms=7, label="overlapping bin")
    bot.axhline(1, color="0.4", lw=0.8, ls="--")
    bot.set_yscale("log", nonpositive="mask")
    bot.set_ylim(0.05, 50)
    bot.set_ylabel("sim/data", fontsize=8)
    bot.set_xlabel(xlabel, fontsize=8)
    bot.tick_params(labelsize=7)


def legend(fig, with_data: bool, na49: bool = False) -> None:
    """One legend for the whole figure (the first panel may have no simulated points)."""
    from matplotlib.lines import Line2D
    h = [Line2D([], [], **{k: v for k, v in SIM_STYLE.items() if k not in ("elinewidth", "capsize")},
                label="Geant4 (stat)")]
    if with_data:
        h += [Line2D([], [], **{k: v for k, v in DATA_STYLE.items() if k not in ("elinewidth", "capsize")},
                     label="data (stat + per-bin syst)")]
    if with_data and na49:
        h += [Line2D([], [], **{**{k: v for k, v in DATA_STYLE.items() if k not in ("elinewidth", "capsize")},
                                "color": "0.6"}, label="data, bin excluded (NA49)"),
              Line2D([], [], marker="o", lw=0, mfc="none", mec="tab:blue", ms=7,
                     label="overlapping bin, correlated (NA49 ratio)")]
    fig.legend(handles=h, loc="upper right", ncol=len(h), fontsize=8, frameon=False,
               bbox_to_anchor=(0.99, 1 - 0.3 / fig.get_figheight()))


def save(fig, out: Path, pdf: bool) -> list[Path]:
    paths = [out.with_suffix(".png")]
    fig.savefig(paths[0], dpi=110)
    if pdf:
        paths.append(out.with_suffix(".pdf"))
        fig.savefig(paths[1])
    plt.close(fig)
    for p in paths:
        log(f"wrote {p}")
    return paths


def git_commit() -> str:
    try:
        c = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                           capture_output=True, text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(ROOT), "diff", "--quiet", "HEAD", "--", ".", ":(exclude)documents/benchmarks.md", ":(exclude)results"]).returncode != 0
        # The pipeline's own records (benchmarks.md, results/) do not make an output "dirty"
        return c + ("+dirty" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--hist-dir", type=Path, default=ROOT / "results/hist")
    ap.add_argument("--data-dir", type=Path, default=ROOT / "data/processed")
    ap.add_argument("--fig-dir", type=Path, default=ROOT / "results/figures")
    ap.add_argument("--bench-dir", type=Path, default=ROOT / "results/benchmarks")
    ap.add_argument("--n-protons", type=int, default=1000)
    ap.add_argument("--n-chunks", type=int, default=1, help="selects the run tag N<N>_c<k> of stage 04")
    ap.add_argument("--no-pdf", action="store_true")
    args = ap.parse_args()
    for a in ("hist_dir", "data_dir", "fig_dir", "bench_dir"):
        setattr(args, a, getattr(args, a).resolve())
    args.fig_dir.mkdir(parents=True, exist_ok=True)
    args.bench_dir.mkdir(parents=True, exist_ok=True)
    N = args.n_protons
    T = f"N{N}" if args.n_chunks == 1 else f"N{N}_c{args.n_chunks}"     # run tag of stage 04
    commit, today = git_commit(), dt.date.today().isoformat()
    test_tag = (f"functional test, N={N} protons per energy - not a physics result" if N < 10**6
                else f"N={N:.0e} protons per energy" + (f" in {args.n_chunks} chunks" if args.n_chunks > 1 else ""))
    rows, slice_rows, bin_rows = [], [], []

    def keep(m, p, charge, dataset, slice_name):
        for r in slice_ratios(m, slice_name):
            slice_rows.append(dict(beam_momentum_GeV_c=p, particle=f"pi_{charge}", dataset=dataset, **r))
        b = bin_table(m)
        b.insert(0, "dataset", dataset); b.insert(0, "particle", f"pi_{charge}"); b.insert(0, "beam_momentum_GeV_c", p)
        bin_rows.append(b)

    def check_meta(meta: dict, p: int, path: str):
        if meta["n_beam"] != N:
            raise CompareError(f"{path}: N_beam = {meta['n_beam']}, expected {N}")
        if abs(meta["p_beam"] - p) > 1e-3:
            raise CompareError(f"{path}: p_beam = {meta['p_beam']}, expected {p}")

    for charge, clabel in CHARGES.items():
        # ---- 158 GeV/c vs NA49 ----
        sim, meta = read_hist(args.hist_dir / f"sim_158gev_pi_{charge}_na49_{T}.csv")
        check_meta(meta, 158, "158 GeV/c NA49 histogram")
        m = match_na49(sim, pd.read_csv(args.data_dir / f"na49_158gev_pi_{charge}.csv"))
        slices = sorted(m.slice.unique())
        fig, axes = grid(len(slices), 5, True,
                         f"p+C $\\to$ {clabel} X at 158 GeV/c: Geant4 {meta['physics']} vs NA49  "
                         f"[{test_tag}]")
        for (top, bot), xf in zip(axes, slices):
            draw_slice(top, bot, m[m.slice == xf], f"$x_F$ = {xf:g}", r"$p_T$ [GeV/c]",
                       r"$E\,d^3\sigma/dp^3$ [mb/(GeV$^2$/c$^3$)]", True)
        legend(fig, True, na49=True)
        stamp(fig, [f"Geant4 normalised to sigma = 226.3 mb / N_prod = {meta['n_prod']}",
                    NA49_SYST_SRC + "; error bars: stat + per-bin syst",
                    "grey: excluded bins (no unique edges); blue rings: overlapping bins (correlated)",
                    f"git {commit}, {today}"])
        save(fig, args.fig_dir / f"compare_158gev_pi_{charge}_na49_{T}", not args.no_pdf)
        keep(m, 158, charge, "NA49_2007_158GeV", "xF")
        rows.append(dict(beam_momentum_GeV_c=158, particle=f"pi_{charge}", dataset="NA49_2007_158GeV",
                         observable="E d3sigma/dp3", **agreement(m), n_beam=N, n_chunks=args.n_chunks,
                         n_prod=meta["n_prod"], physics_list=meta["physics"], data_syst=NA49_SYST_SRC,
                         note="6 overlapping NA49 bins (x_F 0.125/0.15, p_T 0.4/0.5/0.6) have correlated "
                              "sim errors, ignored in chi2; 6 bins excluded (no unique edges)"))

        # ---- 31 GeV/c vs NA61 ----
        sim, meta = read_hist(args.hist_dir / f"sim_31gev_pi_{charge}_na61_{T}.csv")
        check_meta(meta, 31, "31 GeV/c NA61 histogram")
        m = match_na61(sim, pd.read_csv(args.data_dir / f"na61_31gev_pi_{charge}.csv"))
        slices = sorted(m.slice.unique())
        fig, axes = grid(len(slices), 5, True,
                         f"p+C $\\to$ {clabel} X at 31 GeV/c: Geant4 {meta['physics']} vs NA61/SHINE  "
                         f"[{test_tag}]")
        for (top, bot), th in zip(axes, slices):
            draw_slice(top, bot, m[m.slice == th], f"{th[0]:g}-{th[1]:g} mrad", r"$p$ [GeV/c]",
                       r"$d\sigma/dp$ [mb/(GeV/c)]", True)
        legend(fig, True)
        stamp(fig, [f"Geant4 normalised to sigma_prod = 229.3 mb / N_prod = {meta['n_prod']}",
                    NA61_SYST_SRC + "; " + NA61_NORM_SRC, "dsigma/dp integrated over each theta bin",
                    f"git {commit}, {today}"])
        save(fig, args.fig_dir / f"compare_31gev_pi_{charge}_na61_{T}", not args.no_pdf)
        keep(m, 31, charge, "NA61SHINE_2011_31GeV", "theta_mrad")
        rows.append(dict(beam_momentum_GeV_c=31, particle=f"pi_{charge}", dataset="NA61SHINE_2011_31GeV",
                         observable="dsigma/dp", **agreement(m), n_beam=N, n_chunks=args.n_chunks,
                         n_prod=meta["n_prod"], physics_list=meta["physics"],
                         data_syst=NA61_SYST_SRC + "; " + NA61_NORM_SRC, note=""))

        # ---- 120 GeV/c: simulation only, absolute normalisation ----
        for grid_name, data_file, xlabel, ylabel, sl_label in (
                ("na49", f"na49_158gev_pi_{charge}.csv", r"$p_T$ [GeV/c]",
                 r"$E\,d^3\sigma/dp^3$ [mb/(GeV$^2$/c$^3$)]", lambda s: f"$x_F$ = {s:g}"),
                ("na61", f"na61_31gev_pi_{charge}.csv", r"$p$ [GeV/c]",
                 r"$d\sigma/dp$ [mb/(GeV/c)]", lambda s: f"{s[0]:g}-{s[1]:g} mrad")):
            sim, meta = read_hist(args.hist_dir / f"sim_120gev_pi_{charge}_{grid_name}_{T}.csv")
            check_meta(meta, 120, f"120 GeV/c {grid_name} histogram")
            d = pd.read_csv(args.data_dir / data_file)
            m = match_na49(sim, d) if grid_name == "na49" else match_na61(sim, d)
            m = m[m.skip != "excluded_no_unique_edges"]       # data columns are not drawn
            s = sim.copy()
            if grid_name == "na49":
                key = ["k_xf", "k_pt"]
                s["k_xf"], s["k_pt"] = s.xF.round(6), s.pT_GeV_c.round(6)
            else:
                key = ["theta_low_mrad", "theta_high_mrad", "p_low_GeV_c", "p_high_GeV_c"]
            m = m.merge(s[key + ["value_absolute", "stat_uncertainty_absolute"]], on=key, how="left")
            if m.value_absolute.isna().any():
                raise CompareError(f"120 GeV/c {grid_name}: absolute values missing for some bins")
            slices = sorted(m.slice.unique())
            fig, axes = grid(len(slices), 5, False,
                             f"p+C $\\to$ {clabel} X at 120 GeV/c: Geant4 prediction ({meta['physics']}), "
                             f"no data  [{test_tag}]")
            for (top, _), sl in zip(axes, slices):
                draw_slice(top, None, m[m.slice == sl], sl_label(sl), xlabel, ylabel, False,
                           sim_col="value_absolute", sim_err="stat_uncertainty_absolute")
            legend(fig, False)
            stamp(fig, ["absolute normalisation 1/(N_beam n L): n = 8.925e22 cm^-3, L = 0.7 cm "
                        f"(no sigma measured at 120 GeV/c); {grid_name.upper()} binning",
                        f"git {commit}, {today}"])
            save(fig, args.fig_dir / f"sim_120gev_pi_{charge}_{grid_name}grid_{T}", not args.no_pdf)

    acc = pd.DataFrame(rows)
    acc.insert(0, "date", today)
    acc.insert(1, "git_commit", commit)
    out = args.bench_dir / f"accuracy_test_{T}.csv"
    with out.open("w") as f:
        f.write(f"# Stage-05 agreement, {test_tag}. chi2 = min over lambda of sum (data-(1+eps*lambda)*sim)^2/"
                f"(data_stat^2+data_syst_uncorr^2+sim_stat^2) + lambda^2 over bins where sim and data are both "
                f"filled, eps = the paper's correlated normalisation (norm_rel); norm_pull = best lambda; "
                f"chi2_uncorr_only = the same without the normalisation term; ndf = bins used. "
                f"mean_ratio = mean of sim/data over the same bins (error = std/sqrt(n)); biased high at low N "
                f"because only bins that caught a pion are used. integrated_ratio = sum(sim*binsize)/"
                f"sum(data*binsize) over all placed bins, empty sim bins as 0; integrated_ratio_err = sim stat (+) "
                f"data stat+uncorrelated syst, in quadrature over bins; the normalisation (norm_rel) is not included. "
                f"See documents/analysis_plan.md section 8.\n")
        acc.to_csv(f, index=False, float_format="%.6g")
    log(f"wrote {out.relative_to(ROOT)}")
    sl = pd.DataFrame(slice_rows)
    sl.insert(0, "git_commit", commit); sl.insert(0, "date", today); sl.insert(2, "run_tag", T)
    sout = args.bench_dir / f"slices_{T}.csv"
    with sout.open("w") as f:
        f.write(f"# Stage-05 per-slice integrated sim/data ratios, {test_tag}: sum(sim*binsize)/sum(data*binsize) "
                f"over the placed bins of each slice (x_F at 158 GeV/c, theta [mrad] at 31 GeV/c); errors as for "
                f"integrated_ratio in accuracy_test_{T}.csv; correlated normalisation (2.5%) not included.\n")
        sl.to_csv(f, index=False, float_format="%.6g")
    log(f"wrote {sout.relative_to(ROOT)}")
    bt = pd.concat(bin_rows, ignore_index=True)
    bout = args.hist_dir / f"compare_bins_{T}.csv"
    with bout.open("w") as f:
        f.write(f"# Stage-05 matched bins, {test_tag}. data_total = stat (+) uncorrelated syst (+) normalisation; "
                f"data_uncorr = stat (+) uncorrelated syst; sim_rel_stat = sim_stat/sim (inf if no pion in the bin).\n")
        bt.to_csv(f, index=False, float_format="%.6g")
    log(f"wrote {bout.relative_to(ROOT)}")
    for r in rows:
        log(f"{r['beam_momentum_GeV_c']:>3} GeV/c {r['particle']:8s}: used {r['n_bins_used']}/{r['n_bins_total']} bins "
            f"(skipped {r['n_bins_skipped']}: {r['n_skipped_sim_empty']} sim empty, {r['n_skipped_excluded']} excluded; "
            f"{r['n_overlapping_used']} overlapping used), chi2/ndf = {r['chi2']:.1f}/{r['ndf']} = {r['chi2_ndf']:.2f}, "
            f"mean sim/data = {r['mean_ratio']:.3f} ± {r['mean_ratio_err']:.3f}; "
            f"all-bins integral sim/data = {r['integrated_ratio']:.3f} ± {r['integrated_ratio_err']:.3f}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except CompareError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
