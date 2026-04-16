reinitialize
set retain_order, 1
set cartoon_transparency, 0.2
set stick_radius, 0.2
set sphere_scale, 0.32
bg_color white

load ../03_AlphaFold_Output/WT_unphospho/WT_unphospho_ba4b9.result/WT_unphospho_ba4b9/WT_unphospho_ba4b9_unrelaxed_rank_001_alphafold2_multimer_v3_model_3_seed_000.pdb, WT_11aa
load ../05_Round4_Register_and_Motif_Test/02_Output/S632A_S633E_11aa_440b8.result/S632A_S633E_11aa_440b8/S632A_S633E_11aa_440b8_unrelaxed_rank_001_alphafold2_multimer_v3_model_5_seed_000.pdb, S632A_S633E_11aa

align S632A_S633E_11aa and chain A, WT_11aa and chain A

hide everything
show cartoon, chain A
show sticks, chain B

color gray85, WT_11aa and chain A
color gray60, S632A_S633E_11aa and chain A
color marine, WT_11aa and chain B
color brown, S632A_S633E_11aa and chain B

select pocket, chain A and resi 51+62+122+129+130+175+226
show sticks, pocket
color yelloworange, pocket

select wt_s633, WT_11aa and chain B and resi 8
select mutant_s632_s633e, S632A_S633E_11aa and chain B and resi 7+8
show spheres, wt_s633 or mutant_s632_s633e

distance wt_s633_to_lys122, WT_11aa and chain B and resi 8, WT_11aa and chain A and resi 122
distance mutant_e633_to_lys122, S632A_S633E_11aa and chain B and resi 8, S632A_S633E_11aa and chain A and resi 122
hide labels, wt_s633_to_lys122 or mutant_e633_to_lys122

set label_size, 18
label pocket and name CA, resn+resi
zoom chain B or pocket, 10
orient chain B or pocket

png ../06_Figures/Fig2_interface_zoom/wt_vs_s632a_s633e_focus.png, width=2200, height=1700, dpi=300, ray=1
