"""Read-only health tool: reachability, server version and the pin."""

import httpx
from fastmcp import FastMCP
from fastmcp.exceptions import ToolError
from scion_sdk.mcp.concurrency import run_blocking

from ..album_metadata import SOURCE_SHA256
from ..auth import get_client
from ..version_pin import PINNED_SERVER_VERSION, version_text


def register_health_tools(mcp: FastMCP):
    @mcp.tool(
        tags={"health", "read-only"},
        annotations={
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": True,
        },
    )
    async def immich_health() -> dict:
        """Ping the library and read its version; an unreachable server refuses.

        Returns ok, server_version, pinned_version and schema_digest. A dead
        address refuses with LIBRARY_UNREACHABLE.
        """
        client = get_client()
        try:
            ping = await run_blocking(
                client.execute, "server", {"action": "pingServer"}
            )
            version = await run_blocking(
                client.execute, "server", {"action": "getServerVersion"}
            )
        except (httpx.HTTPError, OSError):
            raise ToolError("LIBRARY_UNREACHABLE") from None
        return {
            "ok": ping["data"].get("res") == "pong",
            "server_version": version_text(version["data"]),
            "pinned_version": PINNED_SERVER_VERSION,
            "schema_digest": SOURCE_SHA256,
        }
