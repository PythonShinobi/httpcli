from rich.console import Console
from requests import Response, PreparedRequest

console = Console()


def print_raw_request(request: PreparedRequest) -> None:
    """
    Print the raw HTTP request.
    """

    console.print("\n[cyan]Raw Request[/cyan]")

    # Request line
    console.print(
        f"{request.method} {request.path_url} HTTP/1.1"
    )

    # Headers
    for key, value in request.headers.items():
        console.print(f"{key}: {value}")

    # Body
    if request.body:
        console.print()
        console.print(request.body)


def print_raw_response(response: Response) -> None:
    """
    Print the raw HTTP response.
    """

    console.print("\n[cyan]Raw Response[/cyan]")

    # Status line
    console.print(
        f"HTTP/1.1 {response.status_code} {response.reason}"
    )

    # Headers
    for key, value in response.headers.items():
        console.print(f"{key}: {value}")

    # Body
    console.print()
    console.print(response.text)