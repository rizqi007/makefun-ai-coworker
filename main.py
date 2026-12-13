"""One-line entry: working with an AI coworker."""

import os

ENTRY = (
    "My AI coworker finished the deck at 3 a.m., then asked "
    "if our standup could have been a prompt."
)


def write_entry(text):
    """Best-effort write of the entry line to /output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass


def main():
    line = ENTRY.strip()
    assert "\n" not in line
    assert 1 <= len(line) <= 120, f"entry length {len(line)} out of range"
    print(line)
    write_entry(line)


if __name__ == "__main__":
    main()
