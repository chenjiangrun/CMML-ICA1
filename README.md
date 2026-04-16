# CMML-ICA1

This repository contains the code, figures, analysis tables, and submission files for the HDAC4/14-3-3 mini-project.

## Quick Navigation For Marking

If you want to review the project quickly, the most useful files are:

- Main report:
  `08_Report/MAIN_REPORT_FINAL_SUBMISSION.md`
- Supporting materials:
  `08_Report/SUPPORTING_MATERIALS.md`
- Submission-ready package:
  `12_Final_Submission_Package/`
- Blackboard upload-ready files:
  `13_Blackboard_Submission_Ready/`

## Where The Main Results Come From

- Figure 1 design overview:
  `06_Figures/plot_design_overview.py`
- Figure 2 AF3 core 11-aa validation:
  `06_Figures/plot_af3_core11_validation.py`
- Main quantitative analysis:
  `05_Round4_Register_and_Motif_Test/analyze_all_results.py`
- Early AlphaFold screening summary:
  `04_Model_Screening/selected_models/analyze_alphafold_rank_confidence.py`
- Selected-model metric calculations:
  `04_Model_Screening/selected_models/measure_hdac4_ywhab_metrics.py`
- Hydrogen-bond-like geometric summary:
  `04_Model_Screening/selected_models/measure_hdac4_ywhab_hbonds.py`
- Round-2 metric calculations:
  `04_Model_Screening/selected_models/measure_round2_metrics.py`

## Key Tables And Outputs

- AF3 core validation summary table:
  `11_AF3_Core11_Validation/03_Tables/af3_core11_model_summary_2026-04-16.csv`
- AF3 rank-1 pocket comparison:
  `11_AF3_Core11_Validation/03_Tables/af3_core11_rank1_pocket_summary_2026-04-16.csv`
- AF3 WT vs pS633 value check:
  `11_AF3_Core11_Validation/03_Tables/af3_wt_ps633_value_check_2026-04-16.csv`
- Final packaged supplementary tables:
  `12_Final_Submission_Package/04_Supplementary_Tables/`

## Repository Structure

- `02_Model_Input/`
  Input FASTA files and modelling inputs.
- `03_AlphaFold_Output/`
  Raw AlphaFold/ColabFold output folders and archives.
- `04_Model_Screening/selected_models/`
  Early screening scripts and summary tables.
- `05_Round2_Length_and_Site_Test/`
  Length and site-control modelling outputs.
- `05_Round3_Matched_Length_Test/`
  Matched-length comparison inputs and outputs.
- `05_Round4_Register_and_Motif_Test/`
  Main downstream analysis for matched-length and register-control comparisons.
- `05_Structural_Analysis/`
  Structural measurements and derived summary tables.
- `06_Figures/`
  Figure-generation scripts and exported figures.
- `07_PyMOL_Sessions/`
  Structural visualization command files and session materials.
- `08_Report/`
  Main report, supporting materials, and export scripts.
- `10_AF3_Server_Output/`
  AF3 server output files.
- `11_AF3_Core11_Validation/`
  Consolidated AF3 validation outputs and summary tables.
- `12_Final_Submission_Package/`
  Submission-ready packaged materials.
- `13_Blackboard_Submission_Ready/`
  Final upload-ready report and supporting zip.

## Important Interpretation Notes

- `S633D` and `S633E` are treated as phosphomimetic substitutions, not true phosphoserine models.
- True phosphoserine comparison is represented by the AF3 `pS633`/`CCD_SEP` models.
- Raw AlphaFold outputs are retained for traceability, but the report conclusions are based on the selected downstream analyses and AF3 validation summaries.
