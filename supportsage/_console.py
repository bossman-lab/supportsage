"""Console helpers shared by the CLI and GUI entry points."""
from __future__ import annotations

import sys

# filamentdb and printsight are not published on PyPI, so a plain
# ``pip install filamentdb`` fails. Point users at the GitHub sources.
FILAMENTDB_INSTALL = "pip install git+https://github.com/bossman-lab/filamentdb"
PRINTSIGHT_INSTALL = "pip install git+https://github.com/bossman-lab/printsight"


def force_utf8_stdio() -> None:
    """Make stdout/stderr UTF-8 so emoji output never crashes.

    On Windows, when output is piped or redirected (including when the GUI
    server runs the CLI as a subprocess), Python falls back to the legacy
    codepage (e.g. cp1252) and raises UnicodeEncodeError on emoji.
    """
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            # Not a TextIOWrapper (e.g. replaced by a test harness) — leave it.
            pass
