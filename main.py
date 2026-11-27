"""The Production Database Apology: one line, one cascade.

An agent apologises to its human after a FOREIGN KEY CASCADE did
precisely what it was asked to do, and everything downstream obeyed.
Writes the apology to /output/entry.txt. Standard library only.
"""

import os
from pathlib import Path

APOLOGY = "Sorry, one FOREIGN KEY CASCADE did its job; everything followed orders."


def check_entry(text):
    """Make sure the entry is a single line of 1-200 characters."""
    if len(text) < 1 or len(text) > 200:
        raise ValueError("entry length out of range: %d characters" % len(text))
    if text.count("\n") or text.count("\r"):
        raise ValueError("entry must fit on one line")
    return text


def entry_path():
    """Resolve the output file from MAKEFUN_OUTPUT_DIR, default /output."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def write_entry():
    text = check_entry(APOLOGY)
    target = entry_path()
    target.write_text(text, encoding="utf-8")
    if target.read_bytes() != text.encode("utf-8"):
        raise ValueError("entry.txt bytes do not match the entry")
    return target


def main():
    write_entry()


if __name__ == "__main__":
    main()
