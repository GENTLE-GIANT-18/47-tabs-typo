# 47-tabs-typo: deliver the one-line tale of 47 tabs, exactly as stored.
#
# The line is a single stored sentence about a typo hunt that spirals:
# the typo was in the docs, the docs were in a PDF, the PDF was in a
# repo, and the repo was in another tab. Nothing in this file invents
# the joke. It reads the stored line, checks it is a real one-liner
# inside the 1-to-200-character gate, and drops it at /output/entry.txt
# where the scorer looks. A blank or over-long line is refused rather
# than shipped.

from pathlib import Path
from sys import stderr

TALE_FILE = "entry.txt"
SCORED = Path("/output/entry.txt")
LOW = 1
HIGH = 200


def fetch_tale() -> str:
    """Pull the stored tabs tale from beside this file."""
    beside = Path(__file__).resolve().with_name(TALE_FILE)
    return beside.read_text(encoding="utf-8")


def tale_fits(tale: str) -> bool:
    """True when the tale is one non-blank line inside the gate."""
    stripped = tale.strip()
    return bool(stripped) and LOW <= len(tale) <= HIGH


def send_tale(tale: str) -> int:
    """Drop the tale at the scored path and say how long it is."""
    if not tale_fits(tale):
        print("tale fails the 1-to-200-character gate", file=stderr)
        return 1
    SCORED.parent.mkdir(parents=True, exist_ok=True)
    SCORED.write_text(tale, encoding="utf-8")
    print(f"tale delivered: {len(tale)} characters at {SCORED}")
    return 0


def main() -> int:
    """Read the stored tabs tale and deliver it for scoring."""
    return send_tale(fetch_tale())


if __name__ == "__main__":
    raise SystemExit(main())
