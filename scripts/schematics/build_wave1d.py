"""Build Wave 1D: Phase Interpolator & HV18 LDO (3 core sheets)."""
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
    auto_routes_for,
    collect_net_taps,
    load_core_module,
    make_contact_sheet,
    materialize_analog_canvas_from_lock,
    materialize_cktir_flow,
)


def build_pi4_diff_rec() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["pi4_diff_rec"])
    routes = auto_routes_for(mod, skip_nets={"vdd", "vss"})
    return SketchSpec(
        module_name="pi4_diff_rec",
        places=(
            # Input AC coupling caps
            PlaceSpec(ref="Xcp1", at=(100, 310), orient="R270"),
            PlaceSpec(ref="Xcn1", at=(100, 410), orient="R270"),
            # Stage 1 self-bias resistors
            PlaceSpec(ref="Xrp1", at=(180, 230), orient="R0"),
            PlaceSpec(ref="Xrn1", at=(460, 230), orient="R0"),
            # Stage 1 PMOS loads & cross-coupled pair
            PlaceSpec(ref="Xmp1p", at=(210, 110), orient="R0"),
            PlaceSpec(ref="Xmc1p", at=(280, 110), orient="MY"),
            PlaceSpec(ref="Xmc1n", at=(360, 110), orient="R0"),
            PlaceSpec(ref="Xmp1n", at=(430, 110), orient="MY"),
            # Stage 1 NMOS diff pair + tail
            PlaceSpec(ref="Xmn1p", at=(250, 340), orient="R0"),
            PlaceSpec(ref="Xmn1n", at=(390, 340), orient="MY"),
            PlaceSpec(ref="Xmt1", at=(320, 460), orient="R0"),
            # Stage 2 PMOS loads & cross-coupled pair
            PlaceSpec(ref="Xmp2p", at=(590, 110), orient="R0"),
            PlaceSpec(ref="Xmc2p", at=(660, 110), orient="MY"),
            PlaceSpec(ref="Xmc2n", at=(740, 110), orient="R0"),
            PlaceSpec(ref="Xmp2n", at=(810, 110), orient="MY"),
            # Stage 2 NMOS diff pair + tail
            PlaceSpec(ref="Xmn2p", at=(630, 340), orient="R0"),
            PlaceSpec(ref="Xmn2n", at=(770, 340), orient="MY"),
            PlaceSpec(ref="Xmt2", at=(700, 460), orient="R0"),
            # Output buffers & cross-coupled aligner
            PlaceSpec(ref="Xr2p", at=(960, 190), orient="R0"),
            PlaceSpec(ref="Xr2n", at=(960, 370), orient="R0"),
            PlaceSpec(ref="Xcco", at=(1140, 280), orient="R0"),
        ),
        rails=(
            RailSpec(
                net="vdd",
                role="power",
                y=10,
                x_span=(40, 1220),
                marker_x=600,
                taps=(
                    ("Xmp1p", "S"), ("Xmc1p", "S"), ("Xmc1n", "S"), ("Xmp1n", "S"),
                    ("Xmp2p", "S"), ("Xmc2p", "S"), ("Xmc2n", "S"), ("Xmp2n", "S"),
                ),
            ),
            RailSpec(
                net="vss",
                role="ground",
                y=550,
                x_span=(40, 1220),
                marker_x=600,
                taps=(("Xmt1", "S"), ("Xmt2", "S")),
            ),
        ),
        markers=(
            MarkerSpec(ref="Xmp1p", pin="G", net="vss", role="ground", direction="left", length=10),
            MarkerSpec(ref="Xmp1n", pin="G", net="vss", role="ground", direction="right", length=10),
            MarkerSpec(ref="Xmp2p", pin="G", net="vss", role="ground", direction="left", length=10),
            MarkerSpec(ref="Xmp2n", pin="G", net="vss", role="ground", direction="right", length=10),
            MarkerSpec(ref="Xmt1", pin="G", net="vdd", role="power", direction="left", length=10),
            MarkerSpec(ref="Xmt2", pin="G", net="vdd", role="power", direction="left", length=10),
            MarkerSpec(ref="Xr2p", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xr2p", pin="vss", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xr2n", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xr2n", pin="vss", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xcco", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xcco", pin="vss", net="vss", role="ground", direction="down", length=10),
        ),
        stubs=(
            StubSpec(ref="Xcp1", pin="N", net="mixp", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xcn1", pin="N", net="mixn", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xr2p", pin="y", net="op", direction="right", length=30, show_port_circle=True),
            StubSpec(ref="Xr2n", pin="y", net="on", direction="right", length=30, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


def build_pi4_slice_r() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["pi4_slice_r"])
    taps_by_net = collect_net_taps(mod)
    bus_x = {"ca": 260, "cb": 290, "f": 320, "fb": 350}
    routes = []
    for n, taps in sorted(taps_by_net.items()):
        if n in {"vdd", "vss"} or len(taps) < 2:
            continue
        if n in bus_x:
            routes.append(RouteSpec(net=n, kind="trunk", axis="v", coord=bus_x[n], taps=tuple(taps)))
        else:
            routes.append(RouteSpec(net=n, kind="auto_net", taps=tuple(taps), pad_grids=10, max_bends=8))
    return SketchSpec(
        module_name="pi4_slice_r",
        places=(
            # 2x2 matrix of transmission gates mirrored (pins on right facing drivers)
            PlaceSpec(ref="Xsa", at=(180, 160), orient="MY"),
            PlaceSpec(ref="Xsb", at=(180, 320), orient="MY"),
            PlaceSpec(ref="Xda", at=(180, 480), orient="MY"),
            PlaceSpec(ref="Xdb", at=(180, 640), orient="MY"),
            # Right-center: active inverter (top) & dummy load MOS (bottom)
            PlaceSpec(ref="Xinv_p", at=(540, 160), orient="R0"),
            PlaceSpec(ref="Xinv_n", at=(540, 300), orient="R0"),
            PlaceSpec(ref="Xdp", at=(540, 480), orient="R0"),
            PlaceSpec(ref="Xdn", at=(540, 620), orient="R0"),
            # Right: output weighting resistor
            PlaceSpec(ref="Xres", at=(700, 230), orient="R90"),
        ),
        rails=(
            RailSpec(
                net="vdd",
                role="power",
                y=20,
                x_span=(40, 840),
                marker_x=400,
                taps=(("Xinv_p", "S"),),
            ),
            RailSpec(
                net="vss",
                role="ground",
                y=710,
                x_span=(40, 840),
                marker_x=400,
                taps=(("Xdn", "S"),),
            ),
        ),
        markers=(
            MarkerSpec(ref="Xinv_n", pin="S", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xdp", pin="S", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xdp", pin="D", net="vdd", role="power", direction="right", length=10),
            MarkerSpec(ref="Xdn", pin="D", net="vss", role="ground", direction="right", length=10),
            MarkerSpec(ref="Xsa", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xsa", pin="vss", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xsb", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xsb", pin="vss", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xda", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xda", pin="vss", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xdb", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xdb", pin="vss", net="vss", role="ground", direction="down", length=10),
        ),
        stubs=(
            StubSpec(ref="Xsa", pin="a", net="ca", direction="right", length=10, show_port_circle=True),
            StubSpec(ref="Xsb", pin="a", net="cb", direction="right", length=10, show_port_circle=True),
            StubSpec(ref="Xsa", pin="enb", net="f", direction="right", length=10, show_port_circle=True),
            StubSpec(ref="Xsa", pin="en", net="fb", direction="right", length=10, show_port_circle=True),
            StubSpec(ref="Xres", pin="N", net="mix", direction="right", length=40, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


def build_serdes_ldo_hv18_core_v2() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["serdes_ldo_hv18_core_v2"])
    # 'va' is the internal pre-regulated power rail for the error amplifier & bias mirror
    routes = auto_routes_for(mod, skip_nets={"vin", "vss", "va"})
    return SketchSpec(
        module_name="serdes_ldo_hv18_core_v2",
        places=(
            # Zone 1: Pre-regulator (vin -> va)
            PlaceSpec(ref="Xrpre_off", at=(100, 120), orient="R0"),
            PlaceSpec(ref="Xrpre", at=(210, 340), orient="R0"),
            PlaceSpec(ref="Xcpre", at=(100, 260), orient="R0"),
            PlaceSpec(ref="Xpre_p", at=(340, 110), orient="R0"),
            PlaceSpec(ref="Xpre_d", at=(340, 260), orient="R0"),
            PlaceSpec(ref="Xpre_sink", at=(340, 440), orient="R0"),
            PlaceSpec(ref="Xcva", at=(430, 440), orient="R0"),
            # Zone 2: Bias mirror & shutdown
            PlaceSpec(ref="Xboff", at=(500, 440), orient="R0"),
            PlaceSpec(ref="Xnb", at=(590, 460), orient="R0"),
            PlaceSpec(ref="Xnr", at=(680, 440), orient="R0"),
            PlaceSpec(ref="Xcbp", at=(560, 280), orient="R0"),
            PlaceSpec(ref="Xpd", at=(680, 180), orient="R0"),
            # Zone 3: Error amplifier (diff pair + active mirror + 2nd stage + Miller comp)
            PlaceSpec(ref="Xpt", at=(880, 150), orient="R0"),
            PlaceSpec(ref="Xpl_dum", at=(760, 290), orient="R0"),
            PlaceSpec(ref="Xpl", at=(840, 290), orient="R0"),
            PlaceSpec(ref="Xpr", at=(960, 290), orient="MY"),
            PlaceSpec(ref="Xnl_dum", at=(760, 440), orient="R0"),
            PlaceSpec(ref="Xnl", at=(840, 440), orient="R0"),
            PlaceSpec(ref="Xnm", at=(960, 440), orient="MY"),
            PlaceSpec(ref="Xrzero", at=(1060, 350), orient="R90"),
            PlaceSpec(ref="Xccomp", at=(1180, 350), orient="R0"),
            PlaceSpec(ref="Xp2", at=(1300, 180), orient="R0"),
            PlaceSpec(ref="Xn2", at=(1300, 440), orient="R0"),
            PlaceSpec(ref="Xoff", at=(1400, 440), orient="R0"),
            PlaceSpec(ref="Xcghf", at=(1500, 440), orient="R0"),
            # Zone 4: Cascode pass stage (vin -> mid -> out)
            PlaceSpec(ref="Xrcas", at=(1600, 120), orient="R0"),
            PlaceSpec(ref="Xccas", at=(1680, 300), orient="R0"),
            PlaceSpec(ref="Xcas", at=(1820, 160), orient="R0"),
            PlaceSpec(ref="Xpass", at=(1820, 320), orient="R0"),
        ),
        rails=(
            RailSpec(
                net="vin",
                role="power",
                y=10,
                x_span=(40, 1880),
                marker_x=940,
                taps=(("Xpre_p", "S"), ("Xcas", "D")),
            ),
            RailSpec(
                net="va",
                role="power",
                y=60,
                x_span=(280, 1340),
                marker_x=800,
                taps=(("Xpd", "S"), ("Xpt", "S"), ("Xp2", "S")),
            ),
            RailSpec(
                net="vss",
                role="ground",
                y=550,
                x_span=(40, 1880),
                marker_x=940,
                taps=(
                    ("Xpre_sink", "S"), ("Xboff", "S"), ("Xnb", "S"), ("Xnr", "S"),
                    ("Xnl_dum", "S"), ("Xnl", "S"), ("Xnm", "S"),
                    ("Xn2", "S"), ("Xoff", "S"),
                ),
            ),
        ),
        markers=(
            MarkerSpec(ref="Xpre_p", pin="D", net="va", role="power", direction="right", length=10),
            MarkerSpec(ref="Xpre_d", pin="S", net="va", role="power", direction="up", length=10),
            MarkerSpec(ref="Xcva", pin="a", net="va", role="power", direction="up", length=10),
            MarkerSpec(ref="Xcbp", pin="b", net="va", role="power", direction="up", length=10),
            MarkerSpec(ref="Xpl_dum", pin="D", net="va", role="power", direction="left", length=10),
            MarkerSpec(ref="Xpl_dum", pin="G", net="va", role="power", direction="left", length=10),
            MarkerSpec(ref="Xrpre_off", pin="a", net="vin", role="power", direction="up", length=10),
            MarkerSpec(ref="Xcpre", pin="b", net="vin", role="power", direction="right", length=10),
            MarkerSpec(ref="Xrcas", pin="a", net="vin", role="power", direction="up", length=10),
            MarkerSpec(ref="Xrpre_off", pin="sub", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xrpre", pin="sub", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xrcas", pin="sub", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xcva", pin="b", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xcghf", pin="b", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xccas", pin="b", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xnl_dum", pin="D", net="vss", role="ground", direction="right", length=10),
            MarkerSpec(ref="Xnl_dum", pin="G", net="vss", role="ground", direction="left", length=10),
        ),
        stubs=(
            StubSpec(ref="Xrpre_off", pin="a", net="vin", direction="left", length=30, show_port_circle=True),
            StubSpec(ref="Xnb", pin="G", net="ibias", direction="left", length=30, show_port_circle=True),
            StubSpec(ref="Xpl", pin="G", net="fb", direction="left", length=30, show_port_circle=True),
            StubSpec(ref="Xpr", pin="G", net="ref", direction="right", length=30, show_port_circle=True),
            StubSpec(ref="Xoff", pin="G", net="off", direction="left", length=30, show_port_circle=True),
            StubSpec(ref="Xpass", pin="S", net="out", direction="right", length=40, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


BUILDERS = [
    ("pi4_diff_rec", build_pi4_diff_rec),
    ("pi4_slice_r", build_pi4_slice_r),
    ("serdes_ldo_hv18_core_v2", build_serdes_ldo_hv18_core_v2),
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
        make_contact_sheet(pairs, INTERMEDIATE / "review_wave1d.png")
    print(f"\nWave 1D summary: {len(pairs)}/{len(BUILDERS)} built, failed={failed}")
    raise SystemExit(1 if failed else 0)
