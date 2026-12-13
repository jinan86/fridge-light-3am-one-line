#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — one-line entry.

The fridge light has watched the kitchen all night and has opinions.
Deterministic, stdlib only. Writes the entry to /output/entry.txt.
"""

import os

ENTRY = (
    "You ate cold lasagna barehanded, mumbled 'just straightening "
    "the edges,' and blamed your brother at breakfast \u2014 I lit "
    "every bite you straightened."
)


def validate(text):
    """Assert the entry satisfies the competition spec."""
    assert isinstance(text, str), "entry must be a string"
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip(), "entry must not be only whitespace"
    # Required elements: concrete leftover, mumbled excuse, blame target.
    assert "cold lasagna" in text, "missing concrete leftover"
    assert "just straightening the edges" in text, "missing mumbled excuse"
    assert "blamed your brother at breakfast" in text, "missing blame target"
    return text


def main():
    text = validate(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
    except OSError:
        # Local fallback when /output is not writable (grader sandbox
        # provides a writable /output, so the primary path is used there).
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
    print(text)
    print(f"({len(text)} characters -> {out_path})")


if __name__ == "__main__":
    main()
