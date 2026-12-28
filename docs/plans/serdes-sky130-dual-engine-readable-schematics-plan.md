# Milestone 1 Plan: SKY130 SerDes Dual-Engine Human-Readable Schematics (`cktir-flow` + `analog-canvas`)

- **PR Classification**: `Docs` (Plan PR)
- **Target Repository**: `why250/serdes_sky130` (MIT License)
- **Companion Sync Target**: `why250/cktir-flow` (Apache-2.0 — strictly Apache-2.0 `.sketch.json`/`.geom.json` upgrades only; zero AGPL-3.0 `analog-canvas` files)
- **Pinned Ecosystem Baseline**:
  - `why250/serdes_sky130@70d2101` (`main`, 0 open PRs)
  - `why250/cktir@d8d3788` (`v6.0.0`)
  - `why250/cktir-flow@dded720` (`v0.30.0`, Post-M18 Maintenance Mode, 0 open PRs)
  - `why250/cktir-eda@85121ca` (`main`, Phase 1.5 PRs #51–#53 open & unmerged pending Stage-1 schematic sign-off)
  - `cascode-ai/analog-canvas@e419196` (`AGPL-3.0-only`, requires Node.js >= 24 and `pnpm >= 11.16.0`)

---

## 1. Objective & Staged-Milestone Governance

### Milestone 1 Goal
Convert the **12 SKY130A 5 Gb/s SerDes blocks** in `why250/serdes_sky130` (specifically the **19 core analog/RF circuit sheets** after single-MOS wrapper inlining) into **textbook-quality, human-readable schematics** using **both**:
1. **`cktir-flow`** (Apache-2.0 deterministic $10\mathbb{Z}^2$ sketch compiler with LLM-authored `.sketch.json`, `audit_sketch_lock` 0 violations, `textbook-v1` SVG/PNG), and
2. **`analog-canvas`** (AGPL-3.0-only Razavi-reference schematic engine via headless CLI / `.icproj.json` + vector SVG/PNG),

retaining all generated schematics and a side-by-side comparison gallery under `docs/schematics/` in `why250/serdes_sky130` for direct human visual evaluation.

### Hard Process Gate (Preventing Downstream EDA Drift)
- **Stage 1 (this plan) MUST pass human visual sign-off BEFORE Stage 2 (`cktir-eda` Xschem import)**: Do not judge schematic aesthetics inside Xschem or feed zero-LLM `auto_sketch` fallback grids into Xschem readability gates.
- **Zero Silent Fallback**: If `cktir-flow` falls back to `auto_sketch` (`sidecar is None`) or `analog-canvas` cannot render a netlist headlessly, stop and surface the failure explicitly rather than substituting a mechanical grid.
- **Visual Self-Inspection Gate**: Every SVG must be rasterized to PNG and visually inspected before committing or presenting to the maintainer.
- **License Isolation**:
  - `why250/serdes_sky130` (MIT) hosts the full dual-engine gallery (`docs/schematics/cktir_flow/**`, `docs/schematics/analog_canvas/**`, `docs/schematics/comparison/**`). User-authored circuit drawings exported from `analog-canvas` fall under its design exception; no `analog-canvas` source code is vendored.
  - `why250/cktir-flow` (Apache-2.0) receives **only** Apache-2.0 `.sketch.json` and `.geom.json` upgrades under `benchmarks/sketch_serdes_sky130/` via a separate companion PR — never any `analog-canvas` files or external SPICE netlists.

---

## 2. Code-Grounded Baseline & Gap Analysis

### Verified Repository Inventory (`serdes_sky130@70d2101`)
Auditing all 12 SPICE blocks defined in `cktir-eda/scripts/verify_serdes_native_xschem.py:SERDES_TASKS` after single-device wrapper inlining (`cktir_eda.xschem_inline:inline_single_device_wrappers`) yields **98 unique inlined modules** total:
- **5 flat blocks** (single module each): `hs_esd_5g`, `tcoil_5g`, `lf_5g`, `cp_v5`, `pfd_5g`.
- **7 hierarchical blocks**: `ctle_5g`, `slicer_5g`, `lc_vco_5g`, `div_ab_5g`, `sspd_5g`, `pi_v4_5g`, `ldo_hv18` (containing both core analog/RF subcircuits and repetitive 2-MOS inverters/tgates/standard cells).

### Evidence-Backed Gaps

| Gap ID | Code Evidence (`file:symbol`) | Current State | Target State |
| :--- | :--- | :--- | :--- |
| **G1** | `cktir-flow/benchmarks/sketch_serdes_sky130/*.sketch.json` (12 files) | Visually audited (`hs_tcoil_m5m4_em`, `lf_5g_prog_pdk`, `cp_5g_prog_pdk`): all 12 existing sketches are mechanical row-by-row `auto_sketch` grids, not textbook analog topologies. | Hand/LLM-authored textbook `.sketch.json` + `.geom.json` (`audit_sketch_lock` = 0 violations) with classic analog symmetry and clean signal flow. |
| **G2** | `cktir-flow/tests/test_sketch_serdes_sky130.py:EXPECTED_MODULES` | Covers only the 12 top-level wrappers (e.g. `serdes_rx_ctle_shunt_5g_w3_pdk` has 1 box; `serdes_rx_dt_slicer_5g` and `vco5g_lc_div2_oct_pdk` have 2 boxes); 0 inner core subcircuits are sketched. | All **19 core analog/RF sheets** across the 12 blocks have textbook `.sketch.json`, `.geom.json`, `.svg`, and `.png` preserved in `serdes_sky130`. |
| **G3** | `serdes_sky130/docs/schematics/analog_canvas/rx_cmos_pi/` | Only 1 manual SPICE export (`rx_cmos_pi_canvas.sp`) exists; no `.icproj.json`, no rendered `analog-canvas` SVGs, and no side-by-side comparison against `cktir-flow`. | Paired `analog-canvas` exports (`.sp`, `.icproj.json`, `.svg`, `.png`) + interactive side-by-side HTML comparison gallery (`docs/schematics/comparison/index.html`). |
| **G4** | Sandbox runtime (`node v18.20.4`, no `pnpm`) vs `analog-canvas/README.md` (`Node >= 24`, `pnpm >= 11.16.0`) | `analog-canvas` headless CLI cannot run on default sandbox Node 18 without user-space Node 24 + `pnpm` bootstrap. | Wave 0 installs Node 24 + `pnpm` in `$HOME` (no `sudo`) and verifies headless `analog-canvas` rendering on `ctle_5g` core (with clean host-PC fallback documented if build exceeds sandbox limits). |

### Reference Benchmark Already Approved
- **`ctle_5g` core (`serdes_rx_ctle_shunt_5g_pdk`, 17 elements)**: Textbook Razavi shunt-peaked differential CTLE `.sketch.json` compiled via `cktir-flow` (`textbook-v1`, **0 audit violations**) and **visually approved by maintainer** as the quality bar for Milestone 1.

---

## 3. Target Core Schematic Scope (19 Sheets Covering 12/12 Blocks)

Trivial 2-MOS inverters, transmission gates, and empty standard-cell shells are deferred to a follow-up wave so Milestone 1 focuses strictly on the high-value analog/RF schematics:

| Track | Block | Core Module (`subckt`) | SPICE Source (`serdes_sky130/`) | Devs / Insts (Inlined) | Ports | Status |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **Track A** | `ctle_5g` | `serdes_rx_ctle_shunt_5g_pdk` | `analog/rx/cmos_rx/spice/rx_ctle_shunt_5g_pdk.spice` | 12 / 5 (17) | 9 | `cktir-flow` **Approved** |
| **Track A** | `ctle_5g` | `rx_ctle_ind_6n5_pdk` | `analog/rx/cmos_rx/spice/rx_ctle_shunt_5g_pdk.spice` | 15 / 0 (15) | 4 | Pending |
| **Track A** | `slicer_5g` | `serdes_rx_sa_comp_5g` | `analog/rx/cmos_rx/spice/rx_dt_sampler_5g.spice` | 15 / 1 (16) | 13 | Pending |
| **Track A** | `slicer_5g` | `serdes_rx_sr_latch_5g` | `analog/rx/cmos_rx/spice/rx_dt_sampler_5g.spice` | 16 / 0 (16) | 6 | Pending |
| **Track A** | `tcoil_5g` | `hs_tcoil_m5m4_em` | `analog/io/hs_5g/spice/hs_tcoil_m5m4_em.spice` | 13 / 0 (13) | 4 | Pending |
| **Track A** | `hs_esd_5g` | `hbm_source_2kv` | `analog/io/hs_5g/spice/hs_io_esd_5g.spice` | 6 / 0 (6) | 2 | Pending |
| **Track B** | `lc_vco_5g` | `vco5g_lc_core_oct_pdk` | `analog/pll/vco_5g/spice/lc_5g_div2_oct_pdk.spice` | 12 / 2 (14) | 9 | Pending |
| **Track B** | `lc_vco_5g` | `vco5g_oct_div2_quad` | `analog/pll/vco_5g/spice/lc_5g_div2_oct_pdk.spice` | 8 / 2 (10) | 8 | Pending |
| **Track B** | `lc_vco_5g` | `vco5g_oct_cml_latch_5g` | `analog/pll/vco_5g/spice/lc_5g_div2_oct_pdk.spice` | 11 / 0 (11) | 9 | Pending |
| **Track B** | `lc_vco_5g` | `vco5g_oct_bank_unit` | `analog/pll/vco_5g/spice/lc_5g_div2_oct_pdk.spice` | 9 / 0 (9) | 5 | Pending |
| **Track B** | `div_ab_5g` | `divab2_diff_latch` | `analog/pll/divider/spice/pll_div_ab_5g_v2.spice` | 10 / 3 (13) | 10 | Pending |
| **Track B** | `div_ab_5g` | `divab2_saff_dff` | `analog/pll/divider/spice/pll_div_ab_5g_v2.spice` | 22 / 2 (24) | 9 | Pending |
| **Track C** | `lf_5g` | `lf_5g_prog_pdk` | `analog/pll/loop_filter/spice/passive_rc_5g_prog.spice` | 43 / 0 (43) | 6 | Pending |
| **Track C** | `cp_v5` | `cp_5g_prog_pdk` | `analog/pll/cp/spice/charge_pump_steer_v5_prog.spice` | 73 / 0 (73) | 11 | Pending |
| **Track C** | `pfd_5g` | `pfd_5g_prog_pdk` | `analog/pll/pfd/spice/pfd_sc_prog.spice` | 112 / 0 (112) | 11 | Pending |
| **Track C** | `sspd_5g` | `sspd_5g_pdk` | `analog/pll/sspd/spice/sspd_5g_pdk.spice` | 66 / 24 (90) | 13 | Pending |
| **Track D** | `pi_v4_5g` | `pi4_diff_rec` | `analog/rx/cmos_rx/spice/rx_pi_4ph_iq_5g_v4.spice` | 18 / 3 (21) | 6 | Pending |
| **Track D** | `pi_v4_5g` | `pi4_slice_r` | `analog/rx/cmos_rx/spice/rx_pi_4ph_iq_5g_v4.spice` | 5 / 4 (9) | 7 | Pending |
| **Track D** | `ldo_hv18` | `serdes_ldo_hv18_core_v2` | `analog/ldo/spice/ldo_hv18_core_v2.spice` | 19 / 10 (29) | 7 | Pending |

---

## 4. Parallel-First Wave DAG & Execution Matrix

```text
Wave 0 (Contract & Toolchain Bootstrap — 1 PR in serdes_sky130)
  ├─ Directory schema + gallery builder script + ctle_5g baseline
  └─ Sandbox Node 24 + pnpm 11 bootstrap & analog-canvas headless smoke test on ctle_5g
         │
         ├──▶ Wave 1A (feat/schematics-wave1a-rx-io)        [6 sheets, disjoint]
         ├──▶ Wave 1B (feat/schematics-wave1b-pll-vco-div)  [6 sheets, disjoint]
         ├──▶ Wave 1C (feat/schematics-wave1c-pll-loop)     [4 sheets, disjoint]
         └──▶ Wave 1D (feat/schematics-wave1d-pi-ldo)       [3 sheets, disjoint]
                    │
                    ▼
Wave 2 (Join & Cross-Repo Sync — 2 independent PRs)
  ├─ Wave 2A (serdes_sky130): Build 19-sheet dual-engine comparison gallery + README links
  └─ Wave 2B (cktir-flow):    Sync upgraded Apache-2.0 sketches to benchmarks/sketch_serdes_sky130/
```

| Wave / PR | Repo | Branch | Depends On | Parallelizable | Allowed Write-Set (Disjoint) | Risk | CI Impact |
| :--- | :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| **Plan PR** | `serdes_sky130` | `docs/serdes-dual-engine-readable-schematics-plan` | None | N/A | `docs/plans/serdes-sky130-dual-engine-readable-schematics-plan.md` | Low | Docs only |
| **Wave 0** | `serdes_sky130` | `feat/schematics-wave0-contract-and-ctle` | Plan PR | Serial gate | `scripts/build_schematic_gallery.py`, `docs/schematics/README.md`, `docs/schematics/cktir_flow/ctle_5g/*`, `docs/schematics/analog_canvas/ctle_5g/*`, `docs/schematics/manifest.json` | Med (`analog-canvas` Node 24 bootstrap) | Pure Python |
| **Wave 1A** | `serdes_sky130` | `feat/schematics-wave1a-rx-io` | Wave 0 | Yes (with 1B–1D) | `docs/schematics/{cktir_flow,analog_canvas}/{ctle_5g,slicer_5g,tcoil_5g,hs_esd_5g}/**` | Low | Asset + schema check |
| **Wave 1B** | `serdes_sky130` | `feat/schematics-wave1b-pll-vco-div` | Wave 0 | Yes (with 1A, 1C–1D) | `docs/schematics/{cktir_flow,analog_canvas}/{lc_vco_5g,div_ab_5g}/**` | Low | Asset + schema check |
| **Wave 1C** | `serdes_sky130` | `feat/schematics-wave1c-pll-loop` | Wave 0 | Yes (with 1A–1B, 1D) | `docs/schematics/{cktir_flow,analog_canvas}/{lf_5g,cp_v5,pfd_5g,sspd_5g}/**` | Med (large 73–112 dev sheets) | Asset + schema check |
| **Wave 1D** | `serdes_sky130` | `feat/schematics-wave1d-pi-ldo` | Wave 0 | Yes (with 1A–1C) | `docs/schematics/{cktir_flow,analog_canvas}/{pi_v4_5g,ldo_hv18}/**` | Low | Asset + schema check |
| **Wave 2A** | `serdes_sky130` | `feat/schematics-wave2a-comparison-gallery` | Wave 1A–1D | Yes (with 2B) | `docs/schematics/manifest.json`, `docs/schematics/comparison/index.html`, `README.md` | Low | Pure Python |
| **Wave 2B** | `cktir-flow` | `feat/upgrade-serdes-sky130-textbook-sketches` | Wave 1A–1D | Yes (with 2A) | `benchmarks/sketch_serdes_sky130/*.{sketch,geom}.json`, `tests/test_sketch_serdes_sky130.py` | Low | `pytest` + Pages lock guard |

**Forbidden Shared Files in Wave 1A–1D**: Parallel tracks must NOT edit `README.md`, `docs/schematics/manifest.json`, `docs/schematics/comparison/index.html`, or any SPICE netlist under `analog/**`.

---

## 5. Directory & Artifact Contracts

### Per-Module File Layout (`why250/serdes_sky130`)
```text
docs/schematics/
├── README.md
├── manifest.json                              # Machine-readable index of all 19 core sheets
├── cktir_flow/
│   └── <block>/
│       ├── <module>.sketch.json               # LLM/human-authored 10*Z^2 SketchSpec (Apache-2.0)
│       ├── <module>.geom.json                 # Audited SketchGeometryLock / ModuleGeometryPlan v2
│       ├── <module>.svg                       # Native cktir-flow textbook-v1 vector SVG
│       └── <module>.png                       # 1400px raster PNG for visual sign-off
├── analog_canvas/
│   └── <block>/
│       ├── <module>.sp                        # Clean inlined SPICE subckt input for analog-canvas
│       ├── <module>.icproj.json               # Analog Canvas project file (placements + wires)
│       ├── <module>.svg                       # Analog Canvas vector SVG export
│       └── <module>.png                       # 1400px raster PNG for visual sign-off
└── comparison/
    └── index.html                             # Self-contained side-by-side comparison gallery
```

### `manifest.json` Schema
Each entry in `manifest.json["sheets"]` records:
```json
{
  "block": "ctle_5g",
  "module": "serdes_rx_ctle_shunt_5g_pdk",
  "spice_source": "analog/rx/cmos_rx/spice/rx_ctle_shunt_5g_pdk.spice",
  "device_count": 12,
  "instance_count": 5,
  "cktir_flow": {
    "sketch": "docs/schematics/cktir_flow/ctle_5g/serdes_rx_ctle_shunt_5g_pdk.sketch.json",
    "geom": "docs/schematics/cktir_flow/ctle_5g/serdes_rx_ctle_shunt_5g_pdk.geom.json",
    "svg": "docs/schematics/cktir_flow/ctle_5g/serdes_rx_ctle_shunt_5g_pdk.svg",
    "png": "docs/schematics/cktir_flow/ctle_5g/serdes_rx_ctle_shunt_5g_pdk.png",
    "audit_violations": 0,
    "status": "approved"
  },
  "analog_canvas": {
    "spice_in": "docs/schematics/analog_canvas/ctle_5g/serdes_rx_ctle_shunt_5g_pdk.sp",
    "icproj": "docs/schematics/analog_canvas/ctle_5g/serdes_rx_ctle_shunt_5g_pdk.icproj.json",
    "svg": "docs/schematics/analog_canvas/ctle_5g/serdes_rx_ctle_shunt_5g_pdk.svg",
    "png": "docs/schematics/analog_canvas/ctle_5g/serdes_rx_ctle_shunt_5g_pdk.png",
    "status": "pending"
  }
}
```

---

## 6. Non-Goals & Compatibility Guardrails

- **No SPICE netlist modifications**: Zero edits to `analog/**` SPICE files or signed-off GDSII/LVS/DRC ledgers.
- **No Xschem `.sch` generation in Milestone 1**: Xschem fidelity import belongs strictly to Milestone 2 (`cktir-eda`), after Milestone 1 schematics pass visual evaluation.
- **No `cktir-flow` renderer changes**: `cktir-flow` remains in Post-M18 Maintenance Mode (`src/cktir_flow/**` untouched); Wave 2B updates only `benchmarks/sketch_serdes_sky130/**` and its test fixture list.
- **No AGPL-3.0 leakage**: Never commit `analog-canvas` source code into either repo, and never commit `analog-canvas` `.icproj.json`/SVG/PNG into `why250/cktir-flow`.

---

## 7. Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
| :--- | :---: | :---: | :--- |
| **Sandbox Node 24 + `pnpm` build of `analog-canvas` hits RAM/network limits** | Med | Med | Test Node 24 user-space install (`$HOME/.local/node24`) + `analog-canvas` headless CLI on `ctle_5g` first in Wave 0 before Wave 1 begins. If sandbox build is blocked, immediately report to maintainer and switch `analog-canvas` rendering to the user's host PC / web MCP while sandbox completes all 19 `cktir-flow` sheets + `.sp` inputs. |
| **Large flat blocks (`pfd_5g` 112 devs, `sspd_5g` 90 devs, `cp_v5` 73 devs) look crowded on a single sheet** | High | Med | Group into clean functional sub-regions (left-to-right signal flow: logic/control -> steering switches -> current mirrors/output stage), use `cktir-flow` `RepeatSpec`/`BranchSpec`, and verify readability on 1400px+ rasterized PNGs before sign-off. |
| **`cktir-flow` `test_sketch_serdes_sky130.py` fails when inner core sketches are added** | Low | Low | Update `EXPECTED_MODULES` explicitly in Wave 2B and run full `pytest tests/test_sketch_serdes_sky130.py tests/test_sketch_pages_upgrade.py` before pushing. |

---

## 8. Verification Commands & Quantitative Definition of Done (DoD)

### Verification Commands
```bash
# 1. serdes_sky130 pure-Python CI gate
uv run pytest -q \
  --ignore=tests/test_campaign_audit.py \
  --ignore=tests/test_mc.py \
  --ignore=tests/test_spice_output.py \
  --ignore=tests/test_spice_smoke.py \
  --ignore=tests/test_doc_links.py

# 2. cktir-flow zero-violation audit across all Wave 2B synced sketches
ruff check src tests scripts
pytest -q tests/test_sketch_serdes_sky130.py tests/test_sketch_pages_upgrade.py
```

### Quantitative Acceptance Dashboard

| Metric | Baseline (`70d2101` / `dded720`) | Milestone 1 Target |
| :--- | :---: | :---: |
| Core analog/RF sheets with textbook `cktir-flow` `.sketch.json` + `.geom.json` + `.svg`/`.png` | `0 / 19` (all 12 existing were `auto_sketch`) | **`19 / 19`** |
| `cktir-flow` `audit_sketch_lock` violations across all 19 sheets | N/A | **`0`** |
| Core analog/RF sheets with paired `analog-canvas` `.icproj.json` + `.svg`/`.png` | `0 / 19` | **`19 / 19`** (starting with Wave 0 `ctle_5g` proof) |
| Side-by-side HTML comparison gallery (`docs/schematics/comparison/index.html`) | Missing | **Live & browsable for all 19 sheets** |
| Maintainer visual sign-off on retained schematics | `1 / 19` (`ctle_5g` `cktir-flow`) | **`19 / 19` evaluated & archived in PRs** |
| `cktir-flow` Apache-2.0 hygiene (0 AGPL-3.0 / 0 external `.spice` files) | Clean | **Clean (100% enforced)** |
