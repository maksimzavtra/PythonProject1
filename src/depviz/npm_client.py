"""Fetch npm package metadata."""

import json
import urllib.error
import urllib.request


class NpmError(Exception):
    """Raised on npm data errors."""


class NpmClient:
    """Client for npm registry."""

    def __init__(self, base_url: str) -> None:
        self.base_url = base_url.rstrip("/")

    def _fetch_json(self, url: str) -> dict:
        req = urllib.request.Request(url, headers={"Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = resp.read().decode("utf-8")
        except urllib.error.URLError as exc:
            raise NpmError(f"Network error: {exc}") from exc
        try:
            return json.loads(data)
        except json.JSONDecodeError as exc:
            raise NpmError(f"Invalid JSON from {url}") from exc

    def package_info(self, name: str) -> dict:
        """Get package metadata."""
        return self._fetch_json(f"{self.base_url}/{name}")

    def direct_dependencies(self, name: str) -> list:
        """Get direct dependencies of latest version."""
        info = self.package_info(name)
        versions = info.get("versions", {})
        latest = info.get("dist-tags", {}).get("latest")
        if not latest or latest not in versions:
            raise NpmError(f"No latest version for {name}")
        deps = versions[latest].get("dependencies", {})
        return sorted(deps.keys())