* Clean inlined SPICE subckt for rx_ctle_ind_6n5_pdk (SKY130A 5 Gb/s SerDes)
.subckt rx_ctle_ind_6n5_pdk pa pb ct sub
Rsa1 pa na1 {0.5*rs*rm_scale} tc1=3.2e-3
La na1 na2 {lhalf}
Rsa2 na2 ct {0.5*rs*rm_scale} tc1=3.2e-3
Cwa pa ct {cw*c_scale}
Csa pa sa {csub*c_scale}
Rsub_a sa sub {rsub} tc1=1.5e-3
Rsb1 ct nb1 {0.5*rs*rm_scale} tc1=3.2e-3
Lb nb1 nb2 {lhalf}
Rsb2 nb2 pb {0.5*rs*rm_scale} tc1=3.2e-3
Cwb ct pb {cw*c_scale}
Csb pb sb {csub*c_scale}
Rsub_b sb sub {rsub} tc1=1.5e-3
Cs_ct ct sct {csub*c_scale}
Rsub_ct sct sub {rsub} tc1=1.5e-3
Kab La Lb {kmut}
.ends rx_ctle_ind_6n5_pdk
