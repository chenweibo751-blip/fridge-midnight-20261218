#!/usr/bin/env python3
"""Write one midnight-fridge sentence to /output/entry.txt.

The joke escalates in three concrete beats: an innocent midnight
trip for one sip of water, all three cold dumplings eaten from a
roommate's container labeled DO NOT TOUCH, and the empty container
put back with a sticky note blaming the victim's snack security.
The punchline lands last.
"""

import os
from pathlib import Path

ENTRY = (
    "I opened the fridge at midnight for one sip of water, ate all "
    "three cold dumplings from my roommate's container labeled "
    "DO NOT TOUCH, then put it back empty with a sticky note: "
    "'we need to talk about your snack security'."
)
MAX_CHARS = 280


def validate(entry: str) -> str:
    """Return the entry stripped, or raise if it breaks the rules.

    The entry must be exactly one sentence on one line, at most 280
    characters, with the concrete beats that carry the joke (the
    midnight water trip, the three dumplings, the DO NOT TOUCH
    label, and the snack-security punchline) all present.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    text = entry.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, limit is {MAX_CHARS}"
        )
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be one line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text != text.strip() or text[0].islower():
        raise ValueError("entry must start capitalised, without padding")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if any(char in text for char in "!?;"):
        raise ValueError("entry must be one plain sentence")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry contains control characters")
    for required in ("midnight", "one sip of water",
                     "three cold dumplings", "DO NOT TOUCH",
                     "snack security"):
        if required not in text:
            raise ValueError(f"entry is missing: {required}")
    return text


def output_dir() -> Path:
    """Resolve where entry.txt should be written.

    An explicit MAKEFUN_OUTPUT_DIR wins, then the harness /output
    directory when it exists and is writable, and finally an output
    folder beside this file for local runs.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    """Validate the entry, write it to entry.txt, and print it.

    Validation runs before any file is touched and again on the
    exact string about to be written, so the file on disk and the
    line printed to stdout are always the same checked sentence.
    The entry text itself is fixed above; only the checks and the
    output handling around it may change.
    """
    text = validate(ENTRY)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    # Re-validate right before writing so nothing unchecked reaches
    # disk, and pin the file mode so the grader can read it back.
    text = validate(text)
    target.write_text(text + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass  # Some mounted filesystems refuse chmod; do not fail.
    print(text)


if __name__ == "__main__":
    main()
