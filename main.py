"""Last Cookie Excuse: write one funny excuse line to entry.txt.

The competition gate accepts UTF-8 text of 1 to 120 characters that is not
only whitespace. This program validates its own line against that gate
before writing, so a bad edit fails loudly instead of producing an invalid
entry.
"""

import os
from pathlib import Path

ENTRY = (
    "The last cookie was a gingerbread man missing one leg; "
    "I ate him so he wouldn't have to hop through Christmas."
)


def check_gate(text: str) -> None:
    """Fail loudly if the line would not pass the 1-120 character gate."""
    if not 1 <= len(text) <= 120:
        raise SystemExit(f"entry is {len(text)} characters, gate is 1-120")
    if not text.strip() or "\n" in text:
        raise SystemExit("entry must be one non-blank line")


def main() -> None:
    check_gate(ENTRY)

    # The grader reads /output/entry.txt; OUTPUT_DIR only redirects local
    # verification runs. Create the directory if needed, never remove it:
    # a populated output directory must survive with its other files intact.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
