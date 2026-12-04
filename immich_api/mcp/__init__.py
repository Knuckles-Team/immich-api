"""Catalog-bound registrars preserving the SDK's per-domain toggles."""

from functools import partial

from ..auth import get_client
from ..openapi_runtime import CONTRACT, register_domain
from .album_sample import register_album_sample_tools as register_album_sample_tools
from .asset_tags import register_asset_tags_tools as register_asset_tags_tools
from .health import register_health_tools as register_health_tools
from .upgrade_digest import (
    register_upgrade_digest_tools as register_upgrade_digest_tools,
)


def _domain_registrar(domain):
    registrar = partial(register_domain, domain=domain, client_factory=get_client)
    registrar.__name__ = f"register_{domain}_tools"
    return registrar


globals().update(
    {
        f"register_{domain}_tools": _domain_registrar(domain)
        for domain in sorted(CONTRACT["domains"])
    }
)
