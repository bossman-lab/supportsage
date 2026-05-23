"""Shared configuration for the SupportSage ecosystem.

Reads ~/.supportsage/config.toml with fallbacks for all three projects
(SupportSage core, Printsight, FilamentDB).
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any

try:
    import tomllib
except ImportError:
    import tomli as tomllib  # type: ignore[no-redef]


DEFAULT_CONFIG_PATH = Path.home() / ".supportsage" / "config.toml"

DEFAULTS: dict[str, dict[str, Any]] = {
    "core": {
        "data_dir": "~/.supportsage",
    },
    "printsight": {
        "annotate_default": False,
    },
    "filamentdb": {
        "data_dir": "~/.supportsage/data",
    },
}


def load_config(config_path: str | Path | None = None) -> dict[str, Any]:
    """Load config from TOML file, merged with defaults.

    Args:
        config_path: Path to config file. Defaults to ~/.supportsage/config.toml.

    Returns:
        Nested dict with sections for core, printsight, filamentdb.
        Missing keys are filled from DEFAULTS.
    """
    # Start with a deep copy of defaults
    config = _deep_merge({}, DEFAULTS)

    raw_path = Path(config_path) if config_path else DEFAULT_CONFIG_PATH

    # Expand ~ and env vars if the user passed a path with special characters
    resolved = Path(expand_path(str(raw_path)))

    if resolved.exists():
        try:
            with open(resolved, "rb") as f:
                user_config = tomllib.load(f)
            config = _deep_merge(config, user_config)
        except (tomllib.TOMLDecodeError, OSError):
            pass  # Fall back to defaults on any read error

    return config


def _deep_merge(base: dict, override: dict) -> dict:
    """Recursively merge override into base, preserving base keys not in override."""
    result = base.copy()
    for key, val in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(val, dict):
            result[key] = _deep_merge(result[key], val)
        else:
            result[key] = val
    return result


def expand_path(path_str: str) -> str:
    """Expand ~ and environment variables in a path string."""
    return os.path.expanduser(os.path.expandvars(path_str))
