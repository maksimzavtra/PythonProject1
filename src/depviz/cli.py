"""CLI entry point."""

import argparse
import sys

from depviz.config import load_config, ConfigError
from depviz.npm_client import NpmClient, NpmError


def main() -> None:
    """Run CLI."""
    parser = argparse.ArgumentParser(description="Dependency visualizer")
    parser.add_argument("-c", "--config", default="config.ini")
    parser.add_argument("--show-deps", action="store_true")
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

    if args.show_deps and not cfg.test_mode:
        client = NpmClient(cfg.repo_url)
        try:
            deps = client.direct_dependencies(cfg.package)
            print("Direct dependencies:")
            for dep in deps:
                print(f"  {dep}")
        except NpmError as exc:
            print(f"NPM error: {exc}", file=sys.stderr)
            sys.exit(1)