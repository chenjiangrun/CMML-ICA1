# Supporting Materials Scaffold

This file organizes material for the supplementary submission. Rewrite final sections in your own words.

## Supplementary Methods, Maximum 500 Words

Recommended structure:

### Input Design

- YWHAB/14-3-3 was modelled with short HDAC4 peptides containing the S632/S633/P634 motif.
- Main 11-aa peptide variants:
  - WT_11aa: `PLSRAQSSPAS`
  - S633A_11aa: `PLSRAQSAPAS`
  - S633D_11aa: `PLSRAQSDPAS`
  - S633E_11aa: `PLSRAQSEPAS`
  - P634A_11aa: `PLSRAQSSAAS`
- Additional 15-aa comparison:
  - WT_15aa: `HRPLSRAQSSPASAT`
  - S633E_15aa: `HRPLSRAQSEPASAT`
- Register-control variants:
  - S632A_11aa: `PLSRAQASPAS`
  - S632A_S633A_11aa: `PLSRAQAAPAS`
  - S632A_S633E_11aa: `PLSRAQAEPAS`
  - RmotifA_11aa: `PLSAAQSSPAS`

### Structure Prediction

- Complexes were predicted with ColabFold/AlphaFold-Multimer.
- Five ranked models were retained for each variant.
- Raw outputs were kept under the relevant numbered workflow directories.

### Quantitative Analysis

Analysis script:

```bash
python 05_Round4_Register_and_Motif_Test/analyze_all_results.py
```

Main output tables:

- `05_Round4_Register_and_Motif_Test/03_Analysis/all_rank_confidence_summary.csv`
- `05_Round4_Register_and_Motif_Test/03_Analysis/rank1_interface_summary.csv`
- `05_Round4_Register_and_Motif_Test/03_Analysis/rank1_key_pocket_distances.csv`
- `05_Round4_Register_and_Motif_Test/03_Analysis/model_level_summary_for_plotting.csv`

Metrics:

- Mean peptide pLDDT across the peptide chain.
- Mean inter-chain PAE between YWHAB and peptide residues.
- Rank-1 peptide-to-pocket centre-of-mass distance.
- Number of peptide and pocket residues in contact.
- Atom pairs within 4 A as a contact proxy.
- Atom pairs within 2 A as a clash-like close-contact proxy.
- Minimum heavy-atom distances between the residue of interest and key YWHAB pocket residues.

### Figure Generation

Quantitative figure script:

```bash
python 06_Figures/plot_round4_quantitative.py
```

Generated figure directory:

```text
06_Figures/Fig3_quantitative/round4_quantitative/
```

### Important Method Caveats

- S633D and S633E were treated as phosphomimetic substitutions, not true phosphoserine models.
- FASTA-based AlphaFold inputs do not encode phosphorylated serine.
- Contact and clash metrics are geometric proxies from unrelaxed structures.
- Hydrogen-bond-like contacts should not be interpreted as strict hydrogen bonds unless donor/acceptor identity and angles are analysed.
- AlphaFold confidence metrics do not directly measure binding affinity.

## Code/Documentation Notes

Mention that the repository is organized by workflow stage:

- `02_Model_Input/`: FASTA inputs.
- `03_AlphaFold_Output/`: initial ColabFold outputs.
- `05_Round2_Length_and_Site_Test/`: length/site-control runs.
- `05_Round4_Register_and_Motif_Test/`: register and motif-control runs.
- `06_Figures/`: generated figures.
- `07_PyMOL_Sessions/`: PyMOL scripts.
- `08_Report/`: report drafts and writing materials.

Scripts used:

- `04_Model_Screening/selected_models/analyze_alphafold_rank_confidence.py`
- `05_Round4_Register_and_Motif_Test/analyze_all_results.py`
- `06_Figures/plot_round4_quantitative.py`

## Reflection, Maximum 200 Words

Points you can adapt in your own words:

- The project began with a simple hypothesis that acidic substitutions might mimic phosphorylation.
- Repeated modelling and matched controls showed that this assumption was too simple.
- The most useful technical lesson was that computational confidence metrics must be interpreted with chemical context.
- Adding register-control variants helped separate a mutation effect from possible ambiguity caused by adjacent serines.
- A future action point is to use true phosphoserine modelling or template-guided comparison with experimental 14-3-3 phosphopeptide complexes.
- Another future action point is to improve interface analysis using stricter hydrogen-bond geometry, surface area calculations, and optional molecular dynamics refinement.

Do not copy this reflection directly; make it personal and specific to your workflow.
