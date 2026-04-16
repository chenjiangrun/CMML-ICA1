reinitialize
set retain_order, 1
set cartoon_transparency, 0.55
set stick_radius, 0.24
bg_color white

load ../03_AlphaFold_Output/WT_unphospho/WT_unphospho_ba4b9.result/WT_unphospho_ba4b9/WT_unphospho_ba4b9_unrelaxed_rank_001_alphafold2_multimer_v3_model_3_seed_000.pdb, WT_11aa
load ../05_Round4_Register_and_Motif_Test/02_Output/S632A_S633E_11aa_440b8.result/S632A_S633E_11aa_440b8/S632A_S633E_11aa_440b8_unrelaxed_rank_001_alphafold2_multimer_v3_model_5_seed_000.pdb, S632A_S633E_11aa

align S632A_S633E_11aa and chain A, WT_11aa and chain A

hide everything
show cartoon, WT_11aa and chain A
show sticks, WT_11aa and chain B
show sticks, S632A_S633E_11aa and chain B
show sticks, WT_11aa and chain A and resi 51+62+122+129+130+175+226

color gray80, WT_11aa and chain A
color yelloworange, WT_11aa and chain A and resi 51+62+122+129+130+175+226
color marine, WT_11aa and chain B
color brown, S632A_S633E_11aa and chain B

select wt_site, WT_11aa and chain B and resi 8
select mutant_site, S632A_S633E_11aa and chain B and resi 7+8
show spheres, wt_site or mutant_site

select focus, WT_11aa and chain B or S632A_S633E_11aa and chain B or (WT_11aa and chain A and resi 51+62+122+129+130+175+226)
zoom focus, 7
orient focus
set ray_opaque_background, off

png ../06_Figures/Fig2_interface_zoom/round4_clean_wt_vs_s632a_s633e.png, width=2200, height=1700, dpi=300, ray=1
