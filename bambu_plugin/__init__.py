"""
SupportSage — Bambu Studio integration.

Bambu Studio uses a modified PrusaSlicer engine (based on libslic3r).
Plugin support is limited — the recommended integration path is
via the command-line interface or 3MF import.

Setup:
  1. Install supportsage: `pip install supportsage`
  2. Generate tree supports from CLI: `supportsage tree model.stl -o out.stl`
  3. Import the output STL into Bambu Studio:
     File → Import → Select the supports STL
  4. Assign interface material (if multi-material):
     In Bambu Studio, right-click the support model → Assign filament

For multi-material (AMS):
  - Body: PLA (AMS slot 0)
  - Interface: PVA (AMS slot 1)
  
  Use `supportsage tree --dual-material` to generate separate body/interface STLs.

Notes:
  - Bambu Studio does NOT support third-party plugins via Python API
  - Use the CLI as a pre-processor, then import generated STLs
  - For AMS integration: load body STL + interface STL as separate objects
"""
from __future__ import annotations

# Bambu Studio integration notes
PLUGIN_COMPATIBLE = False
INTEGRATION_PATH = "CLI → Import STL"

__all__ = ["PLUGIN_COMPATIBLE", "INTEGRATION_PATH"]
