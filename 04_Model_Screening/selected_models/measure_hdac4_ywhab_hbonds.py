from Bio.PDB import PDBParser
import os
import csv
import numpy as np

# =========================
# User settings
# =========================
MODEL_FILES = [
    r"C:\Users\陈江润\Desktop\MP3_HDAC4_14-3-3\04_Model_Screening\selected_models\WT_unphospho_ba4b9_unrelaxed_rank_001_alphafold2_multimer_v3_model_3_seed_000.pdb",
    r"C:\Users\陈江润\Desktop\MP3_HDAC4_14-3-3\04_Model_Screening\selected_models\S633D_68b46_unrelaxed_rank_001_alphafold2_multimer_v3_model_4_seed_000.pdb",
    r"C:\Users\陈江润\Desktop\MP3_HDAC4_14-3-3\04_Model_Screening\selected_models\S633E_80da4_unrelaxed_rank_001_alphafold2_multimer_v3_model_2_seed_000.pdb",
    r"C:\Users\陈江润\Desktop\MP3_HDAC4_14-3-3\04_Model_Screening\selected_models\P634A_1e00f_unrelaxed_rank_001_alphafold2_multimer_v3_model_4_seed_000.pdb",
]

OUTPUT_CSV = r"C:\Users\陈江润\Desktop\MP3_HDAC4_14-3-3\04_Model_Screening\selected_models\hbond_summary.csv"

PROTEIN_CHAIN = "A"
PEPTIDE_CHAIN = "B"

# 几何阈值：常用 3.2~3.5 Å
HBOND_DISTANCE_CUTOFF = 3.5

# 只看这些原子元素
HBOND_ELEMENTS = {"N", "O"}

# =========================
# Helpers
# =========================
parser = PDBParser(QUIET=True)

def get_chain(structure, chain_id):
    return structure[0][chain_id]

def residue_label(res):
    hetflag, resseq, icode = res.id
    if icode.strip():
        return f"{res.resname}{resseq}{icode.strip()}"
    return f"{res.resname}{resseq}"

def is_hbond_atom(atom):
    return atom.element in HBOND_ELEMENTS

def get_hbond_atoms_from_chain(chain):
    atoms = []
    for res in chain:
        for atom in res.get_atoms():
            if is_hbond_atom(atom):
                atoms.append(atom)
    return atoms

def atom_distance(a, b):
    return float(np.linalg.norm(a.coord - b.coord))

# =========================
# Main
# =========================
rows = []

for pdb_file in MODEL_FILES:
    model_name = os.path.splitext(os.path.basename(pdb_file))[0]
    structure = parser.get_structure(model_name, pdb_file)

    prot = get_chain(structure, PROTEIN_CHAIN)
    pep = get_chain(structure, PEPTIDE_CHAIN)

    prot_atoms = get_hbond_atoms_from_chain(prot)
    pep_atoms = get_hbond_atoms_from_chain(pep)

    hbond_pairs = []
    pep_res_with_hbond = set()
    prot_res_with_hbond = set()

    for pa in pep_atoms:
        pep_res = pa.get_parent()
        for qa in prot_atoms:
            prot_res = qa.get_parent()

            d = atom_distance(pa, qa)
            if d <= HBOND_DISTANCE_CUTOFF:
                hbond_pairs.append((
                    residue_label(pep_res), pa.name,
                    residue_label(prot_res), qa.name,
                    round(d, 3)
                ))
                pep_res_with_hbond.add(residue_label(pep_res))
                prot_res_with_hbond.add(residue_label(prot_res))

    rows.append({
        "model": model_name,
        "hbond_pair_count": len(hbond_pairs),
        "peptide_residues_in_hbond": len(pep_res_with_hbond),
        "protein_residues_in_hbond": len(prot_res_with_hbond),
        "hbond_pairs_preview": "; ".join(
            [f"{p_res}:{p_atom}-{q_res}:{q_atom}({dist})"
             for p_res, p_atom, q_res, q_atom, dist in hbond_pairs[:15]]
        )
    })

# Save CSV
with open(OUTPUT_CSV, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "model",
            "hbond_pair_count",
            "peptide_residues_in_hbond",
            "protein_residues_in_hbond",
            "hbond_pairs_preview",
        ],
    )
    writer.writeheader()
    writer.writerows(rows)

print(f"Saved to: {OUTPUT_CSV}\n")
for row in rows:
    print(row)