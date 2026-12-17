"""What Immich provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.

The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence="Search and browse your Immich photo library and manage albums, people, tags, shared links and server settings; read-only until you allow writes.",
    asks=(
        "Find the photos of the beach trip last August and put them in a new album.",
        "Which people appear most often in my library, and how many photos does each have?",
        "How much storage is the library using, and which version is the server running?",
    ),
    example=ProfileExample(
        tool="immich_health",
        arguments={},
        text="Pings the Immich server and returns its version; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Albums",
            can_do="Create and manage albums, add or remove photos and people, and read comments and likes on them.",
            tools=(
                "albums_operations",
                "album_metadata_sample",
                "activities_operations",
            ),
        ),
        ProfilePurpose(
            purpose="Photos and videos",
            can_do="Read, edit, download, copy, delete and restore assets, handle their files, stacks and duplicates.",
            tools=(
                "assets_operations",
                "asset_files_operations",
                "download_operations",
                "trash_operations",
                "stacks_operations",
                "duplicates_operations",
            ),
        ),
        ProfilePurpose(
            purpose="Search and browse",
            can_do="Search by text, content, place or person, browse the timeline, folders and map, and explore suggestions.",
            tools=(
                "search_operations",
                "timeline_operations",
                "views_operations",
                "map_operations",
            ),
        ),
        ProfilePurpose(
            purpose="Tags",
            can_do="Create tags, tag or untag assets in bulk and read the tags of one asset.",
            tools=("tags_operations", "immich_asset_tags"),
        ),
        ProfilePurpose(
            purpose="People and faces",
            can_do="Name, merge and reassign people and faces, and manage face-group requests.",
            tools=(
                "people_operations",
                "faces_operations",
                "cluster_groups_operations",
            ),
        ),
        ProfilePurpose(
            purpose="Memories",
            can_do="Create and manage memories and the assets in them.",
            tools=("memories_operations",),
        ),
        ProfilePurpose(
            purpose="Sharing",
            can_do="Create shared links and manage partner sharing.",
            tools=("shared_links_operations", "partners_operations"),
        ),
        ProfilePurpose(
            purpose="Libraries",
            can_do="Manage external libraries and scan them for new files.",
            tools=("libraries_operations",),
        ),
        ProfilePurpose(
            purpose="Your account",
            can_do="Manage your profile, preferences, API keys, sessions, sign-in and notifications.",
            tools=(
                "users_operations",
                "authentication_operations",
                "api_keys_operations",
                "sessions_operations",
                "notifications_operations",
                "config_user_operations",
            ),
        ),
        ProfilePurpose(
            purpose="Jobs and automation",
            can_do="Inspect and control background job queues, and manage plugins and workflows.",
            tools=(
                "jobs_operations",
                "queues_operations",
                "plugins_operations",
                "workflows_operations",
            ),
        ),
        ProfilePurpose(
            purpose="Server information and sync",
            can_do="Check the server's health, version, features, storage and public settings, and read the device sync stream.",
            tools=(
                "immich_health",
                "server_operations",
                "config_public_operations",
                "sync_operations",
                "immich_upgrade_digest",
            ),
        ),
        ProfilePurpose(
            purpose="Administration",
            can_do="Manage users, server configuration, database backups, maintenance and admin notifications.",
            tools=(
                "users_admin_operations",
                "authentication_admin_operations",
                "config_admin_operations",
                "system_config_operations",
                "system_metadata_operations",
                "maintenance_admin_operations",
                "database_backups_admin_operations",
                "notifications_admin_operations",
            ),
        ),
    ),
    settings=(
        ProfileSetting(
            name="IMMICH_API_BASE_URL",
            required=True,
            meaning="Address of your Immich server's API.",
            example="https://photos.example.com/api",
        ),
        ProfileSetting(
            name="IMMICH_API_TOKEN_REF",
            required=True,
            meaning="Reference to the stored Immich API key the connector signs in with.",
            example="immich-api-key",
        ),
        ProfileSetting(
            name="IMMICH_API_ALLOW_WRITES",
            required=False,
            meaning="Set to true to allow changes; without it the connector only reads.",
        ),
        ProfileSetting(
            name="IMMICH_API_AUTH_SCHEME",
            required=False,
            meaning="How the key is sent: api_key (default) or a bearer token.",
        ),
        ProfileSetting(
            name="IMMICH_API_ALLOW_PLAINTEXT",
            required=False,
            meaning="Allow a plain http address, for a server on a trusted network.",
        ),
        ProfileSetting(
            name="IMMICH_API_PIN_SERVER_VERSION",
            required=False,
            meaning="Refuse a server whose schema differs from the one the connector was built for (on by default).",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Immich",
    profile=PROFILE,
)
