"""Entry runner for the One-Line Office Joke Laugh-Off competition.

Deterministically copies ``line.txt`` alongside this module to ``entry.txt``
under ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``) with ``0644`` mode.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Fall back to /output whenever MAKEFUN_OUTPUT_DIR is unset or empty.
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(target_dir)


def main() -> None:
    """Copy the competition entry to the target output directory."""
    # Resolve relative to this file so execution works from any working directory.
    source_path = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    # Copy raw bytes to keep output deterministic across platforms and locales.
    output_path.write_bytes(source_path.read_bytes())
    # Ensure the grader can read the emitted entry regardless of process umask.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
