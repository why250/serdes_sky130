"""Build Wave 1B: 5 GHz LC-VCO & Divider-by-A/B (6 core sheets)."""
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
    load_core_module,
    make_contact_sheet,
    materialize_analog_canvas_from_lock,
    materialize_cktir_flow,
)


def _routes(mod, skip: set[str] | None = None, pad_grids: int = 8, max_bends: int = 6) -> list[RouteSpec]:
    skip_set = skip if skip is not None else {"vdd", "vss"}
    return [
        RouteSpec(net=n, kind="auto_net", taps=tuple(taps), pad_grids=pad_grids, max_bends=max_bends)
        for n, taps in sorted(collect_net_taps(mod).items())
        if n not in skip_set and len(taps) >= 2
    ]


def build_vco5g_lc_core_oct_pdk() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["vco5g_lc_core_oct_pdk"])
    routes = _routes(mod)
    return SketchSpec(
        module_name="vco5g_lc_core_oct_pdk",
        places=(
            # Left: decoupling cap + tail bias mirror + RC filter
            PlaceSpec(ref="Xctail", at=(60, 260), orient="R0"),
            PlaceSpec(ref="Xrbias", at=(160, 140), orient="R0"),
            PlaceSpec(ref="Xnbias", at=(160, 420), orient="R0"),
            PlaceSpec(ref="Xrf_t", at=(260, 340), orient="R90"),
            PlaceSpec(ref="Xcf_t", at=(330, 440), orient="R0"),
            # Center: complementary cross-coupled LC tank
            PlaceSpec(ref="Xmp1", at=(450, 120), orient="MY"),
            PlaceSpec(ref="Xmp2", at=(630, 120), orient="R0"),
            PlaceSpec(ref="Xind", at=(540, 220), orient="R0"),
            PlaceSpec(ref="Xvarp", at=(720, 220), orient="R0"),
            PlaceSpec(ref="Xvarn", at=(720, 360), orient="R180"),
            PlaceSpec(ref="Xmn1", at=(450, 420), orient="MY"),
            PlaceSpec(ref="Xmn2", at=(630, 420), orient="R0"),
            PlaceSpec(ref="Xtail", at=(540, 520), orient="R0"),
            # Right: 4-bit switched-capacitor tuning bank
            PlaceSpec(ref="Xbank", at=(900, 280), orient="R0"),
        ),
        rails=(
            RailSpec(
                net="vdd",
                role="power",
                y=10,
                x_span=(40, 960),
                marker_x=460,
                taps=(("Xctail", "P"), ("Xrbias", "P"), ("Xmp1", "S"), ("Xmp2", "S")),
            ),
            RailSpec(
                net="vss",
                role="ground",
                y=600,
                x_span=(40, 960),
                marker_x=460,
                taps=(("Xctail", "N"), ("Xnbias", "S"), ("Xcf_t", "N"), ("Xtail", "S")),
            ),
        ),
        markers=(
            MarkerSpec(ref="Xind", pin="sub", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xbank", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xbank", pin="vss", net="vss", role="ground", direction="down", length=10),
        ),
        stubs=(
            StubSpec(ref="Xvarp", pin="N", net="vctrl", direction="right", length=20, show_port_circle=True),
            StubSpec(ref="Xmp1", pin="D", net="vp", direction="left", length=30, show_port_circle=True),
            StubSpec(ref="Xmp2", pin="D", net="vn", direction="right", length=30, show_port_circle=True),
            StubSpec(ref="Xbank", pin="b0", net="b0", direction="left", length=20, show_port_circle=True),
            StubSpec(ref="Xbank", pin="b1", net="b1", direction="left", length=20, show_port_circle=True),
            StubSpec(ref="Xbank", pin="b2", net="b2", direction="left", length=20, show_port_circle=True),
            StubSpec(ref="Xbank", pin="b3", net="b3", direction="left", length=20, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


def build_vco5g_oct_div2_quad() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["vco5g_oct_div2_quad"])
    routes = _routes(mod, skip={"vdd", "vss", "qp", "qn"}, pad_grids=12, max_bends=8)
    # Clean textbook top/bottom quadrature feedback loops (Xs.qp -> Xm.dn, Xs.qn -> Xm.dp)
    routes.append(RouteSpec(net="qp", kind="ortho", a=("Xs", "qp"), b=("Xm", "dn"), via=((950, 300), (950, 90), (490, 90), (490, 190))))
    routes.append(RouteSpec(net="qn", kind="ortho", a=("Xs", "qn"), b=("Xm", "dp"), via=((960, 320), (960, 480), (470, 480), (470, 170))))
    return SketchSpec(
        module_name="vco5g_oct_div2_quad",
        places=(
            # Left: AC-coupled clock input & common-mode bias ladder (staggered so ckp/ckn never cross)
            PlaceSpec(ref="Xacp", at=(90, 160), orient="R90"),
            PlaceSpec(ref="Xacn", at=(90, 400), orient="R90"),
            PlaceSpec(ref="Xrc_hi", at=(160, 90), orient="R0"),
            PlaceSpec(ref="Xrc_lo", at=(160, 470), orient="R0"),
            PlaceSpec(ref="Xrc_p", at=(240, 260), orient="R180"),
            PlaceSpec(ref="Xrc_n", at=(240, 390), orient="R0"),
            # Bias current reference
            PlaceSpec(ref="Xrb1", at=(350, 110), orient="R0"),
            PlaceSpec(ref="Xnb1", at=(350, 460), orient="R0"),
            # Center-Right: Master-Slave CML quadrature divide-by-2 loop
            PlaceSpec(ref="Xm", at=(560, 210), orient="R0"),
            PlaceSpec(ref="Xs", at=(860, 330), orient="R0"),
        ),
        rails=(
            RailSpec(
                net="vdd",
                role="power",
                y=10,
                x_span=(40, 980),
                marker_x=470,
                taps=(("Xrc_hi", "P"), ("Xrb1", "P")),
            ),
            RailSpec(
                net="vss",
                role="ground",
                y=580,
                x_span=(40, 980),
                marker_x=470,
                taps=(("Xrc_lo", "N"), ("Xnb1", "S")),
            ),
        ),
        markers=(
            MarkerSpec(ref="Xm", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xm", pin="vss", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xs", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xs", pin="vss", net="vss", role="ground", direction="down", length=10),
        ),
        stubs=(
            StubSpec(ref="Xacp", pin="P", net="clkp", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xacn", pin="P", net="clkn", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xm", pin="qp", net="ip", direction="right", length=30, show_port_circle=True),
            StubSpec(ref="Xm", pin="qn", net="in", direction="right", length=30, show_port_circle=True),
            StubSpec(ref="Xs", pin="qp", net="qp", direction="right", length=30, show_port_circle=True),
            StubSpec(ref="Xs", pin="qn", net="qn", direction="right", length=30, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


def build_vco5g_oct_cml_latch_5g() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["vco5g_oct_cml_latch_5g"])
    routes = _routes(mod)
    return SketchSpec(
        module_name="vco5g_oct_cml_latch_5g",
        places=(
            # Top differential load resistors (parallel pairs)
            PlaceSpec(ref="Xrp1", at=(160, 110), orient="R0"),
            PlaceSpec(ref="Xrp2", at=(240, 110), orient="R0"),
            PlaceSpec(ref="Xrn1", at=(480, 110), orient="R0"),
            PlaceSpec(ref="Xrn2", at=(560, 110), orient="R0"),
            # Middle: Tracking differential pair (left) + Cross-coupled holding pair (right)
            PlaceSpec(ref="Xdp", at=(180, 260), orient="R0"),
            PlaceSpec(ref="Xdn", at=(300, 260), orient="MY"),
            PlaceSpec(ref="Xhp", at=(420, 260), orient="R0"),
            PlaceSpec(ref="Xhn", at=(540, 260), orient="MY"),
            # Clock steering differential pair
            PlaceSpec(ref="Xckp", at=(240, 390), orient="R0"),
            PlaceSpec(ref="Xckn", at=(480, 390), orient="MY"),
            # Tail current source
            PlaceSpec(ref="Xtail", at=(360, 500), orient="R0"),
        ),
        rails=(
            RailSpec(
                net="vdd",
                role="power",
                y=10,
                x_span=(80, 640),
                marker_x=360,
                taps=(("Xrp1", "P"), ("Xrp2", "P"), ("Xrn1", "P"), ("Xrn2", "P")),
            ),
            RailSpec(
                net="vss",
                role="ground",
                y=580,
                x_span=(80, 640),
                marker_x=360,
                taps=(("Xtail", "S"),),
            ),
        ),
        stubs=(
            StubSpec(ref="Xdp", pin="G", net="dp", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xdn", pin="G", net="dn", direction="right", length=20, show_port_circle=True),
            StubSpec(ref="Xckp", pin="G", net="ckp", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xckn", pin="G", net="ckn", direction="right", length=40, show_port_circle=True),
            StubSpec(ref="Xtail", pin="G", net="vbias", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xrp1", pin="N", net="qp", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xrn2", pin="N", net="qn", direction="right", length=40, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


def build_vco5g_oct_bank_unit() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["vco5g_oct_bank_unit"])
    routes = _routes(mod)
    return SketchSpec(
        module_name="vco5g_oct_bank_unit",
        places=(
            # Symmetric differential switched-capacitor unit
            PlaceSpec(ref="Xcap_p", at=(100, 240), orient="R90"),
            PlaceSpec(ref="Xcap_n", at=(580, 240), orient="R270"),
            PlaceSpec(ref="Xoff_p", at=(230, 120), orient="R0"),
            PlaceSpec(ref="Xoff_n", at=(450, 120), orient="MY"),
            PlaceSpec(ref="Xsw", at=(340, 240), orient="R90"),
            PlaceSpec(ref="Cbpp", at=(170, 360), orient="R0"),
            PlaceSpec(ref="Xon_p", at=(250, 360), orient="R0"),
            PlaceSpec(ref="Xon_n", at=(430, 360), orient="MY"),
            PlaceSpec(ref="Cbpn", at=(510, 360), orient="R0"),
        ),
        rails=(
            RailSpec(
                net="vdd",
                role="power",
                y=10,
                x_span=(40, 640),
                marker_x=340,
                taps=(("Xoff_p", "S"), ("Xoff_n", "S")),
            ),
            RailSpec(
                net="vss",
                role="ground",
                y=450,
                x_span=(40, 640),
                marker_x=340,
                taps=(("Cbpp", "N"), ("Xon_p", "S"), ("Xon_n", "S"), ("Cbpn", "N")),
            ),
        ),
        stubs=(
            StubSpec(ref="Xcap_p", pin="P", net="vp", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xcap_n", pin="P", net="vn", direction="right", length=40, show_port_circle=True),
            StubSpec(ref="Xsw", pin="G", net="en", direction="down", length=30, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


def build_divab2_diff_latch() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["divab2_diff_latch"])
    routes = _routes(mod, skip={"vdd", "vss", "ck", "ckb"})
    routes.append(RouteSpec(net="ck", kind="trunk", axis="v", coord=210, taps=(("Xtgp_n", "G"), ("Xtgn_n", "G"))))
    routes.append(RouteSpec(net="ckb", kind="trunk", axis="v", coord=240, taps=(("Xtgp_p", "G"), ("Xtgn_p", "G"))))
    return SketchSpec(
        module_name="divab2_diff_latch",
        places=(
            # Left: Differential CMOS transmission gates (dp_in -> int_p, dn_in -> int_n)
            PlaceSpec(ref="Xtgp_p", at=(140, 120), orient="R270"),
            PlaceSpec(ref="Xtgp_n", at=(140, 220), orient="R270"),
            PlaceSpec(ref="Xtgn_p", at=(140, 360), orient="R270"),
            PlaceSpec(ref="Xtgn_n", at=(140, 460), orient="R270"),
            # Center: Cross-coupled CMOS keeper + async reset
            PlaceSpec(ref="Xrp", at=(300, 420), orient="R0"),
            PlaceSpec(ref="Xkp1", at=(390, 130), orient="R0"),
            PlaceSpec(ref="Xkn1", at=(390, 420), orient="R0"),
            PlaceSpec(ref="Xkp2", at=(510, 130), orient="MY"),
            PlaceSpec(ref="Xkn2", at=(510, 420), orient="MY"),
            PlaceSpec(ref="Xrn", at=(600, 130), orient="MY"),
            # Right: Output inverters + cross-coupled aligner
            PlaceSpec(ref="Xop", at=(760, 180), orient="R0"),
            PlaceSpec(ref="Xon", at=(760, 380), orient="R0"),
            PlaceSpec(ref="Xcc", at=(940, 280), orient="R0"),
        ),
        rails=(
            RailSpec(
                net="vdd",
                role="power",
                y=10,
                x_span=(40, 1020),
                marker_x=520,
                taps=(("Xkp1", "S"), ("Xkp2", "S"), ("Xrn", "S")),
            ),
            RailSpec(
                net="vss",
                role="ground",
                y=530,
                x_span=(40, 1020),
                marker_x=520,
                taps=(("Xrp", "S"), ("Xkn1", "S"), ("Xkn2", "S")),
            ),
        ),
        markers=(
            MarkerSpec(ref="Xop", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xop", pin="vss", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xon", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xon", pin="vss", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xcc", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xcc", pin="vss", net="vss", role="ground", direction="down", length=10),
        ),
        stubs=(
            StubSpec(ref="Xtgp_p", pin="D", net="dp_in", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xtgn_p", pin="D", net="dn_in", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xtgn_n", pin="G", net="ck", direction="up", length=20, show_port_circle=True),
            StubSpec(ref="Xtgp_p", pin="G", net="ckb", direction="up", length=20, show_port_circle=True),
            StubSpec(ref="Xrp", pin="G", net="rst", direction="left", length=30, show_port_circle=True),
            StubSpec(ref="Xrn", pin="G", net="rst_n", direction="right", length=30, show_port_circle=True),
            StubSpec(ref="Xop", pin="y", net="qp", direction="right", length=30, show_port_circle=True),
            StubSpec(ref="Xon", pin="y", net="qn", direction="right", length=30, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


def build_divab2_saff_dff() -> SketchSpec:
    _, mod = load_core_module(SHEET_BY_MODULE["divab2_saff_dff"])
    routes = _routes(mod)
    return SketchSpec(
        module_name="divab2_saff_dff",
        places=(
            # Left half: StrongARM sense-amplifier front-end
            PlaceSpec(ref="Xprep", at=(100, 120), orient="R0"),
            PlaceSpec(ref="Xlpp", at=(210, 150), orient="MY"),
            PlaceSpec(ref="Xeq", at=(300, 80), orient="R90"),
            PlaceSpec(ref="Xlpn", at=(390, 150), orient="R0"),
            PlaceSpec(ref="Xpren", at=(500, 120), orient="MY"),
            PlaceSpec(ref="Xpmp", at=(120, 290), orient="R0"),
            PlaceSpec(ref="Xlnp", at=(230, 270), orient="MY"),
            PlaceSpec(ref="Xlnn", at=(370, 270), orient="R0"),
            PlaceSpec(ref="Xpmn", at=(480, 290), orient="MY"),
            PlaceSpec(ref="Xdp", at=(230, 410), orient="R0"),
            PlaceSpec(ref="Xdn", at=(370, 410), orient="MY"),
            PlaceSpec(ref="Xtail", at=(300, 520), orient="R0"),
            # Middle: Slave inverters (sp -> sb, sn -> rb)
            PlaceSpec(ref="Xinvs", at=(640, 240), orient="R0"),
            PlaceSpec(ref="Xinvr", at=(640, 380), orient="R0"),
            # Right half: Symmetric SR slave latch + reset
            PlaceSpec(ref="Xpp_s", at=(820, 120), orient="R0"),
            PlaceSpec(ref="Xkp_p", at=(920, 120), orient="MY"),
            PlaceSpec(ref="Xkn_p", at=(1040, 120), orient="R0"),
            PlaceSpec(ref="Xpn_s", at=(1140, 120), orient="MY"),
            PlaceSpec(ref="Xrstn", at=(1230, 120), orient="MY"),
            PlaceSpec(ref="Xrstp", at=(750, 440), orient="R0"),
            PlaceSpec(ref="Xdp_d", at=(830, 440), orient="R0"),
            PlaceSpec(ref="Xkp_n", at=(920, 440), orient="MY"),
            PlaceSpec(ref="Xkn_n", at=(1040, 440), orient="R0"),
            PlaceSpec(ref="Xdn_d", at=(1140, 440), orient="MY"),
        ),
        rails=(
            RailSpec(
                net="vdd",
                role="power",
                y=10,
                x_span=(40, 1290),
                marker_x=660,
                taps=(
                    ("Xprep", "S"), ("Xlpp", "S"), ("Xlpn", "S"), ("Xpren", "S"),
                    ("Xpp_s", "S"), ("Xkp_p", "S"), ("Xkn_p", "S"), ("Xpn_s", "S"), ("Xrstn", "S"),
                ),
            ),
            RailSpec(
                net="vss",
                role="ground",
                y=600,
                x_span=(40, 1290),
                marker_x=660,
                taps=(
                    ("Xtail", "S"),
                    ("Xrstp", "S"), ("Xdp_d", "S"), ("Xkp_n", "S"), ("Xkn_n", "S"), ("Xdn_d", "S"),
                ),
            ),
        ),
        markers=(
            MarkerSpec(ref="Xpmp", pin="S", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xpmn", pin="S", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xinvs", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xinvs", pin="vss", net="vss", role="ground", direction="down", length=10),
            MarkerSpec(ref="Xinvr", pin="vdd", net="vdd", role="power", direction="up", length=10),
            MarkerSpec(ref="Xinvr", pin="vss", net="vss", role="ground", direction="down", length=10),
        ),
        stubs=(
            StubSpec(ref="Xdp", pin="G", net="dp", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xdn", pin="G", net="dn", direction="right", length=40, show_port_circle=True),
            StubSpec(ref="Xtail", pin="G", net="ck", direction="left", length=40, show_port_circle=True),
            StubSpec(ref="Xrstp", pin="G", net="rst", direction="left", length=30, show_port_circle=True),
            StubSpec(ref="Xrstn", pin="G", net="rst_n", direction="right", length=30, show_port_circle=True),
            StubSpec(ref="Xpp_s", pin="D", net="qp", direction="left", length=20, show_port_circle=True),
            StubSpec(ref="Xpn_s", pin="D", net="qn", direction="right", length=20, show_port_circle=True),
        ),
        routes=tuple(routes),
    )


BUILDERS = [
    ("vco5g_lc_core_oct_pdk", build_vco5g_lc_core_oct_pdk),
    ("vco5g_oct_div2_quad", build_vco5g_oct_div2_quad),
    ("vco5g_oct_cml_latch_5g", build_vco5g_oct_cml_latch_5g),
    ("vco5g_oct_bank_unit", build_vco5g_oct_bank_unit),
    ("divab2_diff_latch", build_divab2_diff_latch),
    ("divab2_saff_dff", build_divab2_saff_dff),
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
        make_contact_sheet(pairs, INTERMEDIATE / "review_wave1b.png")
    print(f"\nWave 1B summary: {len(pairs)}/{len(BUILDERS)} built, failed={failed}")
    raise SystemExit(1 if failed else 0)
