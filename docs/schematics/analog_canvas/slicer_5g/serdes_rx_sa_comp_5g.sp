* Clean inlined SPICE subckt for serdes_rx_sa_comp_5g (SKY130A 5 Gb/s SerDes)
.subckt serdes_rx_sa_comp_5g inp inn clk outp_b outn_b t5 t4 t3 t2 t1 t0 vdd vss
MXtail tail clk vss vss std md=sky130_fd_pr__nfet_01v8_lvt w={wtail} l=0.15 nf=6 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXinp fn inp tail vss std md=sky130_fd_pr__nfet_01v8_lvt w={win} l={lin} nf={nfin} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXinn fp inn tail vss std md=sky130_fd_pr__nfet_01v8_lvt w={win} l={lin} nf={nfin} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpf1 fn clk vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wpre} l=0.15 nf=3 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpf2 fp clk vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wpre} l=0.15 nf=3 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpfeq fn clk fp vdd std md=sky130_fd_pr__pfet_01v8 w={weq} l=0.15 nf=3 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXln1 outp_b outn_b fn vss std md=sky130_fd_pr__nfet_01v8_lvt w={wln} l=0.15 nf=6 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXln2 outn_b outp_b fp vss std md=sky130_fd_pr__nfet_01v8_lvt w={wln} l=0.15 nf=6 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXlp1s outp_b outn_b vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wlp} l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXlp1l outp_b outn_b vdd vdd std md=sky130_fd_pr__pfet_01v8_lvt w={wlp_lvt} l=0.35 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXlp2s outn_b outp_b vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wlp} l=0.15 nf=4 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXlp2l outn_b outp_b vdd vdd std md=sky130_fd_pr__pfet_01v8_lvt w={wlp_lvt} l=0.35 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpo1 outp_b clk vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wpre} l=0.15 nf=3 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpo2 outn_b clk vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wpre} l=0.15 nf=3 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpoeq outp_b clk outn_b vdd std md=sky130_fd_pr__pfet_01v8 w={weq} l=0.15 nf=3 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
Xtrim fn fp t5 t4 t3 t2 t1 t0 vdd vss serdes_rx_trim_5g wcap_u={wcap_u} lcap_u={lcap_u}
.ends serdes_rx_sa_comp_5g
