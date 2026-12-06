#!/usr/bin/env python3
"""Last Slice, One Line: write one line to /output/entry.txt.

The line is spoken by the last slice of pizza left in the box, the one
nobody took. The humans shut the lid like a coffin and argued till 2 a.m.
over who gets it, so the slice has never felt so wanted - or so uneaten.
The joke turns on that paradox: desired all night, eaten never. It stays
concrete (the lid, the argument, 2 a.m.) and the punch lands on the final
two words. The line is 117 characters, 119 bytes, inside the 140 cap.

Writes the line exactly, with no trailing newline, atomically, so the file
is never left half-written.
"""
import os

LINE = ("They shut the lid like a coffin and argued till 2 a.m. over who "
        "gets me. I have never felt so wanted \u2014 or so uneaten.")
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    tmp_path = OUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp_path, OUT_PATH)


if __name__ == "__main__":
    main()
