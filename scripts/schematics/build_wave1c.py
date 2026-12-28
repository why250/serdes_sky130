"""Build Wave 1C: PLL Loop Filter, Charge Pump, PFD, and Sub-Sampling PD (4 large core sheets)."""
from __future__ import annotations

import subprocess
from pathlib import Path

from cktir_flow.sketch import MarkerSpec, PlaceSpec, RailSpec, RouteSpec, SketchSpec, StubSpec

import sys
from pathlib import Path as _Path; sys.path.insert(0, str(_Path(__file__).resolve().parent))
from dual_engine_lib import (
    INTERMEDIATE,
    REPO,
    SHEET_BY_MODULE,
    collect_net_taps,
    is_ground_net,
    is_power_net,
    load_core_module,
    make_contact_sheet,
    materialize_analog_canvas_from_lock,
    materialize_cktir_flow,
)


def _outward_dir(kind: str, orient: str, pin: str) -> str:
    if kind in ("nmos", "pmos"):
        if orient == "R0":
            if pin == "G":
                return "left"
            if kind == "nmos":
                return "up" if pin == "D" else "down"
            return "up" if pin == "S" else "down"
        if orient == "MY":
            if pin == "G":
                return "right"
            if kind == "nmos":
                return "up" if pin == "D" else "down"
            return "up" if pin == "S" else "down"
        if orient == "R90":
            if pin == "G":
                return "down"
            if kind == "nmos":
                return "left" if pin == "D" else "right"
            return "left" if pin == "S" else "right"
        if orient == "R270":
            if pin == "G":
                return "up"
            if kind == "nmos":
                return "right" if pin == "D" else "left"
            return "right" if pin == "S" else "left"
    if kind in ("res", "cap", "ind"):
        if orient == "R0":
            return "up" if pin == "P" else "down"
        if orient == "R180":
            return "down" if pin == "P" else "up"
        if orient == "R90":
            return "left" if pin == "P" else "right"
        if orient == "R270":
            return "right" if pin == "P" else "left"
    return "left"


def _build_modular_spec(
    mod_name: str,
    places: list[PlaceSpec],
    *,
    force_route_nets: set[str] | None = None,
    stub_fanout_threshold: int = 5,
    extra_stubs: list[StubSpec] | None = None,
    extra_routes: list[RouteSpec] | None = None,
    pad_grids: int = 10,
    max_bends: int = 8,
) -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE[mod_name])
    taps_by_net = collect_net_taps(mod)
    place_map = {pl.ref: pl for pl in places}

    markers: list[MarkerSpec] = []
    stubs: list[StubSpec] = list(extra_stubs or [])
    routes: list[RouteSpec] = list(extra_routes or [])
    extra_route_nets = {r.net for r in routes}
    extra_stub_nets = {s.net for s in stubs}
    force_route = force_route_nets or set()

    def _inst_pin_dir(ref: str, pin: str) -> str:
        inst = mod.instances[ref]
        pl = place_map[ref]
        net = inst.pin_bindings[pin]
        if is_power_net(net):
            return "up"
        if is_ground_net(net):
            return "down"
        return "right" if pl.orient == "MY" else "left"

    def _pin_dir(ref: str, pin: str) -> str:
        pl = place_map[ref]
        if ref in mod.devices:
            return _outward_dir(mod.devices[ref].kind, pl.orient, pin)
        return _inst_pin_dir(ref, pin)

    for net, taps in sorted(taps_by_net.items()):
        if not (is_power_net(net) or is_ground_net(net)):
            continue
        role = "power" if is_power_net(net) else "ground"
        for ref, pin in taps:
            if ref not in place_map:
                continue
            d = _pin_dir(ref, pin)
            markers.append(MarkerSpec(ref=ref, pin=pin, net=net, role=role, direction=d, length=10))

    port_has_stub = set(extra_stub_nets)
    for net, taps in sorted(taps_by_net.items()):
        if is_power_net(net) or is_ground_net(net) or net in extra_route_nets:
            continue
        valid_taps = [(r, p) for r, p in taps if r in place_map]
        if not valid_taps:
            continue
        use_stub = (len(valid_taps) >= stub_fanout_threshold) and (net not in force_route)
        if use_stub or len(valid_taps) == 1:
            for idx, (ref, pin) in enumerate(valid_taps):
                d = _pin_dir(ref, pin)
                is_port = (net in mod.ports) and (idx == 0) and (net not in port_has_stub)
                if is_port:
                    port_has_stub.add(net)
                stubs.append(StubSpec(ref=ref, pin=pin, net=net, direction=d, length=20, show_port_circle=is_port))
        else:
            routes.append(RouteSpec(net=net, kind="auto_net", taps=tuple(valid_taps), pad_grids=pad_grids, max_bends=max_bends))
            if net in mod.ports and net not in port_has_stub:
                ref, pin = valid_taps[0]
                d = _pin_dir(ref, pin)
                stubs.append(StubSpec(ref=ref, pin=pin, net=net, direction=d, length=20, show_port_circle=True))
                port_has_stub.add(net)

    return SketchSpec(
        module_name=mod_name,
        places=tuple(places),
        markers=tuple(markers),
        stubs=tuple(stubs),
        routes=tuple(routes),
    )


def build_lf_5g_prog_pdk() -> SketchSpec:
    places: list[PlaceSpec] = [
        # Row 1 (Top): Main loop filter analog path (vctrl_cp -> Rz ladder -> z -> Ci bank; R3 -> vctrl)
        PlaceSpec(ref="Xcp", at=(80, 260), orient="R0"),
        PlaceSpec(ref="Xr0", at=(160, 120), orient="R90"),
        PlaceSpec(ref="Xr1", at=(360, 120), orient="R90"),
        PlaceSpec(ref="Xr2", at=(560, 120), orient="R90"),
        PlaceSpec(ref="Xr3s", at=(760, 120), orient="R90"),
        # Bypass transmission gates aligned directly above decoder inverters (Xib00/01/10 at x=540/860/1180)
        PlaceSpec(ref="Xtg0_p", at=(610, 220), orient="R270"),
        PlaceSpec(ref="Xtg0_n", at=(610, 310), orient="R90"),
        PlaceSpec(ref="Xtg1_p", at=(970, 220), orient="R270"),
        PlaceSpec(ref="Xtg1_n", at=(970, 310), orient="R90"),
        PlaceSpec(ref="Xtg2_p", at=(1310, 220), orient="R270"),
        PlaceSpec(ref="Xtg2_n", at=(1310, 310), orient="R90"),
        # Output RC pole (R3 + C3) on upper left
        PlaceSpec(ref="Xr3", at=(160, 40), orient="R90"),
        PlaceSpec(ref="Xc3", at=(280, 40), orient="R0"),
        # Integrating capacitor bank (4 MIM + 4 NMOS caps on node z)
        PlaceSpec(ref="Xci_m0", at=(1380, 120), orient="R0"),
        PlaceSpec(ref="Xci_m1", at=(1480, 120), orient="R0"),
        PlaceSpec(ref="Xci_m2", at=(1580, 120), orient="R0"),
        PlaceSpec(ref="Xci_m3", at=(1680, 120), orient="R0"),
        PlaceSpec(ref="Xci_c0", at=(1780, 120), orient="R0"),
        PlaceSpec(ref="Xci_c1", at=(1880, 120), orient="R0"),
        PlaceSpec(ref="Xci_c2", at=(1980, 120), orient="R0"),
        PlaceSpec(ref="Xci_c3", at=(2080, 120), orient="R0"),
        # Row 2 (Bottom): 2-to-4 Digital Rz Decoder (place Xinv0 next to Xn01, Xinv1 next to Xn10 so rz0_b/rz1_b are short local wires!)
        # NOR00 + INV00 (s00, s00_b)
        PlaceSpec(ref="Xn00_pa", at=(380, 500), orient="R0"),
        PlaceSpec(ref="Xn00_pb", at=(380, 580), orient="R0"),
        PlaceSpec(ref="Xn00_na", at=(360, 680), orient="R0"),
        PlaceSpec(ref="Xn00_nb", at=(440, 680), orient="R0"),
        PlaceSpec(ref="Xib00_p", at=(540, 540), orient="R0"),
        PlaceSpec(ref="Xib00_n", at=(540, 680), orient="R0"),
        # Xinv0 (rz_sel0 -> rz0_b) right before NOR01
        PlaceSpec(ref="Xinv0_p", at=(640, 540), orient="R0"),
        PlaceSpec(ref="Xinv0_n", at=(640, 680), orient="R0"),
        # NOR01 + INV01 (s01, s01_b)
        PlaceSpec(ref="Xn01_pa", at=(740, 500), orient="R0"),
        PlaceSpec(ref="Xn01_pb", at=(740, 580), orient="R0"),
        PlaceSpec(ref="Xn01_nb", at=(720, 680), orient="R0"),
        PlaceSpec(ref="Xn01_na", at=(800, 680), orient="MY"),
        PlaceSpec(ref="Xib01_p", at=(920, 540), orient="R0"),
        PlaceSpec(ref="Xib01_n", at=(920, 680), orient="R0"),
        # Xinv1 (rz_sel1 -> rz1_b) right before NOR10
        PlaceSpec(ref="Xinv1_p", at=(1020, 540), orient="R0"),
        PlaceSpec(ref="Xinv1_n", at=(1020, 680), orient="R0"),
        # NOR10 + INV10 (s10, s10_b)
        PlaceSpec(ref="Xn10_pa", at=(1120, 500), orient="R0"),
        PlaceSpec(ref="Xn10_pb", at=(1120, 580), orient="MY"),
        PlaceSpec(ref="Xn10_na", at=(1100, 680), orient="R0"),
        PlaceSpec(ref="Xn10_nb", at=(1180, 680), orient="R0"),
        PlaceSpec(ref="Xib10_p", at=(1260, 540), orient="R0"),
        PlaceSpec(ref="Xib10_n", at=(1260, 680), orient="R0"),
    ]
    return _build_modular_spec("lf_5g_prog_pdk", places)


def build_cp_5g_prog_pdk() -> SketchSpec:
    places: list[PlaceSpec] = [
        # Zone 1 (Top-Left): Control inverters & UP/DN enable gating
        PlaceSpec(ref="Xicpen_p", at=(100, 100), orient="R0"),
        PlaceSpec(ref="Xicpen_n", at=(100, 220), orient="R0"),
        PlaceSpec(ref="Xisel0_p", at=(220, 100), orient="R0"),
        PlaceSpec(ref="Xisel0_n", at=(220, 220), orient="R0"),
        PlaceSpec(ref="Xisel1_p", at=(340, 100), orient="R0"),
        PlaceSpec(ref="Xisel1_n", at=(340, 220), orient="R0"),
        # Gating NAND/NOR cells
        PlaceSpec(ref="Xg_upb_pa", at=(500, 100), orient="R0"),
        PlaceSpec(ref="Xg_upb_pb", at=(580, 100), orient="R0"),
        PlaceSpec(ref="Xg_upb_na", at=(540, 200), orient="R0"),
        PlaceSpec(ref="Xg_upb_nb", at=(540, 280), orient="R0"),
        PlaceSpec(ref="Xg_up_pa", at=(720, 80), orient="R0"),
        PlaceSpec(ref="Xg_up_pb", at=(720, 160), orient="R0"),
        PlaceSpec(ref="Xg_up_na", at=(680, 260), orient="R0"),
        PlaceSpec(ref="Xg_up_nb", at=(760, 260), orient="R0"),
        PlaceSpec(ref="Xg_dn_pa", at=(900, 80), orient="R0"),
        PlaceSpec(ref="Xg_dn_pb", at=(900, 160), orient="R0"),
        PlaceSpec(ref="Xg_dn_na", at=(860, 260), orient="R0"),
        PlaceSpec(ref="Xg_dn_nb", at=(940, 260), orient="R0"),
        PlaceSpec(ref="Xg_dnb_pa", at=(1080, 100), orient="R0"),
        PlaceSpec(ref="Xg_dnb_pb", at=(1160, 100), orient="R0"),
        PlaceSpec(ref="Xg_dnb_na", at=(1120, 200), orient="R0"),
        PlaceSpec(ref="Xg_dnb_nb", at=(1120, 280), orient="R0"),
        # Zone 2 (Top-Right): Bias diode + 3 Current-Steering CP Slices
        PlaceSpec(ref="Xbd_n", at=(1320, 320), orient="R0"),
        # Slice 0
        PlaceSpec(ref="Xp0", at=(1460, 80), orient="R0"),
        PlaceSpec(ref="Xps0", at=(1420, 190), orient="R0"),
        PlaceSpec(ref="Xpd0", at=(1520, 190), orient="MY"),
        PlaceSpec(ref="Xns0", at=(1420, 310), orient="R0"),
        PlaceSpec(ref="Xnd0", at=(1520, 310), orient="MY"),
        PlaceSpec(ref="Xn0", at=(1460, 420), orient="R0"),
        # Slice 1 + local bias muxes
        PlaceSpec(ref="Xs1_pgp", at=(1680, 80), orient="R270"),
        PlaceSpec(ref="Xs1_pgn", at=(1680, 160), orient="R90"),
        PlaceSpec(ref="Xs1_pgo", at=(1780, 120), orient="R0"),
        PlaceSpec(ref="Xp1", at=(1900, 80), orient="R0"),
        PlaceSpec(ref="Xps1", at=(1860, 190), orient="R0"),
        PlaceSpec(ref="Xpd1", at=(1960, 190), orient="MY"),
        PlaceSpec(ref="Xns1", at=(1860, 310), orient="R0"),
        PlaceSpec(ref="Xnd1", at=(1960, 310), orient="MY"),
        PlaceSpec(ref="Xn1", at=(1900, 420), orient="R0"),
        PlaceSpec(ref="Xs1_ngp", at=(1680, 360), orient="R270"),
        PlaceSpec(ref="Xs1_ngn", at=(1680, 440), orient="R90"),
        PlaceSpec(ref="Xs1_ngo", at=(1780, 420), orient="R0"),
        # Slice 2 + local bias muxes
        PlaceSpec(ref="Xs2_pgp", at=(2140, 80), orient="R270"),
        PlaceSpec(ref="Xs2_pgn", at=(2140, 160), orient="R90"),
        PlaceSpec(ref="Xs2_pgo", at=(2240, 120), orient="R0"),
        PlaceSpec(ref="Xp2", at=(2360, 80), orient="R0"),
        PlaceSpec(ref="Xps2", at=(2320, 190), orient="R0"),
        PlaceSpec(ref="Xpd2", at=(2420, 190), orient="MY"),
        PlaceSpec(ref="Xns2", at=(2320, 310), orient="R0"),
        PlaceSpec(ref="Xnd2", at=(2420, 310), orient="MY"),
        PlaceSpec(ref="Xn2", at=(2360, 420), orient="R0"),
        PlaceSpec(ref="Xs2_ngp", at=(2140, 360), orient="R270"),
        PlaceSpec(ref="Xs2_ngn", at=(2140, 440), orient="R90"),
        PlaceSpec(ref="Xs2_ngo", at=(2240, 420), orient="R0"),
        # Zone 3 (Bottom): Replica Branch + Servo Op-Amp + Unity-Gain Dummy Buffer
        # Replica branch placed right next to Servo Op-Amp so 'rep' is a clean local wire
        PlaceSpec(ref="Xpr", at=(1260, 620), orient="R0"),
        PlaceSpec(ref="Xpsr", at=(1260, 720), orient="R0"),
        PlaceSpec(ref="Xnsr", at=(1260, 820), orient="R0"),
        PlaceSpec(ref="Xnr", at=(1260, 920), orient="R0"),
        # Servo Op-Amp
        PlaceSpec(ref="Xsla", at=(1420, 660), orient="MY"),
        PlaceSpec(ref="Xslb", at=(1560, 660), orient="R0"),
        PlaceSpec(ref="Xsa", at=(1420, 780), orient="R0"),
        PlaceSpec(ref="Xsb", at=(1560, 780), orient="MY"),
        PlaceSpec(ref="Xst", at=(1490, 900), orient="R0"),
        PlaceSpec(ref="Xslc", at=(1720, 660), orient="R0"),
        PlaceSpec(ref="Xsld", at=(1860, 660), orient="MY"),
        PlaceSpec(ref="Xsn2", at=(1720, 820), orient="MY"),
        PlaceSpec(ref="Xsn1", at=(1860, 820), orient="R0"),
        PlaceSpec(ref="Xcsrv", at=(1340, 620), orient="R0"),
        # Unity-gain dummy buffer
        PlaceSpec(ref="Xla", at=(2160, 660), orient="MY"),
        PlaceSpec(ref="Xlb", at=(2300, 660), orient="R0"),
        PlaceSpec(ref="Xa", at=(2160, 780), orient="R0"),
        PlaceSpec(ref="Xb", at=(2300, 780), orient="MY"),
        PlaceSpec(ref="Xt", at=(2230, 900), orient="R0"),
        PlaceSpec(ref="Xcdum", at=(2420, 780), orient="R0"),
    ]
    return _build_modular_spec("cp_5g_prog_pdk", places)


def build_pfd_5g_prog_pdk() -> SketchSpec:
    places: list[PlaceSpec] = []

    def add_tspc(prefix: str, x0: int, y0: int) -> None:
        places.extend([
            PlaceSpec(ref=f"X{prefix}_mp1", at=(x0, y0), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_mn1", at=(x0, y0 + 100), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_mn2", at=(x0, y0 + 180), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_ixp", at=(x0 + 120, y0), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_ixn", at=(x0 + 120, y0 + 140), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_kpx", at=(x0 + 260, y0), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_knx", at=(x0 + 260, y0 + 140), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_mpr", at=(x0 + 400, y0), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_mpc", at=(x0 + 480, y0), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_mn3", at=(x0 + 440, y0 + 90), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_mn4", at=(x0 + 440, y0 + 170), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_mn5", at=(x0 + 440, y0 + 250), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_iqp", at=(x0 + 600, y0), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_iqn", at=(x0 + 600, y0 + 140), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_kpq", at=(x0 + 720, y0), orient="MY"),
            PlaceSpec(ref=f"X{prefix}_knq1", at=(x0 + 720, y0 + 90), orient="MY"),
            PlaceSpec(ref=f"X{prefix}_knq2", at=(x0 + 720, y0 + 170), orient="MY"),
            PlaceSpec(ref=f"X{prefix}_knq3", at=(x0 + 720, y0 + 250), orient="MY"),
        ])

    def add_diff_drv(prefix: str, x0: int, y0: int) -> None:
        places.extend([
            PlaceSpec(ref=f"X{prefix}_a1p", at=(x0, y0), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_a1n", at=(x0, y0 + 110), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_t1p", at=(x0, y0 + 200), orient="R270"),
            PlaceSpec(ref=f"X{prefix}_t1n", at=(x0, y0 + 270), orient="R90"),
            PlaceSpec(ref=f"X{prefix}_a2p", at=(x0 + 140, y0), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_a2n", at=(x0 + 140, y0 + 110), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_b2p", at=(x0 + 140, y0 + 190), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_b2n", at=(x0 + 140, y0 + 300), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_a3p", at=(x0 + 280, y0), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_a3n", at=(x0 + 280, y0 + 110), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_b3p", at=(x0 + 280, y0 + 190), orient="R0"),
            PlaceSpec(ref=f"X{prefix}_b3n", at=(x0 + 280, y0 + 300), orient="R0"),
        ])

    add_tspc("u", 120, 80)
    add_diff_drv("du", 1020, 80)
    add_tspc("d", 120, 500)
    add_diff_drv("dd", 1020, 500)

    # Row 3a: Reset Detect NAND + 3-Stage Delay Chain
    places.extend([
        PlaceSpec(ref="Xdet_pa", at=(100, 920), orient="R0"),
        PlaceSpec(ref="Xdet_pb", at=(180, 920), orient="R0"),
        PlaceSpec(ref="Xdet_na", at=(140, 1020), orient="R0"),
        PlaceSpec(ref="Xdet_nb", at=(140, 1100), orient="R0"),
        PlaceSpec(ref="Xd1a_p", at=(320, 920), orient="R0"),
        PlaceSpec(ref="Xd1a_n", at=(320, 1040), orient="R0"),
        PlaceSpec(ref="Xd1b_p", at=(460, 920), orient="R0"),
        PlaceSpec(ref="Xd1b_n", at=(460, 1040), orient="R0"),
        PlaceSpec(ref="Xd2a_p", at=(640, 920), orient="R0"),
        PlaceSpec(ref="Xd2a_n", at=(640, 1040), orient="R0"),
        PlaceSpec(ref="Xd2b_p", at=(780, 920), orient="R0"),
        PlaceSpec(ref="Xd2b_n", at=(780, 1040), orient="R0"),
        PlaceSpec(ref="Xd3a_p", at=(960, 920), orient="R0"),
        PlaceSpec(ref="Xd3a_n", at=(960, 1040), orient="R0"),
        PlaceSpec(ref="Xd3b_p", at=(1100, 920), orient="R0"),
        PlaceSpec(ref="Xd3b_n", at=(1100, 1040), orient="R0"),
    ])

    # Row 3b: 4:1 T-Gate Mux offset +40px from Xs*i_p so s0..s3 drop straight down without crossing Xs*i_p
    for idx in range(4):
        tx = 600 + idx * 300
        places.extend([
            PlaceSpec(ref=f"Xtg{idx}_p", at=(tx, 1180), orient="R270"),
            PlaceSpec(ref=f"Xtg{idx}_n", at=(tx, 1260), orient="R90"),
        ])

    # Row 4: 2-to-4 Delay Select Decoder
    places.extend([
        PlaceSpec(ref="Xid0_p", at=(100, 1400), orient="R0"),
        PlaceSpec(ref="Xid0_n", at=(100, 1520), orient="R0"),
        PlaceSpec(ref="Xid1_p", at=(220, 1400), orient="R0"),
        PlaceSpec(ref="Xid1_n", at=(220, 1520), orient="R0"),
    ])
    for idx in range(4):
        bx = 380 + idx * 300
        places.extend([
            PlaceSpec(ref=f"Xs{idx}_pa", at=(bx, 1400), orient="R0"),
            PlaceSpec(ref=f"Xs{idx}_pb", at=(bx + 80, 1400), orient="R0"),
            PlaceSpec(ref=f"Xs{idx}_na", at=(bx + 40, 1500), orient="R0"),
            PlaceSpec(ref=f"Xs{idx}_nb", at=(bx + 40, 1580), orient="R0"),
            PlaceSpec(ref=f"Xs{idx}i_p", at=(bx + 180, 1400), orient="R0"),
            PlaceSpec(ref=f"Xs{idx}i_n", at=(bx + 180, 1520), orient="R0"),
        ])

    return _build_modular_spec(
        "pfd_5g_prog_pdk",
        places,
        extra_routes=[
            RouteSpec(net="ref", kind="trunk", axis="h", coord=40, taps=(("Xu_mp1", "G"), ("Xu_mn1", "G"), ("Xu_mn3", "G"))),
            RouteSpec(net="fb", kind="trunk", axis="h", coord=460, taps=(("Xd_mp1", "G"), ("Xd_mn1", "G"), ("Xd_mn3", "G"))),
        ],
        extra_stubs=[
            StubSpec(ref="Xu_mp1", pin="G", net="ref", direction="left", length=30, show_port_circle=True),
            StubSpec(ref="Xd_mp1", pin="G", net="fb", direction="left", length=30, show_port_circle=True),
        ],
    )


def build_sspd_5g_pdk() -> SketchSpec:
    places: list[PlaceSpec] = [
        # Row 1: RF Pre-Amps + AC Coupling + Self-Biased CMOS Buffers + Sampler
        PlaceSpec(ref="Xbd", at=(80, 340), orient="R0"),
        PlaceSpec(ref="Xlp1", at=(200, 100), orient="MY"),
        PlaceSpec(ref="Xlp2", at=(320, 100), orient="R0"),
        PlaceSpec(ref="Xp1", at=(200, 220), orient="R0"),
        PlaceSpec(ref="Xp2", at=(320, 220), orient="MY"),
        PlaceSpec(ref="Xtp", at=(260, 320), orient="R0"),
        PlaceSpec(ref="Xtp_en", at=(260, 400), orient="R0"),
        PlaceSpec(ref="Xln1", at=(460, 100), orient="MY"),
        PlaceSpec(ref="Xln2", at=(580, 100), orient="R0"),
        PlaceSpec(ref="Xn1", at=(460, 220), orient="R0"),
        PlaceSpec(ref="Xn2", at=(580, 220), orient="R0"),
        PlaceSpec(ref="Xtn", at=(520, 320), orient="R0"),
        PlaceSpec(ref="Xtn_en", at=(520, 400), orient="R0"),
        # AC coupling + self-bias feedback + inverters + keeper + buffer (P top, N bottom)
        PlaceSpec(ref="Xcac_p", at=(720, 140), orient="R270"),
        PlaceSpec(ref="Xacp_off", at=(780, 40), orient="R0"),
        PlaceSpec(ref="Xrfp_p", at=(880, 120), orient="R270"),
        PlaceSpec(ref="Xrfp_n", at=(880, 190), orient="R90"),
        PlaceSpec(ref="Xi1p_p", at=(1020, 100), orient="R0"),
        PlaceSpec(ref="Xi1p_n", at=(1020, 210), orient="R0"),
        PlaceSpec(ref="Xk1p_p", at=(1140, 100), orient="MY"),
        PlaceSpec(ref="Xk1p_n", at=(1140, 210), orient="MY"),
        PlaceSpec(ref="Xi2p_p", at=(1280, 100), orient="R0"),
        PlaceSpec(ref="Xi2p_n", at=(1280, 210), orient="R0"),
        # Negative chain
        PlaceSpec(ref="Xcac_n", at=(720, 320), orient="R270"),
        PlaceSpec(ref="Xacn_off", at=(780, 450), orient="MY"),
        PlaceSpec(ref="Xrfn_p", at=(880, 330), orient="R270"),
        PlaceSpec(ref="Xrfn_n", at=(880, 400), orient="R90"),
        PlaceSpec(ref="Xi1n_p", at=(1020, 330), orient="R0"),
        PlaceSpec(ref="Xi1n_n", at=(1020, 440), orient="R0"),
        PlaceSpec(ref="Xk1n_p", at=(1140, 330), orient="MY"),
        PlaceSpec(ref="Xk1n_n", at=(1140, 440), orient="MY"),
        PlaceSpec(ref="Xi2n_p", at=(1280, 330), orient="R0"),
        PlaceSpec(ref="Xi2n_n", at=(1280, 440), orient="R0"),
        # Sampling switches + dummy cancel + hold caps
        PlaceSpec(ref="Xswp_p", at=(1460, 100), orient="R270"),
        PlaceSpec(ref="Xswp_n", at=(1460, 180), orient="R90"),
        PlaceSpec(ref="Xdmp_p", at=(1600, 100), orient="R270"),
        PlaceSpec(ref="Xdmp_n", at=(1600, 180), orient="R90"),
        PlaceSpec(ref="Xcsp", at=(1720, 160), orient="R0"),
        PlaceSpec(ref="Xswn_p", at=(1460, 340), orient="R270"),
        PlaceSpec(ref="Xswn_n", at=(1460, 420), orient="R90"),
        PlaceSpec(ref="Xdmn_p", at=(1600, 340), orient="R270"),
        PlaceSpec(ref="Xdmn_n", at=(1600, 420), orient="R90"),
        PlaceSpec(ref="Xcsn", at=(1720, 400), orient="R0"),

        # Row 2: Sampling OTA + Pulser Output Switches + Unity-Gain Dummy Buffer
        PlaceSpec(ref="Xsla", at=(200, 620), orient="MY"),
        PlaceSpec(ref="Xslb", at=(340, 620), orient="R0"),
        PlaceSpec(ref="Xsa", at=(200, 740), orient="R0"),
        PlaceSpec(ref="Xsb", at=(340, 740), orient="MY"),
        PlaceSpec(ref="Xot", at=(270, 840), orient="R0"),
        PlaceSpec(ref="Xot_en", at=(270, 920), orient="R0"),
        PlaceSpec(ref="Xtg_out_p", at=(500, 640), orient="R270"),
        PlaceSpec(ref="Xtg_out_n", at=(500, 730), orient="R90"),
        PlaceSpec(ref="Xtg_dm_p", at=(740, 660), orient="R270"),
        PlaceSpec(ref="Xtg_dm_n", at=(740, 750), orient="R90"),
        PlaceSpec(ref="Xtg_dum_p", at=(500, 860), orient="R270"),
        PlaceSpec(ref="Xtg_dum_n", at=(500, 950), orient="R90"),
        PlaceSpec(ref="Xdla", at=(920, 620), orient="MY"),
        PlaceSpec(ref="Xdlb", at=(1060, 620), orient="R0"),
        PlaceSpec(ref="Xda", at=(920, 740), orient="R0"),
        PlaceSpec(ref="Xdb", at=(1060, 740), orient="MY"),
        PlaceSpec(ref="Xdt", at=(990, 840), orient="R0"),
        PlaceSpec(ref="Xdt_en", at=(990, 920), orient="R0"),
        PlaceSpec(ref="Xcdum", at=(1200, 740), orient="R0"),

        # Row 3: Digital Control FSM (Col 1, all R0 in single column so left pins share clean channel)
        PlaceSpec(ref="Xctrl_modeb", at=(740, 540), orient="MY"),
        PlaceSpec(ref="Xctrl_refb", at=(240, 1180), orient="R0"),
        PlaceSpec(ref="Xctrl_ff1", at=(240, 1380), orient="R0"),
        PlaceSpec(ref="Xctrl_ff2", at=(240, 1580), orient="R0"),
        PlaceSpec(ref="Xctrl_ok", at=(240, 1780), orient="R0"),
        PlaceSpec(ref="Xctrl_act", at=(240, 1980), orient="R0"),
        PlaceSpec(ref="Xctrl_cp", at=(240, 2160), orient="R0"),

        # Column 2 (x=700..1200): Pulser Clock Generator directly below Xtg_out/dm/dum
        PlaceSpec(ref="Xpul_d2", at=(700, 1200), orient="R0"),
        PlaceSpec(ref="Xpulb_d2", at=(940, 1090), orient="R0"),
        PlaceSpec(ref="Xpul_d1", at=(700, 1400), orient="R0"),
        PlaceSpec(ref="Xpulb_d1", at=(940, 1380), orient="R0"),
        PlaceSpec(ref="Xpul_eq_p", at=(700, 1580), orient="R90"),
        PlaceSpec(ref="Xpul_eq_n", at=(700, 1720), orient="R270"),
        PlaceSpec(ref="Xpul_i1", at=(940, 1780), orient="R0"),
        PlaceSpec(ref="Xpul_ds1", at=(1200, 1180), orient="R0"),
        PlaceSpec(ref="Xpul_ds2", at=(1200, 1380), orient="R0"),
        PlaceSpec(ref="Xpul_and", at=(1200, 1580), orient="R0"),
        PlaceSpec(ref="Xpul_dw1", at=(1200, 1780), orient="R0"),
        PlaceSpec(ref="Xpul_dinv", at=(1200, 1980), orient="R0"),

        # Column 3 (x=1480..1720): Sample Clock Generator
        PlaceSpec(ref="Xsmp_nand", at=(1480, 1180), orient="R0"),
        PlaceSpec(ref="Xsmp_inv0", at=(1480, 1380), orient="R0"),
        PlaceSpec(ref="Xsmp_eq_p", at=(1480, 1560), orient="R270"),
        PlaceSpec(ref="Xsmp_eq_n", at=(1480, 1640), orient="R90"),
        PlaceSpec(ref="Xsmp_d1", at=(1480, 1820), orient="R0"),
        PlaceSpec(ref="Xsmp_d2", at=(1480, 2020), orient="R0"),
        PlaceSpec(ref="Xsmp_i1", at=(1720, 1600), orient="R0"),
        PlaceSpec(ref="Xsmpb_d1", at=(1720, 1820), orient="R0"),
        PlaceSpec(ref="Xsmpb_d2", at=(1720, 2020), orient="R0"),
    ]
    return _build_modular_spec(
        "sspd_5g_pdk",
        places,
        extra_routes=[
            RouteSpec(net="mode_b", kind="trunk", axis="v", coord=820, taps=(("Xrfp_p", "G"), ("Xrfn_p", "G"), ("Xacn_off", "G"), ("Xctrl_modeb", "P6"))),
            RouteSpec(net="pul", kind="trunk", axis="v", coord=590, taps=(("Xtg_out_n", "G"), ("Xtg_dm_p", "G"), ("Xtg_dum_p", "G"), ("Xpul_d2", "P6"))),
            RouteSpec(net="pul_b", kind="trunk", axis="v", coord=620, taps=(("Xtg_out_p", "G"), ("Xtg_dm_n", "G"), ("Xtg_dum_n", "G"), ("Xpulb_d2", "P6"))),
            RouteSpec(net="ref", kind="ortho", a=("Xctrl_refb", "P1"), b=("Xpul_ds1", "P1"), via=((150, 1170), (150, 1000), (1120, 1000), (1120, 1170))),
            RouteSpec(net="ref_b", kind="trunk", axis="v", coord=120, taps=(("Xctrl_refb", "P6"), ("Xctrl_ff1", "P1"), ("Xctrl_ff2", "P1"))),
            RouteSpec(net="ref_b", kind="ortho", a=("Xctrl_refb", "P6"), b=("Xsmp_nand", "P1"), via=((120, 1190), (120, 1020), (1400, 1020), (1400, 1170))),
            RouteSpec(net="q2", kind="trunk", axis="v", coord=140, taps=(("Xctrl_ff2", "P8"), ("Xctrl_act", "P1"), ("Xctrl_cp", "P1"))),
            RouteSpec(net="sspd_active", kind="ortho", a=("Xctrl_act", "P6"), b=("Xpul_and", "P1"), via=((100, 1990), (100, 2240), (1120, 2240), (1120, 1540))),
            RouteSpec(net="sspd_active", kind="ortho", a=("Xpul_and", "P1"), b=("Xpul_and", "P4"), via=((1120, 1540), (1120, 1600))),
            RouteSpec(net="sspd_active", kind="ortho", a=("Xpul_and", "P4"), b=("Xsmp_nand", "P2"), via=((1120, 1600), (1120, 2240), (1380, 2240), (1380, 1180))),
        ],
        extra_stubs=[
            StubSpec(ref="Xctrl_refb", pin="P1", net="ref", direction="left", length=20, show_port_circle=True),
            StubSpec(ref="Xctrl_act", pin="P6", net="sspd_active", direction="left", length=20, show_port_circle=True),
        ],
        pad_grids=6,
        max_bends=6,
    )

BUILDERS = [
    ("lf_5g_prog_pdk", build_lf_5g_prog_pdk),
    ("cp_5g_prog_pdk", build_cp_5g_prog_pdk),
    ("pfd_5g_prog_pdk", build_pfd_5g_prog_pdk),
    ("sspd_5g_pdk", build_sspd_5g_pdk),
]

if __name__ == "__main__":
    pairs = []
    failed = 0
    for mod_name, fn in BUILDERS:
        meta = SHEET_BY_MODULE[mod_name]
        sketch = fn()
        lock, cv, av = materialize_cktir_flow(meta, sketch)
        if lock is None:
            failed += 1
            continue
        materialize_analog_canvas_from_lock(meta, lock)
        pairs.append((
            f"{meta.block}/{mod_name}",
            REPO / f"docs/schematics/cktir_flow/{meta.block}/{mod_name}.png",
            REPO / f"docs/schematics/analog_canvas/{meta.block}/{mod_name}.png",
        ))
    if pairs:
        make_contact_sheet(pairs, INTERMEDIATE / "review_wave1c.png")
    print(f"\nWave 1C summary: {len(pairs)}/{len(BUILDERS)} built, failed={failed}")
    raise SystemExit(1 if failed else 0)
