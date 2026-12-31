"""Checks on the plugin layout that Claude Code and claude.ai require."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_no_root_bin_folder():
    """claude.ai refuses plugins that have files in bin/."""
    assert not (ROOT / "bin").exists()


def test_session_start_hooks_are_commands():
    """SessionStart does not support prompt-type hooks."""
    config = json.loads((ROOT / "hooks" / "hooks.json").read_text())
    hooks = [h for group in config["hooks"]["SessionStart"] for h in group["hooks"]]
    assert hooks
    assert {h["type"] for h in hooks} == {"command"}
