"""Summarize HDAC4-YWHAB AlphaFold outputs for plotting.

The script uses only Python standard library modules. It reads existing
AlphaFold/ColabFold result folders from rounds 1, 2, and 4, then writes
CSV tables with rank confidence, rank-1 interface metrics, pocket distances,
and a compact model-level summary.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = Path(__file__).resolve().parent / "03_Analysis"

RESULT_PATTERNS = [
    "03_AlphaFold_Output/*/*.result/*",
    "05_Round2_Length_and_Site_Test/02_Output/*.result/*",
    "05_Round4_Register_and_Motif_Test/02_Output/*.result/*",
]

POCKET_RESIDUES = {
    16,
    44,
    48,
    51,
    52,
    62,
    122,
    129,
    130,
    167,
    171,
    174,
    175,
    178,
    182,
    218,
    219,
    222,
    225,
    226,
    229,
    230,
    233,
}
KEY_POCKET_RESIDUES = {51, 62, 122, 129, 130, 175, 226}
CONTACT_CUTOFF = 4.0
CLASH_CUTOFF = 2.0


def safe_float(value: str) -> float:
    try:
        return float(value)
    except ValueError:
        return float("nan")


def mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else float("nan")


def distance(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    return math.sqrt(sum((a[i] - b[i]) ** 2 for i in range(3)))


def min_distance(atoms_a: list[dict], atoms_b: list[dict]) -> float:
    if not atoms_a or not atoms_b:
        return float("nan")
    return min(distance(a["coord"], b["coord"]) for a in atoms_a for b in atoms_b)


def center(atoms: list[dict]) -> tuple[float, float, float]:
    if not atoms:
        return (float("nan"), float("nan"), float("nan"))
    return (
        mean([a["coord"][0] for a in atoms]),
        mean([a["coord"][1] for a in atoms]),
        mean([a["coord"][2] for a in atoms]),
    )


def center_coords(coords: list[tuple[float, float, float]]) -> tuple[float, float, float]:
    if not coords:
        return (float("nan"), float("nan"), float("nan"))
    return (
        mean([c[0] for c in coords]),
        mean([c[1] for c in coords]),
        mean([c[2] for c in coords]),
    )


def subtract(a: tuple[float, float, float], b: tuple[float, float, float]) -> tuple[float, float, float]:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def add(a: tuple[float, float, float], b: tuple[float, float, float]) -> tuple[float, float, float]:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def mat_vec_mul(m: list[list[float]], v: tuple[float, float, float]) -> tuple[float, float, float]:
    return (
        m[0][0] * v[0] + m[0][1] * v[1] + m[0][2] * v[2],
        m[1][0] * v[0] + m[1][1] * v[1] + m[1][2] * v[2],
        m[2][0] * v[0] + m[2][1] * v[1] + m[2][2] * v[2],
    )


def normalize4(v: list[float]) -> list[float]:
    norm = math.sqrt(sum(x * x for x in v))
    if norm == 0:
        return [1.0, 0.0, 0.0, 0.0]
    return [x / norm for x in v]


def dominant_eigenvector_4x4(m: list[list[float]], n_iter: int = 50) -> list[float]:
    v = [1.0, 0.0, 0.0, 0.0]
    for _ in range(n_iter):
        v = [
            sum(m[i][j] * v[j] for j in range(4))
            for i in range(4)
        ]
        v = normalize4(v)
    return v


def quaternion_to_rotation(q: list[float]) -> list[list[float]]:
    w, x, y, z = q
    return [
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)],
    ]


def best_fit_rotation(mobile: list[tuple[float, float, float]], target: list[tuple[float, float, float]]) -> tuple[list[list[float]], tuple[float, float, float], tuple[float, float, float]]:
    mobile_center = center_coords(mobile)
    target_center = center_coords(target)
    p = [subtract(c, mobile_center) for c in mobile]
    q = [subtract(c, target_center) for c in target]

    sxx = sum(a[0] * b[0] for a, b in zip(p, q))
    sxy = sum(a[0] * b[1] for a, b in zip(p, q))
    sxz = sum(a[0] * b[2] for a, b in zip(p, q))
    syx = sum(a[1] * b[0] for a, b in zip(p, q))
    syy = sum(a[1] * b[1] for a, b in zip(p, q))
    syz = sum(a[1] * b[2] for a, b in zip(p, q))
    szx = sum(a[2] * b[0] for a, b in zip(p, q))
    szy = sum(a[2] * b[1] for a, b in zip(p, q))
    szz = sum(a[2] * b[2] for a, b in zip(p, q))

    n = [
        [sxx + syy + szz, syz - szy, szx - sxz, sxy - syx],
        [syz - szy, sxx - syy - szz, sxy + syx, szx + sxz],
        [szx - sxz, sxy + syx, -sxx + syy - szz, syz + szy],
        [sxy - syx, szx + sxz, syz + szy, -sxx - syy + szz],
    ]
    quat = dominant_eigenvector_4x4(n)
    return quaternion_to_rotation(quat), mobile_center, target_center


def apply_transform(
    coords: list[tuple[float, float, float]],
    rotation: list[list[float]],
    mobile_center: tuple[float, float, float],
    target_center: tuple[float, float, float],
) -> list[tuple[float, float, float]]:
    return [
        add(mat_vec_mul(rotation, subtract(c, mobile_center)), target_center)
        for c in coords
    ]


def rmsd(a: list[tuple[float, float, float]], b: list[tuple[float, float, float]]) -> float:
    if not a or not b or len(a) != len(b):
        return float("nan")
    return math.sqrt(sum(distance(x, y) ** 2 for x, y in zip(a, b)) / len(a))


def read_sequence(result_dir: Path) -> tuple[str, str, str]:
    csv_files = sorted(result_dir.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No CSV sequence file in {result_dir}")
    with csv_files[0].open(newline="", encoding="utf-8-sig") as handle:
        row = next(csv.DictReader(handle))
    protein, peptide = row["sequence"].split(":", 1)
    return row["id"], protein, peptide


def infer_round(result_dir: Path) -> str:
    parts = [p.lower() for p in result_dir.parts]
    if "05_round4_register_and_motif_test" in parts:
        return "round4_register_motif"
    if "05_round2_length_and_site_test" in parts:
        return "round2_length_site"
    if "03_alphafold_output" in parts:
        return "round1_reference"
    return "unknown"


def normalize_model_id(raw_id: str, peptide: str) -> str:
    mapping = {
        "PLSRAQSSPAS": "WT_11aa",
        "PLSRAQSAPAS": "S633A_11aa",
        "PLSRAQSDPAS": "S633D_11aa",
        "PLSRAQSEPAS": "S633E_11aa",
        "PLSRAQSSAAS": "P634A_11aa",
        "HRPLSRAQSSPASAT": "WT_15aa",
        "HRPLSRAQSEPASAT": "S633E_15aa",
        "PLSRAQASPAS": "S632A_11aa",
        "PLSRAQAAPAS": "S632A_S633A_11aa",
        "PLSRAQAEPAS": "S632A_S633E_11aa",
        "PLSAAQSSPAS": "RmotifA_11aa",
    }
    return mapping.get(peptide, raw_id)


def mutation_class(model_id: str) -> str:
    if model_id.startswith("WT"):
        return "WT_control"
    if "S632A_S633" in model_id:
        return "double_serine_register"
    if model_id.startswith("S632A"):
        return "register_test"
    if model_id.startswith("S633D") or model_id.startswith("S633E"):
        return "phosphomimetic"
    if model_id.startswith("S633A"):
        return "phosphosite_loss"
    if model_id.startswith("P634A"):
        return "motif_proline_loss"
    if model_id.startswith("RmotifA"):
        return "motif_arginine_loss"
    return "other"


def score_rank(score_file: Path) -> str:
    name = score_file.name
    return name.split("_scores_")[1].split("_alphafold")[0]


def summarize_scores(result_dir: Path, raw_id: str, model_id: str, peptide: str, protein_len: int) -> list[dict]:
    rows = []
    peptide_len = len(peptide)
    for score_file in sorted(result_dir.glob("*scores_rank_*.json")):
        data = json.loads(score_file.read_text(encoding="utf-8"))
        plddt = data["plddt"]
        pae = data.get("pae")
        peptide_plddt = mean(plddt[protein_len : protein_len + peptide_len])
        protein_plddt = mean(plddt[:protein_len])
        inter_pae = float("nan")
        if pae:
            vals = []
            for i in range(protein_len, protein_len + peptide_len):
                vals.extend(pae[i][j] for j in range(protein_len))
            for i in range(protein_len):
                vals.extend(pae[i][j] for j in range(protein_len, protein_len + peptide_len))
            inter_pae = mean(vals)
        rows.append(
            {
                "model_id": model_id,
                "raw_id": raw_id,
                "round": infer_round(result_dir),
                "mutation_class": mutation_class(model_id),
                "peptide": peptide,
                "peptide_len": peptide_len,
                "rank": score_rank(score_file),
                "protein_mean_plddt": round(protein_plddt, 3),
                "peptide_mean_plddt": round(peptide_plddt, 3),
                "inter_chain_pae": round(inter_pae, 3),
            }
        )
    return rows


def parse_pdb(pdb_file: Path) -> list[dict]:
    atoms = []
    with pdb_file.open(encoding="utf-8", errors="ignore") as handle:
        for line in handle:
            if not line.startswith("ATOM"):
                continue
            element = line[76:78].strip() or line[12:16].strip()[0]
            if element == "H":
                continue
            atoms.append(
                {
                    "atom": line[12:16].strip(),
                    "resname": line[17:20].strip(),
                    "chain": line[21].strip(),
                    "resseq": int(line[22:26]),
                    "coord": (
                        safe_float(line[30:38]),
                        safe_float(line[38:46]),
                        safe_float(line[46:54]),
                    ),
                    "bfactor": safe_float(line[60:66]),
                    "element": element,
                }
            )
    return atoms


def ca_coords_by_chain(atoms: list[dict], chain: str) -> dict[int, tuple[float, float, float]]:
    return {
        a["resseq"]: a["coord"]
        for a in atoms
        if a["chain"] == chain and a["atom"] == "CA"
    }


def rank1_pdb(result_dir: Path) -> Path | None:
    files = sorted(result_dir.glob("*unrelaxed_rank_001*.pdb"))
    return files[0] if files else None


def count_contact_residues(res_atoms: dict[int, list[dict]], target_atoms: list[dict], cutoff: float) -> int:
    total = 0
    for atoms in res_atoms.values():
        if min_distance(atoms, target_atoms) <= cutoff:
            total += 1
    return total


def rank1_interface_metrics(result_dir: Path, raw_id: str, model_id: str, peptide: str) -> dict | None:
    pdb_file = rank1_pdb(result_dir)
    if pdb_file is None:
        return None
    atoms = parse_pdb(pdb_file)
    protein_atoms = [a for a in atoms if a["chain"] == "A"]
    peptide_atoms = [a for a in atoms if a["chain"] == "B"]
    pocket_atoms = [a for a in protein_atoms if a["resseq"] in POCKET_RESIDUES]
    key_pocket_atoms = [a for a in protein_atoms if a["resseq"] in KEY_POCKET_RESIDUES]

    peptide_res_atoms: dict[int, list[dict]] = {}
    pocket_res_atoms: dict[int, list[dict]] = {}
    for atom in peptide_atoms:
        peptide_res_atoms.setdefault(atom["resseq"], []).append(atom)
    for atom in pocket_atoms:
        pocket_res_atoms.setdefault(atom["resseq"], []).append(atom)

    pep_com = center(peptide_atoms)
    pocket_com = center(pocket_atoms)
    clash_pairs = 0
    contact_atom_pairs = 0
    for pep_atom in peptide_atoms:
        for pocket_atom in pocket_atoms:
            d = distance(pep_atom["coord"], pocket_atom["coord"])
            if d <= CONTACT_CUTOFF:
                contact_atom_pairs += 1
            if d <= CLASH_CUTOFF:
                clash_pairs += 1

    return {
        "model_id": model_id,
        "raw_id": raw_id,
        "round": infer_round(result_dir),
        "mutation_class": mutation_class(model_id),
        "peptide": peptide,
        "peptide_len": len(peptide),
        "rank1_pdb": pdb_file.name,
        "rank1_peptide_mean_plddt_from_pdb": round(mean([a["bfactor"] for a in peptide_atoms]), 3),
        "min_peptide_to_pocket_dist": round(min_distance(peptide_atoms, pocket_atoms), 3),
        "min_peptide_to_key_pocket_dist": round(min_distance(peptide_atoms, key_pocket_atoms), 3),
        "peptide_pocket_com_dist": round(distance(pep_com, pocket_com), 3),
        "peptide_contact_residue_count": count_contact_residues(peptide_res_atoms, pocket_atoms, CONTACT_CUTOFF),
        "pocket_contact_residue_count": count_contact_residues(pocket_res_atoms, peptide_atoms, CONTACT_CUTOFF),
        "contact_atom_pairs_le_4A": contact_atom_pairs,
        "clash_atom_pairs_le_2A": clash_pairs,
    }


def residue_of_interest(peptide: str) -> tuple[str, int]:
    mapping = {
        "PLSRAQSSPAS": ("S633", 8),
        "PLSRAQSAPAS": ("A633", 8),
        "PLSRAQSDPAS": ("D633", 8),
        "PLSRAQSEPAS": ("E633", 8),
        "PLSRAQSSAAS": ("A634", 9),
        "HRPLSRAQSSPASAT": ("S633", 10),
        "HRPLSRAQSEPASAT": ("E633", 10),
        "PLSRAQASPAS": ("A632", 7),
        "PLSRAQAAPAS": ("A632_A633", 8),
        "PLSRAQAEPAS": ("E633_after_S632A", 8),
        "PLSAAQSSPAS": ("RmotifA", 4),
    }
    return mapping.get(peptide, ("unknown", 8))


def pocket_distance_rows(result_dir: Path, raw_id: str, model_id: str, peptide: str) -> list[dict]:
    pdb_file = rank1_pdb(result_dir)
    if pdb_file is None:
        return []
    atoms = parse_pdb(pdb_file)
    label, pep_pos = residue_of_interest(peptide)
    residue_atoms = [a for a in atoms if a["chain"] == "B" and a["resseq"] == pep_pos]
    rows = []
    for pocket_res in sorted(KEY_POCKET_RESIDUES):
        pocket_atoms = [a for a in atoms if a["chain"] == "A" and a["resseq"] == pocket_res]
        rows.append(
            {
                "model_id": model_id,
                "raw_id": raw_id,
                "round": infer_round(result_dir),
                "mutation_class": mutation_class(model_id),
                "peptide": peptide,
                "residue_of_interest": label,
                "peptide_resseq": pep_pos,
                "pocket_resseq": pocket_res,
                "min_distance_to_pocket_residue": round(min_distance(residue_atoms, pocket_atoms), 3),
            }
        )
    return rows


def collect_result_dirs() -> list[Path]:
    dirs = []
    for pattern in RESULT_PATTERNS:
        for path in ROOT.glob(pattern):
            if path.is_dir() and list(path.glob("*.csv")) and list(path.glob("*scores_rank_*.json")):
                dirs.append(path)
    return sorted(set(dirs))


def pose_rmsd_rows(result_dir_map: dict[str, Path], interface_rows: list[dict]) -> list[dict]:
    ref_models = {}
    rows_by_model = {row["model_id"]: row for row in interface_rows}
    for model_id in rows_by_model:
        if model_id == "WT_11aa":
            ref_models[11] = model_id
        elif model_id == "WT_15aa":
            ref_models[15] = model_id

    parsed = {}
    for model_id, result_dir in result_dir_map.items():
        pdb_file = rank1_pdb(result_dir)
        if pdb_file:
            parsed[model_id] = parse_pdb(pdb_file)

    rows = []
    for model_id, row in rows_by_model.items():
        peptide_len = int(row["peptide_len"])
        ref_model = ref_models.get(peptide_len)
        if not ref_model or model_id not in parsed or ref_model not in parsed:
            continue

        mobile_atoms = parsed[model_id]
        ref_atoms = parsed[ref_model]
        mobile_a = ca_coords_by_chain(mobile_atoms, "A")
        ref_a = ca_coords_by_chain(ref_atoms, "A")
        shared_a = sorted(set(mobile_a) & set(ref_a))
        if len(shared_a) < 3:
            continue

        mobile_anchor = [mobile_a[r] for r in shared_a]
        ref_anchor = [ref_a[r] for r in shared_a]
        rotation, mobile_center, ref_center = best_fit_rotation(mobile_anchor, ref_anchor)
        aligned_anchor = apply_transform(mobile_anchor, rotation, mobile_center, ref_center)

        mobile_b = ca_coords_by_chain(mobile_atoms, "B")
        ref_b = ca_coords_by_chain(ref_atoms, "B")
        shared_b = sorted(set(mobile_b) & set(ref_b))
        mobile_peptide = [mobile_b[r] for r in shared_b]
        ref_peptide = [ref_b[r] for r in shared_b]
        aligned_peptide = apply_transform(mobile_peptide, rotation, mobile_center, ref_center)

        rows.append(
            {
                "model_id": model_id,
                "reference_model_id": ref_model,
                "peptide_len": peptide_len,
                "aligned_chainA_ca_rmsd": round(rmsd(aligned_anchor, ref_anchor), 3),
                "aligned_peptide_ca_rmsd_to_reference": round(rmsd(aligned_peptide, ref_peptide), 3),
            }
        )
    return rows


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rank_rows = []
    interface_rows = []
    pocket_rows = []
    result_dir_map: dict[str, Path] = {}

    for result_dir in collect_result_dirs():
        raw_id, protein, peptide = read_sequence(result_dir)
        model_id = normalize_model_id(raw_id, peptide)
        result_dir_map[model_id] = result_dir
        rank_rows.extend(summarize_scores(result_dir, raw_id, model_id, peptide, len(protein)))
        metrics = rank1_interface_metrics(result_dir, raw_id, model_id, peptide)
        if metrics:
            interface_rows.append(metrics)
        pocket_rows.extend(pocket_distance_rows(result_dir, raw_id, model_id, peptide))

    pose_rows = pose_rmsd_rows(result_dir_map, interface_rows)

    write_csv(
        OUT_DIR / "all_rank_confidence_summary.csv",
        rank_rows,
        [
            "model_id",
            "raw_id",
            "round",
            "mutation_class",
            "peptide",
            "peptide_len",
            "rank",
            "protein_mean_plddt",
            "peptide_mean_plddt",
            "inter_chain_pae",
        ],
    )
    write_csv(
        OUT_DIR / "rank1_interface_summary.csv",
        interface_rows,
        [
            "model_id",
            "raw_id",
            "round",
            "mutation_class",
            "peptide",
            "peptide_len",
            "rank1_pdb",
            "rank1_peptide_mean_plddt_from_pdb",
            "min_peptide_to_pocket_dist",
            "min_peptide_to_key_pocket_dist",
            "peptide_pocket_com_dist",
            "peptide_contact_residue_count",
            "pocket_contact_residue_count",
            "contact_atom_pairs_le_4A",
            "clash_atom_pairs_le_2A",
        ],
    )
    write_csv(
        OUT_DIR / "rank1_key_pocket_distances.csv",
        pocket_rows,
        [
            "model_id",
            "raw_id",
            "round",
            "mutation_class",
            "peptide",
            "residue_of_interest",
            "peptide_resseq",
            "pocket_resseq",
            "min_distance_to_pocket_residue",
        ],
    )
    write_csv(
        OUT_DIR / "rank1_pose_rmsd_summary.csv",
        pose_rows,
        [
            "model_id",
            "reference_model_id",
            "peptide_len",
            "aligned_chainA_ca_rmsd",
            "aligned_peptide_ca_rmsd_to_reference",
        ],
    )

    by_model = {}
    for row in rank_rows:
        model = row["model_id"]
        by_model.setdefault(model, {"rank_rows": [], "interface": None})
        by_model[model]["rank_rows"].append(row)
    for row in interface_rows:
        by_model.setdefault(row["model_id"], {"rank_rows": [], "interface": None})
        by_model[row["model_id"]]["interface"] = row

    model_rows = []
    for model_id, bundle in sorted(by_model.items()):
        rows = bundle["rank_rows"]
        iface = bundle["interface"] or {}
        rank1 = next((r for r in rows if r["rank"] == "rank_001"), rows[0] if rows else {})
        model_rows.append(
            {
                "model_id": model_id,
                "round": rank1.get("round", iface.get("round", "")),
                "mutation_class": rank1.get("mutation_class", iface.get("mutation_class", "")),
                "peptide": rank1.get("peptide", iface.get("peptide", "")),
                "peptide_len": rank1.get("peptide_len", iface.get("peptide_len", "")),
                "rank1_peptide_plddt": rank1.get("peptide_mean_plddt", ""),
                "mean_all_rank_peptide_plddt": round(mean([float(r["peptide_mean_plddt"]) for r in rows]), 3)
                if rows
                else "",
                "rank1_inter_chain_pae": rank1.get("inter_chain_pae", ""),
                "mean_all_rank_inter_chain_pae": round(mean([float(r["inter_chain_pae"]) for r in rows]), 3)
                if rows
                else "",
                "rank1_peptide_pocket_com_dist": iface.get("peptide_pocket_com_dist", ""),
                "rank1_peptide_contact_residue_count": iface.get("peptide_contact_residue_count", ""),
                "rank1_pocket_contact_residue_count": iface.get("pocket_contact_residue_count", ""),
                "rank1_clash_atom_pairs_le_2A": iface.get("clash_atom_pairs_le_2A", ""),
            }
        )

    write_csv(
        OUT_DIR / "model_level_summary_for_plotting.csv",
        model_rows,
        [
            "model_id",
            "round",
            "mutation_class",
            "peptide",
            "peptide_len",
            "rank1_peptide_plddt",
            "mean_all_rank_peptide_plddt",
            "rank1_inter_chain_pae",
            "mean_all_rank_inter_chain_pae",
            "rank1_peptide_pocket_com_dist",
            "rank1_peptide_contact_residue_count",
            "rank1_pocket_contact_residue_count",
            "rank1_clash_atom_pairs_le_2A",
        ],
    )

    print(f"Result dirs: {len(collect_result_dirs())}")
    print(f"Rank rows: {len(rank_rows)}")
    print(f"Interface rows: {len(interface_rows)}")
    print(f"Pocket distance rows: {len(pocket_rows)}")
    print(f"Pose RMSD rows: {len(pose_rows)}")
    print(f"Wrote CSV files to {OUT_DIR}")


if __name__ == "__main__":
    main()
