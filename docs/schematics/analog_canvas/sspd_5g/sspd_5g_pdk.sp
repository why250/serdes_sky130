* Clean inlined SPICE subckt for sspd_5g_pdk (SKY130A 5 Gb/s SerDes)
.subckt sspd_5g_pdk clkp clkn ref rst_b ibias sspd_mode_en lock_det vctrl_ok vctrl_ss sspd_active cp_active vdd vss
CXcac_p ap_ac ap std md=sky130_fd_pr__cap_mim_m3_1 w=5.2 l=5.2
CXcac_n an_ac an std md=sky130_fd_pr__cap_mim_m3_1 w=5.2 l=5.2
CXcsp vsp vss std md=sky130_fd_pr__cap_mim_m3_1 w=5.2 l=5.2
CXcsn vsn vss std md=sky130_fd_pr__cap_mim_m3_1 w=5.2 l=5.2
CXcdum dum vss std md=sky130_fd_pr__cap_mim_m3_1 w=5.6 l=5.6
MXsmp_eq_n smp_pre vdd smp_t vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.18 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXsmp_eq_p smp_pre vss smp_t vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.18 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpul_eq_n pul_pre vdd pul_t vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.18 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpul_eq_p pul_pre vss pul_t vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.18 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXbd ibias ibias vss vss std md=sky130_fd_pr__nfet_01v8 w=2 l=1 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtp_en tp_s sspd_mode_en vss vss std md=sky130_fd_pr__nfet_01v8 w=64 l=0.18 nf=16 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtp tp ibias tp_s vss std md=sky130_fd_pr__nfet_01v8 w=40 l=0.5 nf=10 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXp1 dp clkp tp vss std md=sky130_fd_pr__nfet_01v8_lvt w=5 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXp2 ap clkn tp vss std md=sky130_fd_pr__nfet_01v8_lvt w=5 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXlp1 dp dp vdd vdd std md=sky130_fd_pr__pfet_01v8 w=12 l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXlp2 ap dp vdd vdd std md=sky130_fd_pr__pfet_01v8 w=12 l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtn_en tn_s sspd_mode_en vss vss std md=sky130_fd_pr__nfet_01v8 w=64 l=0.18 nf=16 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtn tn ibias tn_s vss std md=sky130_fd_pr__nfet_01v8 w=40 l=0.5 nf=10 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXn1 dn clkn tn vss std md=sky130_fd_pr__nfet_01v8_lvt w=5 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXn2 an clkp tn vss std md=sky130_fd_pr__nfet_01v8_lvt w=5 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXln1 dn dn vdd vdd std md=sky130_fd_pr__pfet_01v8 w=12 l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXln2 an dn vdd vdd std md=sky130_fd_pr__pfet_01v8 w=12 l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXrfp_n ap_ac sspd_mode_en m1p vss std md=sky130_fd_pr__nfet_01v8_lvt w=0.6 l=0.5 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXrfp_p ap_ac mode_b m1p vdd std md=sky130_fd_pr__pfet_01v8 w=1.5 l=0.5 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXrfn_n an_ac sspd_mode_en m1n vss std md=sky130_fd_pr__nfet_01v8_lvt w=0.6 l=0.5 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXrfn_p an_ac mode_b m1n vdd std md=sky130_fd_pr__pfet_01v8 w=1.5 l=0.5 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXacp_off ap_ac sspd_mode_en vdd vdd std md=sky130_fd_pr__pfet_01v8 w=4 l=0.18 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXacn_off an_ac mode_b vss vss std md=sky130_fd_pr__nfet_01v8 w=4 l=0.18 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXi1p_n m1p ap_ac vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=4 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXi1p_p m1p ap_ac vdd vdd std md=sky130_fd_pr__pfet_01v8 w=16 l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXi1n_n m1n an_ac vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=4 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXi1n_p m1n an_ac vdd vdd std md=sky130_fd_pr__pfet_01v8 w=16 l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXk1p_n m1p m1n vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=0.6 l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXk1p_p m1p m1n vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2.4 l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXk1n_n m1n m1p vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=0.6 l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXk1n_p m1n m1p vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2.4 l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXi2p_n bufp m1p vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=4 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXi2p_p bufp m1p vdd vdd std md=sky130_fd_pr__pfet_01v8 w=16 l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXi2n_n bufn m1n vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=4 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXi2n_p bufn m1n vdd vdd std md=sky130_fd_pr__pfet_01v8 w=16 l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXswp_n bufp smp vsp vss std md=sky130_fd_pr__nfet_01v8_lvt w=3 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXswp_p bufp smp_b vsp vdd std md=sky130_fd_pr__pfet_01v8 w=6 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdmp_n vsp smp_b vsp vss std md=sky130_fd_pr__nfet_01v8_lvt w=1.5 l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdmp_p vsp smp vsp vdd std md=sky130_fd_pr__pfet_01v8 w=3 l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXswn_n bufn smp vsn vss std md=sky130_fd_pr__nfet_01v8_lvt w=3 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXswn_p bufn smp_b vsn vdd std md=sky130_fd_pr__pfet_01v8 w=6 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdmn_n vsn smp_b vsn vss std md=sky130_fd_pr__nfet_01v8_lvt w=1.5 l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdmn_p vsn smp vsn vdd std md=sky130_fd_pr__pfet_01v8 w=3 l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXot_en ota_ts smp_b vss vss std md=sky130_fd_pr__nfet_01v8 w=8 l=0.18 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXot ota_t ibias ota_ts vss std md=sky130_fd_pr__nfet_01v8 w=4 l=1 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXsa sda vsn ota_t vss std md=sky130_fd_pr__nfet_01v8_lvt w=2 l=1 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXsb ota_out vsp ota_t vss std md=sky130_fd_pr__nfet_01v8_lvt w=2 l=1 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXsla sda sda vdd vdd std md=sky130_fd_pr__pfet_01v8 w=4 l=0.6 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXslb ota_out sda vdd vdd std md=sky130_fd_pr__pfet_01v8 w=4 l=0.6 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtg_out_n ota_out pul vctrl_ss vss std md=sky130_fd_pr__nfet_01v8 w=2 l=0.18 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtg_out_p ota_out pul_b vctrl_ss vdd std md=sky130_fd_pr__pfet_01v8 w=4 l=0.18 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtg_dm_n vctrl_ss pul_b vctrl_ss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.18 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtg_dm_p vctrl_ss pul vctrl_ss vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.18 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtg_dum_n ota_out pul_b dum vss std md=sky130_fd_pr__nfet_01v8 w=2 l=0.18 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtg_dum_p ota_out pul dum vdd std md=sky130_fd_pr__pfet_01v8 w=4 l=0.18 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdt_en dum_ts sspd_mode_en vss vss std md=sky130_fd_pr__nfet_01v8 w=8 l=0.18 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdt dum_t ibias dum_ts vss std md=sky130_fd_pr__nfet_01v8 w=4 l=1 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXda dda vctrl_ss dum_t vss std md=sky130_fd_pr__nfet_01v8_lvt w=2 l=1 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdb dum dum dum_t vss std md=sky130_fd_pr__nfet_01v8_lvt w=2 l=1 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdla dda dda vdd vdd std md=sky130_fd_pr__pfet_01v8 w=8 l=0.6 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdlb dum dda vdd vdd std md=sky130_fd_pr__pfet_01v8 w=8 l=0.6 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
Xctrl_ok sspd_mode_en lock_det vctrl_ok rst_b vss vss vdd vdd lock_ok sky130_fd_sc_hd__and4_1
Xctrl_modeb sspd_mode_en vss vss vdd vdd mode_b sky130_fd_sc_hd__inv_1
Xctrl_refb ref vss vss vdd vdd ref_b sky130_fd_sc_hd__inv_2
Xctrl_ff1 ref_b lock_ok lock_ok vss vss vdd vdd q1 sky130_fd_sc_hd__dfrtp_1
Xctrl_ff2 ref_b q1 lock_ok vss vss vdd vdd q2 sky130_fd_sc_hd__dfrtp_1
Xctrl_act q2 vss vss vdd vdd sspd_active sky130_fd_sc_hd__buf_4
Xctrl_cp q2 vss vss vdd vdd cp_active sky130_fd_sc_hd__inv_4
Xsmp_nand ref_b sspd_active vss vss vdd vdd smp_pre_b sky130_fd_sc_hd__nand2_1
Xsmp_inv0 smp_pre_b vss vss vdd vdd smp_pre sky130_fd_sc_hd__inv_1
Xsmp_i1 smp_pre vss vss vdd vdd smp_c sky130_fd_sc_hd__inv_1
Xsmp_d1 smp_t vss vss vdd vdd smp_b1 sky130_fd_sc_hd__inv_2
Xsmp_d2 smp_b1 vss vss vdd vdd smp sky130_fd_sc_hd__inv_4
Xsmpb_d1 smp_c vss vss vdd vdd smpb_b1 sky130_fd_sc_hd__inv_2
Xsmpb_d2 smpb_b1 vss vss vdd vdd smp_b sky130_fd_sc_hd__inv_4
Xpul_ds1 ref vss vss vdd vdd ref_ds sky130_fd_sc_hd__dlygate4sd3_1
Xpul_ds2 ref_ds vss vss vdd vdd ref_d1 sky130_fd_sc_hd__dlygate4sd1_1
Xpul_dw1 ref_d1 vss vss vdd vdd ref_d2 sky130_fd_sc_hd__dlygate4sd3_1
Xpul_dinv ref_d2 vss vss vdd vdd ref_d2b sky130_fd_sc_hd__inv_1
Xpul_and sspd_active ref_d1 ref_d2b sspd_active vss vss vdd vdd pul_pre sky130_fd_sc_hd__and4_1
Xpul_i1 pul_pre vss vss vdd vdd pul_c sky130_fd_sc_hd__inv_1
Xpul_d1 pul_t vss vss vdd vdd pul_b1 sky130_fd_sc_hd__inv_2
Xpul_d2 pul_b1 vss vss vdd vdd pul sky130_fd_sc_hd__inv_4
Xpulb_d1 pul_c vss vss vdd vdd pulb_b1 sky130_fd_sc_hd__inv_2
Xpulb_d2 pulb_b1 vss vss vdd vdd pul_b sky130_fd_sc_hd__inv_4
.ends sspd_5g_pdk
