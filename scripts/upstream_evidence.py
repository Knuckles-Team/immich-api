"""Verify four exact, immutable upstream artifacts in the index and the working tree.

The shared ``complexity`` hook owns the scanner, the thresholds and the census; this
script only refuses a pinned upstream evidence file whose bytes changed.
"""

import hashlib
import subprocess
import sys
from pathlib import Path

PINS = {
    "api-spec/immich.openapi.json": "7db8383741eeb5c5c8c87a6221cd1cdd1206c8b1190b83363c64223a00bb020b",
    "api-spec/provider-source/LICENSE": "a3bad629f67f442b23b5224419e49edafc32e6b9c876b89464f7aafe6091ccde",
    "api-spec/provider-source/server/src/services/auth.service.ts": "58c8a233f7637785d2d0b1c10c16e75097041310167badebea5134d149526dd1",
    "api-spec/provider-source/server/src/utils/misc.ts": "55f456af4c6cbd12615e48588c92dd974aa0a721ccb321b5320bca6ab810c4ba",
}
EOF_EXEMPT = frozenset(path for path in PINS if not path.endswith(".ts"))


def verify_bytes(relative, content):
    if content is None or hashlib.sha256(content).hexdigest() != PINS[relative]:
        raise ValueError(f"Pinned upstream evidence changed or missing: {relative}")


def verify_pins(root, read_index):
    for relative in PINS:
        path = root / relative
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Pinned evidence must be a regular file: {relative}")
        path.resolve().relative_to(root.resolve())
        verify_bytes(relative, path.read_bytes())
        verify_bytes(relative, read_index(relative))


def index_bytes(root, relative):
    result = subprocess.run(
        ["git", "show", f":{relative}"], cwd=root, capture_output=True, check=False
    )
    return result.stdout if result.returncode == 0 else None


def main():
    root = Path(
        subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    )
    try:
        verify_pins(root, lambda relative: index_bytes(root, relative))
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
