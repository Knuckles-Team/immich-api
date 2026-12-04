import pytest


@pytest.fixture(autouse=True)
def declared_auth_scheme(monkeypatch):
    """Canonical auth tests exercise bearer mode; provider cases override it."""
    monkeypatch.setenv("IMMICH_API_AUTH_SCHEME", "bearer")


@pytest.fixture(autouse=True)
def unpinned_by_default(monkeypatch):
    """Fakes serve one body for every route; the pin tests turn the check back on."""
    monkeypatch.setenv("IMMICH_API_PIN_SERVER_VERSION", "false")
