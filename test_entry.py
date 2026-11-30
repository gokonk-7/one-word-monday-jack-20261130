#!/usr/bin/env python3
"""Test for the One Word for Monday entry.

Runs main.py into a temp directory and asserts the output satisfies the
sealed gate (UTF-8 text, 1-20 chars, not only whitespace) plus the brief's
first criterion (a single word, no spaces) and matches the intended choice.
"""

import os
import subprocess
import sys
import tempfile

EXPECTED_WORD = "Wakeday"
HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        result = subprocess.run(
            [sys.executable, os.path.join(HERE, "main.py")],
            env=env,
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0, f"main.py failed: {result.stderr}"
        print(result.stdout.strip())

        path = os.path.join(tmp, "entry.txt")
        assert os.path.isfile(path), "entry.txt was not created"

        raw = open(path, "rb").read()
        text = raw.decode("utf-8")  # raises UnicodeDecodeError if not valid UTF-8
        assert 1 <= len(text) <= 20, f"length {len(text)} outside 1-20"
        assert text.strip(), "entry is only whitespace"
        assert text == text.strip(), "entry has leading/trailing whitespace"
        assert not any(ch.isspace() for ch in text), "entry is not a single word"
        assert "\n" not in text and "\r" not in text, "entry contains a newline"
        assert text == EXPECTED_WORD, f"expected {EXPECTED_WORD!r}, got {text!r}"

        print(f"PASS: entry.txt = {text!r} ({len(raw)} bytes, valid UTF-8, "
              f"single word, no trailing newline)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
