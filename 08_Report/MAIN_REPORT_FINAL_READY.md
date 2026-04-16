# AlphaFold 3 models of HDAC4 motif variants show distinct effects on the YWHAB complex and separate true pS633 from phosphomimetics

## Abstract

14-3-3 proteins recognize phosphorylated motifs in many regulatory proteins. Here, AlphaFold-Multimer screening and AlphaFold 3 validation were used to model short HDAC4 peptides with YWHAB. The final matched set included WT, true pS633, phosphomimetic S633D/S633E, and P634A. AF3 identified P634A as the weakest variant and showed that true pS633 adopts a pocket-contact pattern not reproduced by either D or E.

## Background

14-3-3 proteins are regulatory adaptors that bind phosphorylated serine or threonine motifs. This can regulate localization, stability and signalling by placing short linear motifs into a groove of the 14-3-3 dimer (Muslin et al., 1996; Yaffe, 2002). Histone deacetylase 4 (HDAC4) is regulated partly through 14-3-3 binding, and its sequence around S632/S633/P634 is suitable for focused peptide-complex modelling.

AlphaFold-Multimer, ColabFold and AlphaFold 3 can generate structural hypotheses for protein-peptide complexes, but their scores reflect model support rather than experimental binding affinity (Jumper et al., 2021; Evans et al., 2022; Mirdita et al., 2022). A key unresolved issue in this system is whether acidic phosphomimetic substitutions are structurally close enough to represent a true phosphorylated serine. S633D and S633E were therefore used here only as phosphomimetic substitutions. They test whether a negative side chain can mimic phosphorylation, but they are not chemically equivalent to phosphoserine.

## Aim

The aim was to test how mutations in the HDAC4 629-634 motif alter the predicted YWHAB complex. The main questions were whether changes at S633 behave like true phosphorylation and whether P634A disrupts a motif-like pose. Earlier AlphaFold-Multimer screening was used as a first-pass filter, followed by AlphaFold 3 validation of the matched 11-aa set: WT, pS633, S633D, S633E and P634A.

![Figure 1: overview of the HDAC4 peptide modelling strategy](../06_Figures/Fig1_design_overview/figure1_design_overview.png)

**Figure 1.** Overview of the HDAC4 peptide modelling strategy. The figure foregrounds the matched 11-aa core comparison and places the register controls and 15-aa comparison in supporting roles. The study first screened how motif mutations changed the predicted HDAC4-YWHAB complex, then used AlphaFold 3 to test the core WT, pS633, S633D, S633E and P634A comparison more directly.

## Results

Earlier AlphaFold-Multimer screening justified focusing on the matched 11-aa core set. In that first-pass analysis, S633D stayed close to WT, S633E was not clearly improved, and P634A was the weakest variant. The 15-aa models showed that peptide window length changes the prediction. For that reason, the final comparison was restricted to the matched 11-aa set, so that differences would reflect mutation state rather than a combined effect of mutation and peptide length. The broader controls and length tests were retained as supporting material rather than the main result set.

AlphaFold 3 then provided the main comparison across WT, true pS633, S633D, S633E and P634A. In the top-ranked AF3 model, WT had peptide pLDDT 62.43, inter-chain PAE 10.63 and ranking score 0.81. True pS633 had similar inter-chain PAE (10.42) and a slightly higher ranking score (0.82), but lower peptide pLDDT (54.25). That decrease was not centred on the modified residue itself, because the SEP position remained locally confident. Unexpectedly, S633D gave the strongest AF3 confidence metrics overall, with peptide pLDDT 65.44, inter-chain PAE 10.05 and ranking score 0.85. S633E was similar but slightly weaker, with 65.20, 10.78 and 0.82. This was the clearest indication that model confidence does not map directly onto phosphorylation-dependent recognition.

P634A remained the clearest disruptive mutation in AF3. Its top-ranked model had peptide pLDDT 52.20, inter-chain PAE 13.95 and ranking score 0.68, making it the least supported variant by every confidence measure used here. This consistency across the earlier screen and the later AF3 validation strengthens the conclusion that the proline contributes to a motif-compatible pose.

The most informative AF3 result came from pocket-contact geometry. Relative to AF3 WT, true pS633 moved toward pocket residues 62, 129 and 130. In contrast, S633D largely preserved a WT-like contact pattern and S633E mainly stayed closer to residues 51 and 122. True phosphoserine therefore did not collapse onto either phosphomimetic geometry. This is the key result. The project was not only about which variant scored highest, but about how specific motif changes altered the complex. In these models, the mutation effects separated into two patterns: P634A was clearly disruptive, whereas true pS633 and phosphomimetic substitutions were not equivalent.

![Figure 2: AF3 validation of the core 11-aa comparison](../06_Figures/Fig2_af3_core11_validation/figure2_af3_core11_validation.png)

**Figure 2.** AF3 validation of the core 11-aa comparison. Panels show rank-1 peptide confidence relative to WT, rank-1 inter-chain PAE relative to WT, AF3 ranking score for all five core variants, and pocket-distance changes relative to WT. Together they show that P634A is the weakest AF3 variant, S633D is strongest by AF3 confidence, and true pS633 adopts a pocket-contact pattern distinct from both D and E.

The earlier AlphaFold-Multimer plots and control analyses are retained as supplementary support. Supplementary Tables 1 and 2 summarize the AF3 core validation and rank-1 pocket comparison that motivated the final matched 11-aa focus.

## Discussion

The original expectation was that S633D or S633E might mimic phosphorylation and improve HDAC4 peptide recognition by YWHAB. The AF3 analysis did not support that model. S633D and S633E still scored well by AF3 confidence, especially S633D. However, the true pS633 reference showed that confidence alone could be misleading if interpreted as a surrogate for phosphorylation-dependent binding. The clearest lesson was that different motif substitutions perturbed the complex in different ways: P634A weakened support strongly, while D and E failed to reproduce the local phosphoserine interaction pattern.

One plausible explanation is chemical rather than biological. Aspartate and glutamate do not reproduce the size, tetrahedral geometry, double negative charge or multidentate hydrogen-bonding capacity of phosphoserine. A carboxylate side chain may still score well in a model, but that does not mean it recreates the same contact network as a phosphate group. The AF3 pS633 model makes this distinction visible by shifting toward residues 62, 129 and 130, whereas D and E do not. P634A is also consistent with the importance of the local pSXP-like motif context.

Several limitations affect the conclusion. The earlier AlphaFold-Multimer screen and the later AF3 validation should not be merged into one numeric rank order because the score scales differ. The 15-aa models also showed that peptide window length is a confounding variable, which is why the final comparison was restricted to the matched 11-aa core set. AlphaFold confidence metrics are not binding free energies, and contact or distance measurements in unrelaxed models are geometric proxies rather than validated interactions. The models therefore cannot establish binding affinity. Even so, the AF3 contact-pattern result addresses a structural question that the earlier phosphomimetic-only comparison could not test directly.

Overall, these results support a clearer conclusion than before. Mutations in the HDAC4 motif do not have a single common effect on the YWHAB complex. P634A is consistently disruptive, while changes at S633 depend on whether the site is represented as a true phosphate or as a phosphomimetic side chain. True pS633 does not adopt the same pocket-contact pattern as either S633D or S633E, so phosphomimetics are not reliable structural substitutes for phosphoserine in this HDAC4/YWHAB system. The most useful next step would be to compare these AF3 poses with known 14-3-3 phosphopeptide complexes and test the leading models with refinement or molecular dynamics.

## References

Muslin AJ, Tanner JW, Allen PM, Shaw AS. Interaction of 14-3-3 with signaling proteins is mediated by the recognition of phosphoserine. Cell. 1996.

Yaffe MB. How do 14-3-3 proteins work? Gatekeeper phosphorylation and the molecular anvil hypothesis. FEBS Letters. 2002.

Jumper J et al. Highly accurate protein structure prediction with AlphaFold. Nature. 2021.

Evans R et al. Protein complex prediction with AlphaFold-Multimer. 2022.

Mirdita M et al. ColabFold: making protein folding accessible to all. Nature Methods. 2022.
