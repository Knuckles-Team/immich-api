"""The one declared mechanism for every served tool's effect.

Each served tool's effect is declared here from the contract's declared HTTP
verbs and the closing rule, never from a tool name. A facade tool that
dispatches to any mutating operation is destructive; a tool whose response
cannot be closed to an allowlist model is destructive; only a provably clean
GET-only tool stays read-only. The enumeration test binds this table to the
served surface and fails for any tool the table does not name.
"""

from __future__ import annotations

from scion_sdk.mcp.destructive import destructive_operation

from .openapi_runtime import CONTRACT

#: The HTTP verbs that mutate provider state.
WRITE_VERBS = frozenset({"POST", "PUT", "PATCH", "DELETE"})

#: Domains declared destructive for a reason the verb rule alone does not carry.
#: config_public and config_user return parity-bound provider DTOs that cannot
#: be closed to an allowlist model without desynchronising the served schema
#: from the verified OpenAPI contract, so they are destructive. map dispatches
#: to GET operations only, but the fleet effect vocabulary classifies the token
#: "map" as a write; it is declared destructive so the served effect and the
#: arbiter agree and the call fails closed rather than leaking a write hint.
_DECLARED_DESTRUCTIVE_DOMAINS = frozenset({"config_public", "config_user", "map"})


def _domain_effect(domain: str) -> str:
    """The declared effect of one domain's facade tool."""
    if domain in _DECLARED_DESTRUCTIVE_DOMAINS:
        return "destructive"
    mutating = any(
        CONTRACT["operations"][action]["method"] in WRITE_VERBS
        for action in CONTRACT["domains"][domain]
    )
    return "destructive" if mutating else "read"


#: The explicit tool-to-effect enumeration over the domain facade tools.
DOMAIN_TOOL_EFFECTS: dict[str, str] = {
    f"{domain}_operations": _domain_effect(domain)
    for domain in sorted(CONTRACT["domains"])
}

#: The hand-registered tools, each a provably clean read over GET operations.
HAND_TOOL_EFFECTS: dict[str, str] = {
    "album_metadata_sample": "read",
    "immich_asset_tags": "read",
    "immich_health": "read",
    "immich_upgrade_digest": "read",
}

#: Every served tool and its declared effect. The enumeration test asserts this
#: table names exactly the served tools; an undeclared tool fails it.
TOOL_EFFECTS: dict[str, str] = {**DOMAIN_TOOL_EFFECTS, **HAND_TOOL_EFFECTS}


def declare_client_effects(client_class) -> None:
    """Attach the SDK destructive declaration to each mutating tool's Api method.

    The whole-repo effect-check reads a declaration from the Api method whose
    name matches the served tool. One dispatch method per destructive domain is
    generated here, so the declaration lives in this one mechanism, is keyed on
    the contract's verbs, and survives any regeneration of the client file.
    """
    for domain in sorted(CONTRACT["domains"]):
        if DOMAIN_TOOL_EFFECTS[f"{domain}_operations"] != "destructive":
            continue
        name = f"{domain}_operations"

        def _dispatch(self, arguments, _domain: str = domain):
            """Run this domain's declared actions through the bound client."""
            return self.execute(_domain, arguments)

        _dispatch.__name__ = name
        _dispatch.__qualname__ = f"{client_class.__name__}.{name}"
        setattr(client_class, name, destructive_operation(_dispatch))
