import hashlib
from unittest.mock import Mock, patch

import requests

from passguard import HIBP_RANGE_URL, check_breach


def get_hash_parts(password):
    full_hash = hashlib.sha1(
        password.encode("utf-8"),
        usedforsecurity=False,
    ).hexdigest().upper()

    return full_hash[:5], full_hash[5:]


def test_check_breach_finds_password_and_sends_only_prefix():
    prefix, suffix = get_hash_parts("password")

    response = Mock()
    response.text = f"{suffix.lower()}:12345\r\n"

    with patch("passguard.requests.get", return_value=response) as mock_get:
        assert check_breach("password") == 12345

    mock_get.assert_called_once()

    request_url = mock_get.call_args.args[0]
    request_options = mock_get.call_args.kwargs

    assert request_url == HIBP_RANGE_URL + prefix
    assert len(prefix) == 5
    assert suffix not in request_url
    assert request_options["timeout"] == 10
    assert request_options["headers"]["Add-Padding"] == "true"


def test_check_breach_returns_zero_when_suffix_is_not_found():
    _, other_suffix = get_hash_parts("another sample")

    response = Mock()
    response.text = f"{other_suffix}:25\r\n"

    with patch("passguard.requests.get", return_value=response):
        assert check_breach("password") == 0


def test_check_breach_ignores_zero_count_padding_entry():
    _, suffix = get_hash_parts("password")

    response = Mock()
    response.text = f"{suffix}:0\r\n"

    with patch("passguard.requests.get", return_value=response):
        assert check_breach("password") == 0


def test_check_breach_handles_timeout():
    with patch(
        "passguard.requests.get",
        side_effect=requests.Timeout("Connection timed out"),
    ):
        assert check_breach("password") is None


def test_check_breach_handles_connection_error():
    with patch(
        "passguard.requests.get",
        side_effect=requests.ConnectionError("Offline"),
    ):
        assert check_breach("password") is None


def test_check_breach_handles_http_error():
    response = Mock()
    response.raise_for_status.side_effect = requests.HTTPError("Server error")

    with patch("passguard.requests.get", return_value=response):
        assert check_breach("password") is None
