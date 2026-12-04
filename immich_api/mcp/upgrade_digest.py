"""Read-only upgrade check: the published schema against the pinned digest."""

import hashlib
import json
import time

from fastmcp import FastMCP
from scion_sdk.config import setting
from scion_sdk.mcp.concurrency import run_blocking

from ..album_metadata import SOURCE_SHA256
from ..auth import get_client
from ..openapi_response import read_body
from ..openapi_runtime import CONTRACT, MAX_BYTES


def operation_ids(schema: dict) -> set[str]:
    """Every operation id a published OpenAPI document declares."""
    return {
        operation["operationId"]
        for item in schema.get("paths", {}).values()
        for operation in item.values()
        if isinstance(operation, dict) and "operationId" in operation
    }


def fetch_published_schema(client, path: str) -> bytes:
    """Read one bounded document from the configured origin, without redirects."""
    deadline = time.monotonic() + 60
    with client.session.stream("GET", path, follow_redirects=False) as response:
        if not 200 <= response.status_code < 300:
            raise RuntimeError(f"Provider returned HTTP {response.status_code}")
        return bytes(read_body(response, MAX_BYTES, deadline=deadline))


def compare(published: bytes) -> dict:
    """Digest and operation-id comparison; the pin is read, never written."""
    digest = hashlib.sha256(published).hexdigest()
    ids = operation_ids(json.loads(published))
    pinned = set(CONTRACT["operations"])
    added, removed = sorted(ids - pinned), sorted(pinned - ids)
    return {
        "result": "match"
        if digest == SOURCE_SHA256 and not (added or removed)
        else "mismatch",
        "pinned_digest": SOURCE_SHA256,
        "published_digest": digest,
        "added": added,
        "removed": removed,
        "added_count": len(added),
        "removed_count": len(removed),
    }


def register_upgrade_digest_tools(mcp: FastMCP):
    @mcp.tool(
        tags={"upgrade_digest", "read-only"},
        annotations={
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": True,
        },
    )
    async def immich_upgrade_digest() -> dict:
        """Compare the server's published schema with the pinned schema digest.

        Lists the operation ids added and removed and returns match or
        mismatch with both counts. It never changes the pin; a new pin needs a
        reviewed change that passes the operation parity test.
        """
        path = setting("IMMICH_API_SCHEMA_PATH", "/api/spec.json")
        published = await run_blocking(fetch_published_schema, get_client(), path)
        return compare(published)
