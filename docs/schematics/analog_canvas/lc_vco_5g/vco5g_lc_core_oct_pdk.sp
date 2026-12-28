* Clean inlined SPICE subckt for vco5g_lc_core_oct_pdk (SKY130A 5 Gb/s SerDes)
.subckt vco5g_lc_core_oct_pdk vp vn vctrl b0 b1 b2 b3 vdd vss
CXctail vdd vss std md=sky130_fd_pr__cap_mim_m3_1 w=32 l=32
RXrbias vdd vbias_lc std md=sky130_fd_pr__res_high_po_1p41 l=9.8
RXrf_t vbias_lc vbias_f std md=sky130_fd_pr__res_high_po_1p41 l=10
CXcf_t vbias_f vss std md=sky130_fd_pr__cap_mim_m3_1 w=22 l=22
CXvarp vp vctrl std md=sky130_fd_pr__cap_var_lvt w={var_w} l={var_l} vm={var_m}
CXvarn vn vctrl std md=sky130_fd_pr__cap_var_lvt w={var_w} l={var_l} vm={var_m}
MXmn1 vp vn tail vss std md=sky130_fd_pr__nfet_01v8_lvt w={wn} l={l_n} nf={nfn} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmn2 vn vp tail vss std md=sky130_fd_pr__nfet_01v8_lvt w={wn} l={l_n} nf={nfn} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmp1 vp vn vdd vdd std md=sky130_fd_pr__pfet_01v8_lvt w={wp} l={l_p} nf={nfp} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmp2 vn vp vdd vdd std md=sky130_fd_pr__pfet_01v8_lvt w={wp} l={l_p} nf={nfp} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXnbias vbias_lc vbias_lc vss vss std md=sky130_fd_pr__nfet_01v8 w=6 l=0.5 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtail tail vbias_f vss vss std md=sky130_fd_pr__nfet_01v8 w={wt} l={l_t} nf={nft} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
Xind vp vn ct vss vco5g_ind_oct_2n5_pdk rm_scale={rm_scale} c_scale={c_scale}
Xbank vp vn b0 b1 b2 b3 vdd vss vco5g_oct_bank4 capw={capw} capl={capl} sw={sw}
.ends vco5g_lc_core_oct_pdk
