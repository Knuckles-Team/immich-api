"""The tool-use contracts, run 1 of 4, in declaration order."""

from scion_sdk.surface_contracts import Refusal, ToolStep, ToolUseContract

CONTRACTS = (
    ToolUseContract(
        task="activities-operations",
        steps=(
            ToolStep(
                tool="activities_operations",
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the caller has not confirmed the destructive call",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="album-metadata-sample",
        steps=(
            ToolStep(
                tool="album_metadata_sample",
                params=("limit",),
                result=(
                    "authoritative",
                    "complete",
                    "records",
                    "source_action",
                    "source_schema_sha256",
                ),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="NOT_FOUND",
                        when="the requested record does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="immich-asset-tags",
        steps=(
            ToolStep(
                tool="immich_asset_tags",
                params=("asset_id",),
                result=("asset_id", "producer_id", "producer_revision", "tags"),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="TAG_UNAUTHORIZED",
                        when="the caller may not read the asset",
                    ),
                    Refusal(
                        code="MODALITY_UNSUPPORTED",
                        when="the asset is not an image",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="immich-health",
        steps=(
            ToolStep(
                tool="immich_health",
                result=("ok", "server_version", "pinned_version", "schema_digest"),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="LIBRARY_UNREACHABLE",
                        when="the server does not answer",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="immich-upgrade-digest",
        steps=(
            ToolStep(
                tool="immich_upgrade_digest",
                result=(
                    "result",
                    "pinned_digest",
                    "published_digest",
                    "added",
                    "removed",
                    "added_count",
                    "removed_count",
                ),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="LIBRARY_UNREACHABLE",
                        when="the server does not answer",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="albums-operations",
        steps=(
            ToolStep(
                tool="albums_operations",
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the caller has not confirmed the destructive call",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="api-keys-operations",
        steps=(
            ToolStep(
                tool="api_keys_operations",
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the caller has not confirmed the destructive call",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="asset-files-operations",
        steps=(
            ToolStep(
                tool="asset_files_operations",
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the caller has not confirmed the destructive call",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="assets-operations",
        steps=(
            ToolStep(
                tool="assets_operations",
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the caller has not confirmed the destructive call",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="authentication-admin-operations",
        steps=(
            ToolStep(
                tool="authentication_admin_operations",
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the caller has not confirmed the destructive call",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="authentication-operations",
        steps=(
            ToolStep(
                tool="authentication_operations",
                result=("result",),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the caller has not confirmed the destructive call",
                    ),
                ),
            ),
        ),
    ),
)
