"""CONN-IMMICH-API-R012: the asset tag read maps only its declared denial statuses; every other status refuses."""

from __future__ import annotations

import httpx
import pytest

from immich_api.media_tags import asset_tags
from tests.recorded_library import FIRST, Library, asset, tag

pytestmark = pytest.mark.spec("CONN-IMMICH-API-R012")

TAGS = [tag("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa", "beach", "Trips/beach")]


class _Answering(Library):
    """A library whose asset route answers one chosen error status."""

    def __init__(self, status: int) -> None:
        super().__init__(assets=[asset(FIRST, "2026-01-01T00:00:00Z")], tags=TAGS)
        self.status = status

    def _asset(self, asset_id):
        return httpx.Response(self.status, json={"message": "answer"})


async def _read(status: int):
    return await asset_tags(_Answering(status).client(), FIRST)


@pytest.mark.asyncio
@pytest.mark.parametrize("status", [401, 403, 404])
async def test_a_declared_denial_status_is_the_caller_may_not_read(status):
    with pytest.raises(PermissionError, match="may not read") as raised:
        await _read(status)
    assert isinstance(raised.value.__cause__, RuntimeError)
    assert f"HTTP {status}" in str(raised.value.__cause__)


@pytest.mark.asyncio
@pytest.mark.parametrize("status", [301, 400, 408, 409, 422, 429, 500, 503])
async def test_every_other_status_refuses_and_is_never_read_as_a_denial(status):
    with pytest.raises(RuntimeError, match=f"HTTP {status}") as raised:
        await _read(status)
    assert not isinstance(raised.value, PermissionError)


@pytest.mark.asyncio
async def test_a_readable_asset_returns_its_tags():
    library = Library(assets=[asset(FIRST, "2026-01-01T00:00:00Z")], tags=TAGS)
    answer = await asset_tags(library.client(), FIRST)
    assert [t["label"] for t in answer["tags"]] == ["Trips/beach"]
