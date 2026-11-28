#!/usr/bin/env python3
"""Simulate-stage runtime/memory scaling: collect, fit and plot (documents/performance.md).

Reads Slurm accounting (sacct) and the task logs of simulate array jobs run at
several N, plus optional sequential jobs (slurm/03_simulate_sequential.slurm), and writes
to results/benchmarks/:
  scaling.csv               one row per (job, energy): wall, CPU, cgroup peak memory, queue wait
  scaling_fit.csv           per energy: time = a + b*N fits (wall and CPU), projections, chunking
  array_vs_sequential.csv   array vs sequential totals at the same N
  scaling_time.png/.pdf     wall and CPU time vs N per energy (log-log) with the fits
  scaling_memory.png/.pdf   cgroup peak memory vs N per energy (log-log)

Usage (in a job with the pion-pipeline env; the 2026-11-27 run, documents/performance.md):
  python -I scripts/06_scaling.py --array 712794:1000 712800:10000 712806:50000 712813:200000 \
      --validate 712819:1000000 --sequential 712827:10000 --compare-array 712826:10000
  python -I scripts/06_scaling.py --out-dir results/benchmarks/concurrent_batch \
      --array 712755:1000 712756:10000 712758:50000 712776:200000 --validate 712777:1000000 \
      --sequential 712757:10000 --compare-array 712756:10000
Needs the task logs in logs/ (sim_<job>_<task>.out, sim_seq_<job>.out) and sacct access.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import math
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
LOGS = ROOT / "logs"
ENERGIES = [31, 120, 158]
PROJECT_N = [10**6, 10**7, 10**8]
TASK_LIMIT_S = 3600.0          # keep each task under ~1 h
TARGET_S = 0.75 * TASK_LIMIT_S # plan chunks for 45 min, leaving 25% headroom
COLORS = {31: "#2a78d6", 120: "#eb6834", 158: "#1baf7a"}   # dataviz reference categorical slots 1-3


class ScalingError(RuntimeError):
    pass


def secs(t: str) -> float:
    """sacct [D-][HH:]MM:SS[.mmm] -> seconds."""
    if not t:
        return float("nan")
    days = 0
    if "-" in t:
        d, t = t.split("-", 1)
        days = int(d)
    parts = [float(p) for p in t.split(":")]
    while len(parts) < 3:
        parts.insert(0, 0.0)
    h, m, s = parts
    return days * 86400 + h * 3600 + m * 60 + s


def mib(rss: str) -> float:
    if not rss:
        return float("nan")
    units = {"K": 1 / 1024, "M": 1.0, "G": 1024.0, "T": 1024.0**2}
    if rss[-1] in units:
        return float(rss[:-1]) * units[rss[-1]]
    return float(rss) / 1048576


def ts(t: str) -> dt.datetime:
    return dt.datetime.fromisoformat(t)


def sacct(job: str) -> dict[str, dict]:
    """Allocation rows (and the max MaxRSS over each allocation's steps), keyed by JobID."""
    out = subprocess.run(
        ["sacct", "-j", job, "-n", "-P", "-o",
         "JobID,State,ExitCode,ElapsedRaw,TotalCPU,NodeList,Submit,Start,End,MaxRSS,Timelimit,ReqMem"],
        check=True, capture_output=True, text=True).stdout
    rows: dict[str, dict] = {}
    for line in out.splitlines():
        f = line.split("|")
        jid = f[0]
        base = jid.split(".")[0]
        if "." not in jid:
            rows[base] = dict(state=f[1], exit=f[2], wall_s=float(f[3]), cpu_s=secs(f[4]), node=f[5],
                              submit=f[6], start=f[7], end=f[8], maxrss_mib=0.0,
                              timelimit=f[10], reqmem=f[11])
        if base in rows and f[9]:
            rows[base]["maxrss_mib"] = max(rows[base]["maxrss_mib"], mib(f[9]))
    if not rows:
        raise ScalingError(f"sacct has no rows for job {job}")
    return rows


def grep_float(path: Path, pattern: str) -> list[float]:
    if not path.exists():
        raise ScalingError(f"missing log {path.relative_to(ROOT)}")
    return [float(m) for m in re.findall(pattern, path.read_text())]


def collect_array(job: str, n: int, run_type: str = "array") -> list[dict]:
    acc = sacct(job)
    rows = []
    for task, e in enumerate(ENERGIES):
        key = f"{job}_{task}"
        if key not in acc:
            raise ScalingError(f"sacct has no task {key}")
        a = acc[key]
        if a["state"] != "COMPLETED":
            raise ScalingError(f"{key}: state {a['state']} {a['exit']}")
        log = LOGS / f"sim_{job}_{task}.out"
        peak = grep_float(log, r"done in [\d.]+s \(peak memory ([\d.]+) MiB")
        g4 = grep_float(log, r"done in ([\d.]+)s")
        if "SKIP (" in log.read_text():
            raise ScalingError(f"{key} skipped (outputs existed); rerun with FORCE=1")
        rows.append(dict(run_type=run_type, job_id=key, beam_momentum_GeV_c=e, n_protons=n, node=a["node"],
                         submit=a["submit"], start=a["start"], end=a["end"],
                         queue_wait_s=(ts(a["start"]) - ts(a["submit"])).total_seconds(),
                         wall_s=a["wall_s"], g4na49_wall_s=g4[-1], cpu_s=a["cpu_s"],
                         peak_mem_cgroup_mib=peak[-1], maxrss_mib=a["maxrss_mib"],
                         req_time=a["timelimit"], req_mem=a["reqmem"]))
    return rows


def collect_sequential(job: str, n: int) -> tuple[list[dict], dict]:
    a = sacct(job)[job]
    if a["state"] != "COMPLETED":
        raise ScalingError(f"{job}: state {a['state']} {a['exit']}")
    log = LOGS / f"sim_seq_{job}.out"
    per_task = grep_float(log, r"finished in ([\d.]+) s")
    g4 = grep_float(log, r"done in ([\d.]+)s")
    peak = grep_float(log, r"done in [\d.]+s \(peak memory ([\d.]+) MiB")
    if not (len(per_task) == len(g4) == len(peak) == len(ENERGIES)):
        raise ScalingError(f"{log.name}: expected {len(ENERGIES)} finished runs")
    rows = [dict(run_type="sequential", job_id=job, beam_momentum_GeV_c=e, n_protons=n, node=a["node"],
                 submit=a["submit"], start=a["start"], end=a["end"],
                 queue_wait_s=(ts(a["start"]) - ts(a["submit"])).total_seconds(),
                 wall_s=per_task[i], g4na49_wall_s=g4[i], cpu_s=float("nan"),
                 peak_mem_cgroup_mib=peak[i], maxrss_mib=a["maxrss_mib"],
                 req_time=a["timelimit"], req_mem=a["reqmem"]) for i, e in enumerate(ENERGIES)]
    total = dict(run_type="sequential", job_ids=job, n_protons=n,
                 submit=a["submit"], first_start=a["start"], last_end=a["end"],
                 queue_wait_s=(ts(a["start"]) - ts(a["submit"])).total_seconds(),
                 total_wall_s=a["wall_s"], total_cpu_s=a["cpu_s"],
                 time_to_results_s=(ts(a["end"]) - ts(a["submit"])).total_seconds(),
                 peak_mem_cgroup_mib=max(peak), nodes=a["node"], tasks=1)
    return rows, total


def array_total(rows: list[dict]) -> dict:
    sub = min(ts(r["submit"]) for r in rows)
    st = min(ts(r["start"]) for r in rows)
    en = max(ts(r["end"]) for r in rows)
    return dict(run_type="array", job_ids=rows[0]["job_id"].split("_")[0], n_protons=rows[0]["n_protons"],
                submit=sub.isoformat(), first_start=st.isoformat(), last_end=en.isoformat(),
                queue_wait_s=max(r["queue_wait_s"] for r in rows),
                total_wall_s=sum(r["wall_s"] for r in rows), total_cpu_s=sum(r["cpu_s"] for r in rows),
                time_to_results_s=(en - sub).total_seconds(),
                peak_mem_cgroup_mib=max(r["peak_mem_cgroup_mib"] for r in rows),
                nodes=" ".join(sorted({r["node"] for r in rows})), tasks=len(rows))


def linfit(n: np.ndarray, t: np.ndarray) -> tuple[float, float, float, float]:
    """Least squares t = a + b n; returns a, b and their standard errors."""
    X = np.column_stack([np.ones_like(n), n])
    coef, *_ = np.linalg.lstsq(X, t, rcond=None)
    dof = len(n) - 2
    if dof > 0:
        resid = t - X @ coef
        s2 = float(resid @ resid) / dof
        cov = s2 * np.linalg.inv(X.T @ X)
        se = np.sqrt(np.diag(cov))
    else:
        se = np.array([float("nan"), float("nan")])
    return float(coef[0]), float(coef[1]), float(se[0]), float(se[1])


def write_csv(path: Path, rows: list[dict], header: str) -> None:
    with path.open("w", newline="") as f:
        f.write(f"# {header}\n")
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.6g}" if isinstance(v, float) else v) for k, v in r.items()})


def plots(rows: list[dict], fits: dict, out: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    ink, muted, grid = "#0b0b0b", "#52514e", "#e4e3df"
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": muted, "axes.labelcolor": ink,
                         "xtick.color": muted, "ytick.color": muted})
    shift = {31: 0.92, 120: 1.0, 158: 1.08}     # small offsets in N so equal values stay visible
    fitted = [r for r in rows if r["run_type"] == "array"]
    shown = [r for r in rows if r["run_type"] in ("array", "array_validation")]
    nmax = max(r["n_protons"] for r in shown)
    ngrid = np.logspace(math.log10(min(r["n_protons"] for r in shown)) - 0.15, math.log10(nmax) + 0.15, 100)

    def energy_legend(ax, loc):
        handles = [Line2D([], [], color=COLORS[e], lw=2, marker="o", ms=6, mec="white") for e in ENERGIES]
        return ax.legend(handles, [f"{e} GeV/c" for e in ENERGIES], title="beam momentum", fontsize=8,
                         title_fontsize=8, frameon=False, loc=loc)

    # ---- time vs N ----
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    for e in ENERGIES:
        c, k = COLORS[e], shift[e]
        rs = sorted((r for r in fitted if r["beam_momentum_GeV_c"] == e), key=lambda r: r["n_protons"])
        vs = [r for r in shown if r["run_type"] == "array_validation" and r["beam_momentum_GeV_c"] == e]
        ax.plot([r["n_protons"] * k for r in rs], [r["wall_s"] for r in rs], "o", color=c, ms=8, mec="white", mew=1.5)
        ax.plot([r["n_protons"] * k for r in rs + vs], [r["cpu_s"] for r in rs + vs], "s", color=c, ms=7,
                mfc="none", mew=1.5)
        ax.plot([r["n_protons"] * k for r in vs], [r["wall_s"] for r in vs], "D", color=c, ms=8, mec=ink, mew=1.0)
        f = fits[e]
        ax.plot(ngrid, f["proj_a_s"] + f["proj_b_s_per_proton"] * ngrid, "-", color=c, lw=2, alpha=0.85)
        ax.annotate(f"{e} GeV/c: {f['proj_a_s']:.1f} s + {f['proj_b_s_per_proton'] * 1e6:.0f} µs × N",
                    xy=(ngrid[-1], f["proj_a_s"] + f["proj_b_s_per_proton"] * ngrid[-1]), xytext=(6, 0),
                    textcoords="offset points", fontsize=8, color=ink, va="center")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("protons per task, N"); ax.set_ylabel("time per task [s]")
    ax.set_title("Simulate stage (g4na49 p+C, 1 CPU, batch): time per task vs N", fontsize=10, loc="left")
    ax.grid(True, which="major", color=grid, lw=0.6)
    leg = energy_legend(ax, "upper left")
    ax.add_artist(leg)
    kinds = [Line2D([], [], ls="none", marker="o", color=muted, ms=7, mec="white"),
             Line2D([], [], ls="none", marker="D", color=muted, ms=7, mec=ink),
             Line2D([], [], ls="none", marker="s", color=muted, ms=7, mfc="none"),
             Line2D([], [], color=muted, lw=2)]
    ax.legend(kinds, ["wall (sacct), in 1k-200k fit", "wall (sacct), N=10⁶ check", "CPU (sacct TotalCPU)",
                      "fit wall = a + b·N, all wall points"], fontsize=8, frameon=False, loc="upper left",
              bbox_to_anchor=(0.0, 0.78))
    fig.text(0.01, -0.02, "Points offset slightly in N per energy so equal values stay visible. sacct wall is in "
             "whole seconds and includes ~1-4 s of job start/stop overhead.", fontsize=7, color=muted)
    for ext in ("png", "pdf"):
        fig.savefig(out / f"scaling_time.{ext}", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # ---- memory vs N ----
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    for e in ENERGIES:
        rs = sorted((r for r in shown if r["beam_momentum_GeV_c"] == e), key=lambda r: r["n_protons"])
        ax.plot([r["n_protons"] * shift[e] for r in rs], [r["peak_mem_cgroup_mib"] for r in rs], "o-",
                color=COLORS[e], ms=8, lw=2, mec="white", mew=1.5)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_ylim(100, 4096)
    ax.axhline(1024, color=muted, lw=1, ls="--")
    ax.annotate("new --mem=1G request", xy=(ngrid[0], 1024), xytext=(2, 4), textcoords="offset points",
                fontsize=8, color=ink)
    ax.set_xlabel("protons per task, N"); ax.set_ylabel("peak memory per task [MiB]")
    ax.set_title("Simulate stage: cgroup peak memory per task vs N", fontsize=10, loc="left")
    ax.grid(True, which="major", color=grid, lw=0.6)
    energy_legend(ax, "upper left")
    fig.text(0.01, -0.07, "Job cgroup memory.peak: all processes plus page cache (mostly pages of the 2.2 GiB image),\n"
             "the quantity --mem is enforced on. sacct MaxRSS (30 s sampling) misses these short tasks; it is in "
             "scaling.csv.", fontsize=7, color=muted)
    for ext in ("png", "pdf"):
        fig.savefig(out / f"scaling_memory.{ext}", dpi=150, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--array", nargs="+", required=True, help="JOBID:N of simulate array jobs")
    ap.add_argument("--validate", nargs="*", default=[],
                    help="JOBID:N of array jobs kept out of the fit and compared with its prediction")
    ap.add_argument("--sequential", nargs="*", default=[], help="JOBID:N of sequential jobs")
    ap.add_argument("--compare-array", nargs="*", default=[],
                    help="JOBID:N of array jobs to compare with --sequential (an --array job or a separate one)")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "results/benchmarks")
    args = ap.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()

    rows, by_job = [], {}
    for spec in args.array:
        job, n = spec.split(":")
        r = collect_array(job, int(n))
        by_job[job] = r
        rows += r
    for spec in args.validate:
        job, n = spec.split(":")
        rows += collect_array(job, int(n), "array_validation")
    totals = []
    for spec in args.sequential:
        job, n = spec.split(":")
        r, t = collect_sequential(job, int(n))
        rows += r
        totals.append(t)
    for spec in args.compare_array[::-1]:
        job, n = spec.split(":")
        if job not in by_job:
            by_job[job] = collect_array(job, int(n), "array_compare")
            rows += by_job[job]
        totals.insert(0, array_total(by_job[job]))

    write_csv(args.out_dir / "scaling.csv", rows,
              f"simulate-stage scaling, {today}. wall_s/cpu_s: sacct ElapsedRaw/TotalCPU per task (array) or "
              f"per energy from the job log (sequential, cpu n/a per energy); g4na49_wall_s: g4na49 alone "
              f"(no container start); peak_mem_cgroup_mib: job cgroup memory.peak (incl. page cache); "
              f"maxrss_mib: sacct MaxRSS (30 s sampling). See documents/performance.md.")

    fits, fit_rows = {}, []
    arr = [r for r in rows if r["run_type"] == "array"]
    for e in ENERGIES:
        rs = [r for r in arr if r["beam_momentum_GeV_c"] == e]
        val = [r for r in rows if r["run_type"] == "array_validation" and r["beam_momentum_GeV_c"] == e]
        n = np.array([r["n_protons"] for r in rs], float)
        wa, wb, wsa, wsb = linfit(n, np.array([r["wall_s"] for r in rs], float))
        ga, gb, gsa, gsb = linfit(n, np.array([r["g4na49_wall_s"] for r in rs], float))
        ca, cb, csa, csb = linfit(n, np.array([r["cpu_s"] for r in rs], float))
        # projection fit: the same sacct wall time, adding the out-of-fit large-N points
        pn = np.array([r["n_protons"] for r in rs + val], float)
        pa, pb, psa, psb = linfit(pn, np.array([r["wall_s"] for r in rs + val], float))
        f = dict(beam_momentum_GeV_c=e, n_values=" ".join(str(int(x)) for x in sorted(n)),
                 wall_a_s=wa, wall_a_err_s=wsa, wall_b_s_per_proton=wb, wall_b_err_s_per_proton=wsb,
                 g4na49_a_s=ga, g4na49_a_err_s=gsa, g4na49_b_s_per_proton=gb, g4na49_b_err_s_per_proton=gsb,
                 cpu_a_s=ca, cpu_a_err_s=csa, cpu_b_s_per_proton=cb, cpu_b_err_s_per_proton=csb,
                 validation_n=float("nan"), validation_wall_s=float("nan"),
                 validation_predicted_wall_s=float("nan"), validation_ratio=float("nan"),
                 proj_n_values=" ".join(str(int(x)) for x in sorted(pn)),
                 proj_a_s=pa, proj_a_err_s=psa, proj_b_s_per_proton=pb, proj_b_err_s_per_proton=psb,
                 peak_mem_cgroup_mib_max=max(r["peak_mem_cgroup_mib"] for r in rs + val),
                 peak_mem_cgroup_mib_min=min(r["peak_mem_cgroup_mib"] for r in rs + val))
        for r in val:
            f["validation_n"] = r["n_protons"]
            f["validation_wall_s"] = r["wall_s"]
            f["validation_predicted_wall_s"] = wa + wb * r["n_protons"]
            f["validation_ratio"] = r["wall_s"] / (wa + wb * r["n_protons"])
        for N in PROJECT_N:
            k = max(1, math.ceil(pb * N / (TARGET_S - pa)))
            f[f"proj_wall_h_N{N:.0e}"] = (pa + pb * N) / 3600
            f[f"proj_chunks_N{N:.0e}"] = k
            f[f"proj_chunk_wall_min_N{N:.0e}"] = (pa + pb * N / k) / 60
        fits[e] = f
        fit_rows.append(f)
    write_csv(args.out_dir / "scaling_fit.csv", fit_rows,
              f"least-squares fits of time = a + b*N per energy, {today}. wall_*: sacct ElapsedRaw (whole seconds) "
              f"of the array tasks in scaling.csv (run_type array); g4na49_*: g4na49 alone from the task log; "
              f"cpu_*: sacct TotalCPU; validation_*: the wall fit's prediction for the run_type array_validation task "
              f"(not in that fit). proj_*: wall fit including the validation task, used for the projections: "
              f"proj_wall_h_N*: single-task wall [h]; proj_chunks_N*: tasks needed so each runs <= "
              f"{TARGET_S / 60:.0f} min (25% headroom under 1 h); proj_chunk_wall_min_N*: per-chunk wall [min].")
    if totals:
        write_csv(args.out_dir / "array_vs_sequential.csv", totals,
                  f"array vs sequential at the same N, {today}. total_wall_s: sum of task wall times (array) or "
                  f"job wall (sequential); time_to_results_s: last end - first submit (includes queue wait).")
    plots(rows, fits, args.out_dir)

    for f in fit_rows:
        print(f"{f['beam_momentum_GeV_c']:>3} GeV/c ({f['n_values']}): wall = {f['wall_a_s']:.2f} ± {f['wall_a_err_s']:.2f} s"
              f" + {f['wall_b_s_per_proton'] * 1e6:.1f} ± {f['wall_b_err_s_per_proton'] * 1e6:.1f} µs × N;"
              f" g4na49 = {f['g4na49_a_s']:.2f} s + {f['g4na49_b_s_per_proton'] * 1e6:.1f} µs × N;"
              f" cpu = {f['cpu_a_s']:.2f} ± {f['cpu_a_err_s']:.2f} s + {f['cpu_b_s_per_proton'] * 1e6:.1f}"
              f" ± {f['cpu_b_err_s_per_proton'] * 1e6:.1f} µs × N;"
              f" validation N={f['validation_n']:.0f}: {f['validation_wall_s']:.1f} s vs predicted"
              f" {f['validation_predicted_wall_s']:.1f} s; projection fit ({f['proj_n_values']}): "
              f"{f['proj_a_s']:.2f} ± {f['proj_a_err_s']:.2f} s + {f['proj_b_s_per_proton'] * 1e6:.1f}"
              f" ± {f['proj_b_err_s_per_proton'] * 1e6:.1f} µs × N; peak mem {f['peak_mem_cgroup_mib_min']:.0f}-"
              f"{f['peak_mem_cgroup_mib_max']:.0f} MiB; "
              + "; ".join(f"N={N:.0e}: {f[f'proj_wall_h_N{N:.0e}']:.2f} h -> {f[f'proj_chunks_N{N:.0e}']} chunk(s) "
                          f"of {f[f'proj_chunk_wall_min_N{N:.0e}']:.1f} min" for N in PROJECT_N))
    for t in totals:
        print(f"{t['run_type']:>10} {t['job_ids']}: N={t['n_protons']} total wall {t['total_wall_s']:.1f} s, "
              f"CPU {t['total_cpu_s']:.1f} s, queue wait {t['queue_wait_s']:.0f} s, "
              f"time to results {t['time_to_results_s']:.0f} s, peak {t['peak_mem_cgroup_mib']:.0f} MiB")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ScalingError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
