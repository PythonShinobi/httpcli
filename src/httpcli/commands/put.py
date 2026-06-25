import json

from ..core.client import HTTPClient
from ..core.output import print_response

client = HTTPClient()


def execute_put(url: str, json_data: str | None) -> None:
    payload = None

    if json_data:
        payload = json.loads(json_data)

    response = client.put(url, json=payload)
    print_response(response)