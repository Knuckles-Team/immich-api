"""Phase I5: the health tool reports versions and refuses an unreachable library."""

import httpx
import pytest
from fastmcp import Client

import immich_api.auth as auth
from immich_api.mcp_server import build_server
from tests.recorded_library import Library


def served():
    return build_server(command_args=["--transport", "stdio", "--auth-type", "none"])


@pytest.mark.spec("CONN-IMMICH-API-R009.6")
@pytest.mark.asyncio
async def test_health_reports_versions_and_refuses_unreachable(monkeypatch):
    from immich_api.album_metadata import SOURCE_SHA256

    monkeypatch.setattr(auth, "_client", Library().client())
    async with Client(served()) as client:
        answer = (await client.call_tool("immich_health", {})).data
    assert answer == {
        "ok": True,
        "server_version": "3.2.2",
        "pinned_version": "3.2.2",
        "schema_digest": SOURCE_SHA256,
    }

    def dead(request):
        raise httpx.ConnectError("no route", request=request)

    library = Library()
    client_ = library.client()
    client_.session = httpx.Client(
        base_url="https://library.example.invalid", transport=httpx.MockTransport(dead)
    )
    monkeypatch.setattr(auth, "_client", client_)
    async with Client(served()) as client:
        with pytest.raises(Exception, match="LIBRARY_UNREACHABLE"):
            await client.call_tool("immich_health", {})
