# ColabFold Run Instructions

## Input Set

Use the FASTA files in `01_Input/`. This set controls peptide length and mutation separately:

- 11 aa: `WT`, `S633A`, `S633D`, `S633E`, `P634A`
- 15 aa: `WT`, `S633A`, `S633D`, `S633E`, `P634A`

Each FASTA contains two chains: full-length YWHAB and one HDAC4 peptide.

## Recommended ColabFold Settings

- Run each FASTA as a protein complex / multimer prediction.
- Keep 5 model outputs per input.
- Use the same settings for every variant.
- Keep all result ZIP files and model ranks.
- Do not compare only rank 001 in the final analysis.

## After Running

Place downloaded results under:

```text
05_Round3_Matched_Length_Test/02_Output/
```

Then run:

```bash
python 04_Model_Screening/selected_models/analyze_alphafold_rank_confidence.py
```

The main comparison should use peptide pLDDT, inter-chain PAE, interface contacts, and focused distances from residue 633 to YWHAB pocket residues.
