# Reproducible Dual-Engine Schematic Builders (19 Core Sheets)

This folder archives the reproducible Python builders used to generate all **19 textbook-readable SKY130A 5 Gb/s SerDes core schematics** in `docs/schematics/`.

## Prerequisites

- **Apache-2.0 (`cktir-flow`)**: `pip install cktir cktir-flow cairosvg pillow`
- **Optional (`analog-canvas`, external AGPL-3.0 CLI)**: Clone [`why250/analog-canvas`](https://github.com/why250/analog-canvas) with Node 24 (`pnpm build`) and set:
  ```bash
  export ANALOG_CANVAS_CLI=/path/to/analog-canvas/scripts/canvas-local.mjs
  export NODE_BIN_DIR=/path/to/node24/bin   # optional if node 24 is already on PATH
  ```
  *(Zero `analog-canvas` source code is vendored in this repository; `dual_engine_lib.py` invokes the external CLI purely as a subprocess.)*

## Usage

```bash
# List all 19 registered core sheets
python3 scripts/schematics/rebuild_all.py --list

# Rebuild a single sheet with cktir-flow (0 audit violations enforced)
python3 scripts/schematics/rebuild_all.py --module hbm_source_2kv --engine cktir-flow

# Rebuild all 19 sheets with both engines, then refresh the comparison gallery
python3 scripts/schematics/rebuild_all.py --engine both
python3 scripts/build_schematic_gallery.py --check --build
```
