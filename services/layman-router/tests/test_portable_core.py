from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[3]
PORTABLE = ROOT / "portable"
CLAUDE = PORTABLE / "claude-code"
GEMINI = PORTABLE / "gemini-cli"
ANTIGRAVITY = PORTABLE / "antigravity"
SKILL = PORTABLE / "skills/layman/SKILL.md"
CLAUDE_SKILL = CLAUDE / "skills/layman/SKILL.md"
ANTIGRAVITY_SKILL = ANTIGRAVITY / "skills/layman/SKILL.md"
WORKBUDDY_SKILL = PORTABLE / "workbuddy/layman/SKILL.md"
PLUGIN = CLAUDE / ".claude-plugin/plugin.json"
EXTENSION = GEMINI / "gemini-extension.json"


@pytest.mark.parametrize("path", [PLUGIN, EXTENSION], ids=["claude", "gemini"])
def test_portable_manifest_metadata(path):
    manifest = json.loads(path.read_text(encoding="utf-8"))
    assert manifest["name"] == "layman"
    assert manifest["version"] == "1.0.0"
    assert manifest["description"].strip()
    if path == PLUGIN:
        assert manifest["author"]["name"].strip()
        assert manifest["license"] == "MIT"
    else:
        assert manifest["contextFileName"] == "GEMINI.md"
        assert (GEMINI / manifest["contextFileName"]).is_file()


@pytest.mark.parametrize(
    "path",
    [CLAUDE / ".mcp.json", EXTENSION, ANTIGRAVITY / "mcp_config.json"],
    ids=["claude", "gemini", "antigravity"],
)
def test_portable_mcp_launches_existing_stdio_server(path):
    manifest = json.loads(path.read_text(encoding="utf-8"))
    server = manifest["mcpServers"]["layman"]
    assert server["command"] == "uvx"
    assert server["args"] == ["--from", "layman-agent", "layman", "mcp-server"]


@pytest.mark.parametrize(
    "path",
    [SKILL, WORKBUDDY_SKILL, ANTIGRAVITY_SKILL],
    ids=["skill", "workbuddy", "antigravity"],
)
def test_portable_skill_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n")
    header, separator, body = text[4:].partition("\n---\n")
    assert separator and body.strip()
    metadata = yaml.safe_load(header)
    assert metadata["name"] == "layman"
    assert metadata["description"].strip()
    if path == WORKBUDDY_SKILL:
        assert metadata["version"] == "1.0.0"
        assert metadata["author"] == "Drippinblood333"
        for field in ("display_name", "display_name_en", "description_zh", "description_en"):
            assert metadata[field].strip()
        for field in ("examples_zh", "examples_en"):
            examples = metadata[field]
            assert isinstance(examples, list) and 2 <= len(examples) <= 3
            assert all(example.strip() for example in examples)


@pytest.mark.parametrize("filename", ["README.md", "chatgpt-app.md", "deepseek-app.md"])
def test_manual_mode(filename):
    text = (PORTABLE / "manual" / filename).read_text(encoding="utf-8")
    assert "手动模式" in text and "Manual mode" in text
    if filename != "README.md":
        assert text.count("```text\n") == 2
        assert "heuristic-v1 (uncalibrated)" in text


def test_claude_skill_matches_portable_skill():
    assert CLAUDE_SKILL.read_bytes() == SKILL.read_bytes()


@pytest.mark.parametrize(
    "path",
    [SKILL, GEMINI / "GEMINI.md", WORKBUDDY_SKILL, ANTIGRAVITY_SKILL],
    ids=["skill", "gemini", "workbuddy", "antigravity"],
)
def test_portable_recommendation_tiers(path):
    text = path.read_text(encoding="utf-8")
    assert "heuristic-v1 (uncalibrated)" in text
    for row in (
        "| fast | GPT-6 Luna | low |",
        "| balanced | GPT-6.2 Sol | medium |",
        "| deep | GPT-6.3 Astra | high |",
    ):
        assert row in text


def test_portable_files_exclude_codex_commands_and_plugin_paths():
    for path in PORTABLE.rglob("*"):
        if path.is_file():
            content = path.read_text(encoding="utf-8").lower()
            for token in ("$layman", ".codex-plugin", "plugins/layman"):
                assert token not in content, path
