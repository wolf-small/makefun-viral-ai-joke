#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry: writes one original joke to entry.txt."""
import os
import sys

ENTRY = "I asked AI for a viral joke and it confidently cited three studies, two experts, and a cousin who doesn't exist."
MAX_CHARS = 280


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
