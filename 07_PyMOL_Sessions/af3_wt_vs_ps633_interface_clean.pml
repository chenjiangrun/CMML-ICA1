reinitialize
bg_color white
set ray_opaque_background, off
set antialias, 2
set orthoscopic, on
set specular, 0.15
set depth_cue, 0
set ray_shadows, 0
set stick_radius, 0.2
set cartoon_transparency, 0.22
set valence, 0

load ../10_AF3_Server_Output/folds_2026_04_16_10_59/hdac4_ywhab_wt11_test1/fold_hdac4_ywhab_wt11_test1_model_0.cif, wt
load ../10_AF3_Server_Output/folds_2026_04_16_11_14/hdac4_ywhab_ps633_11aa_test1/fold_hdac4_ywhab_ps633_11aa_test1_model_0.cif, ps633

align ps633 and chain A, wt and chain A

hide everything
show cartoon, wt and chain A
color gray88, wt and chain A

show sticks, wt and chain B and resi 6-10
show sticks, ps633 and chain B and resi 6-10
color marine, wt and chain B
color forest, ps633 and chain B

select pocket, wt and chain A and resi 62+129+130
show sticks, pocket
color gray25, pocket

hide nonbonded
hide lines
hide spheres

select wt633, wt and chain B and resi 8
select ps633site, ps633 and chain B and resi 8
show sticks, wt633 or ps633site
color cyan, wt633
color lime, ps633site

orient pocket or wt633 or ps633site
zoom (wt and chain A within 16 of pocket) or pocket or wt633 or ps633site, 6
turn y, -22
turn x, 12

ray 2200, 1600
png ../06_Figures/Fig2_interface_zoom/af3_wt_vs_ps633_interface_clean.png, dpi=300
