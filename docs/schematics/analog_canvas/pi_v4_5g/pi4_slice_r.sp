* Clean inlined SPICE subckt for pi4_slice_r (SKY130A 5 Gb/s SerDes)
.subckt pi4_slice_r ca cb f fb mix vdd vss
RXres drv mix std md=sky130_fd_pr__res_high_po_0p69 l=2.2
MXinv_n drv sel vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=0.7 l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXinv_p drv sel vdd vdd std md=sky130_fd_pr__pfet_01v8 w=3.4 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdn vss dum vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=0.7 l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdp vdd dum vdd vdd std md=sky130_fd_pr__pfet_01v8 w=3.4 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
Xsa ca sel fb f vdd vss pi4_tgate_lvt wn=0.65 wp=2.1 nfn=1 nfp=1
Xsb cb sel f fb vdd vss pi4_tgate_lvt wn=0.65 wp=2.1 nfn=1 nfp=1
Xda ca dum f fb vdd vss pi4_tgate_lvt wn=0.65 wp=2.1 nfn=1 nfp=1
Xdb cb dum fb f vdd vss pi4_tgate_lvt wn=0.65 wp=2.1 nfn=1 nfp=1
.ends pi4_slice_r
