* Clean inlined SPICE subckt for divab2_saff_dff (SKY130A 5 Gb/s SerDes)
.subckt divab2_saff_dff dp dn ck rst_n rst qp qn vdd vss
MXtail tail ck vss vss std md=sky130_fd_pr__nfet_01v8_lvt w={wt} l=0.15 nf={nft} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdp n_sp dp tail vss std md=sky130_fd_pr__nfet_01v8_lvt w={wd} l=0.15 nf={nfd} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdn n_sn dn tail vss std md=sky130_fd_pr__nfet_01v8_lvt w={wd} l=0.15 nf={nfd} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXlnp sp sn n_sp vss std md=sky130_fd_pr__nfet_01v8_lvt w={wl} l=0.15 nf={nfl} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXlnn sn sp n_sn vss std md=sky130_fd_pr__nfet_01v8_lvt w={wl} l=0.15 nf={nfl} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXlpp sp sn vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wlp} l=0.15 nf={nflp} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXlpn sn sp vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wlp} l=0.15 nf={nflp} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXprep sp ck vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wpre} l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpren sn ck vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wpre} l=0.15 nf=2 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXeq sp ck sn vdd std md=sky130_fd_pr__pfet_01v8 w={weq} l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpmp n_sp ck vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wmid} l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpmn n_sn ck vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wmid} l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpp_s qp sp vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wop} l=0.15 nf={nfop} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdp_d qp rb vss vss std md=sky130_fd_pr__nfet_01v8_lvt w={wdn} l=0.15 nf={nfdn} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXpn_s qn sn vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wop} l=0.15 nf={nfop} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXdn_d qn sb vss vss std md=sky130_fd_pr__nfet_01v8_lvt w={wdn} l=0.15 nf={nfdn} ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkp_p qp qn vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wkp+seed_k} l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkp_n qp qn vss vss std md=sky130_fd_pr__nfet_01v8 w={wkn} l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkn_p qn qp vdd vdd std md=sky130_fd_pr__pfet_01v8 w={wkp} l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXkn_n qn qp vss vss std md=sky130_fd_pr__nfet_01v8 w={wkn+seed_k} l=0.15 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXrstp qp rst vss vss std md=sky130_fd_pr__nfet_01v8 w=1.2 l=0.18 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
MXrstn qn rst_n vdd vdd std md=sky130_fd_pr__pfet_01v8 w=2.4 l=0.18 nf=1 ad={floor((nf+1)/2)*(w/nf)*0.29} as={floor((nf+2)/2)*(w/nf)*0.29} pd={2*floor((nf+1)/2)*(w/nf+0.29)} ps={2*floor((nf+2)/2)*(w/nf+0.29)}
Xinvs sp sb vdd vss divab2_inv wn={winv_n} wp={winv_p} nfn=1 nfp=1
Xinvr sn rb vdd vss divab2_inv wn={winv_n} wp={winv_p} nfn=1 nfp=1
.ends divab2_saff_dff
