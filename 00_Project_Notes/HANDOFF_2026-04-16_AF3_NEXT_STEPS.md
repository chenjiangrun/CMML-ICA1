# Handoff Notes - 2026-04-16 - AlphaFold 3 Next Steps

## Current Report Status

- Main report final text prepared:
  - `08_Report/MAIN_REPORT_FINAL_SUBMISSION.md`
  - `08_Report/MAIN_REPORT_FINAL_SUBMISSION.docx`
- Final-ready reading-order draft also exists:
  - `08_Report/MAIN_REPORT_FINAL_READY.md`
- Main figures prepared:
  - `06_Figures/Fig1_design_overview/figure1_design_overview.png`
  - `06_Figures/Fig3_quantitative/round4_quantitative/figure2_quantitative_summary_2x2.png`

## New Analysis Added In This Session

- Added WT-referenced peptide pose RMSD analysis to:
  - `05_Round4_Register_and_Motif_Test/analyze_all_results.py`
- Generated:
  - `05_Round4_Register_and_Motif_Test/03_Analysis/rank1_pose_rmsd_summary.csv`

Core RMSD values currently used:

- `S633D_11aa`: 3.351 A
- `S633E_11aa`: 1.750 A
- `P634A_11aa`: 4.156 A

Interpretation currently used in the report:

- `S633D` stays close to WT by confidence metrics.
- `S633E` is weaker by confidence metrics but still relatively WT-like in pose.
- `P634A` is the clearest disruptive mutation by both confidence and structural displacement.

## AlphaFold 3 Web Server Status

User opened the AlphaFold Server web interface.

Observed from the server page:

- `Add entity` is available, so multi-chain jobs are supported.
- `Upload JSON` is available, which is important because true `pS633` may need JSON input rather than plain sequence entry.

The next unresolved check is whether the web UI directly supports modified residues.

## Exact Next Step For Next Session

The UI check is now complete.

Observed from user screenshot:

- the three-dot menu includes `PTMs`
- therefore the web UI supports direct residue modification
- `Upload JSON` is still available as fallback, but is not the first choice now

## Exact AF3 Web Steps Reached

The user should next create one test job in the web UI with two entities:

1. Entity 1: `Protein`, copies `1`
   - sequence = `YWHAB`
2. Entity 2: `Protein`, copies `1`
   - sequence = WT 11-aa peptide

Sequences prepared:

- `YWHAB`
  - `MTMDKSELVQKAKLAEQAERYDDMAAAMKAVTEQGHELSNEERNLLSVAYKNVVGARRSSWRVISSIEQKTERNEKKQQMGKEYREKIEAELQDICNDVLELLDKYLIPNATQPESKVFYLKMKGDYFRYLSEVASGDNKQTTVSNSQQAYQEAFEISKKEMQPTHPIRLGLALNFSVFYYEILNSPEKACSLAKTAFDEAIAELDTLNEESYKDSTLIMQLLRDNLTWTSENQGDEGDAGEGEN`
- WT peptide
  - `PLSRAQSSPAS`

Then:

3. open the three-dot menu on the peptide row
4. click `PTMs`
5. modify the second `S` in `PLSRAQSSPAS`
   - this is residue position 8 in the 11-aa peptide
   - this corresponds to `S633`
6. choose phosphoserine if available
   - expected names may include `Phosphoserine`, `SEP`, or similar
7. save the PTM edit
8. continue to the preview page
9. take a screenshot before submitting

## Immediate Next Check Required

At the next session, inspect the preview page and confirm:

- the PTM was applied to the second `S`, not the first one
- the peptide still appears as a separate entity from `YWHAB`
- the system is recognized correctly before job submission

Suggested first job name:

- `HDAC4_YWHAB_pS633_11aa_test1`

## Goal Of The AF3 Follow-Up

Generate a true `pS633` reference model to strengthen the report limitation section and compare:

- WT_11aa
- S633D_11aa
- S633E_11aa
- P634A_11aa
- true `pS633`

Preferred outputs from that future run:

- rank-1 structure
- confidence values
- WT-referenced RMSD
- key pocket distances
- optional stricter interface analysis later

## Important Scientific Guardrails

- Do not describe `S633D` or `S633E` as true phosphorylation.
- Treat RMSD as pose similarity after receptor alignment, not as binding affinity.
- Keep claims in terms of predicted confidence, model support, and interface geometry.
