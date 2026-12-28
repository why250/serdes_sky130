* Clean inlined SPICE subckt for pi4_diff_rec (SKY130A 5 Gb/s SerDes)
.subckt pi4_diff_rec mixp mixn op on vdd vss
CXcp1 ac1p mixp std md=sky130_fd_pr__cap_mim_m3_1 w=4.8 l=4.8
CXcn1 ac1n mixn std md=sky130_fd_pr__cap_mim_m3_1 w=4.8 l=4.8
RXrp1 ac1p r1n std md=sky130_fd_pr__res_high_po_0p35 l=6.5
RXrn1 ac1n r1p std md=sky130_fd_pr__res_high_po_0p35 l=6.5
MXmn1p r1n ac1p tail1 vss std md=sky130_fd_pr__nfet_01v8_lvt w=8.8 l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmn1n r1p ac1n tail1 vss std md=sky130_fd_pr__nfet_01v8_lvt w=8.8 l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmt1 tail1 vdd vss vss std md=sky130_fd_pr__nfet_01v8 w=5 l=0.16 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmp1p r1n vss vdd vdd std md=sky130_fd_pr__pfet_01v8_lvt w=4 l=0.35 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmp1n r1p vss vdd vdd std md=sky130_fd_pr__pfet_01v8_lvt w=4 l=0.35 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmc1p r1n r1p vdd vdd std md=sky130_fd_pr__pfet_01v8 w=3.3 l=0.15 nf=3 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmc1n r1p r1n vdd vdd std md=sky130_fd_pr__pfet_01v8 w=3.3 l=0.15 nf=3 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmn2p r2n r1p tail2 vss std md=sky130_fd_pr__nfet_01v8_lvt w=14.4 l=0.15 nf=6 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmn2n r2p r1n tail2 vss std md=sky130_fd_pr__nfet_01v8_lvt w=14.4 l=0.15 nf=6 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmt2 tail2 vdd vss vss std md=sky130_fd_pr__nfet_01v8 w=10 l=0.16 nf=8 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmp2p r2n vss vdd vdd std md=sky130_fd_pr__pfet_01v8_lvt w=6.4 l=0.35 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmp2n r2p vss vdd vdd std md=sky130_fd_pr__pfet_01v8_lvt w=6.4 l=0.35 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmc2p r2n r2p vdd vdd std md=sky130_fd_pr__pfet_01v8 w=5.5 l=0.15 nf=5 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXmc2n r2p r2n vdd vdd std md=sky130_fd_pr__pfet_01v8 w=5.5 l=0.15 nf=5 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
Xr2p r2n op vdd vss pi4_inv_hyb wn=5.6 wps=14.4 wpl=6.2 nfn=2 nfps=6 nfpl=2
Xr2n r2p on vdd vss pi4_inv_hyb wn=5.6 wps=14.4 wpl=6.2 nfn=2 nfps=6 nfpl=2
Xcco op on vdd vss pi4_cc_align wn=1.1 wp=4.2 nfn=1 nfp=2
.ends pi4_diff_rec
