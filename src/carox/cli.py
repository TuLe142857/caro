import importlib.metadata
from typing import Annotated

import typer

cli = typer.Typer()


@cli.command()
def start(
    tui_mode: Annotated[bool, typer.Option("--tui", help="Enable TUI mode")] = False,
) -> None:
    if tui_mode:
        import carox.tui

        carox.tui.run()
    else:
        import carox.gui

        carox.gui.run()


@cli.callback(invoke_without_command=True)
def version_check(
    show_version: Annotated[
        bool, typer.Option("--version", help="Show version")
    ] = False,
):
    if show_version:
        try:
            version = importlib.metadata.version("carox")
        except importlib.metadata.PackageNotFoundError:
            version = "unknown_version"
        typer.echo(version)


if __name__ == "__main__":
    cli()
