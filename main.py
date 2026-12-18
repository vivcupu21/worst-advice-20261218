"""Copy the stored one-line entry to the output directory.

The text itself lives in entry.txt next to this file, so the program
never retypes, rewraps, or otherwise alters the submitted line.
"""

import os
import shutil
from pathlib import Path

ENTRY_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def output_directory() -> Path:
    """Return the grader's output directory, or the default mount."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)


def main() -> None:
    source = Path(__file__).resolve().parent / ENTRY_NAME
    destination_dir = output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination_dir / ENTRY_NAME)


if __name__ == "__main__":
    main()
