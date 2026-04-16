from Bio.PDB import PDBParser
import numpy as np
import csv
import os

# =========================
# 路径（按你桌面结构写死）
# =========================
BASE = r"C:\Users\陈江润\Desktop\MP3_HDAC4_14-3-3\05_Round2_Length_and_Site_Test\03_Selected_models"

REFERENCE_PDB = BASE + r"\WT_15aa_f5c32_unrelaxed_rank_001_alphafold2_multimer_v3_model_4_seed_000.pdb"

MODEL_FILES = [
    BASE + r"\S633A_11aa_ef3ad_unrelaxed_rank_001_alphafold2_multimer_v3_model_4_seed_000.pdb",
    BASE + r"\WT_15aa_f5c32_unrelaxed_rank_001_alphafold2_multimer_v3_model_4_seed_000.pdb",
    BASE + r"\15aaS633E_be9c3_unrelaxed_rank_001_alphafold2_multimer_v3_model_2_seed_000.pdb",
]

OUTPUT_CSV = BASE + r"\round2_metrics_summary.csv"

PROTEIN_CHAIN = "A"
PEPTIDE_CHAIN = "B"

GROOVE_DEF_CUTOFF = 5.0
CONTACT_CUTOFF = 4.0

# =========================
# Functions
# =========================
parser = PDBParser(QUIET=True)

def is_heavy(atom):
    return atom.element != "H"

def get_chain(structure, cid):
    return structure[0][cid]

def atoms_from_res(res):
    return [a for a in res.get_atoms() if is_heavy(a)]

def atoms_from_chain(chain):
    atoms = []
    for r in chain:
        atoms.extend(atoms_from_res(r))
    return atoms

def coords(atoms):
    return np.array([a.coord for a in atoms]) if atoms else np.zeros((0,3))

def min_dist(c1, c2):
    if len(c1)==0 or len(c2)==0:
        return np.nan
    d = c1[:,None,:] - c2[None,:,:]
    return float(np.sqrt(np.min(np.sum(d*d, axis=2))))

def com(c):
    return np.mean(c, axis=0) if len(c)>0 else np.array([np.nan]*3)

def count_contact(residues, target_atoms, cutoff):
    t = coords(target_atoms)
    n = 0
    for r in residues:
        rc = coords(atoms_from_res(r))
        if len(rc)==0: continue
        if min_dist(rc, t) <= cutoff:
            n += 1
    return n

def mean_plddt(chain):
    vals = [a.bfactor for a in chain.get_atoms() if is_heavy(a)]
    return float(np.mean(vals)) if vals else np.nan

# =========================
# Step 1: define groove
# =========================
ref = parser.get_structure("ref", REFERENCE_PDB)
refA = get_chain(ref, PROTEIN_CHAIN)
refB = get_chain(ref, PEPTIDE_CHAIN)

refB_atoms = atoms_from_chain(refB)
refB_coords = coords(refB_atoms)

groove_ids = []
for r in refA:
    rc = coords(atoms_from_res(r))
    if min_dist(rc, refB_coords) <= GROOVE_DEF_CUTOFF:
        groove_ids.append(r.id[1])

# =========================
# Step 2: compute
# =========================
rows = []

for f in MODEL_FILES:
    name = os.path.basename(f)
    s = parser.get_structure(name, f)

    A = get_chain(s, PROTEIN_CHAIN)
    B = get_chain(s, PEPTIDE_CHAIN)

    B_atoms = atoms_from_chain(B)
    B_coords = coords(B_atoms)

    groove_res = [r for r in A if r.id[1] in groove_ids]
    groove_atoms = []
    for r in groove_res:
        groove_atoms.extend(atoms_from_res(r))
    groove_coords = coords(groove_atoms)

    row = {
        "model": name,
        "pep_mean_plddt": round(mean_plddt(B),3),
        "min_pep_to_groove_dist": round(min_dist(B_coords, groove_coords),3),
        "com_dist": round(np.linalg.norm(com(B_coords)-com(groove_coords)),3),
        "pep_contact_res_n": count_contact(list(B), groove_atoms, CONTACT_CUTOFF),
        "groove_contact_res_n": count_contact(groove_res, B_atoms, CONTACT_CUTOFF),
    }

    rows.append(row)

# save
with open(OUTPUT_CSV, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("Saved:", OUTPUT_CSV)
for r in rows:
    print(r)