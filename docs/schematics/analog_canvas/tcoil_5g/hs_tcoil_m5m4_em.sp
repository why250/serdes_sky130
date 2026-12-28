* Clean inlined SPICE subckt for hs_tcoil_m5m4_em (SKY130A 5 Gb/s SerDes)
.subckt hs_tcoil_m5m4_em pad core tap sub
Ra pad n_la 1.906
La n_la tap 233.4p
Rb tap n_lb 2.245
Lb n_lb core 250p
K_ab La Lb 0.5655
Cab_par pad core 9f
Cb_ext pad core {cb_mim}
Csub_p pad n_sp 6.08f
Rsub_p n_sp sub 120
Csub_c core n_sc 6.08f
Rsub_c n_sc sub 120
Csub_t tap n_st 3.04f
Rsub_t n_st sub 120
.ends hs_tcoil_m5m4_em
