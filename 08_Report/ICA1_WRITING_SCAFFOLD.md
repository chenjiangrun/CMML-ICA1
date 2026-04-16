# ICA1 Report Writing Scaffold

This file is a writing scaffold, not a submission-ready report. Rewrite the final report in your own words and keep only the material that you can explain.

## Required Format From Handbook

- Abstract: maximum 70 words, no references.
- Main text: maximum 1000 words.
- Main text should cover background, aims, results, and discussion.
- Maximum 2 display items in the main report.
- Figure/table legends are excluded from the 1000-word count, but should only describe the display item.
- Supporting materials should include methods, code/documentation, reflection, and optional supplementary figures/tables.

## Working Title Options

Choose one and edit it:

- AlphaFold modelling of HDAC4 14-3-3 motif mutations suggests phosphomimetic substitutions do not rescue canonical YWHAB binding
- Modelling HDAC4 peptide mutations in the YWHAB groove using AlphaFold-Multimer
- Phosphomimetic mutation tests in an HDAC4 14-3-3 binding motif

## Central Claim

The safest final claim:

AlphaFold/ColabFold models did not support the hypothesis that S633D or S633E phosphomimetic substitutions strengthen HDAC4 peptide binding to YWHAB. S633D behaved similarly to unphosphorylated WT, S633E was slightly weaker, and P634A was the clearest disruptive mutation. Register-control models showed that removing S632 did not rescue S633E. A true phosphorylated S633 model or phosphopeptide-template comparison would be needed to test phosphorylation-dependent 14-3-3 recognition directly.

Use this as the logic, but rewrite it yourself in the final report.

## Recommended Main Report Structure

### Abstract, 60-70 words

Function:

- State system: HDAC4 peptide binding to YWHAB/14-3-3.
- State method: AlphaFold/ColabFold modelling of WT and motif mutants.
- State main result: S633D/S633E did not improve confidence relative to WT; P634A was disruptive.
- State limitation: Asp/Glu are imperfect phosphomimetics, not true phosphoserine.

Do not include detailed numbers in the abstract unless space remains.

### Background, about 180-220 words

Must cover:

- 14-3-3 proteins bind phosphorylated Ser/Thr motifs in partner proteins.
- HDAC4 contains a short motif around S632/S633/P634 that resembles a 14-3-3 recognition region.
- The assigned project asks whether mutations at or near the phospho-motif alter predicted complex stability.
- S633D and S633E can be tested as phosphomimetic substitutions, but they are not chemically equivalent to phosphoserine.

Useful references to cite:

- Muslin et al., 1996, phosphoserine-dependent 14-3-3 binding.
- Yaffe, 2002, general 14-3-3 mechanism.
- Jumper et al., 2021 and Evans et al., 2022/AlphaFold-Multimer or ColabFold references, depending on exact method statement.

Avoid:

- Saying that S633D/S633E are phosphorylated.
- Overclaiming biological binding affinity from AlphaFold confidence metrics.

### Aim, about 70-100 words

The aim should be narrow:

- Model HDAC4 peptide variants bound to YWHAB.
- Compare predicted peptide placement and interface confidence across WT, S633A, S633D, S633E, P634A, and register-control mutants.
- Test whether phosphomimetic substitutions show stronger predicted binding than WT and whether P634 is required for a stable motif-like pose.

### Results, about 380-450 words

Recommended result order:

1. Start with matched 11-aa variants.
2. Then discuss P634A as the strongest disruptive mutation.
3. Then discuss 15-aa comparison as a length-control caveat.
4. Then discuss Round4 register controls.
5. End with key structural-distance/pocket interpretation.

Core numbers to use:

| Model | Mean all-rank peptide pLDDT | Mean all-rank inter-chain PAE | Rank-1 peptide-pocket COM distance |
| --- | ---: | ---: | ---: |
| WT_11aa | 72.838 | 9.290 | 4.728 |
| S633D_11aa | 72.763 | 9.356 | 4.125 |
| S633E_11aa | 71.262 | 9.702 | 5.092 |
| S633A_11aa | 73.904 | 9.097 | 4.024 |
| P634A_11aa | 60.105 | 11.545 | 4.856 |
| WT_15aa | 67.870 | 10.182 | 3.740 |
| S633E_15aa | 62.373 | 11.299 | 6.659 |
| S632A_S633E_11aa | 67.375 | 10.163 | 4.247 |

Interpretation of these numbers:

- WT_11aa, S633D_11aa, S633E_11aa, and S633A_11aa are broadly similar, but S633E is not improved over WT.
- P634A has the lowest mean peptide pLDDT and higher inter-chain PAE, supporting a disruptive effect of mutating the proline immediately after the phosphosite-like position.
- The 15-aa S633E model is weaker than the 15-aa WT model, but this comparison should be framed carefully because peptide length and context can affect prediction confidence.
- S632A_S633E_11aa does not rescue S633E confidence, arguing against a simple register-confusion explanation.

Suggested wording to avoid:

- Do not write "S633E reduced binding affinity" unless you clearly qualify it as "predicted interface confidence" or "model support".
- Do not write "hydrogen bonds were lost" unless you mention that the current contact counts are distance-based proxies.

### Discussion, about 250-300 words

Main points:

- The original expectation was that acidic substitutions might mimic phosphorylation and strengthen 14-3-3 binding.
- The models do not support this expectation.
- A chemically plausible explanation is that Asp/Glu carboxylates do not reproduce the geometry, size, charge distribution, or multidentate interaction capacity of a phosphate group.
- P634A being disruptive is consistent with the importance of the pSXP-like motif context.
- The project meets the modelling aim by comparing multiple AlphaFold ranks and structural metrics, but the strongest biological question requires a true pS633 reference.

Limitations to include:

- FASTA-based AlphaFold inputs cannot directly encode phosphoserine.
- AlphaFold confidence metrics are not binding free energies.
- Unrelaxed models may include close contacts that are better interpreted as clash-like geometry, not favorable interaction.
- Hydrogen-bond/contact analysis was coarse unless strict donor/acceptor and angle criteria are added.

Final sentence should be cautious:

- The best next step is true pS633 modelling, template-guided comparison with known 14-3-3 phosphopeptide complexes, or molecular dynamics/refinement of selected complexes.

## Recommended Main Display Items

### Figure 1: Model Design and Structural Comparison

Purpose:

- Show the biological system and the tested motif variants.
- Include a clean structure view of YWHAB groove with WT, S633E or S633D, and P634A peptide positions.

Current issue:

- Existing PyMOL images in `06_Figures/Fig2_interface_zoom/` may contain a license watermark. Re-export in valid PyMOL or ChimeraX before using in the final report.

### Figure 2: Quantitative AlphaFold Confidence Summary

Use a multi-panel figure built from:

- `fig3a_mean_peptide_plddt.png`
- `fig3b_mean_interchain_pae.png`
- `fig3e_key_pocket_distance_heatmap.png`
- `fig3g_plddt_vs_interchain_pae.png`

Main message:

- S633D/S633E do not outperform WT.
- P634A and S633E_15aa are weaker by confidence metrics.
- Register-control S632A_S633E does not rescue S633E.

## Supplementary Display Items

Good candidates:

- Rank-wise peptide pLDDT plot.
- Contact/clash plot.
- Full variant table.
- Key pocket distance table.
- Representative PAE/pLDDT output panels if needed.

## Reference List Starter

Check formatting before submission.

- Muslin AJ, Tanner JW, Allen PM, Shaw AS. Interaction of 14-3-3 with signaling proteins is mediated by the recognition of phosphoserine. Cell. 1996.
- Yaffe MB. How do 14-3-3 proteins work? Gatekeeper phosphorylation and the molecular anvil hypothesis. FEBS Letters. 2002.
- Jumper J et al. Highly accurate protein structure prediction with AlphaFold. Nature. 2021.
- Evans R et al. Protein complex prediction with AlphaFold-Multimer. 2022.
- Mirdita M et al. ColabFold: making protein folding accessible to all. Nature Methods. 2022.

## One-Page Writing Plan

1. Write the abstract last.
2. In the background, keep the 14-3-3 biology short and move quickly to the modelling question.
3. In the aim, state only what was tested, not what you hoped to prove.
4. In results, report pLDDT/PAE first because these are all-rank quantitative metrics.
5. In discussion, make the limitation a strength: the negative phosphomimetic result is informative because it shows why true phosphorylation modelling is needed.
6. End by proposing a specific next computational step.
