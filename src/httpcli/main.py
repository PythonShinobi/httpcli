import click

from .commands.get import execute

@click.group(
        help="HTTPCLI - A command-line tool for communicating with HTTP servers."
)
def cli():
    """Main command group."""
    pass

@cli.command(help="Send an HTTP GET request to a URL.")  # Register the function below as a command inside the cli group.
@click.argument("url")  # This command expects one argument called url.
def get(url: str) -> None:
    """
    Handle the 'get' command.

    This command accepts a URL from the command line and
    delegates the request execution to the GET command
    handler.

    Args:
        url (str):
            The URL to send the HTTP GET request to.

    Returns:
        None
    """
    execute(url)

if __name__ == "__main__":
    cli()