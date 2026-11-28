"""Unit tests for the BugPilot CLI."""

from typer.testing import CliRunner

from bugpilot import __version__
from bugpilot.cli import app

runner = CliRunner()


def test_version_command_shows_version() -> None:
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert __version__ in result.output


def test_info_command_shows_environment() -> None:
    result = runner.invoke(app, ["info"])
    assert result.exit_code == 0
    assert "Python version" in result.output


def test_no_arguments_shows_help() -> None:
    result = runner.invoke(app, [])
    assert "version" in result.output
    assert "info" in result.output
