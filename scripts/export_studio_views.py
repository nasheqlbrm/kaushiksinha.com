"""Export the public Studio views listed in studio/deploy.toml."""

from __future__ import annotations

import shutil
import subprocess
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "studio" / "deploy.toml"


def main() -> None:
    with MANIFEST.open("rb") as file:
        manifest = tomllib.load(file)

    if manifest.get("schema") != 1:
        raise ValueError(f"Unsupported manifest schema in {MANIFEST}")

    views = manifest.get("views", [])
    if not views:
        raise ValueError(f"No views configured in {MANIFEST}")

    for view in views:
        name = view["name"]
        target = ROOT / view["target"]
        output = ROOT / "_site" / view["output"]
        runtime = view.get("runtime", "wasm")

        if not target.exists():
            raise FileNotFoundError(f"Studio target does not exist: {target}")
        if runtime not in {"wasm", "zero-python"}:
            raise ValueError(f"Unsupported runtime for {name}: {runtime}")

        output.parent.mkdir(parents=True, exist_ok=True)
        if output.exists():
            shutil.rmtree(output)

        command = [
            "uv",
            "run",
            "marimo-studio",
            "view",
            "export",
            name,
            "--target",
            str(target),
            "--runtime",
            runtime,
            "--output",
            str(output),
        ]
        print(f"Exporting {name} ({runtime}) to {output}")
        subprocess.run(command, cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
