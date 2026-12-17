# Changelog

## v0.7.0 (unreleased)

### 🧠 Community Feedback Loop

Inspired by community member **mamoru**'s insight — turns out 1,700+ PyPI downloads with zero feedback signals means you're flying blind. This release adds two low-friction channels for users to vote on direction:

- **README nudge** — one line after install instructions: "A ⭐ or a one-word issue tells me what to build next"
- **`--version` CTA** — `supportsage --version` now appends "Loving it? ⭐ github.com/bossman-lab/supportsage"

The ask: open a one-word issue ("more" / "different"). That's it. No form to fill, no feature request template. If a majority asks for "more" (more features) or "different" (different direction), that shapes the next release.

> *The silent signal, made cheap to send.*

### What's New

- Community feedback loop — README nudge + `--version` CTA ([mamoru](https://github.com/mamoru)'s suggestion)
- [List other features here]

### Fixes

- **GUI failed to start on Windows** — `supportsage-gui` crashed at startup (so `localhost:5000` was unreachable) because the CLI's emoji output couldn't be encoded/decoded with the Windows `cp1252` codepage. The CLI and GUI now force UTF-8 on stdout/stderr, and the GUI runs CLI subprocesses with UTF-8 I/O.
- **Broken install hints** — `filamentdb` and `printsight` are not on PyPI, so `pip install filamentdb` failed. Messages and docs now point to `pip install git+https://github.com/bossman-lab/...`.

---

## v0.6.3

- Bug fixes and stability improvements

## v0.6.2

- FilamentDB integration — `--filament "Brand Model"` auto-looks up print settings
- Printsight integration — `--inspect photo.jpg` for post-print quality check
- Multi-material interface support
- GCode preflight analysis
- Printability score (pre-slicing check)

## v0.6.1

- Learning engine — record feedback, suggest strategies, manage profiles
- Desktop GUI (`supportsage-gui --open`)

## v0.6.0

- Tree support generation with branch geometry
- Cura plugin
- Web demo (Three.js, client-side)

## v0.5.0

- Overhang analysis and classification
- Pillar support generation
- JSON export for plugin integration
- Initial CLI
