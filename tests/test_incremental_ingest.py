"""Phases I3 and I4: incremental ingest by cursor, and the no-op replay."""

import asyncio
from types import SimpleNamespace

import pytest

from immich_api.kg_ingest import SyncState, ingest_changes
from tests.recorded_library import FIRST, SECOND, THIRD, Library, asset


class FakeIngest:
    def __init__(self, fail=False):
        self.calls = []
        self.fail = fail

    async def submit(self, binding, changes):
        if self.fail:
            raise RuntimeError("submission refused")
        self.calls.append((binding, changes))
        return SimpleNamespace(affected_count=len(changes.entities))


def library():
    return Library(
        assets=[
            asset(FIRST, "2026-01-01T00:00:00Z"),
            asset(SECOND, "2026-01-02T00:00:00Z"),
            asset(THIRD, "2026-01-03T00:00:00Z"),
        ]
    )


def run(state, lib, ingest, **options):
    return asyncio.run(
        ingest_changes(
            state,
            source_scope="fixture.account",
            ingest=ingest,
            client=lib.client(pin=False),
            **options,
        )
    )


@pytest.mark.spec("CONN-IMMICH-API-R009.4")
def test_cursor_advances_only_after_accepted_submission(monkeypatch):
    monkeypatch.setenv("IMMICH_PAGE_SIZE", "2")
    lib, ingest = library(), FakeIngest()
    first = run(SyncState(), lib, ingest)
    assert first.submitted == 3
    assert first.state.cursor == "2026-01-03T00:00:00Z"
    assert [r.url.path for r in lib.requests] == ["/api/search/metadata"] * 2
    binding, changes = ingest.calls[0]
    assert binding.connector == "immich"
    assert binding.stream.startswith("asset-changes:")
    assert {e.node_type for e in changes.entities} == {"ImmichAsset"}
    assert "immichAssetId" in changes.entities[0].properties
    assert not any("Path" in key for key in changes.entities[0].properties)

    lib.assets.append(
        asset("44444444-4444-4444-8444-444444444444", "2026-01-04T00:00:00Z")
    )
    failing = FakeIngest(fail=True)
    with pytest.raises(RuntimeError):
        run(first.state, lib, failing)
    assert first.state.cursor == "2026-01-03T00:00:00Z"
    second = run(first.state, lib, ingest)
    assert second.submitted == 1
    assert second.state.cursor == "2026-01-04T00:00:00Z"


@pytest.mark.spec("CONN-IMMICH-API-R009.5")
def test_replay_of_unchanged_page_submits_nothing():
    lib, ingest = library(), FakeIngest()
    first = run(SyncState(), lib, ingest)
    replay = run(SyncState(cursor=None, digests=first.state.digests), lib, ingest)
    assert replay.submitted == 0
    assert replay.receipt is None
    assert replay.state.cursor is None
    assert len(ingest.calls) == 1
    lib.assets[1] = asset(SECOND, "2026-01-02T00:00:00Z", isFavorite=False)
    edited = run(SyncState(cursor=None, digests=first.state.digests), lib, ingest)
    assert edited.submitted == 1
    assert [e.id for e in ingest.calls[1][1].entities] == [SECOND]
