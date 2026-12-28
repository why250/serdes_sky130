* Clean inlined SPICE subckt for lf_5g_prog_pdk (SKY130A 5 Gb/s SerDes)
.subckt lf_5g_prog_pdk vctrl_cp vctrl rz_sel0 rz_sel1 vdd vss
RXr0 vctrl_cp t0 std md=sky130_fd_pr__res_high_po_0p69 l=15.32
RXr1 t0 t1 std md=sky130_fd_pr__res_high_po_0p69 l=7.34
RXr2 t1 t2 std md=sky130_fd_pr__res_high_po_0p69 l=11.41
RXr3s t2 z std md=sky130_fd_pr__res_high_po_0p69 l=11.41
RXr3 vctrl_cp vctrl std md=sky130_fd_pr__res_high_po_0p69 l=3.67
MXinv0_n rz0_b rz_sel0 vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.15
MXinv0_p rz0_b rz_sel0 vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.15
MXinv1_n rz1_b rz_sel1 vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.15
MXinv1_p rz1_b rz_sel1 vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.15
MXn00_na s00 rz_sel1 vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.15
MXn00_nb s00 rz_sel0 vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.15
MXn00_pa m00 rz_sel1 vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.15
MXn00_pb s00 rz_sel0 m00 vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.15
MXib00_n s00_b s00 vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.15
MXib00_p s00_b s00 vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.15
MXn01_na s01 rz_sel1 vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.15
MXn01_nb s01 rz0_b vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.15
MXn01_pa m01 rz_sel1 vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.15
MXn01_pb s01 rz0_b m01 vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.15
MXib01_n s01_b s01 vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.15
MXib01_p s01_b s01 vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.15
MXn10_na s10 rz1_b vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.15
MXn10_nb s10 rz_sel0 vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.15
MXn10_pa m10 rz1_b vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.15
MXn10_pb s10 rz_sel0 m10 vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.15
MXib10_n s10_b s10 vss vss std md=sky130_fd_pr__nfet_01v8 w=1 l=0.15
MXib10_p s10_b s10 vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2 l=0.15
MXtg0_n t0 s00 z vss std md=sky130_fd_pr__nfet_01v8_lvt w=32 l=0.15 nf=16
MXtg0_p t0 s00_b z vdd std md=sky130_fd_pr__pfet_01v8_lvt w=64 l=0.35 nf=16
MXtg1_n t1 s01 z vss std md=sky130_fd_pr__nfet_01v8_lvt w=32 l=0.15 nf=16
MXtg1_p t1 s01_b z vdd std md=sky130_fd_pr__pfet_01v8_lvt w=64 l=0.35 nf=16
MXtg2_n t2 s10 z vss std md=sky130_fd_pr__nfet_01v8_lvt w=32 l=0.15 nf=16
MXtg2_p t2 s10_b z vdd std md=sky130_fd_pr__pfet_01v8_lvt w=64 l=0.35 nf=16
CXci_m0 z vss std md=sky130_fd_pr__cap_mim_m3_1 w=27 l=27
CXci_m1 z vss std md=sky130_fd_pr__cap_mim_m3_1 w=27 l=27
CXci_m2 z vss std md=sky130_fd_pr__cap_mim_m3_1 w=27 l=27
CXci_m3 z vss std md=sky130_fd_pr__cap_mim_m3_1 w=27 l=27
MXci_c0 vss z vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=144 l=3 nf=6
MXci_c1 vss z vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=144 l=3 nf=6
MXci_c2 vss z vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=144 l=3 nf=6
MXci_c3 vss z vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=144 l=3 nf=6
CXcp vctrl_cp vss std md=sky130_fd_pr__cap_mim_m3_1 w=13.5 l=13.5
CXc3 vctrl vss std md=sky130_fd_pr__cap_mim_m3_1 w=17.5 l=17.5
.ends lf_5g_prog_pdk
