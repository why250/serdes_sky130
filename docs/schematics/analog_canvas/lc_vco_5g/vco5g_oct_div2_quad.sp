* Clean inlined SPICE subckt for vco5g_oct_div2_quad (SKY130A 5 Gb/s SerDes)
.subckt vco5g_oct_div2_quad clkp clkn ip in qp qn vdd vss
CXacp clkp ckp std md=sky130_fd_pr__cap_mim_m3_1 w=8 l=8
CXacn clkn ckn std md=sky130_fd_pr__cap_mim_m3_1 w=8 l=8
RXrb1 vdd vbias_d std md=sky130_fd_pr__res_high_po_1p41 l=14
RXrc_hi vdd vck_cm std md=sky130_fd_pr__res_high_po_1p41 l=60
RXrc_lo vck_cm vss std md=sky130_fd_pr__res_high_po_1p41 l=96
RXrc_p vck_cm ckp std md=sky130_fd_pr__res_high_po_1p41 l=80
RXrc_n vck_cm ckn std md=sky130_fd_pr__res_high_po_1p41 l=80
MXnb1 vbias_d vbias_d vss vss std md=sky130_fd_pr__nfet_01v8 w=6 l=0.35 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
Xm qn qp ip in ckp ckn vbias_d vdd vss vco5g_oct_cml_latch_5g
Xs ip in qp qn ckn ckp vbias_d vdd vss vco5g_oct_cml_latch_5g
.ends vco5g_oct_div2_quad
