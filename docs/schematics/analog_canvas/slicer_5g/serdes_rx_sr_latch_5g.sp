* Clean inlined SPICE subckt for serdes_rx_sr_latch_5g (SKY130A 5 Gb/s SerDes)
.subckt serdes_rx_sr_latch_5g sb rb qp qn vdd vss
MXisop_n sp sb vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=2.4 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXisop_ps sp sb vdd vdd std md=sky130_fd_pr__pfet_01v8 w=6 l=0.15 nf=3 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXisop_pl sp sb vdd vdd std md=sky130_fd_pr__pfet_01v8_lvt w=2.1 l=0.35 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXison_n sn rb vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=2.4 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXison_ps sn rb vdd vdd std md=sky130_fd_pr__pfet_01v8 w=6 l=0.15 nf=3 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXison_pl sn rb vdd vdd std md=sky130_fd_pr__pfet_01v8_lvt w=2.1 l=0.35 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXset qn sp vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=5 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXrst qp sn vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=5 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpup vdd sp qp vss std md=sky130_fd_pr__nfet_01v8_lvt w=5 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpun vdd sn qn vss std md=sky130_fd_pr__nfet_01v8_lvt w=5 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkn1 qp qn vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=0.8 l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkn2 qn qp vss vss std md=sky130_fd_pr__nfet_01v8_lvt w=0.8 l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkp1s qp qn vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2.4 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkp1l qp qn vdd vdd std md=sky130_fd_pr__pfet_01v8_lvt w=1 l=0.35 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkp2s qn qp vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2.4 l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkp2l qn qp vdd vdd std md=sky130_fd_pr__pfet_01v8_lvt w=1 l=0.35 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
.ends serdes_rx_sr_latch_5g
