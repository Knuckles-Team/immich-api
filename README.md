# Immich

[Pages](https://knuckles-team.github.io/immich-api/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=immich-api) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/immich-api)](https://pypi.org/project/immich-api/) [![License](https://img.shields.io/pypi/l/immich-api)](LICENSE) [![CI](https://github.com/Knuckles-Team/immich-api/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/immich-api/actions/workflows/connector.yml)

Search and browse your Immich photo library and manage albums, people, tags, shared links and server settings; read-only until you allow writes.

## What you can ask

- Find the photos of the beach trip last August and put them in a new album.
- Which people appear most often in my library, and how many photos does each have?
- How much storage is the library using, and which version is the server running?

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Immich tools")`. Arbora serves this connector as the fleet server `immich-api`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `immich-api`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install immich-api
IMMICH_API_BASE_URL=https://photos.example.com/api IMMICH_API_TOKEN_REF=immich-api-key immich-api --transport stdio
```

## Example

Pings the Immich server and returns its version; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "immich-api",
        "tool": "immich_health",
        "arguments": {},
    },
)
```

## Tools by purpose

45 tools; 10 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Albums | Create and manage albums, add or remove photos and people, and read comments and likes on them. | `activities_operations`, `albums_operations` |
| Photos and videos | Read, edit, download, copy, delete and restore assets, handle their files, stacks and duplicates. | `asset_files_operations`, `assets_operations`, `download_operations`, `duplicates_operations`, `stacks_operations`, `trash_operations` |
| Search and browse | Search by text, content, place or person, browse the timeline, folders and map, and explore suggestions. | `search_operations` |
| Tags | Create tags, tag or untag assets in bulk and read the tags of one asset. | `tags_operations` |
| People and faces | Name, merge and reassign people and faces, and manage face-group requests. | `cluster_groups_operations`, `faces_operations`, `people_operations` |
| Memories | Create and manage memories and the assets in them. | `memories_operations` |
| Sharing | Create shared links and manage partner sharing. | `partners_operations`, `shared_links_operations` |
| Libraries | Manage external libraries and scan them for new files. | `libraries_operations` |
| Your account | Manage your profile, preferences, API keys, sessions, sign-in and notifications. | `api_keys_operations`, `authentication_operations`, `notifications_operations`, `sessions_operations`, `users_operations` |
| Jobs and automation | Inspect and control background job queues, and manage plugins and workflows. | `jobs_operations`, `queues_operations`, `workflows_operations` |
| Server information and sync | Check the server's health, version, features, storage and public settings, and read the device sync stream. | `server_operations`, `sync_operations` |
| Administration | Manage users, server configuration, database backups, maintenance and admin notifications. | `authentication_admin_operations`, `config_admin_operations`, `database_backups_admin_operations`, `maintenance_admin_operations`, `notifications_admin_operations`, `system_config_operations`, `system_metadata_operations`, `users_admin_operations` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `IMMICH_API_BASE_URL` | yes | Address of your Immich server's API. |
| `IMMICH_API_TOKEN_REF` | yes | Reference to the stored Immich API key the connector signs in with. |
| `IMMICH_API_ALLOW_WRITES` | no | Set to true to allow changes; without it the connector only reads. |
| `IMMICH_API_AUTH_SCHEME` | no | How the key is sent: api_key (default) or a bearer token. |
| `IMMICH_API_ALLOW_PLAINTEXT` | no | Allow a plain http address, for a server on a trusted network. |
| `IMMICH_API_PIN_SERVER_VERSION` | no | Refuse a server whose schema differs from the one the connector was built for (on by default). |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
