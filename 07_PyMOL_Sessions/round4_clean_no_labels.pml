reinitialize
set retain_order, 1
set cartoon_transparency, 0.45
set stick_radius, 0.22
bg_color white

load ../03_AlphaFold_Output/WT_unphospho/WT_unphospho_ba4b9.result/WT_unphospho_ba4b9/WT_unphospho_ba4b9_unrelaxed_rank_001_alphafold2_multimer_v3_model_3_seed_000.pdb, WT_11aa
load ../03_AlphaFold_Output/S633E/S633E_80da4.result/S633E_80da4/S633E_80da4_unrelaxed_rank_001_alphafold2_multimer_v3_model_2_seed_000.pdb, S633E_11aa
load ../03_AlphaFold_Output/P634A/P634A_1e00f.result/P634A_1e00f/P634A_1e00f_unrelaxed_rank_001_alphafold2_multimer_v3_model_4_seed_000.pdb, P634A_11aa
load ../05_Round4_Register_and_Motif_Test/02_Output/S632A_11aa_c727a.result/S632A_11aa_c727a/S632A_11aa_c727a_unrelaxed_rank_001_alphafold2_multimer_v3_model_5_seed_000.pdb, S632A_11aa
load ../05_Round4_Register_and_Motif_Test/02_Output/S632A_S633A_11aa_1ecf7.result/S632A_S633A_11aa_1ecf7/S632A_S633A_11aa_1ecf7_unrelaxed_rank_001_alphafold2_multimer_v3_model_4_seed_000.pdb, S632A_S633A_11aa
load ../05_Round4_Register_and_Motif_Test/02_Output/S632A_S633E_11aa_440b8.result/S632A_S633E_11aa_440b8/S632A_S633E_11aa_440b8_unrelaxed_rank_001_alphafold2_multimer_v3_model_5_seed_000.pdb, S632A_S633E_11aa
load ../05_Round4_Register_and_Motif_Test/02_Output/RmotifA_11aa_ff846.result/RmotifA_11aa_ff846/RmotifA_11aa_ff846_unrelaxed_rank_001_alphafold2_multimer_v3_model_1_seed_000.pdb, RmotifA_11aa

align S633E_11aa and chain A, WT_11aa and chain A
align P634A_11aa and chain A, WT_11aa and chain A
align S632A_11aa and chain A, WT_11aa and chain A
align S632A_S633A_11aa and chain A, WT_11aa and chain A
align S632A_S633E_11aa and chain A, WT_11aa and chain A
align RmotifA_11aa and chain A, WT_11aa and chain A

hide everything
show cartoon, WT_11aa and chain A
show sticks, chain B
show sticks, WT_11aa and chain A and resi 51+62+122+129+130+175+226

color gray80, WT_11aa and chain A
color yelloworange, WT_11aa and chain A and resi 51+62+122+129+130+175+226
color marine, WT_11aa and chain B
color orange, S633E_11aa and chain B
color red, P634A_11aa and chain B
color purple, S632A_11aa and chain B
color gray40, S632A_S633A_11aa and chain B
color brown, S632A_S633E_11aa and chain B
color teal, RmotifA_11aa and chain B

select focus, chain B or (WT_11aa and chain A and resi 51+62+122+129+130+175+226)
zoom focus, 8
orient focus
set ray_opaque_background, off

png ../06_Figures/Fig2_interface_zoom/round4_clean_no_labels.png, width=2400, height=1800, dpi=300, ray=1

