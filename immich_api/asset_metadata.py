"""Bounded projection of asset change records; no network or graph work."""

from __future__ import annotations

import hashlib
import json
import re
from uuid import UUID

from .album_metadata import property_targets

_FIELDS = (
    "type",
    "originalMimeType",
    "fileCreatedAt",
    "updatedAt",
    "isFavorite",
    "isArchived",
    "isTrashed",
    "visibility",
    "width",
    "height",
)
_DURATION = re.compile(r"(\d+):(\d{2}):(\d{2})(?:\.\d+)?")


def _seconds(duration):
    """Whole seconds of the provider's ``H:MM:SS.ffffff`` duration, else nothing."""
    if isinstance(duration, int) and not isinstance(duration, bool):
        return duration
    match = _DURATION.fullmatch(duration) if isinstance(duration, str) else None
    if match is None:
        return None
    hours, minutes, seconds = (int(part) for part in match.groups())
    return hours * 3600 + minutes * 60 + seconds


def project_asset(record: dict) -> dict:
    """Keep only declared fields; paths, owners, people and checksums never leave."""
    record_id = record.get("id")
    if not isinstance(record_id, str) or UUID(record_id).version != 4:
        raise ValueError("asset requires a stable UUID v4 identity")
    if not isinstance(record.get("updatedAt"), str):
        raise ValueError("asset requires an update timestamp")
    projected = {"id": record_id}
    projected.update({k: record[k] for k in _FIELDS if record.get(k) is not None})
    seconds = _seconds(record.get("duration"))
    if seconds is not None:
        projected["duration"] = seconds
    return projected


def asset_graph_properties(projected: dict) -> dict[str, str | int | bool]:
    """Map projected provider fields to the actual ontology predicate keys."""
    targets = property_targets("ImmichAsset")
    return {targets[field]: value for field, value in projected.items()}


def asset_digest(projected: dict) -> str:
    """SHA-256 over the canonical JSON of the mapped fields."""
    body = json.dumps(projected, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(body.encode()).hexdigest()
