"""The served effects and the closed models are declared, enumerated and bound.

Row CONN-IMMICH-API-R013: every read tool returning configuration or
credential-capable data has a closed named output model; value-bearing tools
are destructive; every write tool is explicitly declared destructive.
"""

import asyncio
import secrets

import pytest
from fastmcp import Client
from scion_sdk.mcp.destructive import is_declared_destructive

from immich_api.album_metadata import AlbumMetadata, project_album
from immich_api.api import ApiClientSystem
from immich_api.effect_declarations import TOOL_EFFECTS
from immich_api.mcp_server import build_server

EFFECTS = {"read", "destructive"}


def served():
    return build_server(command_args=["--transport", "stdio", "--auth-type", "none"])


async def _served_tools():
    async with Client(served()) as client:
        return {tool.name: tool for tool in await client.list_tools()}


@pytest.fixture
def extra_secret():
    """A secret-shaped value minted at run time; never a committed literal."""
    return secrets.token_hex(16)


# spec: CONN-IMMICH-API-R013
@pytest.mark.spec("CONN-IMMICH-API-R013")
def test_every_served_tool_has_a_declared_effect():
    """The explicit table names every served tool and the effects it serves."""
    tools = asyncio.run(_served_tools())
    assert set(TOOL_EFFECTS) == set(tools), (
        f"undeclared served tools: {sorted(set(tools) - set(TOOL_EFFECTS))}; "
        f"stale table entries: {sorted(set(TOOL_EFFECTS) - set(tools))}"
    )
    for name, effect in TOOL_EFFECTS.items():
        assert effect in EFFECTS, f"{name} declares an unknown effect {effect!r}"
        annotations = tools[name].annotations
        if effect == "destructive":
            assert annotations.read_only_hint is False, f"{name} must not read"
            assert annotations.destructive_hint is True, f"{name} must be destructive"
        else:
            assert annotations.read_only_hint is True, f"{name} must be a read"
            assert annotations.destructive_hint is False, f"{name} must not be write"


# spec: CONN-IMMICH-API-R013
@pytest.mark.spec("CONN-IMMICH-API-R013")
def test_every_write_tool_carries_an_explicit_declaration():
    """Every destructive facade is declared on its Api method; reads are not."""
    for name, effect in TOOL_EFFECTS.items():
        if not name.endswith("_operations"):
            continue
        method = getattr(ApiClientSystem, name, None)
        if effect == "destructive":
            assert method is not None, f"{name} has no Api method to declare"
            assert is_declared_destructive(method), f"{name} lacks its declaration"
        else:
            assert method is None or not is_declared_destructive(method), (
                f"{name} is a read but carries a destructive declaration"
            )


# spec: CONN-IMMICH-API-R013
@pytest.mark.spec("CONN-IMMICH-API-R013")
def test_configuration_tools_are_declared_destructive():
    """The configuration tools are destructive, never silent credential reads."""
    for name in ("config_public_operations", "config_user_operations"):
        assert TOOL_EFFECTS[name] == "destructive", f"{name} must be destructive"
        method = getattr(ApiClientSystem, name)
        assert is_declared_destructive(method), f"{name} lacks its declaration"


# spec: CONN-IMMICH-API-R013
@pytest.mark.spec("CONN-IMMICH-API-R013")
def test_allowlist_model_drops_an_undeclared_field(extra_secret):
    """The closed projection keeps its fields and drops an extra secret."""
    record = {
        "id": "11111111-1111-4111-8111-111111111111",
        "albumName": "Trips",
        "assetCount": 3,
        "shared": False,
        "hasSharedLink": False,
        "createdAt": "2026-01-01T00:00:00Z",
        "updatedAt": "2026-01-01T00:00:00Z",
        "serviceToken": extra_secret,
    }
    projected = project_album(record)
    assert "serviceToken" not in projected, "the allowlist leaked an undeclared field"
    assert extra_secret not in projected.values(), "the secret value leaked"
    assert set(projected) == set(AlbumMetadata.__annotations__), (
        "the projection must keep exactly its declared fields"
    )
    secret_shaped = {"secret", "token", "password", "key", "credential"}
    assert secret_shaped.isdisjoint(projected), "a projected field is secret-shaped"
