from requests import Response
from rich.console import Console

# This creates an object that knows how to print beautifully to the terminal.
console = Console()

def print_response(response: Response) -> None:
    """
    Display an HTTP response in a formatted and colored manner.

    The function prints:
        - The HTTP status code and reason phrase.
        - The requested URL.
        - The response time.
        - All response headers.
        - The response body.

    The color used for the output is determined by the
    response status code.

    Args:
        response (requests.Response):
            The HTTP response object returned by the
            requests library.

    Returns:
        None
    """
    color = get_status_color(response.status_code)

    console.print(
        f"[{color}]{response.status_code}[/{color}] "
        f"{response.reason}"
    )

    console.print(
        f"[{color}]URL:[/{color}] {response.url}"
    )

    console.print(
        f"[{color}]Time:[/{color}] "
        f"{response.elapsed.total_seconds()}s"
    )

    console.print(f"\n[{color}]Headers[/{color}]")

    for key, value in response.headers.items():
        console.print(
            f"{key}: {value}"
        )

    console.print(f"\n[{color}]Body[/{color}]")
    console.print(response.text)

def get_status_color(status_code: int) -> str:
    """
    Determine the display color for an HTTP status code.

    Status code ranges are mapped as follows:
        - 2xx: green
        - 3xx: yellow
        - 4xx: red
        - 5xx and above: bold red

    Args:
        status_code (int):
            The HTTP status code returned by the server.

    Returns:
        str:
            A Rich color or style string that can be used
            when printing output to the terminal.
    """
    if 200 <= status_code < 300:
        return "green"

    elif 300 <= status_code < 400:
        return "yellow"

    elif 400 <= status_code < 500:
        return "red"

    else:
        return "bold red"