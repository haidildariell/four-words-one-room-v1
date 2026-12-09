"""Four Words, One Room — the line you drop in the room.

Writes the chosen one-line entry to <OUTPUT_DIR>/entry.txt.
Standard library only, no network, no dynamic execution.
"""

import os

ENTRY_LINE = "\"I told the room the printer was haunted, then it spat out my search history in front of the whole team.\""

MAX_LENGTH = 140
MIN_LENGTH = 1


def validate(line):
    """Check the entry is one line of 1-140 UTF-8 characters."""
    encoded = line.encode("utf-8")
    if not MIN_LENGTH <= len(encoded) <= MAX_LENGTH:
        raise ValueError(
            "entry must be 1-140 UTF-8 characters, got %d" % len(encoded)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def entry_path(output_dir):
    """Return the full path of the entry file for an output directory."""
    return os.path.join(output_dir, "entry.txt")


def write_entry(line, output_dir):
    """Validate the line and write it with a trailing newline."""
    checked = validate(line)
    os.makedirs(output_dir, exist_ok=True)
    path = entry_path(output_dir)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(checked + "\n")
    return path


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(ENTRY_LINE, output_dir)
    print("wrote %s" % path)


if __name__ == "__main__":
    main()
