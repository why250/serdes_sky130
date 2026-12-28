#!/usr/bin/env python3
"""Wave 1A (feat/schematics-wave1a-rx-io): 5 remaining Track A sheets in both cktir-flow and analog-canvas."""
from __future__ import annotations

import subprocess
import sys

from pathlib import Path as _Path; sys.path.insert(0, str(_Path(__file__).resolve().parent))
from dual_engine_lib import (
    INTERMEDIATE,
    REPO,
    SHEET_BY_MODULE,
    auto_routes_for,
    make_contact_sheet,
    materialize_analog_canvas_from_lock,
    materialize_cktir_flow,
)
from serdes_loader import load_core_module

from cktir_flow.sketch import (
    MarkerSpec,
    PlaceSpec,
    RailSpec,
    RouteSpec,
    SketchSpec,
    StubSpec,
)


def build_rx_ctle_ind_6n5_pdk() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["rx_ctle_ind_6n5_pdk"])
    routes = auto_routes_for(mod, skip_nets={"sub"})
    return SketchSpec(
        module_name="rx_ctle_ind_6n5_pdk",
        places=(
            PlaceSpec(ref="Cwa", at=(230, 80), orient="R90"),
            PlaceSpec(ref="Cwb", at=(570, 80), orient="R90"),
            PlaceSpec(ref="Rsa1", at=(140, 170), orient="R90"),
            PlaceSpec(ref="La", at=(230, 170), orient="R90"),
            PlaceSpec(ref="Rsa2", at=(320, 170), orient="R90"),
            PlaceSpec(ref="Rsb1", at=(480, 170), orient="R90"),
            PlaceSpec(ref="Lb", at=(570, 170), orient="R90"),
            PlaceSpec(ref="Rsb2", at=(660, 170), orient="R90"),
            PlaceSpec(ref="Csa", at=(80, 260), orient="R0"),
            PlaceSpec(ref="Rsub_a", at=(80, 340), orient="R0"),
            PlaceSpec(ref="Cs_ct", at=(400, 260), orient="R0"),
            PlaceSpec(ref="Rsub_ct", at=(400, 340), orient="R0"),
            PlaceSpec(ref="Csb", at=(720, 280), orient="R0"),
            PlaceSpec(ref="Rsub_b", at=(720, 340), orient="R0"),
        ),
        rails=(
            RailSpec(net="sub", role="ground", y=410, x_span=(40, 760), marker_x=400, taps=(("Rsub_a", "N"), ("Rsub_ct", "N"), ("Rsub_b", "N"))),
        ),
        stubs=(
            StubSpec(ref="Rsa1", pin="P", net="pa", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Rsb2", pin="N", net="pb", direction="right", length=40, show_port_circle=True),
            StubSpec(ref="Cs_ct", pin="P", net="ct", direction="up", length=30, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


def build_hs_tcoil_m5m4_em() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["hs_tcoil_m5m4_em"])
    routes = auto_routes_for(mod, skip_nets={"sub"})
    return SketchSpec(
        module_name="hs_tcoil_m5m4_em",
        places=(
            PlaceSpec(ref="Cab_par", at=(360, 70), orient="R90"),
            PlaceSpec(ref="Cb_ext", at=(360, 130), orient="R90"),
            PlaceSpec(ref="Ra", at=(160, 210), orient="R90"),
            PlaceSpec(ref="La", at=(270, 210), orient="R90"),
            PlaceSpec(ref="Rb", at=(450, 210), orient="R90"),
            PlaceSpec(ref="Lb", at=(560, 210), orient="R90"),
            PlaceSpec(ref="Csub_p", at=(90, 300), orient="R0"),
            PlaceSpec(ref="Rsub_p", at=(90, 380), orient="R0"),
            PlaceSpec(ref="Csub_t", at=(360, 300), orient="R0"),
            PlaceSpec(ref="Rsub_t", at=(360, 380), orient="R0"),
            PlaceSpec(ref="Csub_c", at=(630, 300), orient="R0"),
            PlaceSpec(ref="Rsub_c", at=(630, 380), orient="R0"),
        ),
        rails=(
            RailSpec(net="sub", role="ground", y=450, x_span=(50, 670), marker_x=360, taps=(("Rsub_p", "N"), ("Rsub_t", "N"), ("Rsub_c", "N"))),
        ),
        stubs=(
            StubSpec(ref="Ra", pin="P", net="pad", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Lb", pin="N", net="core", direction="right", length=40, show_port_circle=True),
            StubSpec(ref="Csub_t", pin="P", net="tap", direction="up", length=30, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


def build_hbm_source_2kv() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["hbm_source_2kv"])
    routes = auto_routes_for(mod, skip_nets={"ref"})
    return SketchSpec(
        module_name="hbm_source_2kv",
        places=(
            PlaceSpec(ref="Chbm", at=(100, 180), orient="R0"),
            PlaceSpec(ref="Vctrl", at=(180, 220), orient="R0"),
            PlaceSpec(ref="Ssw", at=(250, 120), orient="R0"),
            PlaceSpec(ref="Rhbm", at=(370, 110), orient="R90"),
            PlaceSpec(ref="Lhbm", at=(480, 110), orient="R90"),
            PlaceSpec(ref="Cpar", at=(570, 180), orient="R0"),
        ),
        rails=(
            RailSpec(
                net="ref",
                role="ground",
                y=280,
                x_span=(60, 620),
                marker_x=340,
                taps=(("Chbm", "N"), ("Vctrl", "N"), ("Ssw", "CN"), ("Cpar", "N")),
            ),
        ),
        stubs=(
            StubSpec(ref="Lhbm", pin="N", net="out", direction="right", length=50, show_port_circle=True),
            StubSpec(ref="Chbm", pin="N", net="ref", direction="left", length=40, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


def build_serdes_rx_sa_comp_5g() -> SketchSpec:
    # Textbook Razavi StrongARM Latch Comparator with clean clk stubs on precharge gates (global clock net, degree=7)
    _, mod = load_core_module(SHEET_BY_MODULE["serdes_rx_sa_comp_5g"])
    routes = auto_routes_for(mod, skip_nets={"vdd", "vss", "clk"})
    return SketchSpec(
        module_name="serdes_rx_sa_comp_5g",
        places=(
            # Top output precharge & equalizer PMOS
            PlaceSpec(ref="Xpo1", at=(100, 110), orient="R0"),
            PlaceSpec(ref="Xpoeq", at=(380, 110), orient="R0"),
            PlaceSpec(ref="Xpo2", at=(660, 110), orient="MY"),
            # Cross-coupled regenerative PMOS
            PlaceSpec(ref="Xlp1s", at=(200, 220), orient="MY"),
            PlaceSpec(ref="Xlp1l", at=(280, 220), orient="R0"),
            PlaceSpec(ref="Xlp2l", at=(480, 220), orient="MY"),
            PlaceSpec(ref="Xlp2s", at=(560, 220), orient="R0"),
            # Cross-coupled regenerative NMOS
            PlaceSpec(ref="Xln1", at=(240, 350), orient="R0"),
            PlaceSpec(ref="Xln2", at=(520, 350), orient="MY"),
            # Internal fn/fp precharge & equalize PMOS
            PlaceSpec(ref="Xpf1", at=(100, 470), orient="R0"),
            PlaceSpec(ref="Xpfeq", at=(380, 470), orient="R0"),
            PlaceSpec(ref="Xpf2", at=(660, 470), orient="MY"),
            # Differential input NMOS pair
            PlaceSpec(ref="Xinp", at=(240, 590), orient="R0"),
            PlaceSpec(ref="Xinn", at=(520, 590), orient="MY"),
            # Clocked tail NMOS
            PlaceSpec(ref="Xtail", at=(380, 710), orient="R0"),
            # 6-bit offset trim DAC block on right (MY puts pins on right; place well clear of fn/fp)
            PlaceSpec(ref="Xtrim", at=(860, 590), orient="R0"),
        ),
        rails=(
            RailSpec(
                net="vdd",
                role="power",
                y=10,
                x_span=(40, 940),
                marker_x=380,
                taps=(("Xpo1", "S"), ("Xlp1s", "S"), ("Xlp1l", "S"), ("Xlp2l", "S"), ("Xlp2s", "S"), ("Xpo2", "S")),
            ),
            RailSpec(
                net="vss",
                role="ground",
                y=790,
                x_span=(40, 940),
                marker_x=380,
                taps=(("Xtail", "S"),),
            ),
        ),
        markers=(
            MarkerSpec(ref="Xpf1", pin="S", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xpf2", pin="S", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xtrim", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xtrim", pin="vss", net="vss", role="ground", direction="down", length=10),
        ),
        stubs=(
            StubSpec(ref="Xinp", pin="G", net="inp", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xinn", pin="G", net="inn", direction="right", length=40, show_port_circle=True),
            StubSpec(ref="Xtail", pin="G", net="clk", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xpo1", pin="G", net="clk", direction="left", length=20, show_port_circle=False),
            StubSpec(ref="Xpoeq", pin="G", net="clk", direction="left", length=20, show_port_circle=False),
            StubSpec(ref="Xpo2", pin="G", net="clk", direction="right", length=20, show_port_circle=False),
            StubSpec(ref="Xpf1", pin="G", net="clk", direction="left", length=20, show_port_circle=False),
            StubSpec(ref="Xpfeq", pin="G", net="clk", direction="left", length=20, show_port_circle=False),
            StubSpec(ref="Xpf2", pin="G", net="clk", direction="right", length=20, show_port_circle=False),
            StubSpec(ref="Xpo1", pin="D", net="outp_b", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xpo2", pin="D", net="outn_b", direction="right", length=40, show_port_circle=True),
            StubSpec(ref="Xtrim", pin="t5", net="t5", direction="left", length=20, show_port_circle=True),
            StubSpec(ref="Xtrim", pin="t4", net="t4", direction="left", length=20, show_port_circle=True),
            StubSpec(ref="Xtrim", pin="t3", net="t3", direction="left", length=20, show_port_circle=True),
            StubSpec(ref="Xtrim", pin="t2", net="t2", direction="left", length=20, show_port_circle=True),
            StubSpec(ref="Xtrim", pin="t1", net="t1", direction="left", length=20, show_port_circle=True),
            StubSpec(ref="Xtrim", pin="t0", net="t0", direction="left", length=20, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


def build_serdes_rx_sr_latch_5g() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["serdes_rx_sr_latch_5g"])
    routes = auto_routes_for(mod, skip_nets={"vdd", "vss"})
    return SketchSpec(
        module_name="serdes_rx_sr_latch_5g",
        places=(
            # Left input inverter (sb -> sp)
            PlaceSpec(ref="Xisop_ps", at=(80, 120), orient="MY"),
            PlaceSpec(ref="Xisop_pl", at=(160, 120), orient="R0"),
            PlaceSpec(ref="Xisop_n", at=(120, 380), orient="R0"),
            # Pull-up NMOS placed cleanly between input inverter and keeper
            PlaceSpec(ref="Xpup", at=(220, 280), orient="R0"),
            # Center-left qp keeper & pull-down
            PlaceSpec(ref="Xkp1s", at=(320, 120), orient="MY"),
            PlaceSpec(ref="Xkp1l", at=(400, 120), orient="R0"),
            PlaceSpec(ref="Xrst", at=(320, 380), orient="R0"),
            PlaceSpec(ref="Xkn1", at=(400, 380), orient="R0"),
            # Center-right qn keeper & pull-down (symmetric)
            PlaceSpec(ref="Xkp2l", at=(540, 120), orient="MY"),
            PlaceSpec(ref="Xkp2s", at=(620, 120), orient="R0"),
            PlaceSpec(ref="Xkn2", at=(540, 380), orient="MY"),
            PlaceSpec(ref="Xset", at=(620, 380), orient="MY"),
            # Pull-up NMOS symmetric on right
            PlaceSpec(ref="Xpun", at=(720, 280), orient="MY"),
            # Right input inverter (rb -> sn)
            PlaceSpec(ref="Xison_pl", at=(780, 120), orient="MY"),
            PlaceSpec(ref="Xison_ps", at=(860, 120), orient="R0"),
            PlaceSpec(ref="Xison_n", at=(820, 380), orient="MY"),
        ),
        rails=(
            RailSpec(
                net="vdd",
                role="power",
                y=10,
                x_span=(40, 900),
                marker_x=470,
                taps=(
                    ("Xisop_ps", "S"), ("Xisop_pl", "S"),
                    ("Xkp1s", "S"), ("Xkp1l", "S"),
                    ("Xkp2l", "S"), ("Xkp2s", "S"),
                    ("Xison_pl", "S"), ("Xison_ps", "S"),
                ),
            ),
            RailSpec(
                net="vss",
                role="ground",
                y=470,
                x_span=(40, 900),
                marker_x=470,
                taps=(
                    ("Xisop_n", "S"), ("Xrst", "S"), ("Xkn1", "S"),
                    ("Xkn2", "S"), ("Xset", "S"), ("Xison_n", "S"),
                ),
            ),
        ),
        markers=(
            MarkerSpec(ref="Xpup", pin="D", net="vdd", role="power", direction="right", length=10),
            MarkerSpec(ref="Xpun", pin="D", net="vdd", role="power", direction="left", length=10),
        ),
        stubs=(
            StubSpec(ref="Xisop_n", pin="G", net="sb", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xison_n", pin="G", net="rb", direction="right", length=40, show_port_circle=True),
            StubSpec(ref="Xkp1s", pin="D", net="qp", direction="left", length=30, show_port_circle=True),
            StubSpec(ref="Xkp2s", pin="D", net="qn", direction="right", length=30, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


BUILDERS = [
    ("rx_ctle_ind_6n5_pdk", build_rx_ctle_ind_6n5_pdk),
    ("hs_tcoil_m5m4_em", build_hs_tcoil_m5m4_em),
    ("hbm_source_2kv", build_hbm_source_2kv),
    ("serdes_rx_sa_comp_5g", build_serdes_rx_sa_comp_5g),
    ("serdes_rx_sr_latch_5g", build_serdes_rx_sr_latch_5g),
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
        make_contact_sheet(pairs, INTERMEDIATE / "review_wave1a.png")
    print(f"\nWave 1A summary: {len(pairs)}/{len(BUILDERS)} built, failed={failed}")
    raise SystemExit(1 if failed else 0)
