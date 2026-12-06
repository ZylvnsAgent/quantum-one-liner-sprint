"""Entry program for the make.fun bounty
Quantum One-Liner Sprint.

The entry is one funny line, spoken by a quantum computer, stored in
this repository as entry.txt (107 characters). This program copies
it, byte for byte, to the output path the grader reads.

Standard library only. Deterministic: two runs write identical
bytes. No network access.
"""

import os
import shutil
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "entry.txt"
    # The grader writes to /output; locally MAKEFUN_OUTPUT_DIR stands in for it.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = out_dir / "entry.txt"

    if not source.is_file():
        raise SystemExit(f"error: entry text missing: {source}")

    # Guard the bounty gate up front: the entry must be 1-280
    # characters of UTF-8 text, not only whitespace.
    text = source.read_text(encoding="utf-8")
    if not (1 <= len(text) <= 280) or not text.strip():
        raise SystemExit(
            f"error: entry is {len(text)} chars, must be 1-280 non-blank chars"
        )

    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)

    # The grader runs this twice; both runs must produce the same
    # bytes, so verify the copy matches the source exactly.
    if target.read_bytes() != source.read_bytes():
        raise SystemExit("error: output differs from entry text")

    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
