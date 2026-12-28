#!/usr/bin/env python3
"""Validate Milestone 1 dual-engine schematic manifest and build the comparison gallery."""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "docs" / "schematics" / "manifest.json"
GALLERY_PATH = ROOT / "docs" / "schematics" / "comparison" / "index.html"

READY_STATUSES = frozenset({"approved", "rendered"})
VALID_STATUSES = frozenset({"pending", "rendered", "approved"})


def load_manifest(path: Path = MANIFEST_PATH) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("sheets"), list):
        raise ValueError(f"Invalid manifest structure in {path}")
    return data


def validate_manifest(data: dict[str, Any], root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    sheets = data.get("sheets", [])
    if len(sheets) != 19:
        errors.append(f"Expected 19 core sheets in manifest, found {len(sheets)}")
    seen_modules: set[str] = set()
    for idx, row in enumerate(sheets):
        mod = row.get("module", "")
        if not mod:
            errors.append(f"sheets[{idx}]: missing 'module'")
            continue
        if mod in seen_modules:
            errors.append(f"Duplicate module entry: {mod}")
        seen_modules.add(mod)

        spice_src = row.get("spice_source", "")
        if not spice_src or not (root / spice_src).is_file():
            errors.append(f"{mod}: missing SPICE source '{spice_src}'")

        cf = row.get("cktir_flow", {})
        cf_status = cf.get("status")
        if cf_status not in VALID_STATUSES:
            errors.append(f"{mod}: invalid cktir_flow.status '{cf_status}'")
        if cf_status in READY_STATUSES:
            if cf.get("audit_violations") != 0:
                errors.append(f"{mod}: cktir_flow ready sheet must have audit_violations == 0")
            for key in ("sketch", "geom", "svg", "png"):
                rel = cf.get(key, "")
                fp = root / rel
                if not rel or not fp.is_file() or fp.stat().st_size == 0:
                    errors.append(f"{mod}: missing/empty cktir_flow.{key} '{rel}'")

        ac = row.get("analog_canvas", {})
        ac_status = ac.get("status")
        if ac_status not in VALID_STATUSES:
            errors.append(f"{mod}: invalid analog_canvas.status '{ac_status}'")
        if ac_status in READY_STATUSES:
            for key in ("spice_in", "icproj", "svg", "png"):
                rel = ac.get(key, "")
                fp = root / rel
                if not rel or not fp.is_file() or fp.stat().st_size == 0:
                    errors.append(f"{mod}: missing/empty analog_canvas.{key} '{rel}'")
    return errors


def _rel_from_gallery(rel_path: str) -> str:
    # Gallery lives at docs/schematics/comparison/index.html -> relative prefix is ../../..
    return "../../../" + rel_path.lstrip("/")


def build_gallery_html(data: dict[str, Any]) -> str:
    sheets = data["sheets"]
    cf_ready = sum(1 for s in sheets if s["cktir_flow"]["status"] in READY_STATUSES)
    ac_ready = sum(1 for s in sheets if s["analog_canvas"]["status"] in READY_STATUSES)
    cards: list[str] = []
    for s in sheets:
        mod = html.escape(s["module"])
        block = html.escape(s["block"])
        track = html.escape(s.get("track", ""))
        devs = int(s["device_count"])
        insts = int(s["instance_count"])
        cf = s["cktir_flow"]
        ac = s["analog_canvas"]

        def _panel(title: str, engine: dict[str, Any], extra_links: list[tuple[str, str]]) -> str:
            status = engine["status"]
            badge_cls = "badge-ok" if status in READY_STATUSES else "badge-pending"
            if status in READY_STATUSES:
                png_rel = html.escape(_rel_from_gallery(engine["png"]))
                svg_rel = html.escape(_rel_from_gallery(engine["svg"]))
                body = (
                    f'<a href="{svg_rel}" target="_blank" rel="noopener">'
                    f'<img loading="lazy" src="{png_rel}" alt="{mod} ({title})">'
                    f"</a>"
                )
                links = " · ".join(
                    f'<a href="{html.escape(_rel_from_gallery(p))}" target="_blank" rel="noopener">{html.escape(lbl)}</a>'
                    for lbl, p in extra_links
                )
            else:
                body = '<div class="placeholder">Pending Wave 1</div>'
                links = ""
            return (
                f'<div class="panel">'
                f'<div class="panel-head"><span>{html.escape(title)}</span>'
                f'<span class="badge {badge_cls}">{html.escape(status)}</span></div>'
                f'<div class="img-wrap">{body}</div>'
                f'<div class="links">{links}</div>'
                f"</div>"
            )

        cf_panel = _panel(
            "cktir-flow (Apache-2.0, textbook-v1)",
            cf,
            [("SVG", cf["svg"]), ("PNG", cf["png"]), (".sketch.json", cf["sketch"]), (".geom.json", cf["geom"])],
        )
        ac_panel = _panel(
            "analog-canvas (Razavi reference)",
            ac,
            [("SVG", ac["svg"]), ("PNG", ac["png"]), (".sp", ac["spice_in"]), (".icproj.json", ac["icproj"])],
        )
        cards.append(
            f'<section class="sheet-card" data-track="{track}">'
            f'<header class="sheet-head">'
            f'<div><span class="track-pill">Track {track}</span> '
            f'<strong>{block}</strong> / <code>{mod}</code></div>'
            f'<div class="meta">{devs} devs · {insts} insts · {int(s.get("port_count", 0))} ports</div>'
            f"</header>"
            f'<div class="pair">{cf_panel}{ac_panel}</div>'
            f"</section>"
        )

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SKY130 5 Gb/s SerDes — Dual-Engine Readable Schematics Comparison</title>
<style>
  :root {{ --bg:#f8fafc; --card:#ffffff; --border:#e2e8f0; --text:#0f172a; --muted:#475569; --accent:#1d4ed8; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--text); line-height:1.45; }}
  header.top {{ background:#0f172a; color:#fff; padding:1.5rem 2rem; }}
  header.top h1 {{ margin:0 0 0.4rem; font-size:1.35rem; }}
  header.top p {{ margin:0; color:#cbd5e1; font-size:0.95rem; }}
  .toolbar {{ display:flex; gap:0.5rem; flex-wrap:wrap; padding:1rem 2rem; background:#fff; border-bottom:1px solid var(--border); align-items:center; }}
  .toolbar button {{ border:1px solid var(--border); background:#fff; padding:0.4rem 0.85rem; border-radius:999px; cursor:pointer; font-weight:600; color:var(--text); }}
  .toolbar button.active {{ background:var(--accent); color:#fff; border-color:var(--accent); }}
  main {{ max-width:1440px; margin:1.25rem auto 3rem; padding:0 1.25rem; display:grid; gap:1.25rem; }}
  .sheet-card {{ background:var(--card); border:1px solid var(--border); border-radius:12px; overflow:hidden; box-shadow:0 1px 2px rgba(15,23,42,.04); }}
  .sheet-head {{ display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.5rem; padding:0.85rem 1.15rem; background:#f1f5f9; border-bottom:1px solid var(--border); }}
  .track-pill {{ display:inline-block; background:#dbeafe; color:#1e40af; font-size:0.75rem; font-weight:700; padding:0.15rem 0.55rem; border-radius:999px; margin-right:0.35rem; }}
  .meta {{ color:var(--muted); font-size:0.85rem; }}
  .pair {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(360px,1fr)); gap:1rem; padding:1rem; }}
  .panel {{ border:1px solid var(--border); border-radius:8px; padding:0.75rem; display:flex; flex-direction:column; gap:0.6rem; background:#fff; }}
  .panel-head {{ display:flex; justify-content:space-between; align-items:center; font-size:0.85rem; font-weight:600; }}
  .badge {{ font-size:0.72rem; padding:0.15rem 0.5rem; border-radius:999px; text-transform:uppercase; }}
  .badge-ok {{ background:#dcfce7; color:#166534; }}
  .badge-pending {{ background:#f1f5f9; color:#64748b; }}
  .img-wrap {{ background:#fff; border:1px solid #f1f5f9; border-radius:6px; min-height:220px; display:flex; align-items:center; justify-content:center; padding:0.5rem; }}
  .img-wrap img {{ max-width:100%; max-height:520px; height:auto; display:block; }}
  .placeholder {{ color:#94a3b8; font-size:0.9rem; font-style:italic; }}
  .links {{ font-size:0.8rem; color:var(--muted); min-height:1.1rem; }}
  .links a {{ color:var(--accent); text-decoration:none; }}
  .links a:hover {{ text-decoration:underline; }}
</style>
</head>
<body>
<header class="top">
  <h1>SKY130A 5 Gb/s SerDes — Dual-Engine Readable Schematics Gallery</h1>
  <p>Side-by-side visual evaluation: <strong>cktir-flow</strong> ({cf_ready}/19 ready, Apache-2.0) vs <strong>analog-canvas</strong> ({ac_ready}/19 ready, Razavi reference).</p>
</header>
<div class="toolbar">
  <button class="active" data-filter="ALL">All (19)</button>
  <button data-filter="A">Track A: RX &amp; IO (6)</button>
  <button data-filter="B">Track B: LC-VCO &amp; Div (6)</button>
  <button data-filter="C">Track C: PLL Loop (4)</button>
  <button data-filter="D">Track D: PI &amp; LDO (3)</button>
</div>
<main>
{"".join(cards)}
</main>
<script>
  document.querySelectorAll('.toolbar button').forEach(btn => {{
    btn.addEventListener('click', () => {{
      document.querySelectorAll('.toolbar button').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const f = btn.dataset.filter;
      document.querySelectorAll('.sheet-card').forEach(c => {{
        c.style.display = (f === 'ALL' || c.dataset.track === f) ? '' : 'none';
      }});
    }});
  }});
</script>
</body>
</html>
"""


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", type=Path, default=MANIFEST_PATH)
    ap.add_argument("--check", action="store_true", help="Validate manifest schema and referenced files.")
    ap.add_argument("--build", action="store_true", help="Build docs/schematics/comparison/index.html.")
    ap.add_argument("--output", type=Path, default=GALLERY_PATH)
    args = ap.parse_args(argv)

    data = load_manifest(args.manifest)
    errors = validate_manifest(data)
    if errors:
        for e in errors:
            print(f"[ERROR] {e}", file=sys.stderr)
        return 1

    sheets = data["sheets"]
    cf_ready = sum(1 for s in sheets if s["cktir_flow"]["status"] in READY_STATUSES)
    ac_ready = sum(1 for s in sheets if s["analog_canvas"]["status"] in READY_STATUSES)
    print(f"[OK] Manifest valid: {len(sheets)} core sheets | cktir-flow={cf_ready}/19 | analog-canvas={ac_ready}/19")

    if args.build:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(build_gallery_html(data), encoding="utf-8")
        print(f"[OK] Built comparison gallery: {args.output.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
