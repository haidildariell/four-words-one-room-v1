"""Four Words, One Room — entry writer.

Writes exactly one line of text (the chosen line) to <output dir>/entry.txt.
Stdlib only. No network, no eval/exec, no subprocess. Deterministic.
"""

import os

ENTRY_LINE = (
    '"I told the room the printer was haunted, then it spat out '
    'my search history in front of the whole team."'
)

MIN_LEN = 1
MAX_LEN = 140


def validate(line):
    n = len(line.encode("utf-8"))
    if not (MIN_LEN <= n <= MAX_LEN):
        raise ValueError("entry length %d outside %d-%d" % (n, MIN_LEN, MAX_LEN))
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def write_entry(output_dir):
    line = validate(ENTRY_LINE)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return path


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(output_dir)
    print("wrote", path)


if __name__ == "__main__":
    main()
