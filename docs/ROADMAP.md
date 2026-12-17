# SupportSage Ecosystem — Product Roadmap

> **Overview:** Printsight (quality inspection) + FilamentDB (filament database) as extension projects of SupportSage (support structure optimization). Together they form a closed-loop 3D printing intelligence platform.

## Current State

| Project | Version | Core Capability | Tests |
|---------|---------|-----------------|-------|
| **SupportSage** | v0.6.3 | AI-optimized support structures + learning engine | 84 |
| **Printsight** | v0.3.0 | Photo-based print quality inspection (stringing, layers, warping) | 16 |
| **FilamentDB** | v0.2.0 | Filament parameter search + recommend + compare | 42 |

---

## Product Vision: Closed-Loop 3D Printing Intelligence

```
FilamentDB ──→ SupportSage ──→ 3D Print ──→ Printsight
     ↑                                              │
     └────────────── Feedback Loop ←────────────────┘
```

- **FilamentDB** tells SupportSage optimal print parameters for the chosen filament
- **SupportSage** generates print-optimized support structures
- **Printsight** inspects the result and feeds quality data back into the learning engine

---

## Phase 1: CLI Unification (Q2 2026)

**Theme:** One tool to rule them all — unified CLI entry point

### 1.1 Unified `supportsage` CLI

Extend the existing CLI to route commands across all three projects:

```
supportsage optimize model.stl                  # existing — support optimization
supportsage inspect photo.jpg                   # → invokes Printsight
supportsage filament search PLA                 # → invokes FilamentDB
supportsage filament recommend --brand "Bambu" # → invokes FilamentDB
supportsage status                              # → health check all components
```

**Implementation:** Internal module dispatching. Keep each project as independent PyPI package but add cross-references. SupportSage becomes the "meta-package" that can optionally depend on the others.

### 1.2 Unified Config

Single config file (`~/.supportsage/config.toml`) shared across all three:

```toml
[learning]
data_dir = "~/.supportsage/learning"

[printsight]
annotate_default = true

[filamentdb]
data_dir = "~/.supportsage/data"
```

### 1.3 Cross-Project Version Sync

- Synchronize release cadence (semver, but ecosystem version docs)
- Shared CI pipeline that tests integration between projects

### 1.4 Printsight: Next Inspection Features

- **Under-extrusion detection:** Detect gaps/sparse layers from photo analysis
- **Overhang quality scoring:** Combine with SupportSage's angle predictions
- **Batch inspection mode:** Scan multiple photos in one command
- **Annotated HTML report:** Visual report with defect callouts (beyond CLI text)

### 1.5 FilamentDB: Data & CLI Polish

- **`filamentdb add` command:** Add new filament entries via CLI
- **`filamentdb export` / `import`:** Share filament profiles
- **Data contributions:** Community PR workflow for new filaments
- **Temperature tower auto-detection:** Analyze temp tower photos → auto-detect optimal range

---

## Phase 2: Cross-Project Integration (Q3 2026)

**Theme:** Data flows between projects

### 2.1 FilamentDB → SupportSage: Filament-Aware Optimization

**Problem:** SupportSage's learning engine currently parameters are printer+material specific, but doesn't use filament-specific thermal properties.

**Solution:**
- SupportSage `learn()` queries FilamentDB for filament-specific defaults
- Nozzle temp affects overhang performance → angle thresholds adjust
- Cooling requirements change support density recommendations
- Bridge length limits derived from filament bridging ratings

**Integration point:**
```python
# In StrategyOptimizer.learn()
filament_data = filamentdb.recommend(brand=printer_filament_brand, 
                                      model=printer_filament_model)
if filament_data["source"] != "not_found":
    # Adjust density based on cooling requirements
    if filament_data.get("fan_speed", 100) < 50:
        params.critical_density *= 1.2  # More support for low-fan filaments
```

### 2.2 Printsight → SupportSage: Auto-Feedback Pipeline

**Problem:** Currently, feedback requires manual `record_feedback()` calls. Printsight inspection results should auto-generate feedback entries.

**Solution:**
- `printsight inspect photo.jpg --model model.stl --auto-feedback`
- Parses inspection scores → generates `PrintFeedback` record
- Low quality scores → triggers SupportSage `learn()` with degraded config mark

**Flow:**
```
printsight detect → quality_score < 0.6 → auto-record bad config → learn() adjusts
```

### 2.3 Unified Learning Data

- Printsight stores annotated images alongside feedback records
- SupportSage's `print_feedback_summary()` includes last inspection results
- Trend dashboard: "Your last 10 prints" with quality trajectory

### 2.4 Printsight: Feedback-Driven Refinement

- If SupportSage suggests config X and Printsight detects stringing → auto-penalize config X
- If SupportSage suggests config Y and Printsight detects warping → auto-penalize config Y
- Weight learning by inspection severity scores

---

## Phase 3: Full Workflow & Community (Q4 2026)

**Theme:** One-command print intelligence

### 3.1 The "Print Intelligence" Pipeline

```
supportsage print model.stl \
  --brand "Bambu Lab" \
  --filament "PLA Basic" \
  --printer bambu_x1c
```

Single command that:
1. Queries FilamentDB for optimal settings
2. Generates support structures via SupportSage
3. Exports G-code with embedded inspection checkpoints
4. After print, user snaps photo → Printsight inspects → auto-feedback

### 3.2 Web GUI / Local Dashboard

Streamlit/FastHTML dashboard:
- Upload photo → see inspection results
- Browse filament database
- View learning progress (parameter convergence charts)
- Compare historical print quality trends

### 3.3 Community Filament Database

- FilamentDB as community resource (not just CLI tool)
- GitHub-based contribution workflow:
  - PR adds filament JSON entry
  - CI validates format
  - Auto-publish to PyPI data update
- Rating/voting system for community-verified settings

### 3.4 ML Model Improvements

- Printsight: Train classification model (stringing/layer/warp) on real photo dataset
- SupportSage: Bayesian optimization for support parameters vs. printsight scoring
- Cross-project: Learn which support strategies yield best inspect scores for each printer+filament combo

---

## Architecture Decisions

### Independence First

Each project remains independently installable and runnable:
```
pip install supportsage           # core only
pip install supportsage[inspect]  # + printsight
pip install supportsage[filament] # + filamentdb
pip install supportsage[all]      # everything
```

> The `inspect`, `filament` and `all` extras only resolve once printsight and
> filamentdb are published to PyPI. Until then, install them from GitHub:
> `pip install git+https://github.com/bossman-lab/filamentdb` (same for printsight).

### Shared Core

Extract shared utilities into `supportsage-core`:
- Data directory conventions
- Config loading
- CLI argument patterns
- Error types / result formats

### Data Interop Format

All three projects speak JSON with a shared schema:
```json
{
  "$schema": "supportsage://schemas/v1/print-result",
  "printer": "bambu_x1c",
  "filament": "Bambu Lab PLA Basic",
  "support_config": { ... },
  "inspection": { ... },
  "quality_score": 0.85
}
```

---

## Immediate Next Steps (This Week)

| Priority | Task | Est. Effort |
|----------|------|-------------|
| 🔴 P0 | CLI unification — `supportsage inspect` and `supportsage filament` subcommands | 2 days |
| 🔴 P0 | Shared config file (`~/.supportsage/config.toml`) | 1 day |
| 🟡 P1 | FilamentDB `add` command for CLI data entry | 1 day |
| 🟡 P1 | Printsight auto-feedback → SupportSage record | 2 days |
| 🟢 P2 | Filament-aware optimization in SupportSage learn() | 3 days |
| 🟢 P2 | Unified HTML inspection report | 2 days |
| 🔵 P3 | Flatten all three into monorepo with shared CI | 1 day |

---

## Key Metrics

- **Adoption:** pip installs, GitHub stars, community PRs
- **Quality:** Printsight detection accuracy (vs. human labeling)
- **Learning:** SupportSage parameter convergence speed (prints to good config)
- **Database:** FilamentDB entries, community contributions
- **Integration:** % of prints that use the full pipeline (CLI unified path)

---

*Roadmap v1.0 — May 2026*
