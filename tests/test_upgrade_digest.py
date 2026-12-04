"""Phase I6: the upgrade digest compares the published schema with the pin."""

import json

import pytest
from fastmcp import Client

import immich_api.auth as auth
from immich_api.mcp_server import build_server
from tests.recorded_library import PUBLISHED, Library


def served():
    return build_server(command_args=["--transport", "stdio", "--auth-type", "none"])


async def digest(monkeypatch, schema):
    monkeypatch.setattr(auth, "_client", Library(schema=schema).client())
    async with Client(served()) as client:
        return (await client.call_tool("immich_upgrade_digest", {})).data


@pytest.mark.spec("CONN-IMMICH-API-R009.7")
@pytest.mark.asyncio
async def test_mismatch_lists_added_and_removed_operations(monkeypatch):
    from immich_api.openapi_runtime import CONTRACT

    pinned = PUBLISHED.read_bytes()
    same = await digest(monkeypatch, pinned)
    assert same["result"] == "match"
    assert same["added"] == [] and same["removed"] == []

    newer = json.loads(pinned)
    removed = sorted(CONTRACT["operations"])[0]
    for item in newer["paths"].values():
        for operation in item.values():
            if isinstance(operation, dict) and operation.get("operationId") == removed:
                operation["operationId"] = "brandNewOperation"
    answer = await digest(monkeypatch, json.dumps(newer).encode())
    assert answer["result"] == "mismatch"
    assert answer["added"] == ["brandNewOperation"]
    assert answer["removed"] == [removed]
    assert (answer["added_count"], answer["removed_count"]) == (1, 1)
    assert answer["pinned_digest"] != answer["published_digest"]
