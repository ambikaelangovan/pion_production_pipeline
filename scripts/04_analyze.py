#!/usr/bin/env python3
"""Stage 04: turn g4na49 output into the NA49 and NA61/SHINE pion observables.

Implements documents/analysis_plan.md. For each beam momentum (31, 120, 158 GeV/c) it reads
<sim-dir>/p<p>GeV_C_N<N>.root, or with --n-chunks k the k chunk files
p<p>GeV_C_N<N>_c<i>of<k>.root, selects production interactions (NA61's definition), and fills
  * NA49 binning (x_F, p_T): invariant cross section E d3sigma/dp3   (158 and 120 GeV/c)
  * NA61 binning (p, theta): dsigma/dp, integrated over each theta bin (31 and 120 GeV/c)
each with the paper normalisation (sigma_norm / N_prod) and the absolute thin-target
cross-check 1 / (N_beam n L). Results go to results/hist/ as CSV (see the plan, section 6).
For the report (stage 06) it also writes xf_<tag>.csv, a full-phase-space x_F histogram of all
pi+/pi- with sum p_T and sum p_T^2 per bin, and adds the mean multiplicity per production
interaction (all x_F and NA49's -0.1 <= x_F < 0.5) and the mean p_T to summary_<tag>.csv.

Chunks are merged before normalising: per bin the raw pion count, sum of weights and sum of
squared weights are added over all chunks, as are N_beam, N_int and N_prod; only then are the
values divided by N_prod (or N_beam n L). Normalised histograms are never averaged. Files are
read in batches (--step entries), so memory does not grow with N. Output names end in the run
tag N<N> (N_CHUNKS=1) or N<N>_c<k>; per-chunk counts go to chunks_<tag>.csv.

Any failed consistency check raises AnalysisError and the script exits with status 1.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import math
import re
import subprocess
import sys
from pathlib import Path

import awkward as ak
import numpy as np
import pandas as pd
import uproot

ROOT = Path(__file__).resolve().parents[1]

# --- constants -----------------------------------------------------------------------------
M_P = 0.938272013          # GeV, G4Proton PDG mass in g4numi_11.4.2.sif (job 625461)
N_AVOGADRO = 6.02214076e23
TARGET_HALF_LENGTH_MM = 3.5          # src/NA49DetectorConstruction.cc:64 (0.7 cm long)
TARGET_LENGTH_CM = 0.7
MB_PER_CM2 = 1e27                    # 1 cm^2 = 1e27 mb
NPART_NEAR_CUT = 140                 # g4na49 drops events with >= 150 secondaries

# Paper cross sections used as sigma_norm (documents/analysis_plan.md, section 5)
SIGMA_NORM = {
    158: (226.3, "NA49 sigma_inel = 226.3 mb, pcpaper.tex:439-440 (treated as production)"),
    31: (229.3, "NA61 sigma_prod = 229.3 mb, submit.tex:1509"),
}
NORM_UNCERTAINTY = {158: "2.5% (pcpaper.tex:440)", 31: "2.5% (submit.tex:1477-1480)"}
NA61_QE_FRACTION_31 = (257.2 - 229.3) / 257.2    # submit.tex:1501, 1509

# NA49 edge rules (analysis_plan.md, section 4): table centres that share one rectangle in
# bin_scheme.eps are excluded; rectangles that overlap are kept as drawn (correlated bins).
# Anything else that cannot be placed is an error.
NA49_N_BINS = 270
NA49_XF_GRID, NA49_PT_GRID = 0.0025, 0.025

# Full-phase-space x_F histogram for the report (stage 06): 400 bins of 0.005 over
# -1 <= x_F < 1 plus an underflow and an overflow bin, all pions of production interactions.
XF_EDGES = np.round(np.linspace(-1.0, 1.0, 401), 6)
# NA49 quotes its total multiplicities for -0.1 < x_F < 0.5 (pcpaper.tex Sect. 9)
NA49_XF_WINDOW = (-0.1, 0.5)

PDG_PROTON, PDG_NEUTRON, PDG_GAMMA = 2212, 2112, 22
PDG_NUCLEUS_MIN = 1_000_000_000


class AnalysisError(RuntimeError):
    """A consistency check failed."""


def log(msg: str) -> None:
    print(f"[{dt.datetime.now():%Y-%m-%d %H:%M:%S}] {msg}", flush=True)


# --- NA49 bin edges from bin_scheme.eps ----------------------------------------------------
def _axis_calibration(body: str) -> tuple:
    """Linear maps PostScript units -> x_F and p_T, from the labelled tick marks."""
    # Bottom-axis x_F ticks: "<x> 223 m -38 Y s", labelled -0.1 ... 0.7 in steps of 0.1.
    xt = sorted({int(v) for v in re.findall(r"(\d+) 223 m -38 Y s", body)})
    # Left-axis p_T ticks: "330 <y> m -58 X s", labelled 0 ... 2 in steps of 0.5.
    yt = sorted({int(v) for v in re.findall(r"330 (\d+) m -58 X s", body)})
    xl = [float(v) for v in re.findall(r"\((-?\d\.?\d*)\) show", body)]
    if len(xt) != 9 or len(yt) != 5:
        raise AnalysisError(f"bin_scheme.eps: expected 9 x_F and 5 p_T ticks, found {len(xt)}, {len(yt)}")
    if xl[:9] != [-0.1, 0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7] or xl[9:14] != [0, 0.5, 1, 1.5, 2]:
        raise AnalysisError(f"bin_scheme.eps: unexpected tick labels {xl[:14]}")
    xfit = np.polyfit(xt, np.arange(-0.1, 0.75, 0.1), 1)
    yfit = np.polyfit(yt, np.arange(0, 2.01, 0.5), 1)
    for ticks, fit, lab in ((xt, xfit, np.arange(-0.1, 0.75, 0.1)), (yt, yfit, np.arange(0, 2.01, 0.5))):
        if np.max(np.abs(np.polyval(fit, ticks) - lab)) > 0.003:
            raise AnalysisError("bin_scheme.eps: tick marks are not evenly spaced")
    return (lambda u: np.polyval(xfit, u)), (lambda v: np.polyval(yfit, v))


def _snap(raw: np.ndarray, grid: float, what: str) -> np.ndarray:
    snapped = np.round(raw / grid) * grid
    worst = np.max(np.abs(raw - snapped))
    if worst > 0.5 * grid:
        raise AnalysisError(f"bin_scheme.eps: {what} edge {worst:.4f} off the {grid} grid")
    return np.round(snapped, 6)


def na49_bin_edges(eps: Path, centres: pd.DataFrame) -> pd.DataFrame:
    """One row per NA49 table centre with its edges and a status:
    ok, ok_overlapping (kept as drawn; shares pions with the bins in `overlaps_with`),
    or excluded_shared_box (another table centre lies in the same rectangle)."""
    text = eps.read_text(errors="replace")
    body = " ".join(text[text.index("%%EndSetup"):].split())
    to_xf, to_pt = _axis_calibration(body)
    rects = np.array([tuple(map(int, r)) for r in
                      re.findall(r"(\d+) (\d+) m (\d+) X (\d+) Y -\3 X -\4 Y f", body)], dtype=float)
    if len(rects) != NA49_N_BINS:
        raise AnalysisError(f"bin_scheme.eps: expected {NA49_N_BINS} rectangles, found {len(rects)}")
    x0, y0, w, h = rects.T
    xlo = _snap(to_xf(x0), NA49_XF_GRID, "x_F"); xhi = _snap(to_xf(x0 + w), NA49_XF_GRID, "x_F")
    plo = _snap(to_pt(y0), NA49_PT_GRID, "p_T"); phi = _snap(to_pt(y0 + h), NA49_PT_GRID, "p_T")

    rows, used = [], {}
    for xf, pt in centres[["xF", "pT_GeV_c"]].itertuples(index=False):
        inside = np.flatnonzero((xlo <= xf) & (xf < xhi) & (plo <= pt) & (pt < phi))   # half-open
        if len(inside) != 1:
            raise AnalysisError(f"NA49 centre (x_F={xf}, p_T={pt}) lies in {len(inside)} rectangles, not 1")
        i = int(inside[0])
        used.setdefault(i, []).append((xf, pt))
        rows.append(dict(xF=xf, pT_GeV_c=pt, box=i, xF_low=xlo[i], xF_high=xhi[i],
                         pT_low_GeV_c=plo[i], pT_high_GeV_c=phi[i]))
    edges = pd.DataFrame(rows)

    shared = {(round(x, 6), round(p, 6)) for cs in used.values() if len(cs) > 1 for x, p in cs}
    empty = [i for i in range(len(rects)) if i not in used]
    if len(empty) != 3 or not all(xlo[i] > 0.5 for i in empty):
        raise AnalysisError(f"NA49: rectangles without a centre {empty} are not the 3 legend swatches")
    key = list(zip(edges.xF.round(6), edges.pT_GeV_c.round(6)))
    edges["status"] = ["excluded_shared_box" if k in shared else "ok" for k in key]
    ok = edges.status == "ok"
    off_x = np.abs(edges.xF - (edges.xF_low + edges.xF_high) / 2) / (edges.xF_high - edges.xF_low)
    off_p = np.abs(edges.pT_GeV_c - (edges.pT_low_GeV_c + edges.pT_high_GeV_c) / 2) / (edges.pT_high_GeV_c - edges.pT_low_GeV_c)
    bad = edges[ok & ((off_x > 0.1) | (off_p > 0.1))]
    if len(bad):
        raise AnalysisError(f"NA49 centres not at their rectangle's middle:\n{bad}")
    # placed bins that overlap are kept as drawn and flagged (their MC values share pions)
    edges["overlaps_with"] = ""
    idx = edges.index[ok]
    for i in idx:
        r = edges.loc[i]
        ov = [j for j in idx if j != i and
              edges.at[j, "xF_low"] < r.xF_high and r.xF_low < edges.at[j, "xF_high"] and
              edges.at[j, "pT_low_GeV_c"] < r.pT_high_GeV_c and r.pT_low_GeV_c < edges.at[j, "pT_high_GeV_c"]]
        if ov:
            edges.at[i, "status"] = "ok_overlapping"
            edges.at[i, "overlaps_with"] = ";".join(
                f"xF={edges.at[j, 'xF']:g}/pT={edges.at[j, 'pT_GeV_c']:g}" for j in ov)
    return edges.drop(columns="box")


def report_edge_cases(edges: pd.DataFrame) -> list[str]:
    """Human-readable list of every excluded and every overlapping NA49 bin."""
    lines = []
    for _, r in edges[edges.status == "excluded_shared_box"].iterrows():
        lines.append(f"excluded (shares a rectangle): x_F={r.xF:g}, p_T={r.pT_GeV_c:g} GeV/c, "
                     f"rectangle x_F {r.xF_low:g}-{r.xF_high:g}, p_T {r.pT_low_GeV_c:g}-{r.pT_high_GeV_c:g}")
    for _, r in edges[edges.status == "ok_overlapping"].iterrows():
        lines.append(f"kept, overlaps {r.overlaps_with}: x_F={r.xF:g}, p_T={r.pT_GeV_c:g} GeV/c, "
                     f"x_F {r.xF_low:g}-{r.xF_high:g}, p_T {r.pT_low_GeV_c:g}-{r.pT_high_GeV_c:g} (correlated errors)")
    return lines


# --- simulation input ----------------------------------------------------------------------
def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def is_new_hadron(pdg):
    """NA61 'new hadron': any hadron except p (+2212), n (+2112) and nuclei; antinucleons count."""
    a = abs(pdg)
    lepton_or_photon = (pdg == PDG_GAMMA) | ((a >= 11) & (a <= 18))
    target_like = (pdg == PDG_PROTON) | (pdg == PDG_NEUTRON) | (pdg >= PDG_NUCLEUS_MIN)
    return ~lepton_or_photon & ~target_like


def run_tag(n: int, k: int) -> str:
    """Name suffix of a run: N<N> for one chunk per energy, N<N>_c<k> for k chunks."""
    return f"N{n}" if k == 1 else f"N{n}_c{k}"


def chunk_paths(sim_dir: Path, p_nom: int, n: int, k: int) -> list[Path]:
    if k == 1:
        return [sim_dir / f"p{p_nom}GeV_C_N{n}.root"]
    return [sim_dir / f"p{p_nom}GeV_C_N{n}_c{i}of{k}.root" for i in range(k)]


def read_setup(path: Path, p_nominal: float) -> dict:
    f = uproot.open(path)
    setup = f["setup"].arrays(library="np")
    if str(setup["particle"][0]) != "proton" or str(setup["target"][0]) != "C":
        raise AnalysisError(f"{path}: not proton on C ({setup['particle'][0]}, {setup['target'][0]})")
    T = float(setup["energy"][0])
    p_beam = math.sqrt(T * T + 2 * T * M_P)
    if abs(p_beam - p_nominal) > 1e-3:
        raise AnalysisError(f"{path}: setup.energy T={T} GeV gives p_beam={p_beam:.4f} GeV/c, "
                            f"not {p_nominal} (file made before the momentum fix?)")
    return dict(T=T, p_beam=p_beam, physics=str(setup["physics"][0]), n_beam=int(setup["nof_events"][0]),
                density=float(setup["density"][0]), A=float(setup["A"][0]))


def iter_selected(path: Path, step: int):
    """Yield (counts, pdg, p4, n_per_event) per batch of hAinfo entries: production interactions
    in the target; n_per_event is the number of stored particles of each selected interaction."""
    for ev in uproot.iterate(f"{path}:hAinfo", ["npart", "pdg", "x", "p", "ff"], step_size=step, library="ak"):
        if not ak.all(ev.npart == ak.num(ev.pdg)):
            raise AnalysisError(f"{path}: npart differs from the stored array length (truncated events)")
        z = ev.x[..., 2]
        in_target = ak.all((abs(z) <= TARGET_HALF_LENGTH_MM) | ev.ff, axis=1)
        production = ak.any(is_new_hadron(ev.pdg), axis=1) | ak.any(ev.ff, axis=1)
        sel = ev[in_target & production]
        c = dict(n_entries=len(ev), n_int=int(ak.sum(in_target)), n_prod=int(len(sel)),
                 max_npart=int(ak.max(ev.npart)) if len(ev) else 0,
                 n_near_cut=int(ak.sum(ev.npart >= NPART_NEAR_CUT)))
        yield (c, ak.to_numpy(ak.flatten(sel.pdg)), ak.to_numpy(ak.flatten(sel.p)).reshape(-1, 4) / 1000.0,
               ak.to_numpy(ak.num(sel.pdg)))


# sumsq_pi_<c>: sum over production interactions of (pions per interaction)^2, for the error of
# the mean multiplicity; *_na49win: the same for pions with -0.1 <= x_F < 0.5
COUNT_KEYS = ("n_beam", "n_entries", "n_int", "n_prod", "max_npart", "n_near_cut", "n_pi_plus", "n_pi_minus",
              "sumsq_pi_plus", "sumsq_pi_minus", "n_pi_plus_na49win", "n_pi_minus_na49win",
              "sumsq_pi_plus_na49win", "sumsq_pi_minus_na49win")


def accumulate(paths: list[Path], p_nom: int, grids: dict, step: int) -> tuple[dict, list[dict]]:
    """Sum raw counts over all chunk files of one energy.

    grids: name -> fill function(k, sel, charge) -> (n, sw, sw2). Returns the merged totals
    (counts, raw sums per (grid, charge)) and one record per chunk with its own counts."""
    tot = dict.fromkeys(COUNT_KEYS, 0)
    raw, chunks, ref = {}, [], None
    for i, path in enumerate(paths):
        st = read_setup(path, p_nom)
        if ref is None:
            ref = st
        elif any(st[x] != ref[x] for x in ("T", "physics", "density", "A")):
            raise AnalysisError(f"{path}: setup differs from {paths[0].name} ({st} vs {ref})")
        c = dict.fromkeys(COUNT_KEYS, 0)
        c["n_beam"] = st["n_beam"]
        craw = {}
        for bc, pdg, p4, n_per_event in iter_selected(path, step):
            for x in ("n_entries", "n_int", "n_prod", "n_near_cut"):
                c[x] += bc[x]
            c["max_npart"] = max(c["max_npart"], bc["max_npart"])
            k = kinematics(p4, st["p_beam"])
            event = np.repeat(np.arange(len(n_per_event)), n_per_event)   # interaction of each particle
            in_win = (k["xf"] >= NA49_XF_WINDOW[0]) & (k["xf"] < NA49_XF_WINDOW[1])
            for charge, code in (("plus", 211), ("minus", -211)):
                sel = pdg == code
                c[f"n_pi_{charge}"] += int(sel.sum())
                per_ev = np.bincount(event[sel], minlength=len(n_per_event))
                c[f"sumsq_pi_{charge}"] += int((per_ev.astype(np.int64) ** 2).sum())
                per_ev = np.bincount(event[sel & in_win], minlength=len(n_per_event))
                c[f"n_pi_{charge}_na49win"] += int(per_ev.sum())
                c[f"sumsq_pi_{charge}_na49win"] += int((per_ev.astype(np.int64) ** 2).sum())
                for g, fn in grids.items():
                    r = fn(k, sel, charge)
                    acc = craw.setdefault((g, charge), [np.zeros_like(a, dtype=float) for a in r])
                    for a, b in zip(acc, r):
                        a += b
        if c["n_entries"] > c["n_beam"]:
            raise AnalysisError(f"{path}: {c['n_entries']} entries for {c['n_beam']} beam protons")
        rec = dict(chunk=i, file=path.name, sha256=sha256(path), **c)
        for (g, charge), (n, _, _) in craw.items():
            rec[f"n_pions_{g}_{charge}"] = int(n.sum())
        chunks.append(rec)
        for x in COUNT_KEYS:
            tot[x] = max(tot[x], c[x]) if x == "max_npart" else tot[x] + c[x]
        for key, arrs in craw.items():
            acc = raw.setdefault(key, [np.zeros_like(a) for a in arrs])
            for a, b in zip(acc, arrs):
                a += b
        log(f"  {path.name}: N_beam={c['n_beam']} N_int={c['n_int']} N_prod={c['n_prod']}")
    return dict(setup=ref, counts=tot, raw=raw), chunks


def kinematics(p4: np.ndarray, p_beam: float) -> dict:
    px, py, pz, E = p4.T
    e_beam = math.sqrt(p_beam ** 2 + M_P ** 2)
    sqrt_s = math.sqrt(2 * M_P ** 2 + 2 * M_P * e_beam)
    beta = p_beam / (e_beam + M_P)
    gamma = (e_beam + M_P) / sqrt_s
    pt = np.hypot(px, py)
    return dict(sqrt_s=sqrt_s, pt=pt,
                xf=2 * gamma * (pz - beta * E) / sqrt_s,
                e_star=gamma * (E - beta * pz),
                p=np.sqrt(px ** 2 + py ** 2 + pz ** 2),
                theta_mrad=1000 * np.arctan2(pt, pz))


# --- histograms ----------------------------------------------------------------------------
def fill(lo1, hi1, lo2, hi2, v1, v2, w):
    """Per-bin count, sum of weights and sum of squared weights for half-open 2-D bins."""
    n, sw, sw2 = (np.zeros(len(lo1)) for _ in range(3))
    for i in range(len(lo1)):          # one bin at a time: memory stays O(particles)
        m = (v1 >= lo1[i]) & (v1 < hi1[i]) & (v2 >= lo2[i]) & (v2 < hi2[i])
        n[i], sw[i], sw2[i] = m.sum(), w[m].sum(), (w[m] ** 2).sum()
    return n.astype(int), sw, sw2


def xf_raw(k: dict, sel: np.ndarray):
    """Full-range x_F histogram: per bin (underflow, 400 bins, overflow) the pion count, sum of
    p_T and sum of p_T^2."""
    idx = np.searchsorted(XF_EDGES, k["xf"][sel], side="right")    # 0 = underflow, 401 = overflow
    pt = k["pt"][sel]
    nb = len(XF_EDGES) + 1
    return (np.bincount(idx, minlength=nb).astype(int), np.bincount(idx, pt, minlength=nb),
            np.bincount(idx, pt * pt, minlength=nb))


def na49_raw(e: pd.DataFrame, k: dict, sel: np.ndarray):
    """Raw NA49 sums for placed bins e: pion count, sum of E* and of E*^2."""
    return fill(e.xF_low.values, e.xF_high.values, e.pT_low_GeV_c.values, e.pT_high_GeV_c.values,
                k["xf"][sel], k["pt"][sel], k["e_star"][sel])


def na61_raw(b: pd.DataFrame, k: dict, sel: np.ndarray):
    return fill(b.theta_low_mrad.values, b.theta_high_mrad.values, b.p_low_GeV_c.values,
                b.p_high_GeV_c.values, k["theta_mrad"][sel], k["p"][sel], np.ones(int(sel.sum())))


def na49_hist(e, raw, sqrt_s, norm, norm_abs):
    n, sw, sw2 = raw
    dp3 = math.pi * (e.pT_high_GeV_c ** 2 - e.pT_low_GeV_c ** 2) * (sqrt_s / 2) * (e.xF_high - e.xF_low)
    out = e[["xF_low", "xF_high", "pT_low_GeV_c", "pT_high_GeV_c", "xF", "pT_GeV_c", "status", "overlaps_with"]].copy()
    out["n_pions"], out["sum_w"], out["sum_w2"] = n.astype(np.int64), sw, sw2
    for col, c in (("value", norm), ("value_absolute", norm_abs)):
        out[col] = c * sw / dp3
        out[col.replace("value", "stat_uncertainty")] = c * np.sqrt(sw2) / dp3
    return out


def na61_hist(b, raw, norm, norm_abs):
    n, sw, sw2 = raw
    dp = b.p_high_GeV_c - b.p_low_GeV_c
    out = b[["theta_low_mrad", "theta_high_mrad", "p_low_GeV_c", "p_high_GeV_c"]].copy()
    out["n_pions"], out["sum_w"], out["sum_w2"] = n.astype(np.int64), sw, sw2
    for col, c in (("value", norm), ("value_absolute", norm_abs)):
        out[col] = c * sw / dp
        out[col.replace("value", "stat_uncertainty")] = c * np.sqrt(sw2) / dp
    return out


def multiplicity_columns(cnt: dict, raw: dict) -> dict:
    """Mean pion multiplicity per production interaction (full phase space and NA49's
    -0.1 <= x_F < 0.5) with its error from the per-interaction spread, and mean p_T."""
    out, n_prod = {}, cnt["n_prod"]
    for charge in ("plus", "minus"):
        for sfx in ("", "_na49win"):
            mean = cnt[f"n_pi_{charge}{sfx}"] / n_prod
            var = cnt[f"sumsq_pi_{charge}{sfx}"] / n_prod - mean ** 2
            if sfx:
                out[f"n_pi_{charge}{sfx}"] = cnt[f"n_pi_{charge}{sfx}"]
            out[f"mult_pi_{charge}{sfx}"] = mean
            out[f"mult_pi_{charge}{sfx}_err"] = math.sqrt(max(var, 0) / n_prod)
        n, spt, spt2 = raw[("xf", charge)]
        if n.sum() != cnt[f"n_pi_{charge}"]:
            raise AnalysisError(f"x_F histogram holds {n.sum()} pi_{charge}, expected {cnt[f'n_pi_{charge}']}")
        mean = spt.sum() / n.sum()
        out[f"mean_pT_pi_{charge}_GeV_c"] = mean
        out[f"mean_pT_pi_{charge}_err"] = math.sqrt(max(spt2.sum() / n.sum() - mean ** 2, 0) / n.sum())
    return out


def write_csv(df: pd.DataFrame, path: Path, header: list[str]) -> None:
    with path.open("w") as f:
        for line in header:
            f.write(f"# {line}\n")
        df.to_csv(f, index=False, float_format="%.10g")
    log(f"wrote {path.relative_to(ROOT)} ({len(df)} bins, {int(df.n_pions.sum())} pions, "
        f"{int((df.n_pions > 0).sum())} non-empty)")


def git_commit() -> str:
    try:
        c = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                           capture_output=True, text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(ROOT), "diff", "--quiet", "HEAD", "--", ".", ":(exclude)documents/benchmarks.md", ":(exclude)results"]).returncode != 0
        # The pipeline's own records (benchmarks.md, results/) do not make an output "dirty"
        return c + ("+dirty" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


# --- main ----------------------------------------------------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sim-dir", type=Path, required=True, help="SIM_DIR from config/pipeline.env")
    ap.add_argument("--data-dir", type=Path, default=ROOT / "data/processed")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "results/hist")
    ap.add_argument("--eps", type=Path, default=ROOT / "data/raw/extracted/na49_pc_158gev/bin_scheme.eps")
    ap.add_argument("--n-protons", type=int, default=1000, help="total protons per energy, N")
    ap.add_argument("--n-chunks", type=int, default=1, help="chunks per energy (files ..._c<i>of<k>.root)")
    ap.add_argument("--only-chunk", type=int, default=None,
                    help="analyse only chunk i (merge test); outputs get the suffix _chunk<i>of<k>")
    ap.add_argument("--step", type=int, default=50_000,
                    help="hAinfo entries per read batch (200k needed >2 GB: job 713120 ran out of memory)")
    ap.add_argument("--momenta", type=int, nargs="+", default=[31, 120, 158])
    args = ap.parse_args()
    for a in ("sim_dir", "data_dir", "out_dir", "eps"):
        setattr(args, a, getattr(args, a).resolve())
    args.out_dir.mkdir(parents=True, exist_ok=True)
    commit, today = git_commit(), dt.date.today().isoformat()

    data = {c: {s: pd.read_csv(args.data_dir / f"{s}_pi_{c}.csv") for s in ("na49_158gev", "na61_31gev")}
            for c in ("plus", "minus")}
    c_plus = data["plus"]["na49_158gev"][["xF", "pT_GeV_c"]]
    c_minus = data["minus"]["na49_158gev"][["xF", "pT_GeV_c"]]
    if len(c_plus) != NA49_N_BINS or not c_plus.sort_values(["xF", "pT_GeV_c"]).reset_index(drop=True).equals(
            c_minus.sort_values(["xF", "pT_GeV_c"]).reset_index(drop=True)):
        raise AnalysisError("NA49 pi+ and pi- tables do not have the same 270 bin centres")
    edges = na49_bin_edges(args.eps, c_plus)
    n_excl = int((edges.status == "excluded_shared_box").sum())
    n_ovl = int((edges.status == "ok_overlapping").sum())
    cases = report_edge_cases(edges)
    with (args.out_dir / "na49_158gev_bin_edges.csv").open("w") as f:
        f.write(f"# NA49 p+C 158 GeV/c bin edges from {args.eps.relative_to(ROOT)} "
                f"(sha256 {sha256(args.eps)}); see documents/analysis_plan.md section 4\n")
        f.write(f"# {len(edges) - n_excl} placed ({n_ovl} of them overlapping, kept as drawn), "
                f"{n_excl} excluded (two table centres in one rectangle)\n")
        for line in cases:
            f.write(f"# {line}\n")
        edges.to_csv(f, index=False, float_format="%.6g")
    log(f"NA49 edges: {len(edges) - n_excl} placed ({n_ovl} overlapping), {n_excl} excluded "
        f"-> results/hist/na49_158gev_bin_edges.csv")
    for line in cases:
        log(f"  NA49 {line}")

    tag = run_tag(args.n_protons, args.n_chunks)
    if args.only_chunk is not None:
        if not 0 <= args.only_chunk < args.n_chunks or args.n_chunks == 1:
            raise AnalysisError(f"--only-chunk {args.only_chunk} needs --n-chunks > 1 and 0 <= i < k")
        tag += f"_chunk{args.only_chunk}of{args.n_chunks}"
    e49 = edges[edges.status != "excluded_shared_box"].reset_index(drop=True)
    # NA61's pi+ and pi- tables have different bins (283 and 332), so each charge has its own grid
    na61_bins = {c: data[c]["na61_31gev"][["theta_low_mrad", "theta_high_mrad", "p_low_GeV_c", "p_high_GeV_c"]]
                 .reset_index(drop=True) for c in ("plus", "minus")}

    summary, chunk_rows, xf_rows = [], [], []
    for p_nom in args.momenta:
        paths = chunk_paths(args.sim_dir, p_nom, args.n_protons, args.n_chunks)
        if args.only_chunk is not None:
            paths = [paths[args.only_chunk]]
        missing = [str(x) for x in paths if not x.is_file()]
        if missing:
            raise AnalysisError("missing simulation file(s): " + ", ".join(missing))
        grids = {"xf": lambda k, sel, charge: xf_raw(k, sel)}
        if p_nom in (158, 120):
            grids["na49"] = lambda k, sel, charge: na49_raw(e49, k, sel)
        if p_nom in (31, 120):
            grids["na61"] = lambda k, sel, charge: na61_raw(na61_bins[charge], k, sel)
        log(f"p={p_nom} GeV/c: {len(paths)} file(s)")
        acc, chunks = accumulate(paths, p_nom, grids, args.step)
        st, cnt = acc["setup"], acc["counts"]
        expect = args.n_protons if args.only_chunk is None else args.n_protons // args.n_chunks
        if cnt["n_beam"] != expect:
            raise AnalysisError(f"p={p_nom}: N_beam summed over chunks = {cnt['n_beam']}, expected {expect}")
        for r in chunks:
            chunk_rows.append(dict(beam_momentum_GeV_c=p_nom, **r))
        sqrt_s = kinematics(np.zeros((0, 4)), st["p_beam"])["sqrt_s"]
        n_target = st["density"] * N_AVOGADRO / st["A"]                        # nuclei / cm^3
        norm_abs = MB_PER_CM2 / (cnt["n_beam"] * n_target * TARGET_LENGTH_CM)  # mb per pion
        sigma_g4 = cnt["n_prod"] * norm_abs                                    # mb
        if cnt["n_prod"] == 0:
            raise AnalysisError(f"p={p_nom}: no production interactions")
        if p_nom in SIGMA_NORM:
            sigma, sigma_src = SIGMA_NORM[p_nom]
            norm, unit_sfx = sigma / cnt["n_prod"], "mb"
        else:
            sigma, sigma_src = float("nan"), "none (no measurement): value = multiplicity per production interaction"
            norm, unit_sfx = 1.0 / cnt["n_prod"], "per production interaction"
        f_qe = 1 - cnt["n_prod"] / cnt["n_int"] if cnt["n_int"] else float("nan")
        f_qe_err = math.sqrt(f_qe * (1 - f_qe) / cnt["n_int"]) if cnt["n_int"] else float("nan")
        header = [
            f"g4na49 p+C at p_beam = {st['p_beam']:.6f} GeV/c (T = {st['T']} GeV), physics list {st['physics']}",
            f"input {len(paths)} file(s) in {args.sim_dir}: " + ", ".join(f"{r['file']} sha256 {r['sha256']}" for r in chunks),
            f"N_beam {cnt['n_beam']}  N_int {cnt['n_int']}  N_prod {cnt['n_prod']}  "
            f"(outside target {cnt['n_entries'] - cnt['n_int']}, max npart {cnt['max_npart']}, "
            f"npart>={NPART_NEAR_CUT}: {cnt['n_near_cut']})",
            f"chunks merged: {len(paths)} (raw counts, sum_w, sum_w2, N_beam, N_int, N_prod summed before normalising)",
            f"value: sigma_norm / N_prod per pion; sigma_norm = {sigma_src}",
            f"normalisation uncertainty (not in stat_uncertainty): {NORM_UNCERTAINTY.get(p_nom, 'n/a')}",
            f"value_absolute: 1/(N_beam n L) per pion, n = {n_target:.4e} cm^-3, L = {TARGET_LENGTH_CM} cm "
            f"(thin target, no attenuation correction); sigma_G4,prod = {sigma_g4:.1f} mb",
            f"git {commit}, {today}; see documents/analysis_plan.md",
        ]
        for charge in ("plus", "minus"):
            name = f"sim_{p_nom}gev_pi_{charge}"
            if "na49" in grids:
                h = na49_hist(e49, acc["raw"][("na49", charge)], sqrt_s, norm, norm_abs)
                h["value_unit"] = f"{unit_sfx} (GeV^2/c^3)^-1" if p_nom == 120 else "mb/(GeV^2/c^3)"
                h["value_absolute_unit"] = "mb/(GeV^2/c^3)"
                write_csv(h, args.out_dir / f"{name}_na49_{tag}.csv",
                          header + [f"E d3sigma/dp3 in NA49 (x_F, p_T) bins, sqrt(s) = {sqrt_s:.4f} GeV"])
            if "na61" in grids:
                h = na61_hist(na61_bins[charge], acc["raw"][("na61", charge)], norm, norm_abs)
                h["value_unit"] = f"{unit_sfx} (GeV/c)^-1" if p_nom == 120 else "mb/(GeV/c)"
                h["value_absolute_unit"] = "mb/(GeV/c)"
                write_csv(h, args.out_dir / f"{name}_na61_{tag}.csv",
                          header + ["dsigma/dp in NA61 (p, theta) bins, integrated over theta within each bin"])
        ratio = sigma_g4 / sigma if p_nom in SIGMA_NORM else float("nan")
        summary.append(dict(
            beam_momentum_GeV_c=p_nom, kinetic_energy_GeV=st["T"], sqrt_s_GeV=round(sqrt_s, 5),
            n_chunks=len(paths), n_beam=cnt["n_beam"], n_int=cnt["n_int"], n_prod=cnt["n_prod"],
            n_quasi_elastic=cnt["n_int"] - cnt["n_prod"],
            qe_fraction=f_qe, qe_fraction_err=f_qe_err,
            na61_qe_fraction_31GeV=NA61_QE_FRACTION_31,
            sigma_g4_prod_mb=sigma_g4, sigma_norm_mb=sigma, absolute_over_paper=ratio,
            n_pi_plus=cnt["n_pi_plus"], n_pi_minus=cnt["n_pi_minus"],
            **multiplicity_columns(cnt, acc["raw"]),
            max_npart=cnt["max_npart"], n_npart_ge_140=cnt["n_near_cut"],
            n_outside_target=cnt["n_entries"] - cnt["n_int"]))
        for charge in ("plus", "minus"):
            n, spt, spt2 = acc["raw"][("xf", charge)]
            lo = np.concatenate([[-np.inf], XF_EDGES]); hi = np.concatenate([XF_EDGES, [np.inf]])
            xf_rows.append(pd.DataFrame(dict(beam_momentum_GeV_c=p_nom, particle=f"pi_{charge}",
                                             xF_low=lo, xF_high=hi, n_pions=n.astype(np.int64),
                                             sum_pT=spt, sum_pT2=spt2, n_prod=cnt["n_prod"])))
        log(f"p={p_nom} GeV/c: N_beam={cnt['n_beam']} N_int={cnt['n_int']} N_prod={cnt['n_prod']} "
            f"f_QE={f_qe:.4f}±{f_qe_err:.4f} (NA61 31 GeV/c: {NA61_QE_FRACTION_31:.3f}); "
            f"sigma_G4,prod={sigma_g4:.1f} mb; absolute/paper={ratio:.3f}; "
            f"pi+={cnt['n_pi_plus']} pi-={cnt['n_pi_minus']}; max npart={cnt['max_npart']}")

    xpath = args.out_dir / f"xf_{tag}.csv"
    with xpath.open("w") as f:
        f.write(f"# Stage 04 full-phase-space x_F histograms, git {commit}, {today}: every pi+/pi- of the "
                f"production interactions, x_F in the c.m. frame of the beam proton and a target nucleon. "
                f"Raw sums per bin (merged over chunks); dn/dx_F = n_pions / (n_prod * bin width), "
                f"<p_T> = sum_pT / n_pions. First and last rows are under- and overflow.\n")
        pd.concat(xf_rows).to_csv(f, index=False, float_format="%.10g")
    log(f"wrote {xpath.relative_to(ROOT)}")

    cpath = args.out_dir / f"chunks_{tag}.csv"
    with cpath.open("w") as f:
        f.write(f"# Stage 04 per-chunk raw counts, git {commit}, {today}. The histograms and summary_{tag}.csv "
                f"use the sums of these rows; n_pions_<grid>_<charge> = pions in that grid's bins.\n")
        pd.DataFrame(chunk_rows).to_csv(f, index=False)
    log(f"wrote {cpath.relative_to(ROOT)}")

    sm = pd.DataFrame(summary)
    with (args.out_dir / f"summary_{tag}.csv").open("w") as f:
        f.write(f"# Stage 04 summary, git {commit}, {today}. qe_fraction = 1 - N_prod/N_int (binomial error); "
                f"NA61 reference (257.2-229.3)/257.2 at 31 GeV/c (submit.tex:1501,1509). "
                f"absolute_over_paper = sigma_G4,prod / sigma_norm.\n")
        sm.to_csv(f, index=False, float_format="%.6g")
    log(f"wrote results/hist/summary_{tag}.csv")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except AnalysisError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
