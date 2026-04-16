reinitialize
bg_color white
set ray_opaque_background, off
set antialias, 2
set orthoscopic, on
set specular, 0.2
set depth_cue, 0
set ray_shadows, 0
set stick_radius, 0.18
set cartoon_fancy_helices, 1
set label_size, 18
set label_color, black

# AF3 core comparison: WT vs pS633 vs S633D
load ../10_AF3_Server_Output/folds_2026_04_16_10_59/hdac4_ywhab_wt11_test1/fold_hdac4_ywhab_wt11_test1_model_0.cif, wt
load ../10_AF3_Server_Output/folds_2026_04_16_11_14/hdac4_ywhab_ps633_11aa_test1/fold_hdac4_ywhab_ps633_11aa_test1_model_0.cif, ps633
load ../10_AF3_Server_Output/folds_2026_04_16_11_50/hdac4_ywhab_s633d_11aa_af3/fold_hdac4_ywhab_s633d_11aa_af3_model_0.cif, s633d

# AF3 output uses chain A for YWHAB and chain B for the peptide
align ps633 and chain A, wt and chain A
align s633d and chain A, wt and chain A

hide everything

show cartoon, wt and chain A
show cartoon, ps633 and chain A
show cartoon, s633d and chain A
color gray80, wt and chain A
color gray80, ps633 and chain A
color gray80, s633d and chain A

show sticks, wt and chain B
show sticks, ps633 and chain B
show sticks, s633d and chain B
color marine, wt and chain B
color forest, ps633 and chain B
color tv_orange, s633d and chain B

select wt_pocket, wt and chain A and resi 51+62+122+129+130+175
select ps_pocket, ps633 and chain A and resi 51+62+122+129+130+175
select d_pocket, s633d and chain A and resi 51+62+122+129+130+175
show sticks, wt_pocket or ps_pocket or d_pocket
color gray40, wt_pocket or ps_pocket or d_pocket

select wt633, wt and chain B and resi 8
select ps633site, ps633 and chain B and resi 8
select d633site, s633d and chain B and resi 8
show sticks, wt633 or ps633site or d633site
color cyan, wt633
color lime, ps633site
color orange, d633site

label wt633 and name CA, "WT S633"
label ps633site and name CA, "pS633"
label d633site and name CA, "S633D"

orient wt and chain B
zoom (wt and chain A within 12 of chain B), 3

ray 2400, 1700
png ../06_Figures/Fig2_interface_zoom/af3_wt_ps633_s633d_interface.png, dpi=300
