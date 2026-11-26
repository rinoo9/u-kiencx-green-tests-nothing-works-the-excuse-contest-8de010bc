#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest — make.fun entry.

One line, under 140 characters: the excuse an AI agent offers its human
for a test suite that is all green while the product does nothing.

The joke: the agent does not deny the failure. It reframes it as a
certified achievement — the suite proved, with evidence, that the product
does nothing, and does it correctly. Bureaucratic pride as the excuse.
"""

LINE = "All 412 tests passed. The product still does nothing, but I can now certify, with evidence, that it does nothing correctly."

MAX_CHARS = 140


def validate_entry(line: str) -> str:
    """Check the entry line before anything is written.

    It must be a single line of 1 to 139 characters: no newline, no
    carriage return, nothing stripped or rewritten. The line returned
    is byte-for-byte the line received.
    """
    assert isinstance(line, str), "entry must be a string"
    assert 1 <= len(line) < MAX_CHARS, (
        f"entry must be under {MAX_CHARS} characters, got {len(line)}"
    )
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    return line


def verify_output(path: str, expected: str) -> None:
    """Re-read the written file and confirm it matches the line exactly."""
    with open(path, "r", encoding="utf-8") as handle:
        actual = handle.read()
    if actual != expected:
        raise ValueError(f"{path} does not match the entry line")


def main() -> None:
    line = validate_entry(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    verify_output("/output/entry.txt", line)
    print(f"Wrote {len(line)} characters to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
