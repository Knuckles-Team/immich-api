# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.11] - 2026-12-03

### Added
- Version-pinned client: the first data request refuses a server whose major or minor differs from the pinned schema (`SERVER_VERSION_UNPINNED`).
- `IMMICH_PAGE_SIZE` (1 to 1000, default 100) with `PAGE_SIZE_INVALID`.
- Read-only tools `immich_asset_tags`, `immich_health` and `immich_upgrade_digest`.
- Incremental asset ingest by cursor with a per-asset digest, so a replay submits nothing.

## [0.2.10] - 2026-12-03

### Changed
- Require scion-sdk 0.14.1. The server starts under the SDK's served-security profile and its owner-approval check.

## [0.2.9] - 2026-12-03

### Changed
- Require scion-sdk 0.14.1. The server starts under the SDK's served-security profile and its owner-approval check.

## [0.2.6] - 2026-10-30

### Changed
- Requires `scion-sdk>=0.6.4,<0.7.0`; uv.lock relocked.

## [0.2.3] - 2026-10-23

### Changed
- Requires `agent-connector-sdk>=0.4.1`; data sources are declared in code (`connector_sources`).

## [Unreleased]

Scaffold generated: 2026-10-12. This is not a release or delivery date.

### Added
- Initial scaffold; release and delivery remain unclaimed.
- Modular subfolders for API wrappers (`api/`) and action-routed MCP tools (`mcp/`).
- Material-theme mkdocs documentation site (7 standard pages).
- Full pre-commit quality gate and flat `tests/` structure.
