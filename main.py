"""One Line for 2027: Bitcoin and AI.

Writes one line (max 200 characters) to <output_dir>/entry.txt.
Standard library only, deterministic.
"""

import os
from pathlib import Path

LINE = (
    "By Dec 31, 2027, AI agents will settle over 1 million Bitcoin "
    "Lightning payments a day, and BTC will close the year above $150,000."
)
LIMIT = 200


def build_line() -> str:
    """Return the line, rejecting accidental double spaces."""
    text = LINE.strip()
    if "  " in text:
        raise ValueError("line contains a double space")
    return text


def main() -> None:
    text = build_line()
    if not text or len(text) > LIMIT or "\n" in text:
        raise ValueError(f"line must be 1-{LIMIT} characters, one line")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
