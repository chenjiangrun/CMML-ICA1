# Working Main Report Draft

## Title

AlphaFold modelling of HDAC4 14-3-3 motif variants suggests phosphomimetic substitutions do not improve predicted YWHAB interface support

## Abstract

14-3-3 proteins recognize phosphorylated motifs in many regulatory proteins. Short HDAC4 peptides were modelled with YWHAB using AlphaFold/ColabFold to test whether S633D or S633E phosphomimetic substitutions improved predicted interface support. Across rank-based confidence metrics and structural comparisons, S633D was similar to unphosphorylated WT, S633E was not improved, and P634A was most disruptive. True phosphoserine modelling is required for direct testing.

Approximate word count: 63-65, depending on hyphen/slash counting

## Background

14-3-3 proteins are conserved regulatory adaptors that commonly bind partner proteins through phosphorylated serine or threonine motifs. This recognition can control protein localization, stability and signalling by placing short linear motifs into a conserved amphipathic groove of the 14-3-3 dimer (Muslin et al., 1996; Yaffe, 2002). Histone deacetylase 4 (HDAC4) is regulated partly through 14-3-3 binding, and its sequence around S632/S633/P634 resembles a short recognition region suitable for focused peptide-complex modelling.

The modelling problem was to test whether mutations at or near this motif alter the predicted HDAC4-YWHAB complex. AlphaFold-Multimer and ColabFold can generate structural hypotheses for protein-peptide complexes, but their confidence scores indicate model support rather than experimental binding affinity (Jumper et al., 2021; Evans et al., 2022; Mirdita et al., 2022). S633D and S633E were used as phosphomimetic substitutions. They test whether a negative side chain improves predicted interface support, but they are not chemically equivalent to phosphoserine because they differ in size, geometry and charge distribution.

Approximate word count: 160-170, depending on hyphen/slash counting

## Aims

The aim was to compare AlphaFold/ColabFold models of YWHAB bound to short HDAC4 peptide variants, including unphosphorylated WT, S633D, S633E, S633A, P634A and register-control designs. The analysis tested whether S633D or S633E produced stronger predicted interface confidence than WT and whether P634A disrupted a motif-like pose. Peptide pLDDT, inter-chain PAE and peptide placement relative to the YWHAB groove were used.

Approximate word count: 61-65, depending on hyphen/slash counting

## Results

HDAC4 peptide variants were modelled against YWHAB using AlphaFold/ColabFold, then compared using peptide pLDDT, inter-chain PAE and rank-1 peptide placement. In the matched 11-residue comparison, phosphomimetic substitutions did not improve the predicted complex relative to unphosphorylated WT. WT_11aa had mean all-rank peptide pLDDT of 72.838 and mean inter-chain PAE of 9.290. S633D_11aa was almost identical, with peptide pLDDT of 72.763 and inter-chain PAE of 9.356. S633E_11aa was slightly weaker, with peptide pLDDT of 71.262 and inter-chain PAE of 9.702. Thus, neither acidic substitution produced the expected pattern of higher peptide confidence with lower inter-chain uncertainty.

P634A was the clearest disruptive mutation. P634A_11aa had the lowest mean all-rank peptide pLDDT among the main 11-residue variants (60.105) and higher mean inter-chain PAE (11.545). Its rank-1 peptide-to-pocket centre-of-mass distance was 4.856 A, not the largest distance observed, but the lower peptide confidence and poorer inter-chain PAE suggest that removing the proline after S633 reduced support for a stable motif-like pose.

The S633A control also did not support a simple phosphorylation-mimic model. S633A_11aa had peptide pLDDT of 73.904 and inter-chain PAE of 9.097, slightly stronger than WT_11aa by these metrics. This does not imply better experimental binding, but it shows that AlphaFold confidence was not selectively improved by a negative side chain at position 633.

Peptide length affected the predictions and therefore had to be treated as a caveat. In the 15-residue comparison, WT_15aa had mean peptide pLDDT of 67.870 and inter-chain PAE of 10.182, whereas S633E_15aa had lower peptide pLDDT (62.373), higher inter-chain PAE (11.299) and a larger rank-1 peptide-pocket centre distance (6.659 A compared with 3.740 A for WT_15aa). This strengthened the observation that S633E was not improved, although the 15-residue models should not be directly mixed with 11-residue models as if length had no effect.

Register-control models tested whether S633E weakness reflected ambiguity between S632 and S633. Removing S632 in S632A_S633E_11aa did not rescue the model: mean peptide pLDDT was 67.375 and mean inter-chain PAE was 10.163. Overall, S633D was close to WT, S633E was not improved, and P634A caused the strongest loss of predicted interface confidence.

WT-referenced structural comparison sharpened that interpretation. After aligning YWHAB chain A, the rank-1 peptide CA RMSD to WT was 3.351 A for S633D_11aa, 1.750 A for S633E_11aa and 4.156 A for P634A_11aa. Thus, S633E remained relatively WT-like in pose despite weaker confidence metrics, whereas P634A showed both reduced confidence and the largest structural displacement. Full rank-wise confidence and contact-proxy plots are retained as supplementary analyses.

Approximate word count: 379-406, depending on hyphen/slash counting

## Discussion

The original expectation was that S633D or S633E might mimic phosphorylation and improve HDAC4 peptide recognition by YWHAB. The models did not support this. S633D remained close to unphosphorylated WT, S633E was slightly weaker, and P634A caused the clearest loss of predicted interface confidence. This argues against a model in which any negative charge at position 633 stabilizes a canonical 14-3-3 binding pose.

One plausible explanation is chemical rather than biological. Aspartate and glutamate are commonly used as phosphomimetic substitutions, but they do not reproduce the size, tetrahedral geometry, double negative charge or multidentate hydrogen-bonding capacity of phosphoserine. A carboxylate side chain may approach basic pocket residues in the YWHAB groove, but this does not mean that it recreates the interaction network made by a phosphate group. The disruptive effect of P634A is also consistent with the importance of the local pSXP-like motif context, although the models cannot prove the exact energetic contribution of this residue.

Several limitations affect the conclusion. FASTA-based AlphaFold inputs did not encode true pS633, so the phosphorylated state was not directly tested. AlphaFold confidence metrics are not binding free energies, and distance-based contacts or close atom pairs in unrelaxed models are geometric proxies rather than validated hydrogen bonds or favourable interactions. Peptide length also influenced confidence, making matched-length comparisons more reliable.

The RMSD analysis should also be interpreted cautiously. It measures deviation from the WT rank-1 pose after receptor alignment, not experimental affinity. Even so, it helps separate two ideas that are blurred in confidence scores alone: whether a model is well supported, and whether its peptide pose is WT-like.

Overall, these results support a cautious conclusion: phosphomimetic S633D/S633E substitutions were insufficient to reproduce strong YWHAB recognition in these models. The next step should be true pS633 modelling, template-guided comparison with experimental 14-3-3 phosphopeptide complexes, or refinement and molecular dynamics of selected poses.

Approximate word count: 262-270, depending on hyphen/slash counting

## Display Items

### Figure 1. Conclusion-first overview of the HDAC4 peptide modelling strategy.

The figure foregrounds the matched 11-aa core comparison, then places the register controls and 15-aa comparison in supporting roles. It is designed to make the main interpretation visible at a glance: S633D is close to WT, S633E is slightly weaker, P634A is most disruptive, and phosphomimetic substitutions are not equivalent to true pS633 models.

Suggested file: `06_Figures/Fig1_design_overview/figure1_design_overview.png`

### Figure 2. WT-referenced quantitative comparison of the core 11-aa variants.

The main figure uses WT_11aa as the baseline for S633D, S633E and P634A. Panels show changes in peptide pLDDT, changes in inter-chain PAE, peptide CA RMSD to WT after YWHAB alignment, and selected pocket-distance changes relative to WT. This layout emphasizes that S633D remains close to WT, S633E is modestly weaker in confidence but still relatively WT-like in pose, and P634A shows the clearest disruptive shift.

Suggested file: `06_Figures/Fig3_quantitative/round4_quantitative/figure2_quantitative_summary_2x2.png`

## References

Muslin AJ, Tanner JW, Allen PM, Shaw AS. Interaction of 14-3-3 with signaling proteins is mediated by the recognition of phosphoserine. Cell. 1996.

Yaffe MB. How do 14-3-3 proteins work? Gatekeeper phosphorylation and the molecular anvil hypothesis. FEBS Letters. 2002.

Jumper J et al. Highly accurate protein structure prediction with AlphaFold. Nature. 2021.

Evans R et al. Protein complex prediction with AlphaFold-Multimer. 2022.

Mirdita M et al. ColabFold: making protein folding accessible to all. Nature Methods. 2022.
