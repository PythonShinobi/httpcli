from ..core.client import HTTPClient
from ..core.output import print_response
from ..core.raw import (
    print_raw_request,
    print_raw_response
)

client = HTTPClient()

def execute_get(
    url: str,
    raw_request: bool = False,
    raw_response: bool = False
) -> None:
    """
    Execute the GET command.

    Sends an HTTP GET request to the specified URL and prints
    the server's response to the terminal.

    Args:
        url (str):
            The URL to send the request to.

    Returns:
        None
    """
    response = client.get(url)

    if raw_request:
        print_raw_request(response.request)

    if raw_response:
        print_raw_response(response)

    if not raw_request and not raw_response:
        print_response(response)