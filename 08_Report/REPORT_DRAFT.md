# HDAC4-YWHAB Mutation Modeling: Draft Results

## Aim

This project examines whether mutations in the HDAC4 629-634 motif alter binding to the 14-3-3 protein YWHAB. The main tested variants are unphosphorylated WT, S633D, S633E, P634A, and a second-round set using altered peptide lengths.

## Initial Expectation

Because 14-3-3 proteins usually recognize phosphorylated Ser/Thr motifs, S633D and S633E were initially treated as possible phosphomimetic substitutions. The expected outcome was stronger or more stable binding for S633D/S633E relative to unphosphorylated WT.

## Observed Results

The results do not support that simple expectation. In the first model set, WT, S633D, and S633E show broadly similar peptide confidence and contact metrics. S633E does not improve the interface relative to WT, and P634A shows reduced peptide confidence. In round 2, the 15-aa S633E model has lower peptide confidence and a larger peptide-groove center-of-mass distance than the 15-aa WT model.

Hydrogen-bond summaries also do not show increased interaction counts for S633D/S633E. WT has the highest distance-based N/O contact count in the current summary, while S633D and S633E are lower. These contacts should be interpreted cautiously because the current script does not apply donor/acceptor or angle criteria.

## Interpretation

The most likely explanation is that Asp/Glu substitutions are poor substitutes for true phosphoserine in the 14-3-3 binding pocket. A carboxylate side chain does not reproduce the size, tetrahedral geometry, or interaction network of a phosphate group. Therefore, the result is not necessarily a biological contradiction; it exposes a limitation of using standard-amino-acid FASTA inputs to model a phosphorylation-dependent complex.

## Current Conclusion

AlphaFold modeling did not provide evidence that S633D or S633E strengthen HDAC4 peptide binding to YWHAB. The data instead support a more cautious conclusion: phosphomimetic mutations are insufficient to test canonical phosphoserine recognition in this system, and true phosphorylated modeling or template-guided structural comparison is needed.

## Next Work

The next analysis should use matched peptide lengths for every variant, report all five AlphaFold ranks, and compare interface confidence using peptide pLDDT and inter-chain PAE. A figure should focus on the S633/S633D/S633E side chain position relative to the YWHAB phosphate-binding pocket residues, especially Lys51, Arg62, Lys122, Arg129, Tyr130, Asn175, and Asn226.
