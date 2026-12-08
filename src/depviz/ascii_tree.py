"""Render graph as ASCII tree."""

from typing import Dict, List, Set


def render_tree(
    edges: Dict[str, List[str]],
    root: str,
    visited: Set[str] = None,
) -> str:
    """Render tree with cycle guard."""
    if visited is None:
        visited = set()
    lines: List[str] = []

    def _walk(node: str, prefix: str, is_last: bool) -> None:
        connector = "└── " if is_last else "├── "
        marker = " (cycle)" if node in visited else ""
        lines.append(f"{prefix}{connector}{node}{marker}")
        if node in visited:
            return
        visited.add(node)
        children = edges.get(node, [])
        new_prefix = prefix + ("    " if is_last else "│   ")
        for idx, child in enumerate(children):
            _walk(child, new_prefix, idx == len(children) - 1)

    lines.append(root)
    children = edges.get(root, [])
    for idx, child in enumerate(children):
        _walk(child, "", idx == len(children) - 1)
    return "\n".join(lines)