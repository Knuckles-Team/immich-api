# CONN-IMMICH-API-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-IMMICH-API-CONNECTOR-CONTENT-R001 Default content.
- [ ] T002 [US1] CONN-IMMICH-API-CONNECTOR-CONTENT-R001.1 Split the tool-use contracts into contiguous-run modules; the four tuples keep their order and content and the rendered `contracts.ttl` stays unchanged.
- [ ] T003 [US1] CONN-IMMICH-API-CONNECTOR-CONTENT-R002 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T004 [US1] CONN-IMMICH-API-CONNECTOR-CONTENT-R003 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
