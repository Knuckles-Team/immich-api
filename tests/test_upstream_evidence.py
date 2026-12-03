"""Approved evidence exceptions never broaden into connector-code exclusions."""

import re
from pathlib import Path

import pytest
import yaml

from scripts import upstream_evidence as evidence

ROOT = Path(__file__).resolve().parents[1]
pytestmark = [
    pytest.mark.concept("IMMICH-001"),
    pytest.mark.spec("CONN-IMMICH-API-R006"),
]


@pytest.fixture
def pinned_tree(tmp_path):
    index = {}
    for relative in evidence.PINS:
        data = (ROOT / relative).read_bytes()
        target = tmp_path / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        index[relative] = data
    return tmp_path, index


def test_original_index_and_worktree_pins_pass(pinned_tree):
    root, index = pinned_tree
    evidence.verify_pins(root, index.get)


@pytest.mark.parametrize("relative", evidence.PINS)
@pytest.mark.parametrize("surface", ["index", "worktree"])
def test_changed_bytes_fail_before_exclusion(pinned_tree, relative, surface):
    root, index = pinned_tree
    changed = index[relative] + b"\n"
    if surface == "index":
        index[relative] = changed
    else:
        (root / relative).write_bytes(changed)
    with pytest.raises(ValueError, match="Pinned upstream evidence changed"):
        evidence.verify_pins(root, index.get)


@pytest.mark.parametrize("relative", evidence.PINS)
def test_missing_index_evidence_fails(pinned_tree, relative):
    root, index = pinned_tree
    del index[relative]
    with pytest.raises(ValueError, match="missing"):
        evidence.verify_pins(root, index.get)


def test_symlink_cannot_replace_pinned_file(pinned_tree):
    root, index = pinned_tree
    relative = "api-spec/immich.openapi.json"
    target = root / relative
    replacement = root / "same-bytes.json"
    target.rename(replacement)
    target.symlink_to(replacement)
    with pytest.raises(ValueError, match="regular file"):
        evidence.verify_pins(root, index.get)


def test_only_exact_two_eof_paths_are_exempt():
    assert evidence.EOF_EXEMPT == {
        "api-spec/immich.openapi.json",
        "api-spec/provider-source/LICENSE",
    }


def test_hook_policy_preserves_main_security_and_exact_eof_scope():
    config = yaml.safe_load((ROOT / ".pre-commit-config.yaml").read_text())
    assert "exclude" not in config
    repositories = {item["repo"]: item for item in config["repos"]}
    pipeline = repositories["https://github.com/Knuckles-Team/pipelines"]
    assert pipeline["rev"] == "main"
    assert "exclude" not in pipeline
    hooks = {hook["id"]: hook for hook in pipeline["hooks"]}
    assert hooks["security-sanitizer"] == {"id": "security-sanitizer"}
    assert hooks["complexity"] == {"id": "complexity"}
    assert "[tool.complexity]\ncensus = true" in (ROOT / "pyproject.toml").read_text()
    local = next(
        h for h in repositories["local"]["hooks"] if h["id"] == "upstream-evidence"
    )
    assert local["entry"] == "python scripts/upstream_evidence.py"
    formatting = repositories["https://github.com/pre-commit/pre-commit-hooks"]
    eof = next(
        hook for hook in formatting["hooks"] if hook["id"] == "end-of-file-fixer"
    )
    pattern = re.compile(eof["exclude"])
    for relative in evidence.EOF_EXEMPT:
        assert pattern.search(relative)
        assert not pattern.search("prefix/" + relative)
        assert not pattern.search(relative + ".copy")
        assert not pattern.search(relative + "\n")
    for relative in [
        "api-spec/provider-source/server/src/utils/misc.ts",
        "immich_api/openapi_runtime.py",
        "scripts/upstream_evidence.py",
    ]:
        assert not pattern.search(relative)
