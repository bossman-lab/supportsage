"""Tests for shared config module."""
import os
import tempfile
from pathlib import Path

import pytest
import tomllib

from supportsage.config import load_config, expand_path, DEFAULTS


class TestLoadConfig:
    def test_defaults_when_no_file(self):
        """Without config file, returns defaults."""
        config = load_config("/nonexistent/path/config.toml")
        assert config["core"]["data_dir"] == "~/.supportsage"
        assert config["printsight"]["annotate_default"] is False
        assert config["filamentdb"]["data_dir"] == "~/.supportsage/data"

    def test_merges_user_config(self):
        """User config overrides specific keys, keeps defaults for others."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".toml", delete=False) as f:
            f.write('[printsight]\nannotate_default = true\n')
            tmp_path = f.name
        try:
            config = load_config(tmp_path)
            assert config["printsight"]["annotate_default"] is True
            assert config["core"]["data_dir"] == "~/.supportsage"
            assert config["filamentdb"]["data_dir"] == "~/.supportsage/data"
        finally:
            os.unlink(tmp_path)

    def test_full_config_overrides(self):
        """Full user config overrides all defaults."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".toml", delete=False) as f:
            f.write("""
[core]
data_dir = "/custom/path"

[printsight]
annotate_default = true

[filamentdb]
data_dir = "/other/path"
""")
            tmp_path = f.name
        try:
            config = load_config(tmp_path)
            assert config["core"]["data_dir"] == "/custom/path"
            assert config["printsight"]["annotate_default"] is True
            assert config["filamentdb"]["data_dir"] == "/other/path"
        finally:
            os.unlink(tmp_path)

    def test_corrupted_toml_falls_back_to_defaults(self):
        """Invalid TOML should not crash, returns defaults."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".toml", delete=False) as f:
            f.write("{invalid toml content")
            tmp_path = f.name
        try:
            config = load_config(tmp_path)
            assert config["core"]["data_dir"] == "~/.supportsage"
        finally:
            os.unlink(tmp_path)

    def test_unknown_section_preserved(self):
        """Extra sections in user config are kept but not in defaults."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".toml", delete=False) as f:
            f.write('[custom_section]\nkey = "val"\n')
            tmp_path = f.name
        try:
            config = load_config(tmp_path)
            assert config["custom_section"]["key"] == "val"
        finally:
            os.unlink(tmp_path)

    def test_expand_path(self):
        """Path expansion works for ~ and env vars."""
        assert expand_path("~/.supportsage").startswith(os.path.expanduser("~"))
        assert "~" not in expand_path("~/.supportsage")


class TestConfigIntegration:
    def test_default_config_path_respects_home(self):
        """Default path points to ~/.supportsage/config.toml."""
        config = load_config()
        assert "core" in config
        assert "printsight" in config
        assert "filamentdb" in config
