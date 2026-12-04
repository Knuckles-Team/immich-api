"""Typed tags the library stored for one asset, through the SDK producer contract."""

from __future__ import annotations

import hashlib
import re

from scion_sdk.adapters.media_tags import (
    MediaInput,
    MediaTagProducer,
    provenance_digest,
    tag_media,
)
from scion_sdk.config import setting
from scion_sdk.mcp.concurrency import run_blocking

from .version_pin import version_text

PRODUCER_ID = "immich-ml"
TAXONOMY_ID = "immich-tags"
TAXONOMY_VERSION = "1"
_DENIED = re.compile(r"HTTP (401|403|404)\b")


def producer_for(server_version: str) -> MediaTagProducer:
    """The producer: the server version plus the classifier model name."""
    model = setting("IMMICH_API_CLASSIFIER_MODEL", "clip")
    return MediaTagProducer(
        producer_id=PRODUCER_ID,
        producer_revision=f"{server_version}+{model}",
        input_modalities=("image", "thumbnail"),
        taxonomy_id=TAXONOMY_ID,
        taxonomy_version=TAXONOMY_VERSION,
    )


def media_input(asset: dict) -> MediaInput:
    """What the SDK may know of the asset: identity, revision, size, never bytes."""
    exif = asset.get("exifInfo") or {}
    revision = asset["updatedAt"]
    basis = f"{asset['id']}|{asset.get('checksum') or revision}"
    return MediaInput(
        media_item=asset["id"],
        media_revision=revision,
        modality=str(asset.get("type", "")).lower(),
        size_bytes=int(exif.get("fileSizeInByte") or 0),
        width_px=int(asset.get("width") or exif.get("exifImageWidth") or 0),
        height_px=int(asset.get("height") or exif.get("exifImageHeight") or 0),
        input_digest=hashlib.sha256(basis.encode()).hexdigest(),
    )


def _raw_tags(producer, media, asset):
    return [
        {
            "media_item": media.media_item,
            "media_revision": media.media_revision,
            "taxonomy_id": TAXONOMY_ID,
            "taxonomy_version": TAXONOMY_VERSION,
            "object_or_context": "object",
            "label": tag["value"] if tag.get("value") else tag["name"],
            "confidence": 1.0,
            "evidence_ref": f"immich:tag/{tag['id']}",
            "opaque_producer_id": PRODUCER_ID,
            "producer_revision": producer.producer_revision,
            "provenance_digest": provenance_digest(
                media.input_digest,
                producer,
                TAXONOMY_ID,
                tag["value"] if tag.get("value") else tag["name"],
                1.0,
            ),
            "origin": "extracted",
        }
        for tag in asset.get("tags") or []
    ]


async def asset_tags(client, asset_id: str) -> dict:
    """Read the asset with the caller's own access and return its stored tags."""
    version = await run_blocking(
        client.execute, "server", {"action": "getServerVersion"}
    )
    producer = producer_for(version_text(version["data"]))
    try:
        answer = await run_blocking(
            client.execute,
            "assets",
            {"action": "getAssetInfo", "path": {"id": asset_id}},
        )
    except RuntimeError as error:
        if _DENIED.search(str(error)):
            raise PermissionError("the caller may not read this asset") from error
        raise
    asset = answer["data"]
    media = media_input(asset)

    async def call(item):
        return _raw_tags(producer, item, asset)

    tags = await tag_media(producer, media, call, registered=frozenset({PRODUCER_ID}))
    return {
        "asset_id": asset_id,
        "producer_id": producer.producer_id,
        "producer_revision": producer.producer_revision,
        "tags": [tag.model_dump(mode="json") for tag in tags],
    }
