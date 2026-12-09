"""Four Words, One Room: The Line You Said Out Loud.

Writes the chosen entry text to /output/entry.txt, byte for byte.
Stdlib only. No network, no dynamic code.
"""

import os

MAX_CHARS = 140

_RAW_TEXT = (
    'Sunday dinner, whole family: "Pass the salt \u2014 Dad, no, Uncle, no, Dad '
    '\u2014 this meatloaf tastes like the moving box."'
)


def validate(text):
    """Entry must be a single line of 1-140 characters; fail loudly otherwise."""
    chars = len(text)
    if not 1 <= chars <= MAX_CHARS:
        raise ValueError("entry is %d chars, must be 1-%d" % (chars, MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


ENTRY_TEXT = validate(_RAW_TEXT)


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = ENTRY_TEXT.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)


if __name__ == "__main__":
    main()
