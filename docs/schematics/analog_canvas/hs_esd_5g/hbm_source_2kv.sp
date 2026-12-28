* Clean inlined SPICE subckt for hbm_source_2kv (SKY130A 5 Gb/s SerDes)
.subckt hbm_source_2kv out ref
Chbm n_cap ref 100p ic={v_zap}
* Ssw (vswitch) n_cap n_sw n_ctrl ref std  md=sw_hbm
* Vctrl (vsrc) n_ctrl ref pulse  v0=0 v1=5 td=1n tr=200p tf=200p pw=1u per=2u
Rhbm n_sw n_l 1.5k
Lhbm n_l out 4.5u
Cpar out ref 1p
.ends hbm_source_2kv
