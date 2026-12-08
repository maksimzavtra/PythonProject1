"""CLI entry point."""

import argparse
import sys

from depviz.ascii_tree import render_tree
from depviz.config import load_config, ConfigError
from depviz.graph import build_graph, GraphError
from depviz.loader_order import loading_order, OrderError
from depviz.npm_client import NpmClient, NpmError
from depviz.visualization import build_plantuml, render_svg


def _load_graph(cfg):
    if cfg.test_mode:
        from pathlib import Path
        # Ищем файл относительно корня проекта
        base_dir = Path(__file__).resolve().parent.parent.parent
        file_path = base_dir / cfg.repo_url

        def get_deps(name):
            res = []
            with open(file_path, encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if not line or ":" not in line:
                        continue
                    pkg, deps = line.split(":", 1)
                    if pkg.strip() == name:
                        res = deps.split()
            return res
    else:
        client = NpmClient(cfg.repo_url)

        def get_deps(name):
            return client.direct_dependencies(name)

    return build_graph(
        root=cfg.package,
        get_deps=get_deps,
        max_depth=cfg.max_depth,
        exclude_substring=cfg.filter_substring,
    )


def main() -> None:
    """Run CLI."""
    parser = argparse.ArgumentParser(description="Dependency visualizer")
    parser.add_argument("-c", "--config", default="config.ini")
    parser.add_argument("--order", action="store_true")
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

    try:
        graph = _load_graph(cfg)
    except (NpmError, GraphError) as exc:
        print(f"Graph error: {exc}", file=sys.stderr)
        sys.exit(1)

    if graph.cycles:
        print("Cycles detected:")
        for cycle in graph.cycles:
            print("  " + " -> ".join(cycle))

    if cfg.ascii_tree:
        print(render_tree(graph.edges, cfg.package))

    if args.order:
        try:
            order = loading_order(graph.edges, cfg.package)
            print("Loading order:")
            for pkg in order:
                print(f"  {pkg}")
        except OrderError as exc:
            print(f"Order error: {exc}", file=sys.stderr)

    puml = build_plantuml(graph.edges, cfg.package)
    ok = render_svg(puml, cfg.output_file)
    if ok:
        print(f"SVG saved: {cfg.output_file}")
    else:
        print(f"PlantUML saved: {cfg.output_file.replace('.svg', '.puml')}")