from ..core.client import HTTPClient
from ..core.output import print_response

client = HTTPClient()

def execute_get(url: str) -> None:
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
    print_response(response)