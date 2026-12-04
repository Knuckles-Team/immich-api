"""Phase I1: read tools return pages and refuse a page size out of range."""

import pytest
from fastmcp import Client

import immich_api.auth as auth
from immich_api.mcp_server import build_server
from tests.recorded_library import Library


def served():
    return build_server(command_args=["--transport", "stdio", "--auth-type", "none"])


@pytest.mark.spec("CONN-IMMICH-API-R009.2")
@pytest.mark.asyncio
async def test_read_tools_return_pages_and_refuse_bad_page_size(monkeypatch):
    monkeypatch.setattr(auth, "_client", Library().client())
    async with Client(served()) as client:
        tools = {t.name: t for t in await client.list_tools()}
        for name in ("album_metadata_sample", "immich_health", "immich_asset_tags"):
            assert tools[name].annotations.readOnlyHint is True
        listed = await client.call_tool("album_metadata_sample", {"limit": 1})
        assert listed.structured_content["records"][0]["albumName"]
        monkeypatch.setenv("IMMICH_PAGE_SIZE", "1001")
        with pytest.raises(Exception, match="PAGE_SIZE_INVALID"):
            await client.call_tool("album_metadata_sample", {"limit": 1})
        monkeypatch.setenv("IMMICH_PAGE_SIZE", "0")
        with pytest.raises(Exception, match="PAGE_SIZE_INVALID"):
            await client.call_tool("album_metadata_sample", {"limit": 1})
