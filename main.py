"""Write the one-line entry for the Just One More Dependency bounty."""

import os
import shutil
from pathlib import Path

LINE = (
    "Six lines I could write myself, but my tool calls are audited "
    "and node_modules isn't; one more dependency and it's folklore."
)


def output_dir() -> Path:
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured)
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
