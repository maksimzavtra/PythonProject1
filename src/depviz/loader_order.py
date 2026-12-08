"""Dependency loading order."""

from typing import Dict, List, Set


class OrderError(Exception):
    """Raised on cycles in order."""


def loading_order(edges: Dict[str, List[str]], root: str) -> List[str]:
    """Return topological order of dependencies."""
    visited: Set[str] = set()
    result: List[str] = []

    def visit(node: str, path: Set[str]) -> None:
        if node in visited:
            return
        if node in path:
            raise OrderError(f"Cycle involving {node}")
        path.add(node)
        for dep in edges.get(node, []):
            visit(dep, path)
        path.discard(node)
        visited.add(node)
        result.append(node)

    visit(root, set())
    return result