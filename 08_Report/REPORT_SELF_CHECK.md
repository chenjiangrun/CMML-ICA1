# Report Self-Check

## Files Prepared

- Main report draft: `08_Report/MAIN_REPORT_WORKING_DRAFT.md`
- Supporting materials source: `08_Report/SUPPORTING_MATERIALS.md`
- Main Figure 1 candidate: `06_Figures/Fig1_design_overview/figure1_design_overview.png`
- Main Figure 2 candidate: `06_Figures/Fig2_af3_core11_validation/figure2_af3_core11_validation.png`

## Word Counts

Using a conservative local count:

- Abstract: 61 words by local script counting
- Main text excluding abstract: 1000 words by local script counting
- Supplementary Methods: 301 words by local script counting
- Reflection: 113 words by local script counting

These are below the stated limits of 70 words for the abstract, 1000 words for the main text, 500 words for supplementary methods, and 200 words for reflection.

## Scientific Claim Check

- S633D and S633E are described as phosphomimetic substitutions, not true phosphorylated S633.
- True pS633 is now represented by the AF3 `CCD_SEP` model, not by D or E.
- The main conclusion is cautious: phosphomimetics do not reproduce the pocket-contact pattern of true pS633, and P634A is the clearest disruptive mutation.
- AlphaFold confidence metrics are not described as binding free energies.
- Contact and distance measurements are treated as geometric proxies.
- The mixed-tool limitation is stated: AlphaFold-Multimer screening and AF3 validation should not be merged into one numeric rank order.

## Evidence Check

The numerical values in the Results section were checked against:

- `11_AF3_Core11_Validation/03_Tables/af3_core11_model_summary_2026-04-16.csv`
- `11_AF3_Core11_Validation/03_Tables/af3_core11_rank1_pocket_summary_2026-04-16.csv`
- `05_Round4_Register_and_Motif_Test/03_Analysis/model_level_summary_for_plotting.csv`

Key values used:

- AF3 WT_11aa: peptide pLDDT 62.43, inter-chain PAE 10.63, ranking score 0.81
- AF3 pS633_11aa: peptide pLDDT 54.25, inter-chain PAE 10.42, ranking score 0.82
- AF3 S633D_11aa: peptide pLDDT 65.44, inter-chain PAE 10.05, ranking score 0.85
- AF3 S633E_11aa: peptide pLDDT 65.20, inter-chain PAE 10.78, ranking score 0.82
- AF3 P634A_11aa: peptide pLDDT 52.20, inter-chain PAE 13.95, ranking score 0.68
- AF3 pS633_11aa pocket shift toward residues 62, 129 and 130 differs from both S633D and S633E
- Earlier AlphaFold-Multimer screening still supports the decision to focus on the matched 11-aa set

## Tomorrow's Manual Checks

- Confirm Figure 1 remains readable after insertion into Word or PDF.
- Check the new AF3 Figure 2 readability after inserting into Word or PDF.
- Decide whether to keep the AF3 validation figure as the main Figure 2 or move the older AF2 figure to supplement only.
- Cite supplementary items explicitly from the main text if they are included in the final submission.
