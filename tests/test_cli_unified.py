"""Tests for unified CLI delegation (inspect, filament subcommands)."""
import subprocess
import sys
from unittest.mock import patch, MagicMock

import pytest

from supportsage.cli import _check_dependency, _delegate_to


class TestCheckDependency:
    def test_known_package_found(self):
        """sys should always be available."""
        assert _check_dependency("sys") is True

    def test_unknown_package_not_found(self):
        """Non-existent package returns False."""
        assert _check_dependency("this_package_does_not_exist_xyz") is False

    def test_printsight_may_be_installed(self):
        """printsight may or may not be installed — just check the function works without error."""
        result = _check_dependency("printsight")
        assert isinstance(result, bool)

    def test_supportsage_is_installed(self):
        """supportsage itself should be importable."""
        assert _check_dependency("supportsage") is True


class TestDelegateTo:
    def test_delegate_returns_int(self):
        """Delegation should return an exit code."""
        result = _delegate_to("sys", ["--version"])
        assert isinstance(result, int)

    def test_delegate_help_exits_zero(self):
        """--help should exit 0."""
        with patch("subprocess.run") as mock_run:
            mock_result = MagicMock()
            mock_result.returncode = 0
            mock_run.return_value = mock_result
            rc = _delegate_to("filamentdb.cli", ["--help"])
            assert rc == 0
            mock_run.assert_called_once_with(
                [sys.executable, "-m", "filamentdb.cli", "--help"]
            )


class TestCliParsing:
    """Test that the CLI subparsers accept the expected arguments."""

    def test_inspect_help(self):
        """supportsage inspect --help should work."""
        from supportsage.cli import main as cli_main

        with patch.object(sys, "argv", ["supportsage", "inspect", "--help"]):
            with pytest.raises(SystemExit) as exc:
                cli_main()
            assert exc.value.code == 0

    def test_filament_help(self):
        """supportsage filament --help should work."""
        from supportsage.cli import main as cli_main

        with patch.object(sys, "argv", ["supportsage", "filament", "--help"]):
            with pytest.raises(SystemExit) as exc:
                cli_main()
            assert exc.value.code == 0

    def test_filament_search_help(self):
        """supportsage filament search --help should work."""
        from supportsage.cli import main as cli_main

        with patch.object(sys, "argv", ["supportsage", "filament", "search", "--help"]):
            with pytest.raises(SystemExit) as exc:
                cli_main()
            assert exc.value.code == 0

    def test_filament_recommend_help(self):
        """supportsage filament recommend --help should work."""
        from supportsage.cli import main as cli_main

        with patch.object(sys, "argv", ["supportsage", "filament", "recommend", "--help"]):
            with pytest.raises(SystemExit) as exc:
                cli_main()
            assert exc.value.code == 0

    def test_inspect_with_image_and_flags(self):
        """Parsing inspect with image and --annotate should delegate properly."""
        from supportsage.cli import main as cli_main

        # Mock check_dependency to return True, and delegate_to to not actually run
        with (
            patch("supportsage.cli._check_dependency", return_value=True),
            patch("supportsage.cli._delegate_to", return_value=0) as mock_delegate,
        ):
            with patch.object(sys, "argv", ["supportsage", "inspect", "photo.jpg", "--annotate"]):
                with pytest.raises(SystemExit) as exc:
                    cli_main()
                assert exc.value.code == 0
                # Verify it called printsight with correct args (no --json unless asked)
                mock_delegate.assert_called_once()
                args, kwargs = mock_delegate.call_args
                assert args[0] == "printsight.cli"
                assert args[1] == ["photo.jpg", "--annotate"]

    def test_inspect_with_json(self):
        """--json flag should be forwarded to printsight."""
        from supportsage.cli import main as cli_main

        with (
            patch("supportsage.cli._check_dependency", return_value=True),
            patch("supportsage.cli._delegate_to", return_value=0) as mock_delegate,
        ):
            with patch.object(sys, "argv", ["supportsage", "inspect", "photo.jpg", "--json"]):
                with pytest.raises(SystemExit) as exc:
                    cli_main()
                assert exc.value.code == 0
                args, kwargs = mock_delegate.call_args
                assert args[1] == ["photo.jpg", "--json"]

    def test_filament_missing_dependency(self):
        """When filamentdb not installed, show error message."""
        from supportsage.cli import main as cli_main

        with (
            patch("supportsage.cli._check_dependency", return_value=False),
            patch("sys.stderr") as mock_stderr,
        ):
            with patch.object(sys, "argv", ["supportsage", "filament", "search", "PLA"]):
                with pytest.raises(SystemExit) as exc:
                    cli_main()
                assert exc.value.code == 1
                # Should tell user to install filamentdb
                error_output = "".join(
                    call[0][0] for call in mock_stderr.write.call_args_list
                )
                assert "FilamentDB not installed" in error_output

    def test_inspect_missing_dependency(self):
        """When printsight not installed, show error message."""
        from supportsage.cli import main as cli_main

        with (
            patch("supportsage.cli._check_dependency", return_value=False),
            patch("sys.stderr") as mock_stderr,
        ):
            with patch.object(sys, "argv", ["supportsage", "inspect", "photo.jpg"]):
                with pytest.raises(SystemExit) as exc:
                    cli_main()
                assert exc.value.code == 1
                error_output = "".join(
                    call[0][0] for call in mock_stderr.write.call_args_list
                )
                assert "Printsight not installed" in error_output
