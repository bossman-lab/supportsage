# SupportSage Roadmap

> v0.2.0 · 11 days old · 1 star · MIT

---

## 🟢 v0.3 — Multi-Material Support

| Feature | Detail |
|---------|--------|
| Soluble interface layer | Support body in PLA, contact surface in PVA/HIPS — zero scarring |
| Dual-color print strategy | Auto-generate MMU/AMS filament swap instructions |
| Material-aware costing | Per-support-type material + time estimates |

## 🟢 v0.4 — Slicer Coverage

| Target | Priority | Effort |
|--------|----------|--------|
| PrusaSlicer plugin | 🔥 High | Medium |
| Orca Slicer plugin | High | Medium |
| Bambu Studio plugin | High | High (walled ecosystem) |

## 🟢 v0.5 — Pre-Print Prediction

| Feature | Detail |
|---------|--------|
| GCode preflight | Analyze toolpath for bridge length, overhang angles, retraction patterns |
| Printability Score | Per-model grade (0-100) before slicing |
| Fix suggestions | "This overhang is 118° — try 15° rotation or add a 0.2mm chamfer" |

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
| Free | CLI + Web Demo + GUI + Cura Plugin | MIT open source |
| Pro | All slicer plugins + API | One-time purchase |
| Farm | Batch analysis + API + SLA | Subscription |
| Enterprise | Self-host + custom model + data pipeline | Annual |

### Data Flywheel

```
Pre-print (SupportSage) → Post-print (Printsight)
       ↑                         ↓
       └── Failure pattern DB ←──┘
```

Each print failure enriches the model. A user's failure mode data automatically improves everyone else's support strategy.

### Monetization

- **Free**: CLI + Web Demo + Cura Plugin (MIT, always free)
- **Pro**: Plugin suite + API access (one-time)
- **Farm**: Batch processing + SLA (monthly)
- **Enterprise**: Private deployment + custom training (annual)

---

## Priority Stack

```
Now:   v0.3 Multi-material      ← algorithmic depth, moat
Next:  v0.4 PrusaSlicer plugin   ← distribution, community capture
Then:  v0.5 GCode preflight      ← differentiation (no one does this)
```
