#!/usr/bin/env python3
"""Chunking test (documents/running_stages.md, "Chunking"): merged chunks add up exactly, and agree with one chunk.

Inputs in results/hist/ (all from stage 04):
  <tag1>  = N<N>        one chunk per energy        (e.g. SEED_BASE=1000)
  <tagk>  = N<N>_c<k>   k chunks per energy, merged (an independent sample, e.g. SEED_BASE=5000)
  <tagk>_chunk<i>of<k>  each chunk analysed alone (04_analyze.py --only-chunk i)

Checks, each printed as PASS/FAIL; exit 1 if any fails:
  1. exact merge: per bin, n_pions of <tagk> = sum over the k single-chunk files (integers,
     exact); sum_w and sum_w2 equal the sums to 1e-9 relative; N_beam, N_int, N_prod and the
     pion totals in summary_<tagk>.csv equal the sums of the single-chunk summaries.
  2. normalised after merging: value * binsize / sum_w = sigma_norm / N_prod(total) and
     value_absolute * binsize / sum_w = 1 / (N_beam(total) n L) in every non-empty bin (so the
     histograms were not averaged).
  3. consistency within statistics, <tag1> vs <tagk>: production fraction N_prod/N_beam and the
     pion totals per histogram differ by < 3 sigma; per histogram, chi2 of value_absolute over
     bins with >= 10 pions in total has p > 0.001, and the chi2 summed over all histograms has
     p > 0.01.
"""

from __future__ import annotations

import argparse
import math
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
HISTS = [f"sim_{p}gev_pi_{c}_{g}" for p, g in ((158, "na49"), (120, "na49"), (120, "na61"), (31, "na61"))
         for c in ("plus", "minus")]
SIGMA = {158: 226.3, 31: 229.3}
results = []


def check(name: str, ok: bool, detail: str) -> None:
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)


def read(path: Path) -> tuple[pd.DataFrame, str]:
    head = "".join(l for l in path.open() if l.startswith("#"))
    return pd.read_csv(path, comment="#"), head


def binsize(df: pd.DataFrame, head: str) -> np.ndarray:
    if "xF_low" in df:
        sqrt_s = float(re.search(r"sqrt\(s\) = ([\d.]+)", head).group(1))
        return (math.pi * (df.pT_high_GeV_c ** 2 - df.pT_low_GeV_c ** 2) * (sqrt_s / 2)
                * (df.xF_high - df.xF_low)).to_numpy()
    return (df.p_high_GeV_c - df.p_low_GeV_c).to_numpy()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--n-protons", type=int, required=True)
    ap.add_argument("--n-chunks", type=int, required=True)
    ap.add_argument("--hist-dir", type=Path, default=ROOT / "results/hist")
    a = ap.parse_args()
    N, K, H = a.n_protons, a.n_chunks, a.hist_dir
    t1, tk = f"N{N}", f"N{N}_c{K}"
    singles = [f"{tk}_chunk{i}of{K}" for i in range(K)]
    sm1 = pd.read_csv(H / f"summary_{t1}.csv", comment="#").set_index("beam_momentum_GeV_c")
    smk = pd.read_csv(H / f"summary_{tk}.csv", comment="#").set_index("beam_momentum_GeV_c")
    sms = [pd.read_csv(H / f"summary_{s}.csv", comment="#").set_index("beam_momentum_GeV_c") for s in singles]

    # 1. exact merge -------------------------------------------------------------------
    for col in ("n_beam", "n_int", "n_prod", "n_pi_plus", "n_pi_minus", "n_outside_target"):
        total = sum(s[col] for s in sms)
        check(f"merge {col}", bool((smk[col] == total).all()),
              f"merged {smk[col].tolist()} = sum of chunks {total.tolist()}")
    chi2_all, ndf_all = 0.0, 0
    for h in HISTS:
        mk, headk = read(H / f"{h}_{tk}.csv")
        parts = [read(H / f"{h}_{s}.csv")[0] for s in singles]
        n_sum = sum(p.n_pions for p in parts)
        check(f"merge n_pions {h}", bool((mk.n_pions == n_sum).all()),
              f"{int(mk.n_pions.sum())} pions in {len(mk)} bins = sum of {K} chunks ({int(n_sum.sum())}), every bin exact")
        for col in ("sum_w", "sum_w2"):
            ssum = sum(p[col] for p in parts)
            rel = float(np.max(np.abs(mk[col] - ssum) / np.maximum(np.abs(ssum), 1e-300)))
            check(f"merge {col} {h}", rel < 1e-9, f"max relative difference {rel:.2e}")

        # 2. normalised after merging ---------------------------------------------------
        p_nom = int(h.split("_")[1].replace("gev", ""))
        nz = mk.sum_w > 0
        bs = binsize(mk, headk)[nz]
        k_rel = (mk.value[nz] * bs / mk.sum_w[nz]).to_numpy()
        expect = SIGMA[p_nom] / smk.n_prod[p_nom] if p_nom in SIGMA else 1.0 / smk.n_prod[p_nom]
        ka = (mk.value_absolute[nz] * bs / mk.sum_w[nz]).to_numpy()
        n_target = float(re.search(r"n = ([\d.e+-]+) cm\^-3", headk).group(1))
        expect_abs = 1e27 / (smk.n_beam[p_nom] * n_target * 0.7)
        check(f"normalise-after-merge {h}",
              bool(np.allclose(k_rel, expect, rtol=1e-6) and np.allclose(ka, expect_abs, rtol=1e-3)),
              f"value*binsize/sum_w = {np.median(k_rel):.6g} vs sigma/N_prod_total {expect:.6g}; "
              f"absolute {np.median(ka):.5g} vs 1/(N_beam n L) {expect_abs:.5g}")

        # 3. consistency, 1 chunk vs k chunks -----------------------------------------------
        m1, _ = read(H / f"{h}_{t1}.csv")
        n1, nk = int(m1.n_pions.sum()), int(mk.n_pions.sum())
        z = (n1 - nk) / math.sqrt(n1 + nk) if n1 + nk else 0.0
        check(f"consistent total pions {h}", abs(z) < 3, f"{n1} (1 chunk) vs {nk} ({K} chunks), z = {z:+.2f}")
        use = (m1.n_pions + mk.n_pions) >= 10
        d = (m1.value_absolute - mk.value_absolute)[use]
        v = (m1.stat_uncertainty_absolute ** 2 + mk.stat_uncertainty_absolute ** 2)[use]
        chi2, ndf = float((d ** 2 / v).sum()), int(use.sum())
        p = float(stats.chi2.sf(chi2, ndf)) if ndf else 1.0
        chi2_all += chi2; ndf_all += ndf
        check(f"consistent bins {h}", p > 1e-3, f"chi2/ndf = {chi2:.1f}/{ndf} = {chi2 / max(ndf, 1):.2f}, p = {p:.3f}")
    for p_nom in smk.index:
        f1 = sm1.n_prod[p_nom] / sm1.n_beam[p_nom]; fk = smk.n_prod[p_nom] / smk.n_beam[p_nom]
        err = math.sqrt(f1 * (1 - f1) / sm1.n_beam[p_nom] + fk * (1 - fk) / smk.n_beam[p_nom])
        z = (f1 - fk) / err
        check(f"consistent N_prod/N_beam {p_nom} GeV/c", abs(z) < 3, f"{f1:.5f} vs {fk:.5f}, z = {z:+.2f}")
    p_all = float(stats.chi2.sf(chi2_all, ndf_all))
    check("consistent bins, all histograms", p_all > 0.01,
          f"chi2/ndf = {chi2_all:.1f}/{ndf_all} = {chi2_all / ndf_all:.3f}, p = {p_all:.3f}")
    print(f"{sum(results)}/{len(results)} checks passed")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
