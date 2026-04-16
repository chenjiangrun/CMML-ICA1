# CMML-ICA1

This repository contains the working files, analysis scripts, figures, and submission-ready documents for the HDAC4/14-3-3 mini-project.

## Repository Structure

- `02_Model_Input/`
  Input FASTA files and modelling inputs.
- `03_AlphaFold_Output/`
  Raw AlphaFold/ColabFold output folders and archives.
- `04_Model_Screening/selected_models/`
  Early screening scripts and summary tables.
- `05_Round4_Register_and_Motif_Test/`
  Main downstream analysis for matched-length and register-control comparisons.
- `06_Figures/`
  Scripts and exported figures used in the report.
- `07_PyMOL_Sessions/`
  Structural visualization command files and session materials.
- `08_Report/`
  Main report, supporting materials, and export scripts.
- `11_AF3_Core11_Validation/`
  Consolidated AF3 validation outputs and summary tables.
- `12_Final_Submission_Package/`
  Submission-ready packaged materials.
- `13_Blackboard_Submission_Ready/`
  Final upload-ready report and supporting zip.

## Key Scripts

- `05_Round4_Register_and_Motif_Test/analyze_all_results.py`
  Main quantitative analysis script for the round 4 comparison.
- `06_Figures/plot_design_overview.py`
  Generates Figure 1, the study-design overview.
- `06_Figures/plot_af3_core11_validation.py`
  Generates Figure 2, the AF3 core 11-aa validation figure.
- `04_Model_Screening/selected_models/analyze_alphafold_rank_confidence.py`
  Summarizes AlphaFold rank confidence across screening models.
- `04_Model_Screening/selected_models/measure_hdac4_ywhab_metrics.py`
  Calculates screening metrics from selected PDB models.
- `04_Model_Screening/selected_models/measure_hdac4_ywhab_hbonds.py`
  Summarizes hydrogen-bond-like geometric contacts.
- `04_Model_Screening/selected_models/measure_round2_metrics.py`
  Computes round-2 model metrics.

## Main Report Outputs

- Main report source:
  `08_Report/MAIN_REPORT_FINAL_SUBMISSION.md`
- Supporting materials source:
  `08_Report/SUPPORTING_MATERIALS.md`
- Submission-ready package:
  `12_Final_Submission_Package/`
- Blackboard upload-ready files:
  `13_Blackboard_Submission_Ready/`

## Notes For Review

- `S633D` and `S633E` are treated as phosphomimetic substitutions, not true phosphoserine models.
- True phosphoserine comparison is represented by the AF3 `pS633`/`CCD_SEP` models.
- Raw AlphaFold outputs are retained for traceability; the report conclusions are based on the selected downstream analyses and AF3 validation summaries.
