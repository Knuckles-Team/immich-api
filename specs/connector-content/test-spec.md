# CONN-IMMICH-API-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R002` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-003 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R002` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-004 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R002` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-005 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R002` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-006 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R003` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-007 | `CONN-IMMICH-API-CONNECTOR-CONTENT-R003` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

## Row test entries

- `CONN-IMMICH-API-CONNECTOR-CONTENT-R002`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-IMMICH-API-CONNECTOR-CONTENT-R003`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-IMMICH-API-CONNECTOR-CONTENT-R001.1`: `tests/test_default_content_surfaces.py::test_default_content_surfaces` must observe the production server still listing the packaged prompts and rendering `contracts.ttl` from the split declaration modules.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-IMMICH-API-CONNECTOR-CONTENT-R001.1` | n/a: the split changes no input handling | n/a: the declaration modules import only the SDK contract vocabulary | n/a: the declarations are literal tuples read at load time; no shared mutable state | n/a: a module that cannot be imported fails the server start, never a partial surface | n/a: the declarations are static literal data | n/a: the declaration modules add no request path | n/a: the split adds no authorization boundary | `CONN-IMMICH-API-CONNECTOR-CONTENT-R001` |
| `CONN-IMMICH-API-CONNECTOR-CONTENT-R002` | `CONN-IMMICH-API-CONNECTOR-CONTENT-R002` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-IMMICH-API-CONNECTOR-CONTENT-R003` | `CONN-IMMICH-API-CONNECTOR-CONTENT-R003` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
