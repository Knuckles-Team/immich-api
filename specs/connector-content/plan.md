# CONN-IMMICH-API-CONNECTOR-CONTENT — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

`pyproject.toml` declares `immich` as the connector identity. `create_mcp_server` resolves the packaged content of `immich_api` from it.

## Technical Context

- **Language/Version**: Python 3.14 (floor 3.12)
- **Primary Dependencies**: scion-sdk, fastmcp
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest; the proof level each row names
- **Target Platform**: Linux containers
- **Project Type**: connector (MCP server)
- **Performance Goals**: N/A
- **Constraints**: one tool per API operation; shared capabilities come from the SDK
- **Scale/Scope**: 1 rows

## Constitution Check

- One owner per concept: pass. The connector owns one external system's calls, mappings and tools only.
- Connectors depend on the SDK and are called through arbora: pass.
- No ratchets: pass. The rows add no suppression.

## Project Structure

```text
pyproject.toml  existing
tests/test_default_content_surfaces.py  existing
immich_api/mcp_server.py  existing
```

## Phase 0: Research

No unknowns. Each row names the code it touches.

## Phase 1: Design

The rows are delivered in place; the design is the caller chain below.

1. **Owner.** The immich connector owns its agent prompts and their rows; no other repository serves them.
2. **Cohesion.** Each prompt sits beside its skill and its row; the prompt text changes with the skill it routes to.
3. **Dependency direction.** Prompts name only tools and skills of this package; nothing points outward.
4. **Interface depth.** None: a prompt file is served as is and no new abstraction is added.
5. **Special cases.** None: the operator prompt routes to the narrowest skill, so no separate router prompt exists.
6. **State.** None: a prompt holds no lifecycle.
7. **Environment.** None: nothing varies per deployment.

## Phase 2: Task approach

`tasks.md` holds one task line per row, producer first.

## Complexity Tracking

None. The constitution check passed.

## Build contract

The repository pre-commit hooks apply: `spec-standard`, `spec-status`, `ruff-format`. Each row names its proving test. No suppression and no duplicate implementation.

## Production caller chain

1. `CONN-IMMICH-API-CONNECTOR-CONTENT-R001`: the `immich = immich_api:connector` entry point in `pyproject.toml` -> `immich_api/__init__.py::connector` (Connector(tools="immich_api.mcp")) -> `immich_api/mcp_server.py::get_mcp_instance` (line 15), which passes `ConnectorContent.for_package("immich_api", ...)` to `create_mcp_server`.
2. `CONN-IMMICH-API-CONNECTOR-CONTENT-R002`: MCP `prompts/list` -> `immich_api/prompts/immich-operator.json` served by the SDK from the package.
3. `CONN-IMMICH-API-CONNECTOR-CONTENT-R003`: MCP `prompts/list` -> `immich_api/prompts/immich_album_review.json` served by the SDK from the package.
4. `CONN-IMMICH-API-CONNECTOR-CONTENT-R004`: MCP `prompts/list` -> `immich_api/prompts/immich_asset_metadata.json` served by the SDK from the package.
5. `CONN-IMMICH-API-CONNECTOR-CONTENT-R005`: MCP `prompts/list` -> `immich_api/prompts/immich_person_record.json` served by the SDK from the package.
6. `CONN-IMMICH-API-CONNECTOR-CONTENT-R006`: MCP `prompts/list` -> `immich_api/prompts/immich_specialist.json` served by the SDK from the package.

## Cross-repo seams

none. The cited owner rows are library capabilities the connector calls in process; spec.md names them.
