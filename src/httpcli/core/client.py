# This file sends HTTP requests
import requests
from requests import Response, Session

class HTTPClient:
    """
    A simple HTTP client responsible for sending HTTP requests.

    This class acts as a wrapper around the requests library and
    provides methods for communicating with HTTP and HTTPS servers.
    Additional methods such as POST, PUT, PATCH, and DELETE can be
    added as the application grows.
    """

    def __init__(self):
        self.session = Session()
        self.session.headers.update({
            "User-Agent": "HTTPCLI/0.1 (+https://github.com/PythonShinobi/httpcli)"
        })

    def get(self, url: str, **kwargs) -> Response:
        """
        Send an HTTP GET request to the specified URL.

        Args:
            url (str):
                The URL to which the GET request will be sent.

            **kwargs:
                Additional keyword arguments passed directly to
                requests.get(). Examples include:

                - headers
                - params
                - timeout
                - cookies
                - auth
                - verify

        Returns:
            requests.Response:
                The response object returned by the server.
        """
        return self.session.get(url, **kwargs)

    def post(self, url: str, **kwargs) -> Response:
        """
        Send an HTTP POST request.

        This method acts as a wrapper around
        requests.post() and forwards any additional
        keyword arguments to the requests library.

        Args:
            url (str):
                The target URL.

            **kwargs:
                Additional arguments passed directly to
                requests.post(), such as:

                - json
                - data
                - headers
                - timeout
                - cookies
                - auth

        Returns:
            requests.Response:
                The response returned by the server.
        """
        return self.session.post(url, **kwargs)

    def put(self, url: str, **kwargs) -> Response:
        """
        Send an HTTP PUT request.

        Args:
            url (str):
                The target URL.

            **kwargs:
                Additional arguments passed to requests.put().

        Returns:
            Response:
                The server's response.
        """
        return self.session.put(url, **kwargs)