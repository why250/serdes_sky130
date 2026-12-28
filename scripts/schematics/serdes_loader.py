#!/usr/bin/env python3
"""Load and inline single-device wrappers for the 19 serdes_sky130 Milestone 1 core modules."""
from __future__ import annotations

import tempfile
from dataclasses import dataclass, replace
from pathlib import Path

from cktir.import_spice import import_spice_file
from cktir.model import Design, Device, Instance, Module
from cktir.parser import load_design

SERDES_ROOT = Path(__file__).resolve().parents[2]

COMMON_LIBS: tuple[str, ...] = (
    "analog/common/devices/spice/sky130_primitives.spice",
    "analog/common/devices/spice/sky130_pfet_lvt.spice",
    "analog/common/devices/spice/cmos_logic.spice",
    "analog/common/devices/spice/cmos_dff_reset.spice",
)


@dataclass(frozen=True)
class CoreSheetSpec:
    track: str
    block: str
    module: str
    spice_source: str
    extra_libs: tuple[str, ...] = ()


CORE_SHEETS: tuple[CoreSheetSpec, ...] = (
    # Track A
    CoreSheetSpec("A", "ctle_5g", "serdes_rx_ctle_shunt_5g_pdk", "analog/rx/cmos_rx/spice/rx_ctle_shunt_5g_pdk.spice"),
    CoreSheetSpec("A", "ctle_5g", "rx_ctle_ind_6n5_pdk", "analog/rx/cmos_rx/spice/rx_ctle_shunt_5g_pdk.spice"),
    CoreSheetSpec("A", "slicer_5g", "serdes_rx_sa_comp_5g", "analog/rx/cmos_rx/spice/rx_dt_sampler_5g.spice"),
    CoreSheetSpec("A", "slicer_5g", "serdes_rx_sr_latch_5g", "analog/rx/cmos_rx/spice/rx_dt_sampler_5g.spice"),
    CoreSheetSpec("A", "tcoil_5g", "hs_tcoil_m5m4_em", "analog/io/hs_5g/spice/hs_tcoil_m5m4_em.spice"),
    CoreSheetSpec("A", "hs_esd_5g", "hbm_source_2kv", "analog/io/hs_5g/spice/hs_io_esd_5g.spice"),
    # Track B
    CoreSheetSpec("B", "lc_vco_5g", "vco5g_lc_core_oct_pdk", "analog/pll/vco_5g/spice/lc_5g_div2_oct_pdk.spice"),
    CoreSheetSpec("B", "lc_vco_5g", "vco5g_oct_div2_quad", "analog/pll/vco_5g/spice/lc_5g_div2_oct_pdk.spice"),
    CoreSheetSpec("B", "lc_vco_5g", "vco5g_oct_cml_latch_5g", "analog/pll/vco_5g/spice/lc_5g_div2_oct_pdk.spice"),
    CoreSheetSpec("B", "lc_vco_5g", "vco5g_oct_bank_unit", "analog/pll/vco_5g/spice/lc_5g_div2_oct_pdk.spice"),
    CoreSheetSpec("B", "div_ab_5g", "divab2_diff_latch", "analog/pll/divider/spice/pll_div_ab_5g_v2.spice"),
    CoreSheetSpec("B", "div_ab_5g", "divab2_saff_dff", "analog/pll/divider/spice/pll_div_ab_5g_v2.spice"),
    # Track C
    CoreSheetSpec("C", "lf_5g", "lf_5g_prog_pdk", "analog/pll/loop_filter/spice/passive_rc_5g_prog.spice"),
    CoreSheetSpec("C", "cp_v5", "cp_5g_prog_pdk", "analog/pll/cp/spice/charge_pump_steer_v5_prog.spice"),
    CoreSheetSpec("C", "pfd_5g", "pfd_5g_prog_pdk", "analog/pll/pfd/spice/pfd_sc_prog.spice"),
    CoreSheetSpec("C", "sspd_5g", "sspd_5g_pdk", "analog/pll/sspd/spice/sspd_5g_pdk.spice"),
    # Track D
    CoreSheetSpec("D", "pi_v4_5g", "pi4_diff_rec", "analog/rx/cmos_rx/spice/rx_pi_4ph_iq_5g_v4.spice"),
    CoreSheetSpec("D", "pi_v4_5g", "pi4_slice_r", "analog/rx/cmos_rx/spice/rx_pi_4ph_iq_5g_v4.spice"),
    CoreSheetSpec(
        "D",
        "ldo_hv18",
        "serdes_ldo_hv18_core_v2",
        "analog/ldo/spice/ldo_hv18_core_v2.spice",
        ("analog/ldo/spice/ldo_v2_passives.spice",),
    ),
)


def is_single_device_wrapper(mod: Module) -> bool:
    """True if module is a 1-device, 0-instance passthrough wrapper (e.g. serdes_nfet)."""
    if len(mod.devices) != 1 or len(mod.instances) != 0:
        return False
    dev = next(iter(mod.devices.values()))
    port_set = set(mod.ports.keys())
    return all(net in port_set for net in dev.pins.values())


def inline_single_device_wrappers(design: Design) -> Design:
    """Collapse single-device passthrough subckts into native devices."""
    wrappers = {
        name: mod
        for name, mod in design.modules.items()
        if is_single_device_wrapper(mod)
    }
    new_modules: dict[str, Module] = {}
    for name, mod in design.modules.items():
        if name in wrappers:
            continue
        new_devices: dict[str, Device] = dict(mod.devices)
        new_instances: dict[str, Instance] = {}
        for inst_name, inst in mod.instances.items():
            w = wrappers.get(inst.module_name)
            if w is None:
                new_instances[inst_name] = inst
                continue
            wdev = next(iter(w.devices.values()))
            pin_map = {
                pin_name: inst.pin_bindings[port_name]
                for pin_name, port_name in wdev.pins.items()
            }
            merged_params = dict(wdev.params)
            merged_params.update(inst.param_bindings)
            new_devices[inst.name] = Device(
                ref=inst.name,
                kind=wdev.kind,
                variant=wdev.variant,
                pins=pin_map,
                value=wdev.value,
                params=merged_params,
            )
        new_modules[name] = replace(mod, devices=new_devices, instances=new_instances)
    return replace(design, modules=new_modules)


def load_core_module(spec: CoreSheetSpec) -> tuple[Design, Module]:
    """Parse and inline a CoreSheetSpec from serdes_sky130."""
    paths = list(COMMON_LIBS) + list(spec.extra_libs) + [spec.spice_source]
    seen: set[str] = set()
    parts: list[str] = []
    for rel in paths:
        if rel in seen:
            continue
        seen.add(rel)
        parts.append((SERDES_ROOT / rel).read_text(encoding="utf-8"))
    combined = "\n".join(parts)
    with tempfile.TemporaryDirectory() as td:
        sp = Path(td) / f"{spec.module}.spice"
        sp.write_text(combined, encoding="utf-8")
        out = Path(td) / "out"
        import_spice_file(sp, out)
        ckt_path = out / f"{spec.module}.ckt.json"
        design = load_design(ckt_path)
    inlined = inline_single_device_wrappers(design)
    return inlined, inlined.modules[spec.module]


def export_clean_spice(design: Design, module_name: str) -> str:
    """Emit a clean standalone SPICE subckt (standard M/R/C/L/K/X) for analog-canvas."""
    mod = design.modules[module_name]
    lines = [
        f"* Clean inlined SPICE subckt for {module_name} (SKY130A 5 Gb/s SerDes)",
        f".subckt {module_name} " + " ".join(mod.ports.keys()),
    ]
    for d in mod.devices.values():
        kind = d.kind.lower()
        params_str = " ".join(f"{k}={v}" for k, v in d.params.items())
        if kind in ("nmos", "pmos"):
            d_net = d.pins.get("D") or d.pins.get("d")
            g_net = d.pins.get("G") or d.pins.get("g")
            s_net = d.pins.get("S") or d.pins.get("s")
            b_net = d.pins.get("B") or d.pins.get("b") or s_net
            mname = d.ref if d.ref.upper().startswith("M") else f"M{d.ref}"
            model = d.variant or ("sky130_fd_pr__nfet_01v8" if kind == "nmos" else "sky130_fd_pr__pfet_01v8")
            lines.append(f"{mname} {d_net} {g_net} {s_net} {b_net} {model} {params_str}".strip())
        elif kind == "res":
            p_net = d.pins.get("P") or list(d.pins.values())[0]
            n_net = d.pins.get("N") or list(d.pins.values())[1]
            rname = d.ref if d.ref.upper().startswith("R") else f"R{d.ref}"
            val = d.value or d.params.get("r") or d.variant or "1k"
            extra = " ".join(f"{k}={v}" for k, v in d.params.items() if k not in ("r",))
            lines.append(f"{rname} {p_net} {n_net} {val} {extra}".strip())
        elif kind == "cap":
            p_net = d.pins.get("P") or list(d.pins.values())[0]
            n_net = d.pins.get("N") or list(d.pins.values())[1]
            cname = d.ref if d.ref.upper().startswith("C") else f"C{d.ref}"
            val = d.value or d.params.get("c") or d.variant or "100f"
            extra = " ".join(f"{k}={v}" for k, v in d.params.items() if k not in ("c",))
            lines.append(f"{cname} {p_net} {n_net} {val} {extra}".strip())
        elif kind == "ind":
            p_net = d.pins.get("P") or list(d.pins.values())[0]
            n_net = d.pins.get("N") or list(d.pins.values())[1]
            lname = d.ref if d.ref.upper().startswith("L") else f"L{d.ref}"
            val = d.value or d.params.get("l") or "1n"
            lines.append(f"{lname} {p_net} {n_net} {val}".strip())
        elif kind == "mutual":
            l1 = d.params.get("l1") or d.params.get("ind1") or ""
            l2 = d.params.get("l2") or d.params.get("ind2") or ""
            kval = d.value or d.params.get("k") or "0.45"
            kname = d.ref if d.ref.upper().startswith("K") else f"K{d.ref}"
            lines.append(f"{kname} {l1} {l2} {kval}".strip())
        else:
            nets = " ".join(d.pins.values())
            lines.append(f"* {d.ref} ({d.kind}) {nets} {d.variant} {d.value or ''} {params_str}".strip())
    for inst in mod.instances.values():
        child = design.modules.get(inst.module_name)
        if child is not None:
            nets = " ".join(inst.pin_bindings[pt] for pt in child.ports.keys())
        else:
            nets = " ".join(inst.pin_bindings.values())
        params_str = " ".join(f"{k}={v}" for k, v in inst.param_bindings.items())
        xname = inst.name if inst.name.upper().startswith("X") else f"X{inst.name}"
        lines.append(f"{xname} {nets} {inst.module_name} {params_str}".strip())
    lines.append(f".ends {module_name}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    for spec in CORE_SHEETS:
        d, m = load_core_module(spec)
        print(f"[{spec.track}] {spec.block:10s} {spec.module:30s} devs={len(m.devices):3d} insts={len(m.instances):2d} ports={len(m.ports):2d}")
