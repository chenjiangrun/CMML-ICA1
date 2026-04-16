# Final Submission Checklist

## Main Report

- [x] Abstract is 70 words or fewer.
- [x] Main text is 1000 words or fewer.
- [x] Main text contains background, aim, results, and discussion.
- [x] No extra methods-heavy detail is hidden in figure legends.
- [x] Maximum 2 main display items.
- [ ] Figures are readable after export to PDF/Word.
- [x] Figure 1 can be supplied as a code-generated overview figure with no PyMOL watermark.
- [x] S633D/S633E are described as phosphomimetic substitutions, not true phosphorylation.
- [x] True pS633 is represented by an explicit AF3 `CCD_SEP` model.
- [x] Claims use "predicted confidence", "model support", or "interface geometry" instead of direct binding-affinity language.
- [x] P634A is presented as the clearest disruptive mutation.
- [x] Limitations explain that AF3 validation and earlier AlphaFold-Multimer screening use different score scales.

## Supporting Materials

- [x] Supplementary methods are 500 words or fewer.
- [x] Reflection is 200 words or fewer.
- [x] Code/documentation location is stated.
- [x] All scripts needed to regenerate tables/figures are listed.
- [x] Supplementary figures/tables are limited to 5.
- [ ] Supplementary items are cited from the main text if included.

## Evidence Checks

- [x] AF3 rank-1 peptide pLDDT values match `af3_core11_model_summary_2026-04-16.csv`.
- [x] AF3 rank-1 inter-chain PAE values match `af3_core11_model_summary_2026-04-16.csv`.
- [x] Any statement about AF3 pocket shifts matches `af3_core11_rank1_pocket_summary_2026-04-16.csv`.
- [x] Figure captions match the plotted variants.
- [x] Any statement about contacts/clashes is described as a geometric proxy.
- [x] Any statement about hydrogen bonds is qualified unless strict donor/acceptor and angle analysis was performed.

## Files Most Likely To Submit Or Use

- Main report document: to be written by student.
- Supporting methods/reflection document: to be written by student.
- Code/documentation: repository or zipped scripts.
- Main figures:
  - Design overview figure from `06_Figures/Fig1_design_overview/`.
  - AF3 validation figure from `06_Figures/Fig2_af3_core11_validation/`.

## Last Scientific Sanity Check

Final conclusion should stay close to:

AF3 validation shows that true pS633 does not reproduce the same pocket-contact pattern as either S633D or S633E, even though phosphomimetic variants can still produce plausible confidence scores. P634A remains the clearest disruptive mutation. Earlier AlphaFold-Multimer models support the same need for a true phosphoserine test, but AF3 now provides the main result set.
