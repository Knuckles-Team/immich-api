"""Read-only producer tool: the tags the library stored for one asset."""

from typing import Annotated

from fastmcp import FastMCP
from fastmcp.exceptions import ToolError
from pydantic import Field
from scion_sdk.adapters.media_tags import MediaTagRefusal, MediaTagRefusalCode

from ..auth import get_client
from ..media_tags import asset_tags


def register_asset_tags_tools(mcp: FastMCP):
    @mcp.tool(
        tags={"asset_tags", "read-only"},
        annotations={
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": True,
        },
    )
    async def immich_asset_tags(
        asset_id: Annotated[str, Field(pattern=r"^[0-9a-fA-F-]{36}$")],
    ) -> dict:
        """Return the tags the library stored for one asset the caller may read.

        Every tag has origin extracted; the producer is immich-ml and its
        revision is the server version plus the classifier model name. The
        modalities are image and thumbnail. An asset the caller cannot read
        refuses with TAG_UNAUTHORIZED.
        """
        try:
            return await asset_tags(get_client(), asset_id)
        except MediaTagRefusal as refusal:
            raise ToolError(refusal.code.value) from None
        except PermissionError:
            raise ToolError(MediaTagRefusalCode.TAG_UNAUTHORIZED.value) from None
