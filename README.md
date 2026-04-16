# CMML-ICA1 Code Repository

This repository contains the main analysis and figure-generation scripts for the HDAC4/14-3-3 mini-project.

## Included Files

- `04_Model_Screening/selected_models/analyze_alphafold_rank_confidence.py`
- `04_Model_Screening/selected_models/measure_hdac4_ywhab_metrics.py`
- `04_Model_Screening/selected_models/measure_hdac4_ywhab_hbonds.py`
- `04_Model_Screening/selected_models/measure_round2_metrics.py`
- `05_Round4_Register_and_Motif_Test/analyze_all_results.py`
- `06_Figures/plot_design_overview.py`
- `06_Figures/plot_af3_core11_validation.py`

## Purpose Of The Main Scripts

- `analyze_alphafold_rank_confidence.py`
  Summarizes AlphaFold rank confidence across screening models.
- `measure_hdac4_ywhab_metrics.py`
  Calculates selected-model interface and geometry metrics.
- `measure_hdac4_ywhab_hbonds.py`
  Summarizes hydrogen-bond-like geometric contacts.
- `measure_round2_metrics.py`
  Computes metrics for the round-2 comparison.
- `analyze_all_results.py`
  Main quantitative analysis script for the matched-length and register-control study.
- `plot_design_overview.py`
  Generates the study-design overview figure.
- `plot_af3_core11_validation.py`
  Generates the AF3 core 11-aa validation figure.

## Note

This GitHub repository is intentionally limited to code and a minimal navigation file. Raw AlphaFold outputs, report drafts, submission packages, and other large project materials were kept out of the GitHub version.
