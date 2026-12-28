* Clean inlined SPICE subckt for vco5g_oct_bank_unit (SKY130A 5 Gb/s SerDes)
.subckt vco5g_oct_bank_unit vp vn en vdd vss
CXcap_p vp sp std md=sky130_fd_pr__cap_mim_m3_1 w={capw} l={capl}
CXcap_n vn sn std md=sky130_fd_pr__cap_mim_m3_1 w={capw} l={capl}
Cbpp sp vss {0.0124e-15*(capw+0.28)*(capl+0.28)+0.041e-15*2*(capw+capl+0.56)+0.2e-15}
Cbpn sn vss {0.0124e-15*(capw+0.28)*(capl+0.28)+0.041e-15*2*(capw+capl+0.56)+0.2e-15}
MXsw sp en sn vss std md=sky130_fd_pr__nfet_01v8_lvt w={sw} l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXon_p sp en vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.5 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXon_n sn en vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.5 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXoff_p sp en vdd vdd std md=sky130_fd_pr__pfet_01v8 w=1 l=0.5 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXoff_n sn en vdd vdd std md=sky130_fd_pr__pfet_01v8 w=1 l=0.5 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
.ends vco5g_oct_bank_unit
