import typer

cli = typer.Typer()

@cli.command()
def start() -> None:
    print("Hello from carox!")

def run() -> None:
    cli()