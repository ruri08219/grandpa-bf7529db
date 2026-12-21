"""Grandpa's Funniest One-Liner — deliver the contest text.

Writes one short line of comedy, the funniest text a grandpa would
send, to entry.txt in the output folder. The line is pinned in this
file, checked against the gate's rules (UTF-8 text, 1 to 200
characters, not only white space), and written exactly as judged.
Standard library only, so the grading sandbox needs nothing beyond
Python itself.
"""

import sys
from pathlib import Path

ENTRY = (
    "Grandpa here, sweetheart. Don't call after 7 \u2014 Grandma's show "
    "is on and she'll tell them I'm deceased again. I'm on the porch "
    "with the good binoculars."
)
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    """Check the gate's rules: length, content, clean encoding."""
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, "
        f"gate wants {MIN_CHARS} to {MAX_CHARS}"
    )
    assert text.strip(), "entry is only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert all(ord(ch) >= 32 for ch in text), "entry has control characters"
    text.encode("utf-8")  # raises if the text cannot be UTF-8
    return text


def main() -> None:
    text = validate(ENTRY)

    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    staging = out_dir / "entry.txt.part"
    try:
        staging.write_text(text, encoding="utf-8")
        staging.replace(target)
    except BaseException:
        # Never leave a half-written staging file behind: the gate
        # should only ever see the finished entry.txt or nothing.
        staging.unlink(missing_ok=True)
        raise

    landed = target.read_text(encoding="utf-8")
    assert landed == text, "landed file differs from the pinned entry"
    validate(landed)
    print(
        f"entry.txt ready: {target} | {len(landed)} characters "
        f"(gate allows up to {MAX_CHARS})"
    )
    print(landed)


if __name__ == "__main__":
    main()
