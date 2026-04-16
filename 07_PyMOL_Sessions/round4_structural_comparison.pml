reinitialize
set retain_order, 1
set cartoon_transparency, 0.15
set stick_radius, 0.18
set sphere_scale, 0.28
bg_color white

load ../03_AlphaFold_Output/WT_unphospho/WT_unphospho_ba4b9.result/WT_unphospho_ba4b9/WT_unphospho_ba4b9_unrelaxed_rank_001_alphafold2_multimer_v3_model_3_seed_000.pdb, WT_11aa
load ../03_AlphaFold_Output/S633E/S633E_80da4.result/S633E_80da4/S633E_80da4_unrelaxed_rank_001_alphafold2_multimer_v3_model_2_seed_000.pdb, S633E_11aa
load ../03_AlphaFold_Output/P634A/P634A_1e00f.result/P634A_1e00f/P634A_1e00f_unrelaxed_rank_001_alphafold2_multimer_v3_model_4_seed_000.pdb, P634A_11aa
load ../05_Round4_Register_and_Motif_Test/02_Output/S632A_11aa_c727a.result/S632A_11aa_c727a/S632A_11aa_c727a_unrelaxed_rank_001_alphafold2_multimer_v3_model_5_seed_000.pdb, S632A_11aa
load ../05_Round4_Register_and_Motif_Test/02_Output/S632A_S633E_11aa_440b8.result/S632A_S633E_11aa_440b8/S632A_S633E_11aa_440b8_unrelaxed_rank_001_alphafold2_multimer_v3_model_5_seed_000.pdb, S632A_S633E_11aa
load ../05_Round4_Register_and_Motif_Test/02_Output/RmotifA_11aa_ff846.result/RmotifA_11aa_ff846/RmotifA_11aa_ff846_unrelaxed_rank_001_alphafold2_multimer_v3_model_1_seed_000.pdb, RmotifA_11aa

align S633E_11aa and chain A, WT_11aa and chain A
align P634A_11aa and chain A, WT_11aa and chain A
align S632A_11aa and chain A, WT_11aa and chain A
align S632A_S633E_11aa and chain A, WT_11aa and chain A
align RmotifA_11aa and chain A, WT_11aa and chain A

hide everything
show cartoon, chain A
show sticks, chain B

color gray80, chain A
color marine, WT_11aa and chain B
color orange, S633E_11aa and chain B
color red, P634A_11aa and chain B
color purple, S632A_11aa and chain B
color brown, S632A_S633E_11aa and chain B
color teal, RmotifA_11aa and chain B

select pocket, chain A and resi 51+62+122+129+130+175+226
show sticks, pocket
color yelloworange, pocket

select wt_s633, WT_11aa and chain B and resi 8
select s633e_site, S633E_11aa and chain B and resi 8
select p634a_site, P634A_11aa and chain B and resi 9
select s632a_site, S632A_11aa and chain B and resi 7+8
select s632a_s633e_site, S632A_S633E_11aa and chain B and resi 7+8
select rmotifa_site, RmotifA_11aa and chain B and resi 4+8
show spheres, wt_s633 or s633e_site or p634a_site or s632a_site or s632a_s633e_site or rmotifa_site

set label_size, 18
label pocket and name CA, resn+resi
zoom chain B or pocket, 12
orient chain B or pocket

png ../06_Figures/Fig2_interface_zoom/round4_structural_comparison.png, width=2400, height=1800, dpi=300, ray=1

