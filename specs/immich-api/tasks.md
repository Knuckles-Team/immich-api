# CONN-IMMICH-API — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [ ] T001 [US1] CONN-IMMICH-API-R001 Credential references.
- [ ] T002 [US1] CONN-IMMICH-API-R002 Bounded API requests.
- [ ] T003 [US1] CONN-IMMICH-API-R003 MCP registration.
- [ ] T004 [US1] CONN-IMMICH-API-R004 Native content contracts.
- [ ] T005 [US1] CONN-IMMICH-API-R005 Typed source observations.
- [ ] T006 [US1] CONN-IMMICH-API-R006 Complete source parity.
- [x] T007 [US1] CONN-IMMICH-API-R007 Fleet name.
- [ ] T008 [US1] CONN-IMMICH-API-R008 Asset tag producer tool.
- [ ] T009 [US1] CONN-IMMICH-API-R009 Pilot phases I0 to I6 (rollup).
- [ ] T010 [US1] CONN-IMMICH-API-R009.1 Phase I0: version-pinned OpenAPI client.
- [ ] T011 [US1] CONN-IMMICH-API-R009.2 Phase I1: read-first tools.
- [x] T012 [US1] CONN-IMMICH-API-R009.3 Phase I2: approval-gated writes.
- [ ] T013 [US1] CONN-IMMICH-API-R009.4 Phase I3: incremental ingest by cursor.
- [ ] T014 [US1] CONN-IMMICH-API-R009.5 Phase I4: no-op replay.
- [ ] T015 [US1] CONN-IMMICH-API-R009.6 Phase I5: health check tool.
- [ ] T016 [US1] CONN-IMMICH-API-R009.7 Phase I6: upgrade digest check.
- [ ] T017 [US1] CONN-IMMICH-API-R010 Adopt scion-sdk 0.10.0 import paths. Size: S, 1 PR, 30 minutes.
- [x] T018 [US1] CONN-IMMICH-API-R011 Serve the scion-sdk 0.17 line: move the pin, relock, and bind the test.
- [x] T019 [US1] CONN-IMMICH-API-R012 Bind the declared denial statuses of the asset tag read and the refusal of every other status to a test.
- [ ] T020 [US1] CONN-IMMICH-API-R013 Declare one explicit tool-to-effect enumeration for every served tool, serve destructive for every tool that dispatches to a mutating operation or cannot be closed, keep only provably clean reads read-only, and bind the enumeration and the closed-model drop to tests.
