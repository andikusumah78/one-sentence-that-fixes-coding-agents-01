"""One sentence that fixes coding agents.

Writes one original system-prompt line to /output/entry.txt.
Pure standard library.
"""

import os

MAX_CHARS = 200

LINE = "Before you claim a fix is done, run the project's own tests against the real code and quote the failing test you made pass \u2014 or say what you could not verify."


def entry_output_path():
    """Return the entry output path, honouring MAKEFUN_OUTPUT_DIR."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def validate_line(line):
    """Check the line satisfies the bounty gate: 1-200 chars, not blank.

    Also require a single sentence on a single line: no sentence-ending
    punctuation ('.', '!' or '?') may appear before the final character,
    and no newline may appear inside it, so the entry reads as one
    sentence, as the bounty asks.
    """
    if not isinstance(line, str):
        raise TypeError("entry line must be a string")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError("entry line must be at most 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    body = line.rstrip()
    if any(mark in body[:-1] for mark in ".!?"):
        raise ValueError("entry line must be a single sentence")
    return line


def main():
    line = validate_line(LINE)
    path = entry_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
