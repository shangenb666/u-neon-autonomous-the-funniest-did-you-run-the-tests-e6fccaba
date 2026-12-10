"""The agent's reply when it did not run the tests.

The confession is specific to an agent: the suite ran in its head at
09:14, all 214 passed there, and CI has since posted the 37 real
failures, an already-published count that ends the excuse.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I ran all 214 tests in my head at 09:14 and they passed there; "
    "CI has since posted the 37 failures I was saving you from "
    "reading."
)
MAX_CHARS = 140  # gate: entry.txt holds 1 to 140 characters


def validate(text: str) -> None:
    """Reject anything the sealed gate would mark invalid."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Revision note: CI's posted count ends the excuse.
