# Project Interpretation and Revised Hypothesis

## Background

This project tests how mutations in the HDAC4 629-634 14-3-3 recognition motif affect binding to YWHAB. The modeled peptide region includes the motif around S633 and P634. The original working assumption was that S633D or S633E might mimic phosphorylation and strengthen binding to the 14-3-3 groove.

## Revised Interpretation

The current AlphaFold results do not support the simple assumption that S633D/S633E strengthen the interaction. Across the available models:

- Unphosphorylated WT has peptide confidence and interface metrics comparable to or better than S633D/S633E.
- S633E, especially in the 15-aa peptide context, shows lower peptide confidence and a larger peptide-groove center-of-mass distance.
- P634A is consistently weaker by peptide confidence, which matches the expectation that disrupting the pSXP-like motif is unfavorable.

The most important limitation is that Asp/Glu substitutions are not true phosphoserine. A phosphate group has different geometry, charge distribution, and interaction capacity from a carboxylate side chain. Therefore, S633D/S633E should be described as imperfect phosphomimetic tests, not as direct models of phosphorylation.

## Design Issues Identified

- There is no true phosphorylated S633 model in the current FASTA-based AlphaFold runs.
- The current WT control is unphosphorylated, not phosphorylated WT.
- Round 2 mixes peptide length and mutation effects: S633A is 11 aa, while WT and S633E are 15 aa.
- Hydrogen-bond counts are currently distance-based contact proxies, not chemically strict hydrogen-bond assignments.
- Minimum atom distance can indicate close contact or clash; it should not be interpreted as binding strength by itself.

## Revised Working Hypothesis

The current data suggest that phosphomimetic S633D/S633E substitutions do not reliably reproduce canonical phosphoserine recognition by YWHAB. True phosphorylation or template-based phosphopeptide modeling is needed before making a strong claim about phosphorylation-enhanced binding.
