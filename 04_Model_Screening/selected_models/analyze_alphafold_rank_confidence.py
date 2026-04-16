"""Summarize AlphaFold peptide confidence and inter-chain PAE for all ranks.

This script does not require Biopython. It reads AlphaFold CSV sequence files
and scores_rank JSON files from the repository layout.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = Path(__file__).with_name("rank_confidence_summary.csv")

RESULT_GLOBS = [
    "03_AlphaFold_Output/*/*.result/*",
    "05_Round2_Length_and_Site_Test/02_Output/*.result/*",
]


def read_sequence(result_dir: Path) -> tuple[str, str]:
    csv_files = list(result_dir.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No sequence CSV found in {result_dir}")

    with csv_files[0].open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    sequence = rows[0]["sequence"]
    protein, peptide = sequence.split(":", 1)
    return protein, peptide


def mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else float("nan")


def inter_chain_pae(pae: list[list[float]], protein_len: int, peptide_len: int) -> float:
    values = []
    peptide_range = range(protein_len, protein_len + peptide_len)
    protein_range = range(protein_len)
    for i in peptide_range:
        values.extend(pae[i][j] for j in protein_range)
    for i in protein_range:
        values.extend(pae[i][j] for j in peptide_range)
    return mean(values)


def summarize_result_dir(result_dir: Path) -> list[dict[str, object]]:
    protein, peptide = read_sequence(result_dir)
    protein_len = len(protein)
    peptide_len = len(peptide)
    rows = []

    for score_file in sorted(result_dir.glob("*scores_rank_*.json")):
        data = json.loads(score_file.read_text(encoding="utf-8"))
        plddt = data["plddt"]
        rank = score_file.name.split("_scores_")[1].split("_alphafold")[0]
        peptide_plddt = mean(plddt[protein_len : protein_len + peptide_len])
        protein_plddt = mean(plddt[:protein_len])
        pae = data.get("pae")
        rows.append(
            {
                "model": result_dir.name,
                "rank": rank,
                "peptide": peptide,
                "peptide_len": peptide_len,
                "protein_mean_plddt": round(protein_plddt, 3),
                "peptide_mean_plddt": round(peptide_plddt, 3),
                "inter_chain_pae": round(inter_chain_pae(pae, protein_len, peptide_len), 3)
                if pae
                else "",
            }
        )
    return rows


def main() -> None:
    rows: list[dict[str, object]] = []
    for pattern in RESULT_GLOBS:
        for result_dir in sorted(ROOT.glob(pattern)):
            if result_dir.is_dir():
                rows.extend(summarize_result_dir(result_dir))

    fieldnames = [
        "model",
        "rank",
        "peptide",
        "peptide_len",
        "protein_mean_plddt",
        "peptide_mean_plddt",
        "inter_chain_pae",
    ]
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {OUTPUT}")


if __name__ == "__main__":
    main()
