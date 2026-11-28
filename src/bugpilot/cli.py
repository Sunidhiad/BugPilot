"""Command-line interface for BugPilot, built with Typer and Rich."""

import platform
import sys

import typer
from rich.console import Console
from rich.table import Table

from bugpilot import __version__

# `app` is the main Typer application. Each @app.command() below becomes
# a sub-command, e.g. `bugpilot version`.
app = typer.Typer(
    name="bugpilot",
    help="BugPilot: bug bounty automation and web application security assessment.",
    no_args_is_help=True,  # running plain `bugpilot` shows the help screen
    add_completion=False,
)

# A Console object prints styled text to the terminal.
console = Console()


@app.callback()
def main() -> None:
    """BugPilot: use only on targets you are explicitly authorized to test."""


@app.command()
def version() -> None:
    """Show the installed BugPilot version."""
    console.print(f"[bold cyan]BugPilot[/bold cyan] version [green]{__version__}[/green]")


@app.command()
def info() -> None:
    """Show environment details (useful for debugging and bug reports)."""
    table = Table(title="BugPilot Environment", show_header=True, header_style="bold cyan")
    table.add_column("Item")
    table.add_column("Value")
    table.add_row("BugPilot version", __version__)
    table.add_row("Python version", platform.python_version())
    table.add_row("Operating system", f"{platform.system()} {platform.release()}")
    table.add_row("Python executable", sys.executable)
    console.print(table)
