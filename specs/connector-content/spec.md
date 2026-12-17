# CONN-IMMICH-API-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.media.immich-api — immich-api

Owner: immich-api. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `immich` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `immich` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-IMMICH-API-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Test: `tests/test_default_content_surfaces.py::test_default_content_surfaces`.

### Edge Cases

- If `CONN-IMMICH-API-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.

## Requirements

- **FR-001**: Default content. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R001`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R001`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The Immich classes join with the classes other fleet connectors serve through the shared core classes their ontologies extend. Each competency question joins them with the classes of at least two other fleet connectors.

### CQ-1 Which Immich albums and media libraries hold the same media that jellyfin-mcp and arr-mcp also list?

- Join keys: the shared core classes `core:Album` and `core:MediaLibrary`; the album or library name that each connector reports
- OWL: `ImmichAlbum` is a `core:Album` and `ImmichLibrary` is a `core:MediaLibrary`, the same classes the jellyfin-mcp and arr-mcp ontologies extend
- SHACL: an album or library carries one name and one source identifier
- UQL: SELECT ?a ?l WHERE { ?a a core:Album ; core:name ?n . ?l a core:MediaLibrary ; core:name ?n }

### CQ-2 Which Immich assets are the same capture that archivebox-api stores as a web snapshot blob or audio-transcriber stores as a recording?

- Join keys: the shared core class `core:AssetOccurrence` and the content digest of the stored bytes
- OWL: `ImmichAsset` is a `core:AssetOccurrence`; archivebox-api and audio-transcriber hang their captures and recordings off the same class
- SHACL: an asset occurrence carries one source identifier and one content digest; the connector never stores the bytes
- UQL: SELECT ?a ?o WHERE { ?a a core:AssetOccurrence ; core:contentDigest ?d . ?o a core:AssetOccurrence ; core:contentDigest ?d }

### CQ-3 Which Immich users are the same account that okta-agent and documentdb-mcp name as an identity user?

- Join keys: the shared core class `core:IdentityUser` and the user's source identifier
- OWL: `ImmichUser` is a `core:IdentityUser`, the class the okta-agent and documentdb-mcp ontologies also extend
- SHACL: an identity user carries one source identifier
- UQL: SELECT ?u ?v WHERE { ?u a core:IdentityUser . ?v a core:IdentityUser . FILTER(?u != ?v) }
