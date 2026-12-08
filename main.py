"""makefun-data2-oneliner: writes the winning one-liner to /output/entry.txt."""

import os

LINE = (
    "I renamed every variable to data2 because I ran a deduplication pass "
    "and discovered the codebase only ever had one variable, wearing 4,000 "
    "different costumes."
)


def write_entry(line, path="/output/entry.txt"):
    """Write exactly one line to path, no trailing newline, mode 0644.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    whitespace, so validate the length before writing anything.
    """
    if not (1 <= len(line) <= 200):
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


def main():
    write_entry(LINE)


if __name__ == "__main__":
    main()
