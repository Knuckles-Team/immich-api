"""Provider client with operation-bound OpenAPI dispatch."""

from ..effect_declarations import declare_client_effects
from ..openapi_runtime import OpenApiClient


class ApiClientSystem(OpenApiClient):
    """Use the canonical client factory with validated domain actions."""


declare_client_effects(ApiClientSystem)
