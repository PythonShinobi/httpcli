import json
 
from ..core.client import HTTPClient
from ..core.output import print_response

client = HTTPClient()

def execute_post(url: str, json_data: str | None) -> None:
    """
    Execute the POST command.

    Sends an HTTP POST request to the specified URL. If JSON
    data is provided, it is parsed into a Python dictionary
    and included in the request body.

    Args:
        url (str):
            The target URL to which the POST request will be
            sent.

        json_data (str | None):
            A JSON string supplied by the user through the
            command line. If None, the request is sent
            without a JSON body.

    Returns:
        None
    """
    payload = None

    if json_data:
        payload = json.loads(json_data)

    response = client.post(url, json=payload)
    print_response(response)