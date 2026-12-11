"""The tool-use contracts, run 2 of 4, in declaration order."""

from scion_sdk.surface_contracts import Refusal, ToolStep, ToolUseContract

CONTRACTS = (
    ToolUseContract(
        task="cluster-groups-operations",
        steps=(
            ToolStep(
                tool="cluster_groups_operations",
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
        task="config-admin-operations",
        steps=(
            ToolStep(
                tool="config_admin_operations",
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
        task="config-public-operations",
        steps=(
            ToolStep(
                tool="config_public_operations",
                result=("result",),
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
        task="config-user-operations",
        steps=(
            ToolStep(
                tool="config_user_operations",
                result=("result",),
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
        task="database-backups-admin-operations",
        steps=(
            ToolStep(
                tool="database_backups_admin_operations",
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
        task="download-operations",
        steps=(
            ToolStep(
                tool="download_operations",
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
        task="duplicates-operations",
        steps=(
            ToolStep(
                tool="duplicates_operations",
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
        task="faces-operations",
        steps=(
            ToolStep(
                tool="faces_operations",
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
        task="jobs-operations",
        steps=(
            ToolStep(
                tool="jobs_operations",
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
        task="libraries-operations",
        steps=(
            ToolStep(
                tool="libraries_operations",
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
        task="maintenance-admin-operations",
        steps=(
            ToolStep(
                tool="maintenance_admin_operations",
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
