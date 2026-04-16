# Next Steps

## 1. Rebuild a Matched-Length Design Matrix

The current Round 2 design mixes mutation and peptide length. Run matched designs before final interpretation:

| Length | Variants |
| --- | --- |
| 11 aa | WT, S633A, S633D, S633E, P634A |
| 15 aa | WT, S633A, S633D, S633E, P634A |

Use consistent naming such as `WT_11aa`, `S633D_15aa`, and `P634A_15aa`.

## 2. Add a True Phosphorylation Reference

S633D and S633E are only imperfect phosphomimetics. For the final report, add at least one of the following:

- A literature/PDB 14-3-3 phosphopeptide complex as a structural reference.
- A template-aligned model with a manually introduced phosphoserine at S633.
- A clearly stated limitation that FASTA-based AlphaFold cannot directly model pS633.

## 3. Recalculate Confidence Across All Ranks

After each AlphaFold run, execute:

```bash
python 04_Model_Screening/selected_models/analyze_alphafold_rank_confidence.py
```

Use `rank_confidence_summary.csv` to compare peptide pLDDT and inter-chain PAE across all five ranks.

## 4. Improve Interface Metrics

Keep current contact summaries as coarse metrics, but add stricter checks:

- Count likely clashes separately from close contacts.
- Separate salt bridges from hydrogen bonds.
- For hydrogen bonds, use donor/acceptor and angle criteria if possible.
- Measure focused distances from residue 633 to Lys51, Arg62, Lys122, Arg129, Tyr130, Asn175, and Asn226.

## 5. Final Figure Plan

Create one comparison figure showing WT, S633D, S633E, and P634A in the YWHAB groove. Highlight residue 633/634 and the YWHAB phosphate-binding pocket. The figure should support the revised conclusion: phosphomimetic substitutions did not clearly reproduce canonical phosphoserine binding.
