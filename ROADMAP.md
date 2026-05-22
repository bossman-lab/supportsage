# SupportSage Roadmap

> v0.5.0 · ✅ v0.3–v0.5 complete · Next: v0.6+

---

## ✅ v0.3 — Multi-Material Support *(DONE)*

| Feature | Detail | Status |
|---------|--------|--------|
| Soluble interface layer | Support body in PLA, contact surface in PVA/HIPS — zero scarring | ✅ CLI |
| Dual-color print strategy | Auto-generate MMU/AMS filament swap instructions | ✅ GCode export |
| Material-aware costing | Per-support-type material + time estimates | ✅ |

`supportsage tree model.stl --dual-material --interface-filament PVA`
→ outputs `model_body.stl` + `model_interface.stl`

---

## ✅ v0.4 — Slicer Coverage *(DONE)*

| Target | Status |
|--------|--------|
| PrusaSlicer plugin | ✅ Plugin scaffold (`prusa_plugin/`) |
| Orca Slicer config | ✅ Process config (`orca_plugin/`) |
| Bambu Studio | ✅ Integration guide (`bambu_plugin/`) |

---

## ✅ v0.5 — Pre-Print Prediction *(DONE)*

| Feature | Detail | Status |
|---------|--------|--------|
| GCode preflight | Analyze toolpath for bridge length, overhang angles, retraction patterns | ✅ `supportsage preflight model.gcode` |
| Printability Score | Per-model grade (0-100) before slicing | ✅ `supportsage precheck model.stl` |
| Fix suggestions | "This overhang is 118° — try 15° rotation or add a 0.2mm chamfer" | ✅ Automated in report |

---

## 🟡 v0.6–0.9 — AI Engine & Native Output

- **Learned strategy**: replace angle thresholds with model trained on print outcomes
- **Failure feedback loop**: Printsight post-inspection → auto-tune support params
- **Dynamic param recommendation**: model + material + printer → optimal settings
- **Native GCode output**: skip intermediate STL, emit GCode segments directly

## 🟡 Community Ecosystem

- Strategy marketplace (share/save/load optimal support configs per model)
- GitHub Actions CI: auto-analyze STLs in PRs
- Print config sharing alongside models (ala Cults3D + supports)

---

## 🔴 v1.0+ — Platform

| Layer | Product | Model |
|-------|---------|-------|
| Free | CLI + Web Demo + GUI + All Plugins | MIT open source |
| Pro | API + priority support | One-time purchase |
| Farm | Batch analysis + SLA | Subscription |
| Enterprise | Self-host + custom model + data pipeline | Annual |

### Data Flywheel

```
Pre-print (SupportSage) → Post-print (Printsight)
       ↑                         ↓
       └── Failure pattern DB ←──┘
```

---

## Next Up

```
v0.6  AI learning engine     ← feedback loop from Printsight
v0.7  Native GCode output     ← bypass intermediate STL
v0.8  Community marketplace   ← strategy sharing network
v0.9  Printer-specific models ← calibrated per-machine profiles
```
