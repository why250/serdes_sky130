* Clean inlined SPICE subckt for divab2_diff_latch (SKY130A 5 Gb/s SerDes)
.subckt divab2_diff_latch dp_in dn_in ck ckb rst_n rst qp qn vdd vss
MXtgp_n dp_in ck int_p vss std md=sky130_fd_pr__nfet_01v8_lvt w={wn_tg} l=0.15 nf={nfn_tg} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtgp_p dp_in ckb int_p vdd std md=sky130_fd_pr__pfet_01v8 w={wp_tg} l=0.15 nf={nfp_tg} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtgn_n dn_in ck int_n vss std md=sky130_fd_pr__nfet_01v8_lvt w={wn_tg} l=0.15 nf={nfn_tg} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtgn_p dn_in ckb int_n vdd std md=sky130_fd_pr__pfet_01v8 w={wp_tg} l=0.15 nf={nfp_tg} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkp1 int_p int_n vdd vdd std md=sky130_fd_pr__pfet_01v8 w=0.42 l=0.28 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkn1 int_p int_n vss vss std md=sky130_fd_pr__nfet_01v8 w=0.42 l=0.28 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkp2 int_n int_p vdd vdd std md=sky130_fd_pr__pfet_01v8 w=0.42 l=0.28 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkn2 int_n int_p vss vss std md=sky130_fd_pr__nfet_01v8 w=0.42 l=0.28 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXrp int_p rst vss vss std md=sky130_fd_pr__nfet_01v8 w=0.9 l=0.18 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXrn int_n rst_n vdd vdd std md=sky130_fd_pr__pfet_01v8 w=1.6 l=0.18 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
Xop int_n qp vdd vss divab2_inv wn={wn_out} wp={wp_out} nfn={nfn_out} nfp={nfp_out}
Xon int_p qn vdd vss divab2_inv wn={wn_out} wp={wp_out} nfn={nfn_out} nfp={nfp_out}
Xcc qp qn vdd vss divab2_cc_align wn=0.42 wp=1.76
.ends divab2_diff_latch
