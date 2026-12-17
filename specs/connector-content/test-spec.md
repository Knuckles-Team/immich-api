# CONN-IMMICH-API-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R002` | `tests/test_agent_rows.py` | The prompt `immich-operator` has exactly one row and the row names only tools the prompt holds. |
| T-003 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R003` | `tests/test_agent_rows.py` | The prompt `immich_album_review` has exactly one row and the row names only tools the prompt holds. |
| T-004 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R004` | `tests/test_agent_rows.py` | The prompt `immich_asset_metadata` has exactly one row and the row names only tools the prompt holds. |
| T-005 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R005` | `tests/test_agent_rows.py` | The prompt `immich_person_record` has exactly one row and the row names only tools the prompt holds. |
| T-006 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R006` | `tests/test_agent_rows.py` | The prompt `immich_specialist` has exactly one row and the row names only tools the prompt holds. |
| T-007 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R007` | `tests/test_connector_declaration.py::test_the_declaration_names_only_what_the_connector_serves` | Test: every named tool and parameter is served. |

## Row test entries

- `CONN-IMMICH-API-CONNECTOR-CONTENT-R001.1`: `tests/test_default_content_surfaces.py::test_default_content_surfaces` must observe the production server still listing the packaged prompts and rendering `contracts.ttl` from the split declaration modules.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-IMMICH-API-CONNECTOR-CONTENT-R001.1` | n/a: the split changes no input handling | n/a: the declaration modules import only the SDK contract vocabulary | n/a: the declarations are literal tuples read at load time; no shared mutable state | n/a: a module that cannot be imported fails the server start, never a partial surface | n/a: the declarations are static literal data | n/a: the declaration modules add no request path | n/a: the split adds no authorization boundary | `CONN-IMMICH-API-CONNECTOR-CONTENT-R001` |
| `CONN-IMMICH-API-CONNECTOR-CONTENT-R002` | n/a: the prompt takes no input | n/a: the prompt imports nothing | n/a: the prompt file is read only | n/a: the prompt is served whole or not at all | n/a: serving the prompt twice returns the same text | n/a: the prompt has no limit | n/a: the prompt grants no access beyond its tools | n/a: the prompt file is replaced with the package |
| `CONN-IMMICH-API-CONNECTOR-CONTENT-R003` | n/a: the prompt takes no input | n/a: the prompt imports nothing | n/a: the prompt file is read only | n/a: the prompt is served whole or not at all | n/a: serving the prompt twice returns the same text | n/a: the prompt has no limit | n/a: the prompt grants no access beyond its tools | n/a: the prompt file is replaced with the package |
| `CONN-IMMICH-API-CONNECTOR-CONTENT-R004` | n/a: the prompt takes no input | n/a: the prompt imports nothing | n/a: the prompt file is read only | n/a: the prompt is served whole or not at all | n/a: serving the prompt twice returns the same text | n/a: the prompt has no limit | n/a: the prompt grants no access beyond its tools | n/a: the prompt file is replaced with the package |
| `CONN-IMMICH-API-CONNECTOR-CONTENT-R005` | n/a: the prompt takes no input | n/a: the prompt imports nothing | n/a: the prompt file is read only | n/a: the prompt is served whole or not at all | n/a: serving the prompt twice returns the same text | n/a: the prompt has no limit | n/a: the prompt grants no access beyond its tools | n/a: the prompt file is replaced with the package |
| `CONN-IMMICH-API-CONNECTOR-CONTENT-R006` | n/a: the prompt takes no input | n/a: the prompt imports nothing | n/a: the prompt file is read only | n/a: the prompt is served whole or not at all | n/a: serving the prompt twice returns the same text | n/a: the prompt has no limit | n/a: the prompt grants no access beyond its tools | n/a: the prompt file is replaced with the package |
| `CONN-IMMICH-API-CONNECTOR-CONTENT-R007` | n/a: the declaration is authored code | n/a: it needs only the SDK | n/a: read once at start | n/a: built whole | n/a: deterministic | n/a: bounded | n/a: it gates certification only | n/a: older SDKs never import the module |
