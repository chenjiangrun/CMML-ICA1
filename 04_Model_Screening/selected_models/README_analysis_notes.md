# Analysis Notes

## Current Result Summary

The current summaries do not show clear binding improvement for S633D or S633E relative to unphosphorylated WT. P634A shows lower peptide confidence, which is consistent with disruption of the local 14-3-3 recognition motif.

## Metric Interpretation

- `pep_mean_plddt`: useful for judging peptide placement confidence, but not binding affinity.
- `min_pep_to_groove_dist`: useful for detecting close contact; very small values may indicate unrealistic geometry or clashes.
- `com_dist`: a coarse peptide-groove position metric.
- `pep_contact_res_n` and `groove_contact_res_n`: contact breadth metrics, not energetic scores.
- `hbond_pair_count`: currently a distance-based N/O contact count, not a strict hydrogen-bond count.

## Important Limitation

S633D and S633E are phosphomimetic substitutions, not true phosphoserine. They should not be presented as direct phosphorylated-state models. The strongest project conclusion should be that the current AlphaFold models do not support phosphomimetic strengthening of YWHAB binding.

## Recommended Additional Analysis

Run matched-length designs for all variants:

- `WT_11aa`, `S633A_11aa`, `S633D_11aa`, `S633E_11aa`, `P634A_11aa`
- `WT_15aa`, `S633A_15aa`, `S633D_15aa`, `S633E_15aa`, `P634A_15aa`

Then compare all ranks rather than only rank 001.
