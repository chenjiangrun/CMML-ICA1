# Supporting Materials

## Supplementary Methods

YWHAB was modelled with short HDAC4 peptides containing the S632/S633/P634 motif. The main matched 11-residue peptide set was WT_11aa (`PLSRAQSSPAS`), S633A_11aa (`PLSRAQSAPAS`), S633D_11aa (`PLSRAQSDPAS`), S633E_11aa (`PLSRAQSEPAS`) and P634A_11aa (`PLSRAQSSAAS`). A peptide-length comparison used WT_15aa (`HRPLSRAQSSPASAT`) and S633E_15aa (`HRPLSRAQSEPASAT`). Register-control variants were S632A_11aa (`PLSRAQASPAS`), S632A_S633A_11aa (`PLSRAQAAPAS`), S632A_S633E_11aa (`PLSRAQAEPAS`) and RmotifA_11aa (`PLSAAQSSPAS`).

Complex structures were first predicted using ColabFold/AlphaFold-Multimer as a screening step, retaining five ranked models per variant where available. A matched AlphaFold 3 validation set was then generated for the core 11-aa comparison of WT_11aa, pS633_11aa, S633D_11aa, S633E_11aa and P634A_11aa. The 15-aa models were kept as a sensitivity test for peptide-window effects. The final mechanistic comparison was restricted to the matched 11-aa set so that length was not changing together with mutation state. Raw outputs were stored in the numbered workflow directories and then consolidated in `11_AF3_Core11_Validation/` for focused downstream analysis.

Quantitative analysis was run with:

```bash
python 05_Round4_Register_and_Motif_Test/analyze_all_results.py
```

The AlphaFold-Multimer screening tables were `all_rank_confidence_summary.csv`, `model_level_summary_for_plotting.csv`, `rank1_interface_summary.csv`, `rank1_key_pocket_distances.csv` and `rank1_pose_rmsd_summary.csv` in `05_Round4_Register_and_Motif_Test/03_Analysis/`. The AF3 validation tables were `af3_core11_model_summary_2026-04-16.csv`, `af3_core11_rank1_pocket_summary_2026-04-16.csv` and `af3_wt_ps633_value_check_2026-04-16.csv` in `11_AF3_Core11_Validation/03_Tables/`. The primary confidence metrics were peptide pLDDT, inter-chain PAE and AF3 ranking score. Rank-1 structures were also used to compare pocket-distance patterns relative to WT.

The AF3 validation figure was generated with:

```bash
python 06_Figures/plot_af3_core11_validation.py
```

The generated AF3 panel set is in `06_Figures/Fig2_af3_core11_validation/`. Structural images were prepared from PyMOL command files stored in `07_PyMOL_Sessions/`.

S633D and S633E were treated only as phosphomimetic substitutions. The AlphaFold 3 validation set directly encoded true phosphoserine as `CCD_SEP` for pS633_11aa. Contact and distance measurements were interpreted as geometric proxies from unrelaxed models, not as binding free energies or strict hydrogen-bond assignments. Because the screening models and AF3 models come from different tools, their score scales were compared qualitatively rather than merged into one numeric ranking.

Approximate word count: 301

## Code and Documentation

The project repository is organized by workflow stage. Input FASTA files are in `02_Model_Input/` and later round-specific input folders. Initial AlphaFold/ColabFold outputs are in `03_AlphaFold_Output/`, with length/site-control and register-control analyses in `05_Round2_Length_and_Site_Test/` and `05_Round4_Register_and_Motif_Test/`. The AF3 validation bundle is in `11_AF3_Core11_Validation/`. Generated figures are in `06_Figures/`, PyMOL scripts are in `07_PyMOL_Sessions/`, and report drafts are in `08_Report/`.

The code and submission-ready analysis materials are also available on GitHub at `https://github.com/chenjiangrun/CMML-ICA1`, so the marker can review the scripts and repository structure directly.

The main scripts used to generate or analyse results were:

- `04_Model_Screening/selected_models/analyze_alphafold_rank_confidence.py`
- `04_Model_Screening/selected_models/measure_hdac4_ywhab_metrics.py`
- `04_Model_Screening/selected_models/measure_hdac4_ywhab_hbonds.py`
- `04_Model_Screening/selected_models/measure_round2_metrics.py`
- `05_Round4_Register_and_Motif_Test/analyze_all_results.py`
- `06_Figures/plot_design_overview.py`
- `06_Figures/plot_af3_core11_validation.py`

## Reflection

This project began with the simple idea that S633D or S633E might mimic phosphorylation and improve predicted HDAC4-YWHAB interface support. The later AF3 validation changed the answer. It showed that the more important question was not just whether D or E gave a high-confidence model, but whether they reproduced the same pocket-contact pattern as true phosphoserine. They did not. The main lesson was therefore both chemical and computational: phosphomimetics can be useful, but they are not automatically reliable structural substitutes. In future work I would compare the AF3 poses with experimental 14-3-3 phosphopeptide complexes and add stricter interface analysis such as buried surface area and geometry-filtered hydrogen bonds.

Approximate word count: 113

## Supplementary Figures and Tables

Items included or suitable for inclusion:

- Supplementary Table 1: AF3 core validation summary from `af3_core11_model_summary_2026-04-16.csv`.
- Supplementary Figure 1: AF3 core validation panel set from `figure2_af3_core11_validation.png`.
- Supplementary Table 2: AF3 pocket comparison from `af3_core11_rank1_pocket_summary_2026-04-16.csv`.
- Supplementary Table 3: WT-referenced peptide pose RMSD from `rank1_pose_rmsd_summary.csv`.
