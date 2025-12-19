from typing import Generator
from unittest.mock import patch, MagicMock
from app.main import can_access_google_page
import pytest


@pytest.fixture
def has_internet() -> MagicMock:
    with patch("app.main.has_internet_connection") as connect_internet:
        yield connect_internet


@pytest.fixture
def valid_google() -> MagicMock:
    with patch("app.main.valid_google_url") as url:
        yield url


@pytest.mark.parametrize(
    "google_url, internet_connection, expected", [
        pytest.param(True, True, "Accessible", id="both is true"),
        pytest.param(False, True, "Not accessible", id="google url is invalid"),
        pytest.param(True, False, "Not accessible", id="internet connection is invalid"),
        pytest.param(False, False, "Not accessible", id="both is false")
    ]
)
def test_can_access_google_page_scenarios(
        has_internet: MagicMock,
        valid_google: MagicMock,
        google_url: bool,
        internet_connection: bool,
        expected: str
) -> None:
    valid_google.return_value = google_url
    has_internet.return_value = internet_connection
    assert can_access_google_page("https://google.com") == expected

