* Clean inlined SPICE subckt for serdes_rx_ctle_shunt_5g_pdk (SKY130A 5 Gb/s SerDes)
.subckt serdes_rx_ctle_shunt_5g_pdk inp inn outp outn eq0 eq1 vbias vdd vss
RXrp lp_mid outp std md=sky130_fd_pr__res_high_po_2p85 l={l_rload}
RXrn ln_mid outn std md=sky130_fd_pr__res_high_po_2p85 l={l_rload}
RXrdeg sp sn std md=sky130_fd_pr__res_high_po_2p85 l={l_rdeg}
CXceq0 sp cap0 std md=sky130_fd_pr__cap_mim_m3_1 w={c_w} l={c_l}
CXceq1a sp cap1 std md=sky130_fd_pr__cap_mim_m3_1 w={c_w} l={c_l}
CXceq1b sp cap1 std md=sky130_fd_pr__cap_mim_m3_1 w={c_w} l={c_l}
MXip outn inp sp vss std md=sky130_fd_pr__nfet_01v8_lvt w={win} l=0.15 nf={nfin} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXin outp inn sn vss std md=sky130_fd_pr__nfet_01v8_lvt w={win} l=0.15 nf={nfin} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtp sp vbias vss vss std md=sky130_fd_pr__nfet_01v8_lvt w={wtail} l=0.5 nf={nftail} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtn sn vbias vss vss std md=sky130_fd_pr__nfet_01v8_lvt w={wtail} l=0.5 nf={nftail} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtie0 cap0 eq0_b sp vss std md=sky130_fd_pr__nfet_01v8 w=0.42 l=0.5 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXtie1 cap1 eq1_b sp vss std md=sky130_fd_pr__nfet_01v8 w=0.42 l=0.5 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
Xind lp_mid ln_mid vdd vss rx_ctle_ind_6n5_pdk lhalf={lhalf} kmut={kmut} rs={rs} csub={csub} rsub={rsub} cw={cw} rm_scale={rm_scale} c_scale={c_scale}
Xeq0 eq0 eq0_b vdd vss ctle5g_inv_s wn=1 wp=2
Xeq1 eq1 eq1_b vdd vss ctle5g_inv_s wn=1 wp=2
Xsw0 cap0 sn eq0 eq0_b vdd vss ctle5g_tgate_s wn={wsw} wp={2*wsw}
Xsw1 cap1 sn eq1 eq1_b vdd vss ctle5g_tgate_s wn={wsw} wp={2*wsw}
.ends serdes_rx_ctle_shunt_5g_pdk
