# tests/test_client.py
import pytest
from unittest.mock import Mock, patch

from httpcli.core.client import HTTPClient

@pytest.fixture
def client():
    return HTTPClient()


def test_client_sets_default_user_agent(client):
    assert (
        client.session.headers["User-Agent"]
        == "HTTPCLI/0.1 (+https://github.com/PythonShinobi/httpcli)"
    )


def test_session_contains_user_agent_header(client):
    assert "User-Agent" in client.session.headers


def test_each_client_has_its_own_session():
    client1 = HTTPClient()
    client2 = HTTPClient()

    assert client1.session is not client2.session


def test_get_delegates_to_session_get(client):
    response = Mock()

    with patch.object(
        client.session,
        "get",
        return_value=response,
    ) as mock_get:
        result = client.get("https://example.com")

    mock_get.assert_called_once_with(
        "https://example.com"
    )
    assert result is response


def test_get_forwards_kwargs(client):
    response = Mock()

    with patch.object(
        client.session,
        "get",
        return_value=response,
    ) as mock_get:
        client.get(
            "https://example.com",
            timeout=5,
            verify=False,
        )

    mock_get.assert_called_once_with(
        "https://example.com",
        timeout=5,
        verify=False,
    )


def test_post_delegates_to_session_post(client):
    response = Mock()

    with patch.object(
        client.session,
        "post",
        return_value=response,
    ) as mock_post:
        result = client.post(
            "https://example.com",
            json={"name": "alice"},
        )

    mock_post.assert_called_once_with(
        "https://example.com",
        json={"name": "alice"},
    )
    assert result is response


def test_put_delegates_to_session_put(client):
    response = Mock()

    with patch.object(
        client.session,
        "put",
        return_value=response,
    ) as mock_put:
        result = client.put(
            "https://example.com",
            json={"name": "alice"},
        )

    mock_put.assert_called_once_with(
        "https://example.com",
        json={"name": "alice"},
    )
    assert result is response