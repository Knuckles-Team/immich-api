"""Phase I0: the connector refuses a server newer than the pinned schema."""

import pytest

from tests.recorded_library import Library, version


@pytest.mark.spec("CONN-IMMICH-API-R009.1")
def test_unpinned_server_version_refuses_before_data_request():
    library = Library(server=version(minor=3))
    client = library.client()
    with pytest.raises(ValueError, match="SERVER_VERSION_UNPINNED"):
        client.execute("albums", {"action": "getAllAlbums"})
    assert len(library.requests) == 1
    assert library.requests[0].url.path == "/api/server/version"
    assert library.data_requests() == []


@pytest.mark.spec("CONN-IMMICH-API-R009.1")
def test_a_pinned_server_reads_the_version_once():
    library = Library(server=version(patch=9))
    client = library.client()
    for _ in range(2):
        assert client.execute("albums", {"action": "getAllAlbums"})["status"] == 200
    paths = [r.url.path for r in library.requests]
    assert paths == ["/api/server/version", "/api/albums", "/api/albums"]


@pytest.mark.spec("CONN-IMMICH-API-R009.1")
def test_version_reads_never_wait_on_the_pin():
    library = Library(server=version(major=4))
    client = library.client()
    assert client.execute("server", {"action": "getServerVersion"})["status"] == 200
    assert client.execute("server", {"action": "pingServer"})["status"] == 200
