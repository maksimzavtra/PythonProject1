"""CLI entry point for stage 1."""

import argparse
import sys

from depviz.config import load_config, ConfigError


def main() -> None:
    """Run CLI."""
    parser = argparse.ArgumentParser(description="Dependency visualizer")
    parser.add_argument("-c", "--config", default="config.ini")
    args = parser.parse_args()

    try:
        cfg = load_config(args.config)
    except ConfigError as exc:
        print(f"Config error: {exc}", file=sys.stderr)
        sys.exit(1)

    print("=== Configuration ===")
    for k, v in cfg.__dict__.items():
        print(f"{k} = {v}")
    print("=====================")