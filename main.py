#!/usr/bin/env python3
"""The Dinner Table Argument Line — a1 entry.

Writes one unpopular food opinion to /output/entry.txt.
Standard library only; deterministic.
"""

import os
import tempfile

ENTRY = "The best part of pizza is the crust, which means the toppings are just an expensive loading screen for bread."


MAX_LEN = 180


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LEN:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_LEN} limit")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        os.replace(tmp_path, "/output/entry.txt")
        os.chmod("/output/entry.txt", 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
