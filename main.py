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
    """Assert the entry satisfies every element of the competition spec.

    Spec: one English line (<=160 chars) spoken by the fridge light at
    3 a.m., containing a concrete leftover, a mumbled mid-bite excuse,
    who gets blamed at breakfast, and a final clause that turns the
    excuse back on the eater.
    """
    assert isinstance(text, str), "entry must be a string"
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    # Exactly one line: no line breaks, tabs, or padding whitespace.
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "\t" not in text, "entry must not contain tabs"
    assert text == text.strip(), "entry must not have leading/trailing space"
    assert "  " not in text, "entry must not contain double spaces"
    assert text.endswith("."), "entry must end as a complete sentence"
    text.encode("utf-8")  # gate reads /output/entry.txt as UTF-8

    # Required elements, in story order: leftover -> excuse -> blame -> twist.
    required = (
        ("cold lasagna", "concrete leftover"),
        ("barehanded", "mid-bite detail"),
        ("mumbled 'just straightening the edges,'", "mumbled excuse"),
        ("blamed your brother at breakfast", "who is blamed at breakfast"),
        ("I lit every bite you straightened.", "final twisting clause"),
    )
    positions = []
    for needle, label in required:
        assert needle in text, f"missing {label}: {needle!r}"
        positions.append(text.index(needle))
    assert positions == sorted(positions), "story beats must stay in order"
    # The em dash sets off the fridge light's own voice for the twist.
    assert " \u2014 I lit " in text, "missing fridge-light twist clause"
    return text


def write_entry(text):
    """Write the entry as UTF-8, preferring the grader's /output gate path.

    Falls back to ./output/entry.txt when /output is not writable
    (local runs outside the grader sandbox). Returns the path written.
    """
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, "entry.txt")
            with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text + "\n")
            return out_path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main():
    text = validate(ENTRY)
    out_path = write_entry(text)
    print(text)
    print(f"({len(text)} characters -> {out_path})")


if __name__ == "__main__":
    main()
