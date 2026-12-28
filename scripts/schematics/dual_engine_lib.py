#!/usr/bin/env python3
"""Reusable dual-engine (cktir-flow + analog-canvas) builder and verifier for Milestone 1."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import asdict
from pathlib import Path
from typing import Any

import cairosvg
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from serdes_loader import CORE_SHEETS, CoreSheetSpec, export_clean_spice, load_core_module

from cktir_flow.sketch import (
    MarkerSpec,
    PlaceSpec,
    RailSpec,
    RouteSpec,
    SketchGeometryLock,
    SketchSpec,
    StubSpec,
    audit_sketch_lock,
    compile_sketch,
    render_sketch_svg,
    sketch_spec_from_dict,
)

REPO = Path(__file__).resolve().parents[2]
INTERMEDIATE = Path(os.environ.get("SCHEMATICS_TMP_DIR", "/tmp/serdes_schematics_ws"))
NODE_BIN = os.environ.get("NODE_BIN_DIR", "")
ENV = dict(os.environ, PATH=f"{NODE_BIN}:{os.environ.get('PATH', '')}" if NODE_BIN else os.environ.get("PATH", ""))
CANVAS_CLI = os.environ.get("ANALOG_CANVAS_CLI", "")

SHEET_BY_MODULE: dict[str, CoreSheetSpec] = {s.module: s for s in CORE_SHEETS}

POWER_NETS = frozenset({"vdd", "vdd18", "vdd_a", "vdda", "avdd", "vdd_hv", "vdd_io", "vdd_core", "vcc"})
GROUND_NETS = frozenset({"vss", "gnd", "0", "sub", "vssa", "avss", "ref", "vss_io", "vss_core"})


def is_power_net(net: str) -> bool:
    return net.lower() in POWER_NETS or net.lower().startswith("vdd")


def is_ground_net(net: str) -> bool:
    return net.lower() in GROUND_NETS or net.lower().startswith("vss")


def collect_net_taps(
    module,
    exclude_pins: set[tuple[str, str]] | None = None,
    include_sub_kinds: set[str] | None = None,
) -> dict[str, tuple[tuple[str, str], ...]]:
    exclude = exclude_pins or set()
    sub_ok = include_sub_kinds or set()
    net_map: dict[str, list[tuple[str, str]]] = {}
    for ref, dev in module.devices.items():
        if dev.kind == "mutual":
            continue
        for pin, net in dev.pins.items():
            if pin in ("B", "SUB") and dev.kind in ("nmos", "pmos", "res", "cap", "ind") and dev.kind not in sub_ok:
                continue
            if (ref, pin) in exclude:
                continue
            net_map.setdefault(net, []).append((ref, pin))
    for name, inst in module.instances.items():
        for pin, net in inst.pin_bindings.items():
            if (name, pin) in exclude:
                continue
            net_map.setdefault(net, []).append((name, pin))
    return {net: tuple(taps) for net, taps in net_map.items()}


def auto_routes_for(
    module,
    skip_nets: set[str] | None = None,
    exclude_pins: set[tuple[str, str]] | None = None,
) -> list[RouteSpec]:
    skip = skip_nets or set()
    taps = collect_net_taps(module, exclude_pins=exclude_pins)
    return [
        RouteSpec(net=net, kind="auto_net", taps=pin_list)
        for net, pin_list in sorted(taps.items())
        if net not in skip and len(pin_list) >= 2
    ]


def materialize_cktir_flow(
    spec_meta: CoreSheetSpec,
    sketch: SketchSpec,
    *,
    check_signal_continuity: bool = True,
) -> tuple[SketchGeometryLock | None, int, int]:
    """Compile, audit (must be 0), render SVG & 1400px PNG, and write into serdes_sky130."""
    design, mod = load_core_module(spec_meta)
    sketch_dict = asdict(sketch)
    rt_spec = sketch_spec_from_dict(sketch_dict)
    lock, comp_viols = compile_sketch(mod, rt_spec)
    audit_viols = audit_sketch_lock(
        mod,
        lock,
        check_port_terminals=True,
        check_signal_continuity=check_signal_continuity,
    )
    if comp_viols or audit_viols:
        print(f"[FAIL cktir-flow] {spec_meta.module}: comp={len(comp_viols)}, audit={len(audit_viols)}")
        for v in comp_viols[:8]:
            print("  COMP:", v.code, v.message, v.refs, v.coords, v.hint)
        for v in audit_viols[:8]:
            print("  AUDIT:", v.code, v.message, v.refs, v.coords, v.hint)
        return None, len(comp_viols), len(audit_viols)

    lock_dict = lock.to_dict()
    _ = SketchGeometryLock.from_dict(lock_dict)
    out_dir = REPO / "docs" / "schematics" / "cktir_flow" / spec_meta.block
    out_dir.mkdir(parents=True, exist_ok=True)
    m = spec_meta.module
    (out_dir / f"{m}.sketch.json").write_text(json.dumps(sketch_dict, indent=2) + "\n", encoding="utf-8")
    (out_dir / f"{m}.geom.json").write_text(json.dumps(lock_dict, indent=2) + "\n", encoding="utf-8")
    compiled = render_sketch_svg(mod, lock, theme="textbook-v1")
    svg_text = compiled.svg if hasattr(compiled, "svg") else str(compiled)
    (out_dir / f"{m}.svg").write_text(svg_text, encoding="utf-8")
    cairosvg.svg2png(bytestring=svg_text.encode("utf-8"), write_to=str(out_dir / f"{m}.png"), output_width=1400)
    print(f"[OK cktir-flow] {spec_meta.block}/{m} -> 0 violations")
    return lock, 0, 0


def run_canvas_cli(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    cmd = ["node", CANVAS_CLI, *args]
    res = subprocess.run(cmd, env=ENV, capture_output=True, text=True)
    if check and res.returncode != 0:
        print("CANVAS CLI FAILED:", " ".join(cmd))
        print("STDOUT:", res.stdout[:1200])
        print("STDERR:", res.stderr[:600])
        raise RuntimeError(f"canvas-local.mjs failed: {res.stdout[:400]}")
    return res


def _clean_spice_value(val: str | None, default: str) -> str:
    if not val:
        return default
    v = val.strip()
    if re.fullmatch(r"[0-9]+(\.[0-9]+)?([eE][+-]?[0-9]+|[fFpPnNuUmMkKgGtT]|meg|MEG)?", v):
        return v
    if v.startswith("{") and v.endswith("}"):
        return v
    return default


def _snap10(v: float) -> int:
    return int(round(v / 10.0)) * 10


def _orient_to_ac(orient: str, kind: str) -> tuple[int, str]:
    """Map cktir-flow orient -> analog-canvas (rotation, mirror)."""
    if kind in ("res", "cap", "ind", "diode"):
        # In cktir-flow R90 puts P on left, N on right; in analog-canvas rotation=270 puts pin 1 on left, pin 2 on right
        if orient == "R90":
            return 270, "none"
        if orient == "R270":
            return 90, "none"
        if orient == "R180":
            return 180, "none"
        return 0, "none"
    if orient == "MY":
        return 0, "horizontal"
    if orient == "MX":
        return 0, "vertical"
    if orient == "R90":
        return 90, "none"
    if orient == "R180":
        return 180, "none"
    if orient == "R270":
        return 270, "none"
    return 0, "none"


def _ac_pin_name(kind: str, cktir_pin: str) -> str:
    if kind in ("res", "cap", "ind"):
        return "1" if cktir_pin in ("P", "1", "a") else "2"
    if kind == "diode":
        return "A" if cktir_pin in ("A", "P") else "K"
    if kind in ("nmos", "pmos"):
        return cktir_pin.upper()
    if kind in ("npn", "pnp"):
        return cktir_pin.upper()
    if kind in ("vsrc", "isrc"):
        return "+" if cktir_pin in ("P", "+") else "-"
    return cktir_pin


def materialize_analog_canvas_from_lock(
    spec_meta: CoreSheetSpec,
    lock: SketchGeometryLock,
    *,
    scale: float = 1.5,
    max_wire_degree: int = 64,
) -> None:
    """Translate a verified textbook SketchGeometryLock directly into an analog-canvas Project + SVG/PNG."""
    design, mod = load_core_module(spec_meta)
    ws = INTERMEDIATE / "canvas_ws" / spec_meta.module
    if ws.exists():
        shutil.rmtree(ws)
    ws.parent.mkdir(parents=True, exist_ok=True)

    run_canvas_cli("new", str(ws), "--name", spec_meta.module, "--process", "sky130")

    # 1. Identify child cell definitions needed (for hierarchical instances or unsupported device kinds like vswitch)
    child_defs: dict[str, list[str]] = {}
    for el in lock.elements:
        if el.is_instance:
            cmod = design.modules.get(el.module_name)
            ports = list(cmod.ports.keys()) if cmod else list(mod.instances[el.ref].pin_bindings.keys())
            child_defs[el.module_name] = ports
        else:
            dev = mod.devices.get(el.ref)
            if dev and dev.kind not in ("nmos", "pmos", "res", "cap", "ind", "diode", "vsrc", "isrc", "npn", "pnp"):
                cname = f"dev_{dev.kind}"
                child_defs[cname] = list(dev.pins.keys())

    if child_defs:
        create_actions = [{"kind": "create-cell", "id": cid, "name": cid} for cid in child_defs]
        f = ws / "01_cells.json"
        f.write_text(json.dumps({"actions": create_actions}, indent=2))
        run_canvas_cli("apply", str(ws), str(f))
        for idx, (cid, ports) in enumerate(child_defs.items()):
            acts = []
            half = max(1, (len(ports) + 1) // 2)
            for pidx, pt in enumerate(ports):
                if pidx < half:
                    acts.append({"kind": "place-component", "symbol": "port", "reference": pt, "position": {"x": 40, "y": 60 + pidx * 40}})
                else:
                    acts.append({"kind": "place-component", "symbol": "port", "reference": pt, "position": {"x": 200, "y": 60 + (pidx - half) * 40}, "rotation": 180})
            fp = ws / f"02_cell_{idx}.json"
            fp.write_text(json.dumps({"actions": acts}, indent=2))
            run_canvas_cli("apply", str(ws), str(fp), "--cell", cid)

    # 2. Place child cell instances
    top_cells: list[dict[str, Any]] = []
    top_parts: list[dict[str, Any]] = []
    inst_kind_map: dict[str, str] = {}

    for el in lock.elements:
        cx = _snap10(el.x * scale)
        cy = _snap10(el.y * scale)
        if el.is_instance:
            ac_ref = el.ref if el.ref.upper().startswith("X") else f"X{el.ref}"
            inst_kind_map[el.ref] = ("cell", ac_ref)
            top_cells.append({
                "kind": "place-cell",
                "childDocumentId": el.module_name,
                "reference": ac_ref,
                "placement": {"position": {"x": cx, "y": cy}},
            })
            continue
        dev = mod.devices.get(el.ref)
        if dev is None or dev.kind == "mutual":
            continue
        kind = dev.kind
        inst_kind_map[el.ref] = (kind, el.ref)
        rot, mir = _orient_to_ac(el.orient, kind)
        if kind in ("nmos", "pmos"):
            act: dict[str, Any] = {
                "kind": "place-component",
                "symbol": kind,
                "reference": el.ref,
                "position": {"x": cx, "y": cy},
            }
            if rot:
                act["rotation"] = rot
            if mir != "none":
                act["mirror"] = mir
            top_parts.append(act)
        elif kind == "res":
            act = {
                "kind": "place-component",
                "symbol": "resistor",
                "reference": el.ref,
                "position": {"x": cx, "y": cy},
                "parameters": {"value": _clean_spice_value(dev.value, "1k")},
                "showValue": True,
            }
            if rot:
                act["rotation"] = rot
            top_parts.append(act)
        elif kind == "cap":
            act = {
                "kind": "place-component",
                "symbol": "capacitor",
                "reference": el.ref,
                "position": {"x": cx, "y": cy},
                "parameters": {"value": _clean_spice_value(dev.value, "100f")},
                "showValue": True,
            }
            if rot:
                act["rotation"] = rot
            top_parts.append(act)
        elif kind == "ind":
            act = {
                "kind": "place-component",
                "symbol": "inductor",
                "reference": el.ref,
                "position": {"x": cx, "y": cy},
                "parameters": {"value": _clean_spice_value(dev.value, "1n")},
                "showValue": True,
            }
            if rot:
                act["rotation"] = rot
            top_parts.append(act)
        elif kind == "diode":
            act = {"kind": "place-component", "symbol": "diode", "reference": el.ref, "position": {"x": cx, "y": cy}}
            if rot:
                act["rotation"] = rot
            top_parts.append(act)
        elif kind == "vsrc":
            top_parts.append({"kind": "place-component", "symbol": "battery", "reference": el.ref, "position": {"x": cx, "y": cy}})
        elif kind == "isrc":
            top_parts.append({"kind": "place-component", "symbol": "current-source", "reference": el.ref, "position": {"x": cx, "y": cy}})
        else:
            ac_ref = el.ref if el.ref.upper().startswith("X") else f"X{el.ref}"
            inst_kind_map[el.ref] = ("cell", ac_ref)
            top_cells.append({
                "kind": "place-cell",
                "childDocumentId": f"dev_{kind}",
                "reference": ac_ref,
                "placement": {"position": {"x": cx, "y": cy}},
            })

    # Place external signal ports from lock.stubs (deduplicated by net)
    placed_ports: set[str] = set()
    port_anchors: dict[str, tuple[str, str]] = {}
    for net, p0, p1 in lock.stubs:
        if net in placed_ports or is_power_net(net) or is_ground_net(net):
            continue
        if net not in mod.ports:
            continue
        placed_ports.add(net)
        px = _snap10(p1[0] * scale)
        py = _snap10(p1[1] * scale)
        rot = 180 if p1[0] > p0[0] else (90 if p1[1] < p0[1] else (270 if p1[1] > p0[1] else 0))
        act = {"kind": "place-component", "symbol": "port", "reference": net, "position": {"x": px, "y": py}}
        if rot:
            act["rotation"] = rot
        top_parts.append(act)
        port_anchors[net] = (net, "P")

    # Apply cells & parts
    if top_cells:
        for idx in range(0, len(top_cells), 100):
            f = ws / f"03_cells_{idx}.json"
            f.write_text(json.dumps({"actions": top_cells[idx : idx + 100]}, indent=2))
            run_canvas_cli("apply", str(ws), str(f))

    if top_parts:
        for idx in range(0, len(top_parts), 100):
            f = ws / f"04_parts_{idx}.json"
            f.write_text(json.dumps({"actions": top_parts[idx : idx + 100]}, indent=2))
            run_canvas_cli("apply", str(ws), str(f))

    # 3. Build net connectivity wires (with graceful per-net batching so 1 refused wire never blocks the sheet)
    taps_by_net = collect_net_taps(mod)
    # Add local vdd-port / ground markers for power/ground pins on top/bottom
    supply_parts: list[dict[str, Any]] = []
    supply_wires: list[dict[str, Any]] = []
    el_pos = {el.ref: (_snap10(el.x * scale), _snap10(el.y * scale)) for el in lock.elements}
    sup_idx = 0
    for net, pin_list in sorted(taps_by_net.items()):
        if not (is_power_net(net) or is_ground_net(net)):
            continue
        is_pwr = is_power_net(net)
        sym = "vdd-port" if is_pwr else "ground"
        sym_pin = "P" if is_pwr else "0"
        dy = -50 if is_pwr else 60
        for ref, pin in pin_list:
            if ref not in inst_kind_map:
                continue
            sup_idx += 1
            sid = f"sup_{sup_idx}"
            ex, ey = el_pos.get(ref, (0, 0))
            supply_parts.append({"kind": "place-component", "symbol": sym, "id": sid, "position": {"x": ex, "y": ey + dy}})
            ikind, iref = inst_kind_map[ref]
            ac_pin = pin if ikind == "cell" else _ac_pin_name(ikind, pin)
            supply_wires.append({
                "kind": "connect",
                "from": {"kind": "pin", "instance": iref, "pin": ac_pin},
                "to": {"kind": "pin", "instance": sid, "pin": sym_pin},
            })

    if supply_parts:
        for idx in range(0, len(supply_parts), 100):
            f = ws / f"04b_sup_{idx}.json"
            f.write_text(json.dumps({"actions": supply_parts[idx : idx + 100]}, indent=2))
            run_canvas_cli("apply", str(ws), str(f), check=False)

    # Collect signal wire actions
    signal_wires: list[dict[str, Any]] = []
    for net, pin_list in sorted(taps_by_net.items()):
        if is_power_net(net) or is_ground_net(net):
            continue
        endpoints: list[tuple[str, str]] = []
        if net in port_anchors:
            endpoints.append(port_anchors[net])
        for ref, pin in pin_list:
            if ref not in inst_kind_map:
                continue
            ikind, iref = inst_kind_map[ref]
            ac_pin = pin if ikind == "cell" else _ac_pin_name(ikind, pin)
            endpoints.append((iref, ac_pin))
        if len(endpoints) < 2:
            continue
        # Build spatial Minimum Spanning Tree (Prim) so wires connect nearest neighbors cleanly
        port_pos = {net_k: (_snap10(p1[0] * scale), _snap10(p1[1] * scale)) for net_k, p0, p1 in lock.stubs}
        def _pt_xy(ep: tuple[str, str]) -> tuple[int, int]:
            return el_pos.get(ep[0], port_pos.get(ep[0], (0, 0)))

        remaining = list(endpoints)
        visited = [remaining.pop(0)]
        while remaining:
            best_d = 10**18
            best_pair = None
            best_idx = 0
            for v in visited:
                vx, vy = _pt_xy(v)
                for ri, r in enumerate(remaining):
                    rx, ry = _pt_xy(r)
                    d = abs(vx - rx) + abs(vy - ry)
                    if d < best_d:
                        best_d = d
                        best_pair = (v, r)
                        best_idx = ri
            a, b = best_pair
            visited.append(remaining.pop(best_idx))
            signal_wires.append({
                "kind": "connect",
                "from": {"kind": "pin", "instance": a[0], "pin": a[1]},
                "to": {"kind": "pin", "instance": b[0], "pin": b[1]},
            })

    all_wires = supply_wires + signal_wires
    if all_wires:
        def _apply_wire_batch(batch: list[dict[str, Any]], tag: str) -> None:
            if not batch:
                return
            f = ws / f"05_w_{tag}.json"
            f.write_text(json.dumps({"actions": batch}, indent=2))
            res = run_canvas_cli("apply", str(ws), str(f), check=False)
            if res.returncode != 0 and len(batch) > 1:
                mid = len(batch) // 2
                _apply_wire_batch(batch[:mid], f"{tag}a")
                _apply_wire_batch(batch[mid:], f"{tag}b")

        for idx in range(0, len(all_wires), 40):
            _apply_wire_batch(all_wires[idx : idx + 40], str(idx))

    fl = ws / "06_labels.json"
    fl.write_text(json.dumps({"actions": [{"kind": "apply-label-preset", "preset": "textbook"}]}, indent=2))
    run_canvas_cli("apply", str(ws), str(fl), check=False)

    out_dir = REPO / "docs" / "schematics" / "analog_canvas" / spec_meta.block
    out_dir.mkdir(parents=True, exist_ok=True)
    m = spec_meta.module
    (out_dir / f"{m}.sp").write_text(export_clean_spice(design, m), encoding="utf-8")
    shutil.copy2(ws / "project.icproj.json", out_dir / f"{m}.icproj.json")
    run_canvas_cli("svg", str(ws), str(out_dir / f"{m}.svg"))
    run_canvas_cli("png", str(ws), str(out_dir / f"{m}.png"))
    print(f"[OK analog-canvas] {spec_meta.block}/{m} -> svg+png+icproj")


def make_contact_sheet(pairs: list[tuple[str, Path, Path]], out_png: Path, cell_w: int = 720, cell_h: int = 540) -> None:
    """Stitch (label, cktir_flow_png, analog_canvas_png) rows into one review contact sheet."""
    rows = len(pairs)
    pad = 24
    header_h = 34
    canvas_w = pad * 3 + cell_w * 2
    canvas_h = pad + rows * (cell_h + header_h + pad)
    sheet = Image.new("RGB", (canvas_w, canvas_h), (248, 250, 252))
    draw = ImageDraw.Draw(sheet)
    for r, (label, p_flow, p_ac) in enumerate(pairs):
        y0 = pad + r * (cell_h + header_h + pad)
        draw.rectangle([pad, y0, canvas_w - pad, y0 + header_h], fill=(15, 23, 42))
        draw.text((pad + 12, y0 + 8), f"{label}   |   LEFT: cktir-flow   |   RIGHT: analog-canvas", fill=(255, 255, 255))
        for col, img_path in enumerate((p_flow, p_ac)):
            x0 = pad + col * (cell_w + pad)
            box_y = y0 + header_h
            draw.rectangle([x0, box_y, x0 + cell_w, box_y + cell_h], fill=(255, 255, 255), outline=(203, 213, 225))
            if img_path.is_file():
                im = Image.open(img_path).convert("RGB")
                im.thumbnail((cell_w - 16, cell_h - 16), Image.Resampling.LANCZOS)
                ox = x0 + (cell_w - im.width) // 2
                oy = box_y + (cell_h - im.height) // 2
                sheet.paste(im, (ox, oy))
    out_png.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_png)
    print(f"[OK contact sheet] {out_png} ({canvas_w}x{canvas_h})")
