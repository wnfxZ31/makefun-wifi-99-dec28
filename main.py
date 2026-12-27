#!/usr/bin/env python3
"""Writes the router's one-line excuse for dropping a download at 99%.

The twist: the missing final percent is not lost, it is where the router
keeps its passwords — and the owner still has not changed the default.
Stdlib only.
"""
import os
from pathlib import Path

LINE = (
    "I cut you at 99% because that last percent is where I keep my "
    "passwords, and you still haven't changed 'admin'."
)
MAX_CHARS = 180


def main() -> None:
    assert LINE.strip(), "entry must not be only whitespace"
    assert 1 <= len(LINE) <= MAX_CHARS, f"char gate failed: {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert "99%" in LINE, "entry must name the 99 percent moment"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")
    print(f"Wrote {out_path}: {len(LINE)} chars (cap {MAX_CHARS})")
    print(LINE)


if __name__ == "__main__":
    main()
