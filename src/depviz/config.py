"""Configuration loading from INI file."""

import configparser
from dataclasses import dataclass
from pathlib import Path


class ConfigError(Exception):
    """Raised when configuration is invalid."""


@dataclass
class Config:
    """User configuration."""
    package: str
    repo_url: str
    test_mode: bool
    output_file: str
    ascii_tree: bool
    max_depth: int
    filter_substring: str


def _parse_bool(value: str, key: str) -> bool:
    val = value.strip().lower()
    if val in ("true", "1", "yes", "on"):
        return True
    if val in ("false", "0", "no", "off"):
        return False
    raise ConfigError(f"Invalid boolean for {key}: {value}")


def load_config(path: str) -> Config:
    """Load configuration from INI file."""
    if not Path(path).is_file():
        raise ConfigError(f"Config file not found: {path}")

    parser = configparser.ConfigParser()
    try:
        parser.read(path, encoding="utf-8")
    except configparser.Error as exc:
        raise ConfigError(f"Cannot parse INI: {exc}") from exc

    if "main" not in parser:
        raise ConfigError("Section [main] missing")

    section = parser["main"]

    def get(key: str) -> str:
        if key not in section:
            raise ConfigError(f"Missing required key: {key}")
        return section[key].strip()

    package = get("package")
    if not package:
        raise ConfigError("package must not be empty")

    repo_url = get("repo_url")
    if not repo_url:
        raise ConfigError("repo_url must not be empty")

    test_mode = _parse_bool(get("test_mode"), "test_mode")
    output_file = get("output_file")
    ascii_tree = _parse_bool(get("ascii_tree"), "ascii_tree")

    depth_str = get("max_depth")
    try:
        max_depth = int(depth_str)
    except ValueError as exc:
        raise ConfigError(f"max_depth is not integer: {depth_str}") from exc
    if max_depth <= 0:
        raise ConfigError("max_depth must be positive")

    filter_sub = section.get("filter_substring", "").strip()

    return Config(
        package=package,
        repo_url=repo_url,
        test_mode=test_mode,
        output_file=output_file,
        ascii_tree=ascii_tree,
        max_depth=max_depth,
        filter_substring=filter_sub,
    )