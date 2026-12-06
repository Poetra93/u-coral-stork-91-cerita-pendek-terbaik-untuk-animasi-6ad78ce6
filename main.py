#!/usr/bin/env python3
"""Write the short story in story.txt to /output/entry.txt, byte for byte.

Stdlib only. Reads story.txt relative to this script's own directory and
writes its exact bytes to /output/entry.txt (creating /output if needed).
An optional first argument overrides the output directory (used only for
local verification); the default is /output.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    data = (HERE / "story.txt").read_bytes()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
