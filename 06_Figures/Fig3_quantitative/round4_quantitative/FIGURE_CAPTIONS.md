# Quantitative Figure Captions

## fig3a_mean_peptide_plddt.png

Mean peptide pLDDT across five AlphaFold ranks. This figure compares confidence in the HDAC4 peptide placement. P634A has the lowest peptide confidence, while S633D is close to WT and S633E is slightly weaker. Round 4 mutations do not rescue S633E confidence.

## fig3b_mean_interchain_pae.png

Mean inter-chain PAE across five AlphaFold ranks. Lower values indicate more confident relative placement of YWHAB and the HDAC4 peptide. The 15-aa S633E model has the weakest interface confidence among the main comparisons.

## fig3c_rank1_com_distance.png

Rank-1 peptide-to-pocket center distance. This is a coarse geometry metric and should not be interpreted as binding affinity. It is useful for detecting large peptide shifts.

## fig3d_contacts_and_clashes.png

Rank-1 interface atom contacts and clash-like close atom pairs. Contacts use a 4 A cutoff; clash-like pairs use a 2 A cutoff. Very close contacts should be interpreted cautiously because AlphaFold outputs are unrelaxed models.

## fig3e_key_pocket_distance_heatmap.png

Minimum heavy-atom distance from the mutation-site residue to selected YWHAB pocket residues. Blue cells are closer and red cells are farther. This figure is useful for showing whether the tested residue approaches Lys51, Lys122, Asn175, and other pocket residues.

## fig3f_rankwise_peptide_plddt.png

Peptide pLDDT for each AlphaFold rank. This checks whether conclusions depend only on rank 1 or are consistent across all five returned models.

## fig3g_plddt_vs_interchain_pae.png

Two-dimensional confidence summary. Better models tend toward high peptide pLDDT and low inter-chain PAE. Use this as a compact overview figure.

## figure2_quantitative_summary_2x2.png

Main quantitative summary figure for the report. This version uses WT_11aa as the visual baseline and focuses on the three core comparisons S633D, S633E and P634A. Panels show relative peptide confidence, relative inter-chain PAE, peptide CA RMSD to WT after YWHAB alignment, and selected pocket-distance changes relative to WT. The figure is designed to make the central pattern obvious at a glance: S633D remains close to WT, S633E is modestly weaker in confidence but still broadly WT-like in pose, and P634A shows the clearest disruptive shift.
