from Bio.PDB import PDBParser
import numpy as np
import csv
import os

# =========================
# User settings
# =========================
REFERENCE_PDB = "C:/Users/陈江润/Desktop/MP3_HDAC4_14-3-3/04_Model_Screening/selected_models/S633E_80da4_unrelaxed_rank_001_alphafold2_multimer_v3_model_2_seed_000.pdb"

MODEL_FILES = [
    "C:/Users/陈江润/Desktop/MP3_HDAC4_14-3-3/04_Model_Screening/selected_models/WT_unphospho_ba4b9_unrelaxed_rank_001_alphafold2_multimer_v3_model_3_seed_000.pdb",
    "C:/Users/陈江润/Desktop/MP3_HDAC4_14-3-3/04_Model_Screening/selected_models/S633D_68b46_unrelaxed_rank_001_alphafold2_multimer_v3_model_4_seed_000.pdb",
    "C:/Users/陈江润/Desktop/MP3_HDAC4_14-3-3/04_Model_Screening/selected_models/S633E_80da4_unrelaxed_rank_001_alphafold2_multimer_v3_model_2_seed_000.pdb",
    "C:/Users/陈江润/Desktop/MP3_HDAC4_14-3-3/04_Model_Screening/selected_models/P634A_1e00f_unrelaxed_rank_001_alphafold2_multimer_v3_model_4_seed_000.pdb",
]

OUTPUT_CSV = "C:/Users/陈江润/Desktop/MP3_HDAC4_14-3-3/04_Model_Screening/selected_models/metrics_summary.csv"

PROTEIN_CHAIN = "A"
PEPTIDE_CHAIN = "B"

# 参考模型里，蛋白链 A 中距 peptide 链 B 任一重原子 <= 5A 的残基定义为 groove/contact region
GROOVE_DEF_CUTOFF = 5.0

# 统计界面接触时的阈值
CONTACT_CUTOFF = 4.0

# =========================
# Helpers
# =========================
parser = PDBParser(QUIET=True)

def is_heavy_atom(atom):
    return atom.element != "H"

def get_chain(structure, chain_id):
    return structure[0][chain_id]

def residue_label(res):
    hetflag, resseq, icode = res.id
    if icode.strip():
        return f"{res.resname}{resseq}{icode.strip()}"
    return f"{res.resname}{resseq}"

def get_residue_heavy_atoms(res):
    return [a for a in res.get_atoms() if is_heavy_atom(a)]

def get_chain_heavy_atoms(chain):
    atoms = []
    for res in chain:
        atoms.extend(get_residue_heavy_atoms(res))
    return atoms

def atoms_to_coords(atoms):
    if not atoms:
        return np.zeros((0, 3), dtype=float)
    return np.array([a.coord for a in atoms], dtype=float)

def min_distance(coords1, coords2):
    if len(coords1) == 0 or len(coords2) == 0:
        return np.nan
    diff = coords1[:, None, :] - coords2[None, :, :]
    d2 = np.sum(diff * diff, axis=2)
    return float(np.sqrt(np.min(d2)))

def center_of_mass(coords):
    if len(coords) == 0:
        return np.array([np.nan, np.nan, np.nan], dtype=float)
    return np.mean(coords, axis=0)

def count_contact_residues(residues, target_atoms, cutoff=4.0):
    if not target_atoms:
        return 0
    target_coords = atoms_to_coords(target_atoms)
    n = 0
    for res in residues:
        res_atoms = get_residue_heavy_atoms(res)
        if not res_atoms:
            continue
        res_coords = atoms_to_coords(res_atoms)
        d = min_distance(res_coords, target_coords)
        if d <= cutoff:
            n += 1
    return n

def mean_bfactor_of_chain(chain):
    vals = [a.bfactor for a in chain.get_atoms() if is_heavy_atom(a)]
    if not vals:
        return np.nan
    return float(np.mean(vals))

# =========================
# Step 1: Define groove residues from reference model
# =========================
ref_struct = parser.get_structure("ref", REFERENCE_PDB)
ref_prot = get_chain(ref_struct, PROTEIN_CHAIN)
ref_pep = get_chain(ref_struct, PEPTIDE_CHAIN)

ref_pep_atoms = get_chain_heavy_atoms(ref_pep)
ref_pep_coords = atoms_to_coords(ref_pep_atoms)

groove_residues_ref = []
for res in ref_prot:
    res_atoms = get_residue_heavy_atoms(res)
    res_coords = atoms_to_coords(res_atoms)
    d = min_distance(res_coords, ref_pep_coords)
    if d <= GROOVE_DEF_CUTOFF:
        groove_residues_ref.append(res)

groove_resseqs = [res.id[1] for res in groove_residues_ref]
groove_labels = [residue_label(res) for res in groove_residues_ref]

print("Groove/contact residues defined from reference model:")
print(", ".join(groove_labels))

# =========================
# Step 2: Measure each model
# =========================
rows = []

for pdb_file in MODEL_FILES:
    model_name = os.path.splitext(os.path.basename(pdb_file))[0]
    struct = parser.get_structure(model_name, pdb_file)

    prot = get_chain(struct, PROTEIN_CHAIN)
    pep = get_chain(struct, PEPTIDE_CHAIN)

    pep_atoms = get_chain_heavy_atoms(pep)
    pep_coords = atoms_to_coords(pep_atoms)

    # 用参考模型中选出的同编号 groove 残基
    groove_residues_this = [res for res in prot if res.id[1] in groove_resseqs]
    groove_atoms = []
    for res in groove_residues_this:
        groove_atoms.extend(get_residue_heavy_atoms(res))
    groove_coords = atoms_to_coords(groove_atoms)

    pep_mean_plddt = mean_bfactor_of_chain(pep)
    min_pep_to_groove_dist = min_distance(pep_coords, groove_coords)

    pep_com = center_of_mass(pep_coords)
    groove_com = center_of_mass(groove_coords)
    com_dist = float(np.linalg.norm(pep_com - groove_com))

    pep_residues = list(pep.get_residues())
    pep_contact_res_n = count_contact_residues(pep_residues, groove_atoms, cutoff=CONTACT_CUTOFF)
    groove_contact_res_n = count_contact_residues(groove_residues_this, pep_atoms, cutoff=CONTACT_CUTOFF)

    rows.append({
        "model": model_name,
        "pep_mean_plddt": round(pep_mean_plddt, 3),
        "min_pep_to_groove_dist": round(min_pep_to_groove_dist, 3),
        "com_dist": round(com_dist, 3),
        "pep_contact_res_n": pep_contact_res_n,
        "groove_contact_res_n": groove_contact_res_n,
        "groove_residues_used": ";".join(groove_labels),
    })

# =========================
# Save
# =========================
with open(OUTPUT_CSV, "w", newline="") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "model",
            "pep_mean_plddt",
            "min_pep_to_groove_dist",
            "com_dist",
            "pep_contact_res_n",
            "groove_contact_res_n",
            "groove_residues_used",
        ],
    )
    writer.writeheader()
    writer.writerows(rows)

print(f"\nSaved to: {OUTPUT_CSV}\n")
for row in rows:
    print(row)