"""One honest line.

Builds the single required output line from named parts, validates it,
writes it to the entry output path with no trailing newline, and prints it.
"""

import os
import sys

PART_PROMPT = "Your prompt was three words."
PART_COMPLAINT = "Your complaint was three paragraphs."

MIN_LEN = 1
MAX_LEN = 200


def build_line():
    """Join the two named sentence parts into the single output line."""
    parts = [PART_PROMPT, PART_COMPLAINT]
    return " ".join(parts)


def validate_line(line):
    """Ensure the line is a non-empty string within the allowed length."""
    if not isinstance(line, str):
        raise ValueError("output line must be a string")
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise ValueError(
            "output line must be %d-%d chars, got %d" % (MIN_LEN, MAX_LEN, len(line))
        )
    return line


def resolve_output_path():
    """Return the entry output path, honouring $ENTRY_OUTPUT when set."""
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return env_path
    return "/output/entry.txt"


def write_output(line, path):
    """Write the line with no trailing newline, creating dirs as needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return path


def main(argv=None):
    """Build, validate, write and print the one honest line."""
    line = validate_line(build_line())
    path = resolve_output_path()
    write_output(line, path)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
