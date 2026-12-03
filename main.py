#!/usr/bin/env python3
"""The Router's Alibi - make.fun bounty entry.

Writes one comedic line, spoken in the voice of a WiFi router
explaining why it dropped the connection at exactly the wrong
moment, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that is set, so local checks never touch the shared /output).
"""

import os

LINE = "I saw your boss join the call and did what any good friend would do: I faked my own death."


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1-140
    # characters, not only whitespace. Refuse to write a line
    # that would fail it instead of submitting an invalid entry.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise SystemExit(f"entry line is {len(LINE)} chars, outside 1-140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
