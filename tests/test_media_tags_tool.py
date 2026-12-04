"""The asset tag producer tool returns extracted tags with their revision."""

import pytest
from fastmcp import Client

import immich_api.auth as auth
from immich_api.mcp_server import build_server
from tests.recorded_library import FIRST, SECOND, Library, asset, tag

TAGS = [
    tag("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa", "beach", "Trips/beach"),
    tag("bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb", "dog", "dog"),
]


def served():
    return build_server(command_args=["--transport", "stdio", "--auth-type", "none"])


@pytest.mark.spec("CONN-IMMICH-API-R008")
@pytest.mark.asyncio
async def test_tool_returns_extracted_tags_with_revision(monkeypatch):
    monkeypatch.setenv("IMMICH_API_CLASSIFIER_MODEL", "clip-test")
    library = Library(
        assets=[
            asset(FIRST, "2026-01-01T00:00:00Z"),
            asset(SECOND, "2026-01-01T00:00:00Z", type="VIDEO"),
        ],
        tags=TAGS,
        denied={"99999999-9999-4999-8999-999999999999"},
    )
    monkeypatch.setattr(auth, "_client", library.client())
    async with Client(served()) as client:
        tool = next(
            t for t in await client.list_tools() if t.name == "immich_asset_tags"
        )
        assert tool.annotations.readOnlyHint is True
        answer = (await client.call_tool("immich_asset_tags", {"asset_id": FIRST})).data
        assert answer["producer_id"] == "immich-ml"
        assert answer["producer_revision"] == "3.2.2+clip-test"
        assert sorted(t["label"] for t in answer["tags"]) == ["Trips/beach", "dog"]
        assert {t["origin"] for t in answer["tags"]} == {"extracted"}
        assert {t["media_item"] for t in answer["tags"]} == {FIRST}
        with pytest.raises(Exception, match="MODALITY_UNSUPPORTED"):
            await client.call_tool("immich_asset_tags", {"asset_id": SECOND})
        with pytest.raises(Exception, match="TAG_UNAUTHORIZED"):
            await client.call_tool(
                "immich_asset_tags",
                {"asset_id": "99999999-9999-4999-8999-999999999999"},
            )
