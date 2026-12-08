"""Tests for config loading."""

import os
import tempfile

import pytest

from depviz.config import ConfigError, load_config


VALID = """[main]
package = react
repo_url = https://registry.npmjs.org
test_mode = false
output_file = graph.svg
ascii_tree = true
max_depth = 3
filter_substring =
"""


def _write(text: str) -> str:
    fd, path = tempfile.mkstemp(suffix=".ini")
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def test_valid_config():
    """Load valid config."""
    cfg = load_config(_write(VALID))
    assert cfg.package == "react"
    assert cfg.max_depth == 3


def test_missing_key():
    """Missing key raises error."""
    with pytest.raises(ConfigError):
        load_config(_write(VALID.replace("package = react\n", "")))