"""The server version this connector is pinned to, and the page size setting."""

from __future__ import annotations

from scion_sdk.config import setting

#: Immich release the pinned OpenAPI schema describes (``info.version``).
PINNED_SERVER_VERSION = "3.2.2"
PAGE_SIZE_DEFAULT = 100
PAGE_SIZE_RANGE = (1, 1000)

#: Public operations that read the version; they never wait on the pin check.
VERSION_ACTIONS = frozenset({"pingServer", "getServerVersion"})


class ServerVersionUnpinned(ValueError):
    """The server runs a major or minor version the pinned schema does not describe."""


def version_text(payload: dict) -> str:
    """Render the ``getServerVersion`` answer as ``major.minor.patch``."""
    return ".".join(str(payload[key]) for key in ("major", "minor", "patch"))


def require_pinned(server_version: str) -> None:
    """Refuse a server whose major or minor differs from the pin."""
    wanted = PINNED_SERVER_VERSION.split(".")[:2]
    if server_version.split(".")[:2] != wanted:
        raise ServerVersionUnpinned(
            f"SERVER_VERSION_UNPINNED: server runs {server_version}, "
            f"this connector is pinned to {PINNED_SERVER_VERSION}"
        )


def page_size() -> int:
    """The configured page size in items; ``PAGE_SIZE_INVALID`` when out of range."""
    raw = setting("IMMICH_PAGE_SIZE", PAGE_SIZE_DEFAULT)
    low, high = PAGE_SIZE_RANGE
    try:
        value = int(raw)
    except (TypeError, ValueError):
        value = None
    if value is None or not low <= value <= high:
        raise ValueError(f"PAGE_SIZE_INVALID: IMMICH_PAGE_SIZE must be {low} to {high}")
    return value


def enforce_settings(client, operation) -> None:
    """Check the page size and, once per client, the server version pin."""
    if operation["read_only"]:
        page_size()
    if not client.pin_version or client.version_checked:
        return
    if operation["action"] in VERSION_ACTIONS:
        return
    answer = client.execute("server", {"action": "getServerVersion"})
    require_pinned(version_text(answer["data"]))
    client.version_checked = True
