"""A recorded Immich library served over a mock transport, for the pilot phases."""

import json
from pathlib import Path

import httpx

from immich_api.openapi_runtime import OpenApiClient

CASES = json.loads(
    (Path(__file__).parent / "fixtures/operation-cases.json").read_text()
)
ASSET = CASES["getAssetInfo"]["result"]["data"]
ALBUM = CASES["getAllAlbums"]["result"]["data"][0]
FIRST = "11111111-1111-4111-8111-111111111111"
SECOND = "22222222-2222-4222-8222-222222222222"
THIRD = "33333333-3333-4333-8333-333333333333"
PUBLISHED = Path(__file__).parents[1] / "api-spec/immich.openapi.json"


def asset(asset_id, updated, **fields):
    return {**ASSET, "id": asset_id, "updatedAt": updated, **fields}


def tag(tag_id, name, value):
    stamp = "2026-01-01T00:00:00Z"
    return {
        "id": tag_id,
        "name": name,
        "value": value,
        "createdAt": stamp,
        "updatedAt": stamp,
    }


def version(minor=2, major=3, patch=2):
    return {"major": major, "minor": minor, "patch": patch, "prerelease": 0}


class Library:
    """Serve recorded answers by route and remember every request."""

    def __init__(self, *, server=None, assets=(), tags=(), schema=None, denied=()):
        self.server = server or version()
        self.assets = list(assets)
        self.tags = list(tags)
        self.schema = schema
        self.denied = set(denied)
        self.requests = []

    def data_requests(self):
        return [r for r in self.requests if not r.url.path.startswith("/api/server")]

    def respond(self, request):
        self.requests.append(request)
        path = request.url.path
        if path == "/api/server/ping":
            return httpx.Response(200, json={"res": "pong"})
        if path == "/api/server/version":
            return httpx.Response(200, json=self.server)
        if path == "/api/spec.json":
            return httpx.Response(200, content=self.schema)
        if path == "/api/albums":
            return httpx.Response(200, json=[ALBUM])
        if path.startswith("/api/assets/"):
            return self._asset(path.rsplit("/", 1)[1])
        if path == "/api/search/metadata":
            return self._search(json.loads(request.content))
        return httpx.Response(404)

    def _asset(self, asset_id):
        if asset_id in self.denied:
            return httpx.Response(403, json={"message": "forbidden"})
        found = next(a for a in self.assets if a["id"] == asset_id)
        return httpx.Response(200, json={**found, "tags": self.tags})

    def _search(self, body):
        after = body.get("updatedAfter")
        rows = [a for a in self.assets if after is None or a["updatedAt"] > after]
        size, start = body["size"], int(body.get("cursor") or 0)
        chunk = rows[start : start + size]
        more = len(rows) > start + size
        return httpx.Response(
            200,
            json={
                "albums": {"count": 0, "facets": [], "items": [], "total": 0},
                "assets": {
                    "count": len(chunk),
                    "facets": [],
                    "items": chunk,
                    "total": len(rows),
                    "nextPage": None,
                    "nextCursor": str(start + size) if more else None,
                },
            },
        )

    def client(self, *, pin=True, writes=True):
        client = OpenApiClient(
            "https://library.example.invalid",
            httpx.Auth(),
            credential_scheme="bearer",
            write_mode="read-write" if writes else "read-only",
            transport=httpx.MockTransport(self.respond),
        )
        client.pin_version = pin
        return client
