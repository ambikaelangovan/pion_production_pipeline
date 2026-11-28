#!/usr/bin/env python3
"""Parse the NA49 and NA61/SHINE publication tables into normalized CSV files.

The script uses only the Python standard library.  It preserves the published
uncertainty convention: NA49 reports relative statistical uncertainty in percent,
whereas NA61 reports absolute statistical and systematic uncertainties.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "extracted"
OUT = ROOT / "data" / "processed"

COLUMNS = [
    "source_id",
    "beam_momentum_GeV_c",
    "particle",
    "observable",
    "value",
    "value_unit",
    "stat_uncertainty",
    "stat_uncertainty_unit",
    "stat_uncertainty_percent",
    "syst_uncertainty",
    "syst_uncertainty_unit",
    "xF",
    "pT_GeV_c",
    "theta_low_mrad",
    "theta_high_mrad",
    "p_low_GeV_c",
    "p_high_GeV_c",
]

NUMBER = re.compile(r"^-?\d+(?:\.\d+)?(?:[Ee][+-]?\d+)?$")
XF_HEADER = re.compile(r"\\multicolumn\{2\}\{\|c\|\}\{([^}]*)\}")


def numeric(cell: str) -> str | None:
    """Return a plain numeric TeX cell or None for a blank/non-data cell."""
    cell = cell.replace("\\hline", "").strip()
    return cell if NUMBER.fullmatch(cell) else None


def row_template(source_id: str, beam: int, particle: str, observable: str, unit: str) -> dict[str, str]:
    row = dict.fromkeys(COLUMNS, "")
    row.update(
        source_id=source_id,
        beam_momentum_GeV_c=str(beam),
        particle=particle,
        observable=observable,
        value_unit=unit,
    )
    return row


def table_block(text: str, label: str) -> str:
    label_at = text.index(rf"\label{{{label}}}")
    start = text.rfind(r"\begin{table}", 0, label_at)
    end = text.index(r"\end{table}", label_at) + len(r"\end{table}")
    return text[start:end]


def parse_na49_table(text: str, label: str, particle: str) -> list[dict[str, str]]:
    """Parse NA49 Tables 4/5: f(xF,pT) and relative statistical error."""
    rows: list[dict[str, str]] = []
    xfs: list[str] = []
    block = table_block(text, label)
    for segment in re.split(r"\\\\\s*(?:\\hline)?", block):
        if "$p_T" in segment:
            xfs = [value for value in XF_HEADER.findall(segment) if numeric(value) is not None]
            continue
        cells = [cell.strip() for cell in segment.replace("\n", " ").split("&")]
        if not cells or numeric(cells[0]) is None or not xfs:
            continue
        p_t = numeric(cells[0])
        for column, x_f in enumerate(xfs):
            value_at = 1 + 2 * column
            error_at = value_at + 1
            if error_at >= len(cells):
                continue
            value = numeric(cells[value_at])
            stat_percent = numeric(cells[error_at])
            if value is None:
                continue
            row = row_template(
                "NA49_2007_158GeV", 158, particle, "invariant_cross_section", "mb/(GeV^2/c^3)"
            )
            row.update(xF=x_f, pT_GeV_c=p_t, value=value, stat_uncertainty_percent=stat_percent or "")
            rows.append(row)
    if not rows:
        raise ValueError(f"No numerical rows parsed from NA49 {label}")
    return rows


def parse_na61_table(text: str) -> dict[str, list[dict[str, str]]]:
    """Parse the NA61 appendix longtable into pi+ and pi- binned spectra."""
    start = text.index(r"\begin {longtable*}")
    end_match = re.search(r"\\end\s*\{longtable\*\}", text[start:])
    if end_match is None:
        raise ValueError("NA61 appendix longtable end marker was not found")
    end = start + end_match.start()
    plus_rows: list[dict[str, str]] = []
    minus_rows: list[dict[str, str]] = []
    theta_low = theta_high = ""

    for line in text[start:end].splitlines():
        if "&" not in line or not line.rstrip().endswith(r"\\"):
            continue
        cells = [cell.strip().replace(r"\\", "") for cell in line.split("&")]
        if len(cells) < 23:
            continue
        if numeric(cells[0]) is not None:
            theta_low, theta_high = numeric(cells[0]) or "", numeric(cells[1]) or ""
        if not theta_low or not theta_high:
            continue
        for particle, offset, target in (("pi+", 2, plus_rows), ("pi-", 13, minus_rows)):
            p_low, p_high = numeric(cells[offset]), numeric(cells[offset + 1])
            value = numeric(cells[offset + 3])
            stat = numeric(cells[offset + 6])
            syst = numeric(cells[offset + 9])
            if value is None:
                continue
            if p_low is None or p_high is None:
                raise ValueError(f"Missing momentum bin for NA61 {particle} row: {line}")
            row = row_template(
                "NA61SHINE_2011_31GeV", 31, particle, "differential_cross_section_dp", "mb/(GeV/c)"
            )
            row.update(
                theta_low_mrad=theta_low,
                theta_high_mrad=theta_high,
                p_low_GeV_c=p_low,
                p_high_GeV_c=p_high,
                value=value,
                stat_uncertainty=stat or "",
                stat_uncertainty_unit="mb/(GeV/c)",
                syst_uncertainty=syst or "",
                syst_uncertainty_unit="mb/(GeV/c)",
            )
            target.append(row)
    if not plus_rows or not minus_rows:
        raise ValueError("No numerical NA61 appendix rows parsed")
    return {"pi_plus": plus_rows, "pi_minus": minus_rows}


INTEGRATED_COLUMNS = [
    "source_id", "beam_momentum_GeV_c", "particle", "xF",
    "F_mb_c", "F_stat_percent", "dn_dxF", "dn_dxF_stat_percent",
    "mean_pT_GeV_c", "mean_pT_stat_percent", "mean_pT2_GeV2_c2", "mean_pT2_stat_percent",
]
MULTIPLICITY_COLUMNS = ["source_id", "beam_momentum_GeV_c", "particle", "xF_min", "xF_max",
                        "mean_multiplicity", "per", "source"]


def parse_na49_integrated(text: str) -> list[dict[str, str]]:
    """Parse NA49 Table 6 (tab:integr): p_T-integrated F, dn/dx_F, <p_T>, <p_T^2> vs x_F.

    Each row holds x_F, eight pi+ cells, eight pi- cells and three dn/dy cells (y, pi+, pi-);
    the uncertainties are statistical, in percent."""
    rows: list[dict[str, str]] = []
    names = INTEGRATED_COLUMNS[4:]
    for segment in re.split(r"\\\\", table_block(text, "tab:integr")):
        cells = [c.replace("\\hline", "").strip() for c in segment.replace("\n", " ").split("&")]
        if len(cells) < 17 or numeric(cells[0]) is None:
            continue
        vals = [numeric(c) for c in cells[1:17]]
        if any(v is None for v in vals):
            raise ValueError(f"NA49 tab:integr: non-numeric cell in row {segment!r}")
        for particle, part in (("pi+", vals[:8]), ("pi-", vals[8:])):
            row = dict(source_id="NA49_2007_158GeV", beam_momentum_GeV_c="158", particle=particle, xF=cells[0])
            row.update(zip(names, part))
            rows.append(row)
    if len(rows) != 2 * 20:
        raise ValueError(f"NA49 tab:integr: expected 20 x_F rows per charge, parsed {len(rows) // 2}")
    return rows


def parse_na49_multiplicity(text: str) -> list[dict[str, str]]:
    """The total pion multiplicities NA49 quotes for -0.1 < x_F < 0.5 (Sect. 9)."""
    sentence = re.search(r"total integrated pion multiplicities in the\s+\$x_F\$ range from (-?\d\.\d+) to \+?(\d\.\d+)", text)
    found = dict(re.findall(r"\\langle n_\{\\pi\^([+-])\}\\rangle &= (\d+\.\d+)", text))
    if sentence is None or set(found) != {"+", "-"}:
        raise ValueError("NA49: total pion multiplicities (Sect. 9) not found")
    line = text[:sentence.start()].count("\n") + 1
    return [dict(source_id="NA49_2007_158GeV", beam_momentum_GeV_c="158", particle=f"pi{c}",
                 xF_min=sentence.group(1), xF_max=sentence.group(2), mean_multiplicity=found[c],
                 per="inelastic interaction", source=f"pcpaper.tex Sect. 9 (line {line}); no uncertainty quoted")
            for c in ("+", "-")]


def write_csv(path: Path, rows: list[dict[str, str]], columns: list[str] = COLUMNS) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    na49_source = RAW / "na49_pc_158gev" / "pcpaper.tex"
    na61_source = RAW / "na61shine_pc_31gev" / "submit.tex"
    if not na49_source.is_file() or not na61_source.is_file():
        raise FileNotFoundError("Raw TeX sources are missing; run scripts/01_download_data.sh first.")

    OUT.mkdir(parents=True, exist_ok=True)
    na49_text = na49_source.read_text(encoding="latin-1")
    na61_text = na61_source.read_text(encoding="latin-1")

    outputs = {
        "na49_158gev_pi_plus.csv": parse_na49_table(na49_text, "tab:pip", "pi+"),
        "na49_158gev_pi_minus.csv": parse_na49_table(na49_text, "tab:pim", "pi-"),
        **{f"na61_31gev_{name}.csv": rows for name, rows in parse_na61_table(na61_text).items()},
    }
    for filename, rows in outputs.items():
        write_csv(OUT / filename, rows)
        print(f"Wrote {len(rows):4d} rows: {OUT / filename}")
    for filename, rows, columns in (
            ("na49_158gev_integrated.csv", parse_na49_integrated(na49_text), INTEGRATED_COLUMNS),
            ("na49_158gev_multiplicity.csv", parse_na49_multiplicity(na49_text), MULTIPLICITY_COLUMNS)):
        write_csv(OUT / filename, rows, columns)
        print(f"Wrote {len(rows):4d} rows: {OUT / filename}")


if __name__ == "__main__":
    main()
