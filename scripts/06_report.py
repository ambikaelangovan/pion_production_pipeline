#!/usr/bin/env python3
"""Stage 06: the report. How does pion production in p+C change from 31 to 120 to 158 GeV/c?

Reads the stage-04/05 outputs of one run (tag N<N> or N<N>_c<k>) and the NA49 158 GeV/c
p_T-integrated data, and writes to --out-dir (default results/report/):
  multiplicity_vs_momentum.png  <n_pi+>, <n_pi-> per production interaction vs beam momentum:
                                all x_F, and -0.1 <= x_F < 0.5 with NA49's 3.279 / 2.909 there
  mean_pt_vs_momentum.png       <p_T> vs beam momentum: all x_F, and NA49's x_F range
                                (-0.05..0.5, same trapezoid rule for simulation and data)
  dndxf_pi_plus.png, dndxf_pi_minus.png
                                dn/dx_F for the three momenta, NA49 at 158 GeV/c overlaid
  ratio_vs_xf.png               pi-/pi+ vs x_F for the three momenta, NA49 at 158 GeV/c
  summary.md                    the numbers, a one-line caption per figure, the agreement
                                with data from stage 05 and the open-issue note

Simulation errors are statistical. Multiplicity errors use the per-interaction spread
(stage 04); <p_T> errors treat pions as independent. NA49's dn/dx_F, <p_T> and ratio errors
are its statistical errors (Table 6); its multiplicities come without an uncertainty.
Any failed check exits with status 1.
"""

from __future__ import annotations

import argparse
import datetime as dt
import math
import re
import subprocess
import sys
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
MOMENTA = (31, 120, 158)
CHARGES = {"plus": r"$\pi^+$", "minus": r"$\pi^-$"}
UNI = {"plus": "π⁺", "minus": "π⁻"}
# Beam momentum is ordered, so one hue light -> dark (reference palette blue ramp, steps
# 300/500/700); each momentum also has its own line style and marker.
P_STYLE = {31: dict(color="#6da7ec", ls=":", marker="^"),
           120: dict(color="#256abf", ls="--", marker="s"),
           158: dict(color="#0d366b", ls="-", marker="o")}
SIM_COLOR = "#eb6834"         # simulation series where momentum is the x axis
DATA_STYLE = dict(color="black", marker="D", ms=6, mfc="white", lw=0, elinewidth=1, capsize=0, zorder=5)
NA49_WINDOW = (-0.1, 0.5)     # pcpaper.tex Sect. 9
FUNCTIONAL_N = 10_000_000     # below this the figures are labelled as a functional test


class ReportError(RuntimeError):
    """A consistency check failed."""


def log(msg: str) -> None:
    print(f"[{dt.datetime.now():%Y-%m-%d %H:%M:%S}] {msg}", flush=True)


def git_commit() -> str:
    try:
        c = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                           capture_output=True, text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(ROOT), "diff", "--quiet", "HEAD", "--", ".",
                                ":(exclude)documents/benchmarks.md", ":(exclude)results"]).returncode != 0
        return c + ("+dirty" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def read_csv(path: Path) -> tuple[pd.DataFrame, str]:
    if not path.is_file():
        raise ReportError(f"missing {path}")
    head = "".join(l for l in path.open() if l.startswith("#"))
    return pd.read_csv(path, comment="#"), head


def run_tag(n: int, k: int) -> str:
    return f"N{n}" if k == 1 else f"N{n}_c{k}"


# --- derived quantities --------------------------------------------------------------------
def rebin(h: pd.DataFrame, edges: np.ndarray) -> pd.DataFrame:
    """Sum the stage-04 0.005-wide x_F bins into coarser bins; edges must lie on the fine grid."""
    fine = h[np.isfinite(h.xF_low) & np.isfinite(h.xF_high)]
    lo = fine.xF_low.to_numpy()
    idx = np.searchsorted(edges, lo + 1e-9, side="right") - 1
    if not np.all(np.isin(np.round(edges, 6), np.round(np.r_[lo, fine.xF_high.iloc[-1]], 6))):
        raise ReportError("display edges are not on the stage-04 x_F grid")
    ok = (idx >= 0) & (idx < len(edges) - 1)
    out = pd.DataFrame({"xF_low": edges[:-1], "xF_high": edges[1:]})
    for col in ("n_pions", "sum_pT", "sum_pT2"):
        out[col] = np.bincount(idx[ok], fine[col].to_numpy()[ok], minlength=len(edges) - 1)
    out["xF"] = (out.xF_low + out.xF_high) / 2
    out["width"] = out.xF_high - out.xF_low
    return out


def window_sum(h: pd.DataFrame, lo: float, hi: float) -> pd.DataFrame:
    m = (h.xF_low >= lo - 1e-9) & (h.xF_high <= hi + 1e-9)
    return h[m]


def trapezoid(x: np.ndarray, y: np.ndarray) -> float:
    return float(np.sum((x[1:] - x[:-1]) * (y[1:] + y[:-1]) / 2))


def sim_at_points(h: pd.DataFrame, n_prod: int, x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Simulated dn/dx_F and <p_T> at points x, from 0.005-wide bins centred on each point
    (half of each neighbouring stage-04 bin pair), so that they compare with NA49's table."""
    fine = h[np.isfinite(h.xF_low) & np.isfinite(h.xF_high)].reset_index(drop=True)
    dn, mpt = [], []
    for xv in x:
        # the two fine bins that touch xv: [xv-0.005, xv) and [xv, xv+0.005); use both (0.01 wide)
        m = (fine.xF_low >= xv - 0.005 - 1e-9) & (fine.xF_high <= xv + 0.005 + 1e-9)
        g = fine[m]
        if len(g) != 2:
            raise ReportError(f"x_F = {xv} is not on the stage-04 grid")
        dn.append(g.n_pions.sum() / (n_prod * 0.01))
        mpt.append(g.sum_pT.sum() / g.n_pions.sum() if g.n_pions.sum() else np.nan)
    return np.array(dn), np.array(mpt)


# --- figures -------------------------------------------------------------------------------
def finish(fig, ax_list, path: Path, caption: str, stamp: str, functional: bool) -> None:
    for ax in ax_list:
        ax.grid(True, color="0.88", lw=0.6)
        ax.set_axisbelow(True)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.tick_params(labelsize=9)
    if functional:
        fig.text(0.5, 0.5, "functional test", ha="center", va="center", fontsize=40, color="0.85",
                 rotation=20, zorder=0)
    # caption and stamp wrapped to the figure width (~0.55 em per character), axes moved up to fit
    w_in, h_in = fig.get_size_inches()
    cap = textwrap.wrap(caption, int(w_in * 72 / (0.55 * 9)))
    stp = textwrap.wrap(stamp, int(w_in * 72 / (0.62 * 7)))
    y = 0.08                                                     # inches from the bottom
    fig.text(0.01, y / h_in, "\n".join(stp), ha="left", va="bottom", fontsize=7, color="0.4")
    y += len(stp) * 7 * 1.25 / 72 + 0.06
    fig.text(0.01, y / h_in, "\n".join(cap), ha="left", va="bottom", fontsize=9)
    y += len(cap) * 9 * 1.25 / 72 + 0.55                         # + room for the x-axis label
    fig.subplots_adjust(bottom=y / h_in)
    fig.savefig(path, dpi=110)
    plt.close(fig)
    log(f"wrote {path}")


def fig_vs_momentum(rows: pd.DataFrame, na49: dict, key: str, ylabel: str, title: str,
                    win_label: str, path: Path, caption: str, stamp: str, functional: bool) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(9, 5.0))
    fig.subplots_adjust(left=0.08, right=0.98, top=0.78, wspace=0.28)
    for ax, charge in zip(axes, ("plus", "minus")):
        r = rows[rows.charge == charge]
        ax.errorbar(r.p, r[f"{key}_all"], yerr=r[f"{key}_all_err"], color=SIM_COLOR, ls="-", marker="o",
                    ms=7, lw=2, label="Geant4, all $x_F$")
        ax.errorbar(r.p, r[f"{key}_win"], yerr=r[f"{key}_win_err"], color=SIM_COLOR, ls="--", marker="s",
                    ms=7, mfc="white", lw=2, label=f"Geant4, {win_label}")
        if charge in na49:
            v, e = na49[charge]
            ax.errorbar([158], [v], yerr=None if e is None else [e], label=f"NA49, {win_label}", **DATA_STYLE)
        ax.set_xticks(MOMENTA)
        ax.set_xlim(15, 175)
        ax.set_xlabel("beam momentum [GeV/c]", fontsize=10)
        ax.set_ylabel(ylabel, fontsize=10)
        ax.set_title(CHARGES[charge], fontsize=11, loc="left")
    h, l = axes[0].get_legend_handles_labels()
    fig.suptitle(title, fontsize=12, y=0.985, x=0.01, ha="left", va="top")
    fig.legend(h, l, loc="upper left", ncol=3, fontsize=9, frameon=False, bbox_to_anchor=(0.0, 0.93))
    finish(fig, axes, path, caption, stamp, functional)


def fig_dndxf(hists: dict, n_prod: dict, data: pd.DataFrame, charge: str, path: Path,
              caption: str, stamp: str, functional: bool) -> None:
    edges = np.round(np.r_[np.arange(-1.0, -0.2, 0.05), np.arange(-0.2, 0.2, 0.01), np.arange(0.2, 1.0001, 0.05)], 6)
    fig, ax = plt.subplots(figsize=(8, 5.6))
    fig.subplots_adjust(left=0.1, right=0.98, top=0.92)
    for p in MOMENTA:
        b = rebin(hists[(p, charge)], edges)
        dn = b.n_pions / (n_prod[p] * b.width)
        err = np.sqrt(b.n_pions) / (n_prod[p] * b.width)
        st = P_STYLE[p]
        ax.stairs(dn, edges, color=st["color"], ls=st["ls"], lw=2, label=f"Geant4, {p} GeV/c")
        ax.errorbar(b.xF, dn, yerr=err, color=st["color"], lw=0, elinewidth=1)
    d = data[data.particle == ("pi+" if charge == "plus" else "pi-")]
    ax.errorbar(d.xF, d.dn_dxF, yerr=d.dn_dxF * d.dn_dxF_stat_percent / 100, label="NA49, 158 GeV/c (stat)",
                **dict(DATA_STYLE, ms=4.5))
    ax.set_yscale("log")
    ax.set_xlim(-1, 1)
    ax.set_xlabel(r"$x_F$ (Feynman x, c.m. of beam proton + one target nucleon)", fontsize=10)
    ax.set_ylabel(rf"$dn/dx_F$ of {CHARGES[charge]} per production interaction", fontsize=10)
    ax.legend(fontsize=9, frameon=False, loc="upper right")
    ax.set_title(rf"{CHARGES[charge]} longitudinal distribution in p+C", fontsize=12, loc="left")
    finish(fig, [ax], path, caption, stamp, functional)


RATIO_EDGES = np.array([-1, -0.6, -0.4, -0.3, -0.2, -0.15, -0.1, -0.07, -0.05, -0.03, -0.01, 0.01, 0.03,
                        0.05, 0.07, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0])


def ratio_table(hists: dict) -> pd.DataFrame:
    out = []
    for p in MOMENTA:
        bp, bm = rebin(hists[(p, "plus")], RATIO_EDGES), rebin(hists[(p, "minus")], RATIO_EDGES)
        with np.errstate(divide="ignore", invalid="ignore"):
            r = bm.n_pions / bp.n_pions
            e = r * np.sqrt(1 / bm.n_pions + 1 / bp.n_pions)
        out.append(pd.DataFrame(dict(p=p, xF_low=bp.xF_low, xF_high=bp.xF_high, xF=bp.xF,
                                     n_pi_plus=bp.n_pions, n_pi_minus=bm.n_pions, ratio=r, err=e)))
    return pd.concat(out, ignore_index=True)


def fig_ratio(rt: pd.DataFrame, data: pd.DataFrame, path: Path, caption: str, stamp: str, functional: bool) -> None:
    fig, ax = plt.subplots(figsize=(8, 5.6))
    fig.subplots_adjust(left=0.1, right=0.98, top=0.92)
    offs = {31: -0.006, 120: 0.0, 158: 0.006}       # small x offsets so error bars do not overlap
    for p in MOMENTA:
        g = rt[(rt.p == p) & (rt.n_pi_plus >= 25) & (rt.n_pi_minus >= 25)]
        st = P_STYLE[p]
        ax.errorbar(g.xF + offs[p], g.ratio, yerr=g.err, color=st["color"], ls=st["ls"], marker=st["marker"],
                    ms=6, lw=1.5, label=f"Geant4, {p} GeV/c")
    dp = data[data.particle == "pi+"].set_index("xF")
    dm = data[data.particle == "pi-"].set_index("xF")
    r = dm.dn_dxF / dp.dn_dxF
    e = r * np.hypot(dm.dn_dxF_stat_percent, dp.dn_dxF_stat_percent) / 100
    ax.errorbar(r.index, r, yerr=e, label="NA49, 158 GeV/c (stat)", **dict(DATA_STYLE, ms=4.5))
    ax.axhline(1, color="0.5", lw=0.8)
    ax.set_xlim(-1, 1)
    ax.set_ylim(0, 1.3)
    ax.set_xlabel(r"$x_F$", fontsize=10)
    ax.set_ylabel(r"$\pi^-/\pi^+$ (ratio of yields in each $x_F$ bin)", fontsize=10)
    ax.legend(fontsize=9, frameon=False, loc="lower left")
    ax.set_title(r"$\pi^-/\pi^+$ ratio vs $x_F$ in p+C", fontsize=12, loc="left")
    finish(fig, [ax], path, caption, stamp, functional)


# --- main ----------------------------------------------------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--hist-dir", type=Path, default=ROOT / "results/hist")
    ap.add_argument("--bench-dir", type=Path, default=ROOT / "results/benchmarks")
    ap.add_argument("--data-dir", type=Path, default=ROOT / "data/processed")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "results/report")
    ap.add_argument("--n-protons", type=int, required=True)
    ap.add_argument("--n-chunks", type=int, default=1)
    args = ap.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    tag = run_tag(args.n_protons, args.n_chunks)
    commit, today = git_commit(), dt.date.today().isoformat()
    functional = args.n_protons < FUNCTIONAL_N
    stamp = f"Geant4 FTFP_BERT via g4na49, N = {args.n_protons:.0e} protons per momentum (run {tag}), git {commit}, {today}"
    if functional:
        stamp = "FUNCTIONAL TEST, not a physics result | " + stamp

    summ, shead = read_csv(args.hist_dir / f"summary_{tag}.csv")
    xf, _ = read_csv(args.hist_dir / f"xf_{tag}.csv")
    acc, _ = read_csv(args.bench_dir / f"accuracy_test_{tag}.csv")
    integ, _ = read_csv(args.data_dir / "na49_158gev_integrated.csv")
    mult49, _ = read_csv(args.data_dir / "na49_158gev_multiplicity.csv")
    summ = summ.set_index("beam_momentum_GeV_c")
    if sorted(summ.index) != list(MOMENTA):
        raise ReportError(f"summary_{tag}.csv has momenta {list(summ.index)}, expected {MOMENTA}")
    if (mult49.xF_min.iloc[0], mult49.xF_max.iloc[0]) != NA49_WINDOW:
        raise ReportError(f"NA49 multiplicity window {mult49.xF_min.iloc[0]}..{mult49.xF_max.iloc[0]} != {NA49_WINDOW}")

    hists, n_prod = {}, {}
    for p in MOMENTA:
        n_prod[p] = int(summ.at[p, "n_prod"])
        for c in ("plus", "minus"):
            h = xf[(xf.beam_momentum_GeV_c == p) & (xf.particle == f"pi_{c}")].reset_index(drop=True)
            if len(h) != 402 or int(h.n_pions.sum()) != int(summ.at[p, f"n_pi_{c}"]):
                raise ReportError(f"xf_{tag}.csv p={p} pi_{c}: {len(h)} bins / {h.n_pions.sum()} pions do not "
                                  f"match summary ({summ.at[p, f'n_pi_{c}']})")
            win = window_sum(h, *NA49_WINDOW).n_pions.sum()
            if int(win) != int(summ.at[p, f"n_pi_{c}_na49win"]):
                raise ReportError(f"p={p} pi_{c}: x_F window sum {win} != summary {summ.at[p, f'n_pi_{c}_na49win']}")
            hists[(p, c)] = h

    # NA49 Table 6 x_F points, and <p_T> / dn/dx_F over -0.05..0.5 by the same trapezoid rule
    xs = np.sort(integ[integ.particle == "pi+"].xF.to_numpy())
    rows = []
    na49_mult, na49_pt = {}, {}
    for c in ("plus", "minus"):
        d = integ[integ.particle == ("pi+" if c == "plus" else "pi-")].sort_values("xF")
        if not np.allclose(d.xF, xs):
            raise ReportError("NA49 Table 6: pi+ and pi- x_F points differ")
        num = trapezoid(xs, d.mean_pT_GeV_c.to_numpy() * d.dn_dxF.to_numpy())
        den = trapezoid(xs, d.dn_dxF.to_numpy())
        na49_pt[c] = (num / den, None)
        na49_mult[c] = (float(mult49[mult49.particle == ("pi+" if c == "plus" else "pi-")].mean_multiplicity.iloc[0]), None)
        for p in MOMENTA:
            h = hists[(p, c)]
            dn, mpt = sim_at_points(h, n_prod[p], xs)
            n = h.n_pions.sum()
            mean_all = h.sum_pT.sum() / n
            rows.append(dict(
                p=p, charge=c,
                mult_all=summ.at[p, f"mult_pi_{c}"], mult_all_err=summ.at[p, f"mult_pi_{c}_err"],
                mult_win=summ.at[p, f"mult_pi_{c}_na49win"], mult_win_err=summ.at[p, f"mult_pi_{c}_na49win_err"],
                pt_all=mean_all, pt_all_err=summ.at[p, f"mean_pT_pi_{c}_err"],
                # trapezoid estimate; its statistical error is below 0.1% at N >= 1e7 and is not drawn
                pt_win=trapezoid(xs, mpt * dn) / trapezoid(xs, dn), pt_win_err=0.0,
                trap_mult=trapezoid(xs, dn)))
            if not math.isclose(mean_all, summ.at[p, f"mean_pT_pi_{c}_GeV_c"], rel_tol=1e-5):   # summary has 6 digits
                raise ReportError(f"p={p} pi_{c}: <p_T> from xf csv {mean_all} != summary")
        na49_trap = den     # (pi- after the loop; logged below as a cross-check)
    res = pd.DataFrame(rows)
    rt = ratio_table(hists)

    def val(p, c, k):
        return float(res[(res.p == p) & (res.charge == c)][k].iloc[0])

    # --- captions (plain language, numbers from this run) --------------------------------
    def trend(v: list[float]) -> str:
        return "rises" if v[0] < v[1] < v[2] else "falls" if v[0] > v[1] > v[2] else "is not monotonic"

    def arrow(v: list[float], fmt: str = ".2f") -> str:
        return " → ".join(f"{x:{fmt}}" for x in v)

    cap = {}
    mp = [val(p, "plus", "mult_all") for p in MOMENTA]
    mm = [val(p, "minus", "mult_all") for p in MOMENTA]
    cap["multiplicity"] = (
        f"Pions per production interaction from 31 to 120 to 158 GeV/c: π⁺ {arrow(mp)} ({trend(mp)}), "
        f"π⁻ {arrow(mm)} ({trend(mm)}). Inside NA49's range −0.1 ≤ x_F < 0.5 Geant4 gives "
        f"{val(158,'plus','mult_win'):.2f} π⁺ and {val(158,'minus','mult_win'):.2f} π⁻ at 158 GeV/c; NA49 measures "
        f"{na49_mult['plus'][0]:.3f} and {na49_mult['minus'][0]:.3f} "
        f"({val(158,'plus','mult_win')/na49_mult['plus'][0]:.2f}× and {val(158,'minus','mult_win')/na49_mult['minus'][0]:.2f}×).")
    pp = [val(p, "plus", "pt_all") for p in MOMENTA]
    pm = [val(p, "minus", "pt_all") for p in MOMENTA]
    cap["mean_pt"] = (
        f"The pions' mean transverse momentum over all x_F {trend(pp)} from {pp[0]:.3f} to {pp[2]:.3f} GeV/c for π⁺ "
        f"({100*(pp[2]/pp[0]-1):+.0f}%) and from {pm[0]:.3f} to {pm[2]:.3f} GeV/c for π⁻ ({100*(pm[2]/pm[0]-1):+.0f}%) "
        f"between 31 and 158 GeV/c. In NA49's range Geant4 gives {val(158,'plus','pt_win'):.3f} (π⁺) and "
        f"{val(158,'minus','pt_win'):.3f} (π⁻) GeV/c at 158 GeV/c; NA49 measures {na49_pt['plus'][0]:.3f} and {na49_pt['minus'][0]:.3f}.")
    for c in ("plus", "minus"):
        pk = [float((rebin(hists[(p, c)], np.array([-0.01, 0.01])).n_pions / (n_prod[p] * 0.02)).iloc[0]) for p in MOMENTA]
        d = integ[integ.particle == ("pi+" if c == "plus" else "pi-")].set_index("xF").dn_dxF
        dn158, _ = sim_at_points(hists[(158, c)], n_prod[158], np.array([0.0, 0.3]))
        cap[f"dndxf_{c}"] = (
            f"How the {UNI[c]} are spread in x_F, the fraction of the c.m. momentum they carry along the beam: "
            f"the central peak (|x_F| < 0.01) {trend(pk)} from {pk[0]:.1f} to {pk[1]:.1f} to {pk[2]:.1f} per unit x_F. "
            f"At 158 GeV/c Geant4 gives {dn158[0]:.1f} at x_F = 0 and {dn158[1]:.2f} at x_F = 0.3; "
            f"NA49 measures {d.loc[0.0]:.1f} and {d.loc[0.3]:.2f}.")
    central = rt[(rt.xF_low >= -0.01 - 1e-9) & (rt.xF_high <= 0.01 + 1e-9)].set_index("p").ratio
    fwd = rt[(np.isclose(rt.xF_low, 0.3)) & (np.isclose(rt.xF_high, 0.4))].set_index("p").ratio
    tot = [summ.at[p, "n_pi_minus"] / summ.at[p, "n_pi_plus"] for p in MOMENTA]
    d_r = integ[integ.particle == "pi-"].set_index("xF").dn_dxF / integ[integ.particle == "pi+"].set_index("xF").dn_dxF
    cap["ratio"] = (
        f"π⁻ per π⁺: over all x_F Geant4 gives {arrow(tot)} at 31, 120, 158 GeV/c; near x_F = 0 "
        f"{arrow([central[p] for p in MOMENTA])} and at 0.3 ≤ x_F < 0.4 {arrow([fwd[p] for p in MOMENTA])}. "
        f"NA49 at 158 GeV/c falls from {d_r.loc[0.0]:.2f} at x_F = 0 to {d_r.loc[0.3]:.2f} at 0.3 and {d_r.loc[0.5]:.2f} at 0.5.")

    out = args.out_dir
    fig_vs_momentum(res, na49_mult, "mult",
                    "pions per production interaction", "Pion multiplicity vs beam momentum, p+C",
                    "$-0.1 \\leq x_F < 0.5$", out / "multiplicity_vs_momentum.png",
                    "Figure 1. " + cap["multiplicity"], stamp, functional)
    fig_vs_momentum(res, na49_pt, "pt",
                    r"mean $p_T$ [GeV/c]", "Mean transverse momentum of pions vs beam momentum, p+C",
                    "$-0.05 \\leq x_F \\leq 0.5$", out / "mean_pt_vs_momentum.png",
                    "Figure 2. " + cap["mean_pt"], stamp, functional)
    for i, c in enumerate(("plus", "minus")):
        fig_dndxf(hists, n_prod, integ, c, out / f"dndxf_pi_{c}.png", f"Figure {3 + i}. " + cap[f"dndxf_{c}"],
                  stamp, functional)
    fig_ratio(rt, integ, out / "ratio_vs_xf.png", "Figure 5. " + cap["ratio"], stamp, functional)

    # --- summary.md ----------------------------------------------------------------------
    a = acc.set_index(["beam_momentum_GeV_c", "particle"])
    L = []
    L.append("# Pion production in p+C at 31, 120 and 158 GeV/c: report\n")
    if functional:
        L.append(f"> **Functional test (N = {args.n_protons}), not a physics result.**\n")
    L.append(f"Run `{tag}`: {args.n_protons:.0e} beam protons per momentum in {args.n_chunks} chunk(s), "
             f"Geant4 11.4.2 FTFP_BERT (g4na49), 0.7 cm carbon target. Git `{commit}`, {today}. "
             f"Written by `scripts/06_report.py` from `results/hist/summary_{tag}.csv`, `results/hist/xf_{tag}.csv`, "
             f"`results/benchmarks/accuracy_test_{tag}.csv` and `data/processed/na49_158gev_{{integrated,multiplicity}}.csv`.\n")
    L.append("**Question:** how does pion production in p+C change as the beam momentum rises from 31 to 120 to "
             "158 GeV/c? The answer below is the simulation's; data exist only at 158 GeV/c (NA49, x_F-integrated "
             "quantities) and 31 GeV/c (NA61/SHINE, (p, θ) spectra only, compared in stage 05).\n")
    L.append("## Numbers\n")
    L.append("Per production interaction. Geant4 errors are statistical; NA49 quotes no uncertainty on its "
             "multiplicities. NA49's ⟨p_T⟩ over −0.05 ≤ x_F ≤ 0.5 is the dn/dx_F-weighted trapezoid integral of "
             "its Table 6, and the Geant4 value in that column uses the same rule on the same 20 x_F points.\n")
    L.append("| | 31 GeV/c | 120 GeV/c | 158 GeV/c | NA49 158 GeV/c |")
    L.append("| --- | --- | --- | --- | --- |")
    L.append(f"| √s per nucleon pair [GeV] | {summ.at[31,'sqrt_s_GeV']:.2f} | {summ.at[120,'sqrt_s_GeV']:.2f} | "
             f"{summ.at[158,'sqrt_s_GeV']:.2f} | 17.27 |")
    L.append(f"| production interactions N_prod | {n_prod[31]} | {n_prod[120]} | {n_prod[158]} | |")
    for c in ("plus", "minus"):
        L.append(f"| ⟨n_{UNI[c]}⟩, all x_F | " + " | ".join(f"{val(p,c,'mult_all'):.4f} ± {val(p,c,'mult_all_err'):.4f}" for p in MOMENTA) + " | |")
        L.append(f"| ⟨n_{UNI[c]}⟩, −0.1 ≤ x_F < 0.5 | " + " | ".join(f"{val(p,c,'mult_win'):.4f} ± {val(p,c,'mult_win_err'):.4f}" for p in MOMENTA)
                 + f" | {na49_mult[c][0]:.3f} |")
    for c in ("plus", "minus"):
        L.append(f"| ⟨p_T⟩ {UNI[c]} [GeV/c], all x_F | " + " | ".join(f"{val(p,c,'pt_all'):.4f} ± {val(p,c,'pt_all_err'):.4f}" for p in MOMENTA) + " | |")
        L.append(f"| ⟨p_T⟩ {UNI[c]} [GeV/c], −0.05 ≤ x_F ≤ 0.5 | " + " | ".join(f"{val(p,c,'pt_win'):.4f}" for p in MOMENTA)
                 + f" | {na49_pt[c][0]:.4f} |")
    L.append(f"| π⁻/π⁺ total | " + " | ".join(f"{summ.at[p,'n_pi_minus']/summ.at[p,'n_pi_plus']:.4f}" for p in MOMENTA)
             + f" | {na49_mult['minus'][0]/na49_mult['plus'][0]:.4f} (−0.1..0.5) |")
    L.append("")
    L.append(f"Geant4 / NA49 at 158 GeV/c for −0.1 ≤ x_F < 0.5: π⁺ {val(158,'plus','mult_win')/na49_mult['plus'][0]:.3f}, "
             f"π⁻ {val(158,'minus','mult_win')/na49_mult['minus'][0]:.3f}. Over all x_F (not what NA49 quotes): "
             f"π⁺ {val(158,'plus','mult_all')/na49_mult['plus'][0]:.3f}, π⁻ {val(158,'minus','mult_all')/na49_mult['minus'][0]:.3f}.\n")
    L.append("## Figures\n")
    figs = [("multiplicity_vs_momentum.png", "Pion multiplicity vs beam momentum", "multiplicity"),
            ("mean_pt_vs_momentum.png", "Mean p_T vs beam momentum", "mean_pt"),
            ("dndxf_pi_plus.png", "dn/dx_F, π⁺", "dndxf_plus"),
            ("dndxf_pi_minus.png", "dn/dx_F, π⁻", "dndxf_minus"),
            ("ratio_vs_xf.png", "π⁻/π⁺ vs x_F", "ratio")]
    for i, (f, t, k) in enumerate(figs, 1):
        L.append(f"**Figure {i}. {t}** (`{f}`). {cap[k]}\n")
        L.append(f"![{t}]({f})\n")
    L.append("## Agreement with data (stage 05)\n")
    L.append("Inside the experiments' bins, from `accuracy_test_" + tag + ".csv`. χ² includes the 2.5% "
             "normalisation as one correlated nuisance; integrated ratio = Σ sim / Σ data over all placed bins.\n")
    L.append("| Dataset | Integrated sim/data | χ²/ndf | normalisation pull |")
    L.append("| --- | --- | --- | --- |")
    for p, ds in ((158, "NA49"), (31, "NA61")):
        for c in ("plus", "minus"):
            lab = UNI[c]
            if (p, f"pi_{c}") not in a.index:
                raise ReportError(f"accuracy_test_{tag}.csv has no row for {p} GeV/c pi_{c}")
            r = a.loc[(p, f"pi_{c}")]
            L.append(f"| {ds} {p} GeV/c {lab} | {r.integrated_ratio:.3f} ± {r.integrated_ratio_err:.3f} | "
                     f"{r.chi2:.0f}/{int(r.ndf)} = {r.chi2_ndf:.1f} | {r.norm_pull:+.1f} |")
    L.append("")
    L.append("## Open issue\n")
    r49 = {c: val(158, c, "mult_win") / na49_mult[c][0] for c in ("plus", "minus")}
    parts = {}
    for c in ("plus", "minus"):
        h = hists[(158, c)]
        back = h[h.xF_high <= NA49_WINDOW[0] + 1e-9].n_pions.sum() / n_prod[158]
        fwd_ = h[h.xF_low >= NA49_WINDOW[1] - 1e-9].n_pions.sum() / n_prod[158]
        parts[c] = (val(158, c, "mult_all") - na49_mult[c][0], back, val(158, c, "mult_win") - na49_mult[c][0], fwd_)
    L.append(
        f"Earlier notes compared the simulation's total multiplicity at 158 GeV/c "
        f"({val(158,'plus','mult_all'):.2f} π⁺, {val(158,'minus','mult_all'):.2f} π⁻ per production interaction) with "
        f"NA49's 3.279 and 2.909, a ratio of {val(158,'plus','mult_all')/na49_mult['plus'][0]:.2f} and "
        f"{val(158,'minus','mult_all')/na49_mult['minus'][0]:.2f}. NA49 quotes those numbers for −0.1 < x_F < 0.5 only "
        f"(pcpaper.tex Sect. 9), so that comparison mixed two ranges. Of the {parts['plus'][0]:.2f} extra π⁺ "
        f"({parts['minus'][0]:.2f} π⁻) per interaction, {parts['plus'][1]:.2f} ({parts['minus'][1]:.2f}) lie at x_F < −0.1 "
        f"and {parts['plus'][3]:.3f} ({parts['minus'][3]:.3f}) at x_F ≥ 0.5, both outside what NA49 integrates, and "
        f"{parts['plus'][2]:.2f} ({parts['minus'][2]:.2f}) inside it. Compared over the same range, Geant4 FTFP_BERT is "
        f"{r49['plus']:.2f}× (π⁺) and {r49['minus']:.2f}× (π⁻) NA49 at 158 GeV/c.\n")
    ir = {c: float(a.loc[(158, f"pi_{c}")].integrated_ratio) for c in ("plus", "minus")}
    cmp_ = "larger" if all(r49[c] > ir[c] for c in r49) else "smaller" if all(r49[c] < ir[c] for c in r49) else "different"
    shape = []
    for c in ("plus", "minus"):
        d = integ[integ.particle == ("pi+" if c == "plus" else "pi-")].set_index("xF").dn_dxF
        sim, _ = sim_at_points(hists[(158, c)], n_prod[158], np.array([0.0, 0.2, 0.4]))
        shape.append(f"{UNI[c]} " + ", ".join(f"{s_ / d.loc[x]:.2f} at x_F = {x:g}" for s_, x in zip(sim, (0.0, 0.2, 0.4))))
    d_r = integ[integ.particle == "pi-"].set_index("xF").dn_dxF / integ[integ.particle == "pi+"].set_index("xF").dn_dxF
    r_sim = rt[(rt.p == 158) & np.isclose(rt.xF_low, 0.3) & np.isclose(rt.xF_high, 0.4)].ratio.iloc[0]
    L.append(
        f"That in-range excess is the open issue. It is {cmp_} than the stage-05 integrated ratios in the table "
        f"above ({ir['plus']:.2f}, {ir['minus']:.2f}), which integrate F = ∫ f dp_T² and so weight each pion by its "
        f"c.m. energy, giving forward pions more weight. Its shape, Geant4 / NA49 for dn/dx_F at 158 GeV/c: "
        f"{'; '.join(shape)}. π⁻/π⁺ at 0.3 ≤ x_F < 0.4: Geant4 {r_sim:.2f}, NA49 {d_r.loc[0.3]:.2f} (x_F = 0.3) and "
        f"{d_r.loc[0.4]:.2f} (x_F = 0.4). Whether this is genuine FTFP_BERT behaviour in Geant4 11.4.2 or comes from "
        f"how g4na49 selects the stored secondaries is not established and is left as future work. The trends "
        f"with beam momentum above are the model's prediction and should not be read as measurements.\n")
    (out / "summary.md").write_text("\n".join(L))
    log(f"wrote {out / 'summary.md'}")
    log(f"NA49 Table 6 trapezoid over -0.05..0.5: pi- dn/dx_F integral {na49_trap:.3f} (quoted -0.1..0.5: "
        f"{na49_mult['minus'][0]}); Geant4 158 same rule: {val(158,'minus','trap_mult'):.3f}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ReportError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
