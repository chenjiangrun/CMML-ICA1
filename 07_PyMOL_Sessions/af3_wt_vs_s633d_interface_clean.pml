reinitialize
bg_color white
set ray_opaque_background, off
set antialias, 2
set orthoscopic, on
set specular, 0.15
set depth_cue, 0
set ray_shadows, 0
set stick_radius, 0.2
set cartoon_transparency, 0.15

load ../10_AF3_Server_Output/folds_2026_04_16_10_59/hdac4_ywhab_wt11_test1/fold_hdac4_ywhab_wt11_test1_model_0.cif, wt
load ../10_AF3_Server_Output/folds_2026_04_16_11_50/hdac4_ywhab_s633d_11aa_af3/fold_hdac4_ywhab_s633d_11aa_af3_model_0.cif, s633d

align s633d and chain A, wt and chain A

hide everything
show cartoon, wt and chain A
color gray85, wt and chain A

show sticks, wt and chain B
show sticks, s633d and chain B
color marine, wt and chain B
color tv_orange, s633d and chain B

select pocket, wt and chain A and resi 62+129+130
show sticks, pocket
color gray35, pocket

select wt633, wt and chain B and resi 8
select d633site, s633d and chain B and resi 8
show sticks, wt633 or d633site
color cyan, wt633
color orange, d633site

orient wt and chain B
zoom (wt and chain A within 10 of chain B), 2.4
turn y, -18
turn x, 10

ray 2200, 1600
png ../06_Figures/Fig2_interface_zoom/af3_wt_vs_s633d_interface_clean.png, dpi=300
