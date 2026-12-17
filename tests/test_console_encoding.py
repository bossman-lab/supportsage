"""Regression tests: emoji output must survive piped, non-UTF-8 stdio.

On Windows, a piped child process defaults to the cp1252 codepage, which
can't encode the CLI's emoji. That crashed ``supportsage --version`` when the
GUI server ran it as a subprocess, so the GUI never started.
"""
import os
import subprocess
import sys


def _run_cli(*args):
    # Simulate a legacy-codepage console on any platform.
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONUTF8", "PYTHONIOENCODING")}
    env["PYTHONIOENCODING"] = "cp1252"
    return subprocess.run(
        [sys.executable, "-m", "supportsage.cli", *args],
        capture_output=True, env=env, timeout=60,
    )


def test_version_with_cp1252_stdio():
    result = _run_cli("--version")
    assert result.returncode == 0, result.stderr.decode("utf-8", "replace")
    out = result.stdout.decode("utf-8")
    assert "supportsage" in out
    assert "⭐" in out


def test_help_with_cp1252_stdio():
    result = _run_cli("--help")
    assert result.returncode == 0, result.stderr.decode("utf-8", "replace")
    result.stdout.decode("utf-8")  # must be valid UTF-8


def test_install_hints_point_to_github():
    from supportsage._console import FILAMENTDB_INSTALL, PRINTSIGHT_INSTALL

    assert FILAMENTDB_INSTALL.startswith("pip install git+https://github.com/")
    assert PRINTSIGHT_INSTALL.startswith("pip install git+https://github.com/")
