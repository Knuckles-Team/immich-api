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
- **FR-002**: Immich Operator agent. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R002`.
- **FR-003**: Immich Album Review agent. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R003`.
- **FR-004**: Immich Asset Metadata agent: inspect metadata for one explicitly selected Immich asset ID. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R004`.
- **FR-005**: Immich Person Record agent. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R005`.
- **FR-006**: Immich Specialist agent. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R006`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R001`.
- **SC-002**: The prompt `immich-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R002`.
- **SC-003**: The prompt `immich_album_review` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R003`.
- **SC-004**: The prompt `immich_asset_metadata` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R004`.
- **SC-005**: The prompt `immich_person_record` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R005`.
- **SC-006**: The prompt `immich_specialist` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-IMMICH-API-CONNECTOR-CONTENT-R006`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R003` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R004` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R005` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The photo library classes join with the classes other fleet connectors serve through the shared identities below. Each competency question joins this connector's classes with the classes served by at least two other fleet connectors.

### CQ-1 Which library assets does the media server or the file store also hold?

- Join keys: the asset identity and the media key of the content
- OWL: ImmichAsset is a subclass of core:SourceRecord
- SHACL: every asset names a UUID identity and an update time
- UQL: SELECT ?a WHERE { ?a a imm:ImmichAsset }

The join properties the ontology declares for this question:

- `:immichAssetPeople` joins `:ImmichAsset` onto `:ImmichPersonRecord`.

### CQ-2 Which people records of the library match the contacts of the directory and the address book?

- Join keys: the person record identity
- OWL: ImmichPersonRecord is a subclass of core:SourceRecord; no equivalence to a real person is inferred
- SHACL: every person record names its identity
- UQL: SELECT ?p WHERE { ?p a imm:ImmichPersonRecord }

The join properties the ontology declares for this question:

- `:immichAssetPeople` joins `:ImmichAsset` onto `:ImmichPersonRecord`.

### CQ-3 Which albums group the assets that another library also names?

- Join keys: the album identity and the asset identity
- OWL: ImmichAlbum groups ImmichAsset
- SHACL: every album names its owner scope
- UQL: SELECT ?al ?a WHERE { ?al a imm:ImmichAlbum }

The join properties the ontology declares for this question:

- `:immichAssetPeople` joins `:ImmichAsset` onto `:ImmichPersonRecord`.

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
