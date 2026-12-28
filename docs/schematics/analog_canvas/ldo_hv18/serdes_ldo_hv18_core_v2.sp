* Clean inlined SPICE subckt for serdes_ldo_hv18_core_v2 (SKY130A 5 Gb/s SerDes)
.subckt serdes_ldo_hv18_core_v2 vin out ref ibias fb off vss
MXpre_sink pre_d ibias vss vss std md=sky130_fd_pr__nfet_g5v0d10v5 w=9 l=2 nf=3 ad=2.61 as=2.61 pd=21.48 ps=21.48
MXpre_d pre_d pre_d va va std md=sky130_fd_pr__pfet_g5v0d10v5 w=300 l=2 nf=60 ad=87.00 as=87.00 pd=634.80 ps=634.80
MXpre_p va pre_g vin vin std md=sky130_fd_pr__pfet_g5v0d10v5 w=150 l=2 nf=30 ad=43.50 as=43.50 pd=317.40 ps=317.40
MXnb ibias ibias vss vss std md=sky130_fd_pr__nfet_g5v0d10v5 w=30 l=2 nf=6 ad=8.70 as=8.70 pd=63.48 ps=63.48
MXnr bp ibias vss vss std md=sky130_fd_pr__nfet_g5v0d10v5 w=30 l=2 nf=6 ad=8.70 as=8.70 pd=63.48 ps=63.48
MXpd bp bp va va std md=sky130_fd_pr__pfet_g5v0d10v5 w=30 l=2 nf=6 ad=8.70 as=8.70 pd=63.48 ps=63.48
MXpt tail bp va va std md=sky130_fd_pr__pfet_g5v0d10v5 w=120 l=2 nf=24 ad=34.80 as=34.80 pd=253.92 ps=253.92
MXpl d fb tail va std md=sky130_fd_pr__pfet_g5v0d10v5 w=120 l=1 nf=24 ad=34.80 as=34.80 pd=253.92 ps=253.92
MXpr x ref tail va std md=sky130_fd_pr__pfet_g5v0d10v5 w=120 l=1 nf=24 ad=34.80 as=34.80 pd=253.92 ps=253.92
MXpl_dum va va tail va std md=sky130_fd_pr__pfet_g5v0d10v5 w=40 l=1 nf=8 ad=11.60 as=11.60 pd=84.64 ps=84.64
MXnl d d vss vss std md=sky130_fd_pr__nfet_g5v0d10v5 w=20 l=2 nf=4 ad=5.80 as=5.80 pd=42.32 ps=42.32
MXnm x d vss vss std md=sky130_fd_pr__nfet_g5v0d10v5 w=20 l=2 nf=4 ad=5.80 as=5.80 pd=42.32 ps=42.32
MXnl_dum vss vss vss vss std md=sky130_fd_pr__nfet_g5v0d10v5 w=20 l=2 nf=4 ad=5.80 as=5.80 pd=42.32 ps=42.32
MXn2 gate x vss vss std md=sky130_fd_pr__nfet_g5v0d10v5 w=90 l=0.5 nf=9 ad=26.10 as=26.10 pd=185.22 ps=185.22
MXp2 gate bp va va std md=sky130_fd_pr__pfet_g5v0d10v5 w=150 l=2 nf=30 ad=43.50 as=43.50 pd=317.40 ps=317.40
MXcas vin casg mid vss std md=sky130_fd_pr__nfet_05v0_nvt w=2k l=0.9 nf=200 ad=580.00 as=580.00 pd=4116.00 ps=4116.00
MXpass mid gate out vss std md=sky130_fd_pr__nfet_05v0_nvt w=1.2k l=0.9 nf=120 ad=348.00 as=348.00 pd=2469.60 ps=2469.60
MXoff gate off vss vss std md=sky130_fd_pr__nfet_g5v0d10v5 w=10 l=0.5 nf=1 ad=2.90 as=2.90 pd=20.58 ps=20.58
MXboff ibias off vss vss std md=sky130_fd_pr__nfet_g5v0d10v5 w=10 l=0.5 nf=1 ad=2.90 as=2.90 pd=20.58 ps=20.58
RXrzero x cz std md=sky130_fd_pr__res_high_po w=1 l=14.58
Xrpre_off vin pre_d vss serdes_ldo_v2_rf1p2m
Xrpre pre_d pre_g vss serdes_ldo_v2_rf400k
Xcpre pre_g vin serdes_ldo_v2_mim2p0
Xcva va vss serdes_ldo_v2_mim14p0
Xrcas vin casg vss serdes_ldo_v2_rf400k
Xccas casg vss serdes_ldo_v2_mim21p0
Xcbp bp va serdes_ldo_v2_mim0p75
Xccomp cz gate serdes_ldo_v2_mim1p0
Xcghf gate vss serdes_ldo_v2_mim1p0
.ends serdes_ldo_hv18_core_v2
