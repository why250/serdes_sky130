#!/usr/bin/env python3
"""Unified CLI to rebuild any or all 19 SKY130A 5 Gb/s SerDes dual-engine schematics."""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from cktir_flow.sketch import SketchSpec, sketch_spec_from_dict  # noqa: E402

import build_wave1a  # noqa: E402
import build_wave1b  # noqa: E402
import build_wave1c  # noqa: E402
import build_wave1d  # noqa: E402
from dual_engine_lib import (  # noqa: E402
    REPO,
    SHEET_BY_MODULE,
    materialize_analog_canvas_from_lock,
    materialize_cktir_flow,
)


def _load_wave0_ctle_sketch() -> SketchSpec:
    p = REPO / "docs/schematics/cktir_flow/ctle_5g/serdes_rx_ctle_shunt_5g_pdk.sketch.json"
    return sketch_spec_from_dict(json.loads(p.read_text(encoding="utf-8")))


ALL_BUILDERS = [
    ("serdes_rx_ctle_shunt_5g_pdk", _load_wave0_ctle_sketch),
    *build_wave1a.BUILDERS,
    *build_wave1b.BUILDERS,
    *build_wave1c.BUILDERS,
    *build_wave1d.BUILDERS,
]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--list", action="store_true", help="List all 19 registered core sheet builders.")
    ap.add_argument("--module", action="append", default=[], help="Module name(s) to rebuild (default: all 19).")
    ap.add_argument(
        "--engine",
        choices=("cktir-flow", "analog-canvas", "both"),
        default="cktir-flow",
        help="Target schematic engine(s). 'analog-canvas' requires ANALOG_CANVAS_CLI env var.",
    )
    args = ap.parse_args(argv)

    if args.list:
        for mod_name, _ in ALL_BUILDERS:
            meta = SHEET_BY_MODULE[mod_name]
            print(f"[Track {meta.track}] {meta.block}/{mod_name}")
        return 0

    if args.engine in ("analog-canvas", "both") and not os.environ.get("ANALOG_CANVAS_CLI"):
        print(
            "[ERROR] ANALOG_CANVAS_CLI is not set. Point it to your analog-canvas checkout's "
            "scripts/canvas-local.mjs (e.g., https://github.com/why250/analog-canvas).",
            file=sys.stderr,
        )
        return 2

    selected = set(args.module)
    targets = [(m, fn) for m, fn in ALL_BUILDERS if not selected or m in selected]
    if not targets:
        print(f"[ERROR] No matching module(s) for {sorted(selected)}", file=sys.stderr)
        return 2

    failed = 0
    for mod_name, fn in targets:
        meta = SHEET_BY_MODULE[mod_name]
        sketch = fn()
        lock, cv, av = materialize_cktir_flow(meta, sketch)
        if lock is None or cv or av:
            failed += 1
            continue
        if args.engine in ("analog-canvas", "both"):
            materialize_analog_canvas_from_lock(meta, lock)

    print(f"\nCompleted {len(targets) - failed}/{len(targets)} sheets (failed={failed}).")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
