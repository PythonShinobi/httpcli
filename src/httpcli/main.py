import click

from .commands.get import execute_get
from .commands.post import execute_post
from .commands.put import execute_put

@click.group(
    help="HTTPCLI - A command-line tool for communicating with HTTP servers."
)
def cli():
    """Main command group."""
    pass

@cli.command(help="Send an HTTP GET request to a URL.")  # Register the function below as a command inside the cli group.
@click.argument("url")  # This command expects one argument called url.
@click.option(
    "--raw-request",
    is_flag=True,
    help="Display the raw HTTP request."
)
@click.option(
    "--raw-response",
    is_flag=True,
    help="Display the raw HTTP response."
)
def get(
    url: str,
    raw_request: bool,
    raw_response: bool
) -> None:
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
    execute_get(
        url,
        raw_request,
        raw_response
    )

@cli.command(help="Send an HTTP POST request.")
@click.argument("url")
@click.option(
    "--json",
    "json_data",
    help="JSON data to send in the request body."
)
def post(url: str, json_data: str | None) -> None:
    """
    Handle the 'post' command.

    Accepts a URL and optional JSON data from the command
    line and delegates the request execution to the POST
    command handler.

    Args:
        url (str):
            The URL to which the POST request will be sent.

        json_data (str | None):
            A JSON string to include in the request body.

    Returns:
        None
    """
    execute_post(url, json_data)

@cli.command(help="Send an HTTP PUT request.")
@click.argument("url")
@click.option(
    "--json",
    "json_data",
    help="JSON data to send in the request body."
)
def put(url: str, json_data: str | None) -> None:
    """
    Handle the 'put' command.

    Accepts a URL and optional JSON data from the command
    line and sends an HTTP PUT request to the specified
    server resource.

    Args:
        url (str):
            The URL to which the PUT request will be sent.

        json_data (str | None):
            A JSON string to include in the request body.
            If None, the request is sent without a JSON
            payload.

    Returns:
        None
    """
    execute_put(url, json_data)


if __name__ == "__main__":
    cli()