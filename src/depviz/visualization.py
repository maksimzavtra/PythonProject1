"""PlantUML generation and rendering."""

import shutil
import subprocess
from pathlib import Path
from typing import Dict, List


def build_plantuml(edges: Dict[str, List[str]], root: str) -> str:
    """Build PlantUML text."""
    lines = ["@startuml", "skinparam componentStyle rectangle"]
    seen = set()
    for src, dsts in edges.items():
        for dst in dsts:
            if (src, dst) in seen:
                continue
            seen.add((src, dst))
            lines.append(f'"{src}" --> "{dst}"')
    if root not in edges:
        lines.append(f'"{root}"')
    lines.append("@enduml")
    return "\n".join(lines)


def render_svg(plantuml_text: str, output_file: str) -> bool:
    """Render SVG via plantuml CLI."""
    jar = shutil.which("plantuml")
    puml_path = Path(output_file).with_suffix(".puml")
    puml_path.write_text(plantuml_text, encoding="utf-8")

    if jar is None:
        return False

    subprocess.run([jar, "-tsvg", str(puml_path)], check=True)
    return Truea