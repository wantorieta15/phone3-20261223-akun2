#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest.

This tiny program writes a single one-line comedy entry, spoken in
the voice of a phone whose battery has just dropped to three
percent. The joke borrows the flat, helpful tone of a calendar
reminder and then lets the dying phone make an executive decision
about the appointment it was supposed to protect.

The entry is deliberately kept as one plain constant so that the
exact text that gets written can be read, counted, and checked at
a glance. There are no external dependencies: only the Python
standard library is used, and only for environment lookup, path
handling, and file permissions.

Output behaviour
----------------
By default the entry is written to ``/output/entry.txt``. When the
``MAKEFUN_OUTPUT_DIR`` environment variable is set, that directory
is used instead, which makes local test runs possible without
touching the real output location. The file is written directly
with ``open()`` and then given mode ``0o644`` so that any grader
running under a different user can still read it.
"""

import os
import sys

# The one-line entry. It must stay between 1 and 140 characters,
# occupy exactly one line, and keep the em dash as a UTF-8
# character (character count, not byte count, is what matters).
ENTRY = (
    "Reminder: dentist, Tuesday, 9 a.m. sharp. At 3%, I'm cancelling "
    "us both — tell your molars I tried, then chose death."
)

# Hard limits for the contest entry.
MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 140

# Default output location and the environment variable that can
# override the output directory for local testing.
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
OUTPUT_FILENAME = "entry.txt"

# Readable by everyone, writable only by the owner. Setting this
# explicitly avoids files that a grader under another uid cannot
# open.
OUTPUT_FILE_MODE = 0o644


def validate_entry(entry):
    """Check that ``entry`` obeys the one-line contest rules.

    Returns the entry unchanged when it is valid. Raises
    ``ValueError`` with a plain explanation when it is empty,
    spans more than one line, or exceeds the character limit.
    Length is measured in characters so multibyte characters
    such as the em dash count once, as a reader would count.
    """
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) < MIN_ENTRY_LENGTH:
        raise ValueError("entry is too short")
    if len(entry) > MAX_ENTRY_LENGTH:
        raise ValueError(
            "entry is %d characters; the limit is %d"
            % (len(entry), MAX_ENTRY_LENGTH)
        )
    return entry


def choose_output_dir(environ=None):
    """Return the directory the entry file should be written to.

    ``MAKEFUN_OUTPUT_DIR`` wins when it is set to a non-empty
    value; otherwise the default ``/output`` directory is used.
    ``environ`` is injectable so the choice can be reasoned about
    without mutating the real process environment.
    """
    env = os.environ if environ is None else environ
    override = env.get(OUTPUT_DIR_ENV_VAR, "").strip()
    if override:
        return override
    return DEFAULT_OUTPUT_DIR


def output_path_for(output_dir):
    """Join an output directory with the fixed entry filename."""
    return os.path.join(output_dir, OUTPUT_FILENAME)


def write_entry(entry, output_dir):
    """Write ``entry`` directly to ``entry.txt`` in ``output_dir``.

    The directory is created when needed. The file itself is
    written in place with ``open()`` — no temporary file and no
    rename step — and its permissions are then set explicitly
    to ``0o644``. Returns the path that was written.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = output_path_for(output_dir)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    os.chmod(path, OUTPUT_FILE_MODE)
    return path


def main(argv=None):
    """Validate the entry and write it to the chosen directory.

    Returns 0 on success. On a validation problem the reason is
    printed to stderr and 1 is returned, so a failing run is
    loud instead of silently producing a bad entry file.
    """
    del argv  # The program takes no command-line arguments.
    try:
        entry = validate_entry(ENTRY)
    except ValueError as error:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    path = write_entry(entry, choose_output_dir())
    print("wrote %d-character entry to %s" % (len(entry), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
