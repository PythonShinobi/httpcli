import click

from .commands.get import execute_get
from .commands.post import execute_post
from .commands.put import execute_put

HELP_CATEGORIES = {
    "http": [
        "get",
        "post",
        "put",
        "patch",
        "delete",
    ],
    "auth": [
        "basic",
        "bearer",
        "api-key",
    ],
    "output": [
        "--raw-request",
        "--raw-response",
        "--save",
    ],
    "security": [
        "headers",
        "cookies",
        "cors",
        "jwt",
    ]
}

def print_help_category(category: str):

    category = category.lower()

    if category not in HELP_CATEGORIES:
        click.echo(
            f"Unknown help category: {category}"
        )
        return

    click.echo(
        f"{category.upper()} OPTIONS\n"
    )

    for item in HELP_CATEGORIES[category]:
        click.echo(f"  {item}")

def print_help_categories() -> None:
    """
    Display all available help categories.
    """
    click.echo("Available help categories:\n")

    for category in sorted(HELP_CATEGORIES):
        click.echo(f"  {category}")

    click.echo(
        "\nUse:\n"
        "  http --help-category <category>\n"
        "\nExample:\n"
        "  http --help-category http"
    )

@click.group(
    invoke_without_command=True,
    help="HTTPCLI - A command-line tool for communicating with HTTP servers."
)
@click.version_option(
    version="0.1.0",
    prog_name="http"
)
@click.option(
    "--help-category",
    type=str,
    help="Show help for a specific category."
)
@click.option(
    "--help-categories",
    is_flag=True,
    help="List all available help categories."
)
@click.pass_context
def cli(ctx, help_category, help_categories):
    """Main command group."""
    if help_category:
        print_help_category(help_category)
        ctx.exit()

    if help_categories:
        print_help_categories()
        ctx.exit()

    if ctx.invoked_subcommand is None:
        click.echo(
            "http: try 'http --help' for more information"
        )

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