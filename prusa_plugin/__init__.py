"""
SupportSage — PrusaSlicer plugin.

Integrates SupportSage analysis and tree support generation into PrusaSlicer.

Installation:
  1. Copy this folder to PrusaSlicer's plugin directory:
     Windows: %APPDATA%\\PrusaSlicer\\plugins\\
     macOS:   ~/Library/Application Support/PrusaSlicer/plugins/
     Linux:   ~/.config/PrusaSlicer/plugins/

  2. Restart PrusaSlicer

  3. Find SupportSage under: Plugins → SupportSage menu

Usage:
  - Analyze: run overhang analysis on the open STL
  - Generate Tree Supports: export optimized support STL
  - Import Strategy: load a pre-exported .json strategy file

Requires: supportsage Python package (pip install supportsage)
"""
from __future__ import annotations

import os
import sys
import json
import subprocess
import tempfile
from pathlib import Path

# PrusaSlicer plugin API (if available)
try:
    import slic3r
except ImportError:
    slic3r = None


PLUGIN_NAME = "SupportSage"
PLUGIN_VERSION = "0.5.0"


def _run_supportsage(args: list) -> str:
    """Run a supportsage CLI command and return output."""
    cmd = [sys.executable, "-m", "supportsage"] + args
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return result.stdout + result.stderr
    except FileNotFoundError:
        return "❌ SupportSage not installed. Run: pip install supportsage"
    except subprocess.TimeoutExpired:
        return "⏱️  SupportSage timed out (60s max)"


def analyze_stl(stl_path: str) -> dict:
    """Run SupportSage analysis on an STL via CLI."""
    output = _run_supportsage(["analyze", stl_path, "--json"])
    try:
        return json.loads(output)
    except json.JSONDecodeError:
        return {"error": output}


def generate_tree_supports(stl_path: str, output_path: str, strategy: str = "balanced") -> str:
    """Generate tree supports via CLI."""
    output = _run_supportsage([
        "tree", stl_path,
        "-o", output_path,
        "--strategy", strategy,
    ])
    return output


def menu_action_analyze():
    """Analyze the open STL file."""
    if not slic3r:
        return "❌ Not running inside PrusaSlicer"

    model_path = slic3r.get_model_path()
    if not model_path:
        return "❌ No model loaded"

    result = analyze_stl(model_path)
    if "error" in result:
        return f"❌ Analysis failed: {result['error']}"

    overhangs = result.get("overhang", {})
    lines = [
        "📊 SupportSage Analysis",
        f"  Overhang: {overhangs.get('percentage', 0):.1f}%",
        f"  Critical: {overhangs.get('critical_faces', 0)}",
        f"  Moderate: {overhangs.get('moderate_faces', 0)}",
        f"  Islands:  {overhangs.get('num_islands', 0)}",
        f"  Estimated support: {overhangs.get('estimated_support_material_g', 0):.1f}g",
    ]
    return "\n".join(lines)


def menu_action_generate_tree():
    """Generate tree supports for the open model."""
    if not slic3r:
        return "❌ Not running inside PrusaSlicer"

    model_path = slic3r.get_model_path()
    if not model_path:
        return "❌ No model loaded"

    output_path = str(Path(model_path).with_suffix(".supports.stl"))
    result = generate_tree_supports(model_path, output_path)

    slic3r.load_model(output_path, as_volume=True)
    return f"🌳 Tree supports generated → {output_path}"


def menu_action_import_strategy():
    """Import a .json support strategy file."""
    if not slic3r:
        return "❌ Not running inside PrusaSlicer"

    file_path = slic3r.open_file_dialog("JSON files (*.json)")
    if not file_path:
        return "❌ No file selected"

    with open(file_path) as f:
        strategy = json.load(f)

    # Apply settings to PrusaSlicer
    config = strategy.get("settings", {})
    if config.get("support_angle"):
        slic3r.set_config("support_material_threshold", config["support_angle"])
    if config.get("support_density"):
        slic3r.set_config("support_material_density", config["support_density"])
    if config.get("support_interface_enable"):
        slic3r.set_config("support_material_interface_layers", 2)

    return f"✅ Imported: {Path(file_path).name}"
