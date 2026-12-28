* Clean inlined SPICE subckt for vco5g_oct_cml_latch_5g (SKY130A 5 Gb/s SerDes)
.subckt vco5g_oct_cml_latch_5g dp dn qp qn ckp ckn vbias vdd vss
RXrp1 vdd qp std md=sky130_fd_pr__res_high_po_2p85 l={rlen}
RXrp2 vdd qp std md=sky130_fd_pr__res_high_po_2p85 l={rlen}
RXrn1 vdd qn std md=sky130_fd_pr__res_high_po_2p85 l={rlen}
RXrn2 vdd qn std md=sky130_fd_pr__res_high_po_2p85 l={rlen}
MXdp qp dp s_trk vss std md=sky130_fd_pr__nfet_01v8_lvt w={wd} l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdn qn dn s_trk vss std md=sky130_fd_pr__nfet_01v8_lvt w={wd} l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXhp qp qn s_hld vss std md=sky130_fd_pr__nfet_01v8_lvt w={wh} l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXhn qn qp s_hld vss std md=sky130_fd_pr__nfet_01v8_lvt w={wh} l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXckp s_trk ckp tail vss std md=sky130_fd_pr__nfet_01v8_lvt w={wc} l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXckn s_hld ckn tail vss std md=sky130_fd_pr__nfet_01v8_lvt w={wc} l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtail tail vbias vss vss std md=sky130_fd_pr__nfet_01v8 w={wt} l=0.35 nf=8 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
.ends vco5g_oct_cml_latch_5g
