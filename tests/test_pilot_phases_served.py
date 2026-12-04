"""The pilot phases I0 to I6 run in order against one recorded library."""

import pytest
from fastmcp import Client

import immich_api.auth as auth
from immich_api.kg_ingest import SyncState, ingest_changes
from immich_api.mcp_server import build_server
from tests.recorded_library import FIRST, PUBLISHED, SECOND, Library, asset
from tests.test_incremental_ingest import FakeIngest


@pytest.mark.spec("CONN-IMMICH-API-R009")
@pytest.mark.asyncio
async def test_phases_run_in_order_against_recorded_library(monkeypatch):
    monkeypatch.setenv("IMMICH_PAGE_SIZE", "1")
    library = Library(
        assets=[
            asset(FIRST, "2026-01-01T00:00:00Z"),
            asset(SECOND, "2026-01-02T00:00:00Z"),
        ],
        schema=PUBLISHED.read_bytes(),
    )
    client = library.client()
    monkeypatch.setattr(auth, "_client", client)
    server = build_server(command_args=["--transport", "stdio", "--auth-type", "none"])
    async with Client(server) as mcp:
        health = (await mcp.call_tool("immich_health", {})).data
        assert health["ok"] and health["server_version"] == health["pinned_version"]
        sample = await mcp.call_tool("album_metadata_sample", {"limit": 1})
        assert sample.structured_content["records"]
        ingest = FakeIngest()
        first = await ingest_changes(
            SyncState(), source_scope="pilot.account", ingest=ingest, client=client
        )
        replay = await ingest_changes(
            SyncState(digests=first.state.digests),
            source_scope="pilot.account",
            ingest=ingest,
            client=client,
        )
        digest = (await mcp.call_tool("immich_upgrade_digest", {})).data
    assert (first.submitted, replay.submitted) == (2, 0)
    assert digest["result"] == "match"
    paths = [r.url.path for r in library.requests]
    assert paths[:3] == [
        "/api/server/ping",
        "/api/server/version",
        "/api/server/version",
    ]
    assert paths.count("/api/server/version") == 2
    assert paths.index("/api/albums") < paths.index("/api/search/metadata")
    assert paths.index("/api/search/metadata") < paths.index("/api/spec.json")
