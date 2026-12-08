"""Graph construction using BFS with recursion."""

from collections import deque
from typing import Callable, Dict, List, Set

from depviz.npm_client import NpmError


class GraphError(Exception):
    """Raised on graph build errors."""


class DependencyGraph:
    """Directed dependency graph."""

    def __init__(self) -> None:
        self.edges: Dict[str, List[str]] = {}
        self.cycles: List[List[str]] = []

    def add_node(self, node: str) -> None:
        """Add node to graph."""
        if node not in self.edges:
            self.edges[node] = []

    def add_edge(self, src: str, dst: str) -> None:
        """Add directed edge."""
        self.add_node(src)
        self.add_node(dst)
        if dst not in self.edges[src]:
            self.edges[src].append(dst)

    def detect_cycles(self) -> List[List[str]]:
        """Find cycles in graph."""
        visited: Set[str] = set()
        stack: List[str] = []
        on_stack: Set[str] = set()
        found: List[List[str]] = []

        def dfs(node: str) -> None:
            visited.add(node)
            stack.append(node)
            on_stack.add(node)
            for nxt in self.edges.get(node, []):
                if nxt not in visited:
                    dfs(nxt)
                elif nxt in on_stack:
                    idx = stack.index(nxt)
                    found.append(stack[idx:] + [nxt])
            stack.pop()
            on_stack.discard(node)

        for node in list(self.edges.keys()):
            if node not in visited:
                dfs(node)
        self.cycles = found
        return found


def build_graph(
    root: str,
    get_deps: Callable[[str], List[str]],
    max_depth: int,
    exclude_substring: str,
) -> DependencyGraph:
    """Build graph using recursive BFS."""
    graph = DependencyGraph()

    def allowed(node: str) -> bool:
        if exclude_substring and exclude_substring in node:
            return False
        return True

    def _bfs_recursive(frontier: List[str], depth: int) -> None:
        if depth > max_depth or not frontier:
            return
        next_frontier: List[str] = []
        queue = deque(frontier)
        while queue:
            node = queue.popleft()
            graph.add_node(node)
            # Если мы уже на максимальной глубине, не ищем дальше
            if depth == max_depth:
                continue
            try:
                deps = get_deps(node)
            except NpmError as exc:
                raise GraphError(str(exc)) from exc
            for dep in deps:
                if not allowed(dep):
                    continue
                graph.add_edge(node, dep)
                next_frontier.append(dep)
        _bfs_recursive(next_frontier, depth + 1)

    if not allowed(root):
        raise GraphError("Root package matches filter")
    _bfs_recursive([root], 0)
    graph.detect_cycles()
    return graph