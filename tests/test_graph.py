"""Tests for graph."""

import pytest

from depviz.graph import build_graph


def fake_deps(mapping):
    return lambda name: mapping.get(name, [])


def test_depth_limit():
    """Respect depth limit."""
    mapping = {"A": ["B"], "B": ["C"], "C": ["D"]}
    g = build_graph("A", fake_deps(mapping), max_depth=1, exclude_substring="")
    assert "A" in g.edges
    assert "B" in g.edges
    assert "C" not in g.edges


def test_cycle_detection():
    """Detect cycles."""
    mapping = {"A": ["B"], "B": ["A"]}
    g = build_graph("A", fake_deps(mapping), max_depth=3, exclude_substring="")
    assert g.cycles