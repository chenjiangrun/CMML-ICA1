# AF3 Core 11-aa Validation Bundle

This folder consolidates the AlphaFold 3 validation set for the HDAC4/YWHAB core 11-aa comparison.

## Contents

- `01_Raw_Zips/`
  Raw AlphaFold Server download archives for:
  - `WT_11aa`
  - `pS633_11aa`
  - `S633D_11aa`
  - `S633E_11aa`
  - `P634A_11aa`

- `02_Extracted/`
  Extracted AlphaFold Server result folders copied from `10_AF3_Server_Output/`.
  These copies are for focused AF3-only analysis without touching the broader workflow folders.

- `03_Tables/`
  Current AF3 summary tables:
  - `af3_core11_model_summary_2026-04-16.csv`
  - `af3_core11_rank1_pocket_summary_2026-04-16.csv`
  - `af3_wt_ps633_value_check_2026-04-16.csv`

- `04_Figures/`
  Reserved for AF3-specific plots and figure panels.

## Recommended Starting Tables

- Use `af3_core11_model_summary_2026-04-16.csv` for confidence-based plots.
- Use `af3_core11_rank1_pocket_summary_2026-04-16.csv` for pocket-contact comparisons.
- Use `af3_wt_ps633_value_check_2026-04-16.csv` for AF2 versus AF3 interpretation notes.

## Current Interpretation Snapshot

- `S633D_11aa_AF3` shows the strongest AF3 confidence metrics in the matched 11-aa set.
- `pS633_11aa_AF3` is most valuable as the true phosphoserine reference.
- `pS633_11aa_AF3` samples a pocket-contact pattern that differs from both `S633D_11aa_AF3` and `S633E_11aa_AF3`.
- `P634A_11aa_AF3` remains the clearest disruptive variant.
